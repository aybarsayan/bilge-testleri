"""Tokenizer'a bakarak "bu model Türkçeye ne kadar yer ayırmış?" sorusuna dolaylı cevap.

Önemli: ağırlıklardan "eğitim verisinin %X'i Türkçe" KESİN olarak okunamaz. Ama tokenizer (sözlük) eğitildiği
verinin dil karışımını yansıtır: çok görülen dizgiler sözlüğe girer ve BPE birleştirme listesinde öne çıkar
(bkz. Hayase vd. 2024, "Data Mixture Inference"). Burada üç dolaylı ölçü üretiyoruz:

  1) Sözlük payı   : kelime-benzeri parçaların yüzde kaçı yalnız Türkçede (Türk dillerinde) olan harfleri (ğ ı ş İ) taşıyor
  2) Türkçe kelime : sözlükte bütün hâlinde duran, mevzuat korpusumuzda geçen ama İngilizce referans metinde geçmeyen kelimeler
  3) Erken birleştirme payı: ilk 1k/5k/20k birleştirmede Türkçeye özgü parçaların payı ve bazı simge parçaların sırası
     (sıra ne kadar önde → tokenizer'ın eğitim verisinde o dizgi o kadar sıktı)

Kaynaklar: GGUF (kendi küçük okuyucumuz, gguf paketi gerekmez), HF tokenizer.json, tiktoken o200k_base (referans).
Kullanım:
  python testler/12-tokenizer/kod/turkce_payi.py --gguf qwen3.5=$MODELLER/Qwen3.5-9B-Q4_K_M.gguf \
      --hf kumru-2b=$MODELLER/kumru-2b-hf [--hf bilge=/yol] [--gguf bilge=/yol.gguf]
Çıktı: testler/12-tokenizer/sonuclar/turkce_payi.json + ekrana tablo
(Sözlük dökümleri sonuclar/sozlukler/ altına yazılır; depoya girmez.)
"""
from __future__ import annotations

import argparse
import json
import re
import struct
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from ortak import DEPO  # noqa: E402

CIKTI = (Path(__file__).resolve().parent.parent / "sonuclar") / "turkce_payi.json"
SOZ = (Path(__file__).resolve().parent.parent / "sonuclar") / "sozlukler"
OZEL = set("ğışİĞŞ")            # Türkçeye (Türk dillerine) özgü harfler
GENIS = OZEL | set("çöüÇÖÜ")
SIMGELER = [" bir", " ve", " için", "ları", "leri", "ğı", "ğ", "ı", "ş", " değil", " olarak",
            " the", " and", "ing", " der", " und", " de", " la"]


# ---------- GPT-2 byte-level çözümü ----------
def _b2u():
    bs = list(range(ord("!"), ord("~") + 1)) + list(range(ord("¡"), ord("¬") + 1)) + list(range(ord("®"), ord("ÿ") + 1))
    cs = bs[:]
    n = 0
    for b in range(256):
        if b not in bs:
            bs.append(b); cs.append(256 + n); n += 1
    return {chr(c): b for b, c in zip(bs, cs)}


U2B = _b2u()


def bl_coz(tok: str) -> str:
    try:
        return bytes(U2B[ch] for ch in tok).decode("utf-8", errors="replace")
    except KeyError:
        return tok.replace("▁", " ")


# ---------- minimal GGUF okuyucu (yalnız metadata) ----------
def gguf_meta(yol: str, anahtarlar: set[str]) -> dict:
    f = open(yol, "rb")
    rd = lambda fmt: struct.unpack("<" + fmt, f.read(struct.calcsize(fmt)))[0]
    assert f.read(4) == b"GGUF"
    rd("I"); rd("Q"); nkv = rd("Q")
    sabit = {0: "B", 1: "b", 2: "H", 3: "h", 4: "I", 5: "i", 6: "f", 7: "?", 10: "Q", 11: "q", 12: "d"}

    def deger(t, tut=True):
        if t == 8:
            n = rd("Q"); b = f.read(n)
            return b.decode("utf-8", errors="replace") if tut else None
        if t == 9:
            it = rd("I"); n = rd("Q")
            return [deger(it, tut) for _ in range(n)] if tut else [deger(it, False) for _ in range(n)] and None
        return rd(sabit[t])

    out = {}
    for _ in range(nkv):
        k = deger(8); t = rd("I")
        v = deger(t, k in anahtarlar or t != 9)
        if k in anahtarlar:
            out[k] = v
    return out


# ---------- tokenizer yükleyiciler: (parçalar listesi [birleştirme sırasıyla], birleştirme sonuçları) ----------
def sp_coz(tok: str) -> str:          # SentencePiece/Gemma/Llama-2 tarzı: ▁ = boşluk, byte-level değil
    return tok.replace("\u2581", " ")


def gguf_yukle(yol):
    m = gguf_meta(yol, {"tokenizer.ggml.tokens", "tokenizer.ggml.merges", "tokenizer.ggml.model", "tokenizer.ggml.scores"})
    bl = m.get("tokenizer.ggml.model") == "gpt2"
    coz = bl_coz if bl else sp_coz
    toks = [coz(t) for t in m["tokenizer.ggml.tokens"]]
    merges = [coz(x.replace(" ", "", 1)) for x in m.get("tokenizer.ggml.merges", [])]
    if not merges and m.get("tokenizer.ggml.scores"):   # SPM: birleştirme listesi yok → skor sırası (yüksek = sık)
        sc = m["tokenizer.ggml.scores"]
        merges = [toks[i] for i in sorted(range(len(toks)), key=lambda i: -sc[i]) if len(toks[i]) > 1]
    return toks, merges


def hf_yukle(klasor):
    d = json.loads((Path(klasor) / "tokenizer.json").read_text(encoding="utf-8"))
    vocab = d["model"]["vocab"]
    coz = bl_coz if "ByteLevel" in json.dumps(d.get("pre_tokenizer")) + json.dumps(d.get("decoder")) else sp_coz
    if isinstance(vocab, list):                          # Unigram: [[parça, skor], ...]
        vocab = {t: i for i, (t, _s) in enumerate(vocab)}
    toks = [coz(t) for t, _ in sorted(vocab.items(), key=lambda kv: kv[1])]
    merges = []
    for x in d["model"].get("merges", []):
        a, b = (x.split(" ", 1) if isinstance(x, str) else x)
        merges.append(coz(a + b))
    return toks, merges


def o200k_yukle():
    import tiktoken
    e = tiktoken.get_encoding("o200k_base")
    items = sorted(e._mergeable_ranks.items(), key=lambda kv: kv[1])
    toks = [b.decode("utf-8", errors="replace") for b, _ in items]
    return toks, [t for t, (b, _) in zip(toks, items) if len(b) > 1]   # sıra = rank


# ---------- referans kelime kümeleri ----------
def tr_kelimeler() -> Counter:
    c = Counter()
    veri = [d for d in (DEPO / "testler").glob("*/veri") if d.is_dir()]
    for p in [q for d in veri for uz in ("*.txt", "*.jsonl", "*.json") for q in d.rglob(uz)]:
        try:
            c.update(w.lower() for w in re.findall(r"[^\W\d_]+", p.read_text(encoding="utf-8", errors="ignore")))
        except Exception:
            pass
    return c


def en_kelimeler() -> set[str]:
    s = set()
    for p in Path("/usr/share/common-licenses").glob("*"):
        if p.is_file():
            s.update(w.lower() for w in re.findall(r"[A-Za-z]+", p.read_text(errors="ignore")))
    return s


def kelime_benzeri(t: str) -> str | None:
    w = t.strip()
    return w if len(w) >= 2 and re.fullmatch(r"[^\W\d_]+", w) else None


def olc(ad, toks, merges, trk: set, en: set) -> dict:
    kb = [w for w in (kelime_benzeri(t) for t in toks) if w]
    ozel = sum(any(ch in OZEL for ch in w) for w in kb)
    genis = sum(any(ch in GENIS for ch in w) for w in kb)
    latin = sum(bool(re.fullmatch(r"[A-Za-zÀ-ɏ]+", w)) for w in kb)
    trw = sum(1 for w in kb if len(w) >= 4 and w.lower() in trk and w.lower() not in en)
    r = {"sozluk": len(toks), "kelime_benzeri": len(kb), "latin": latin,
         "ozel_harf": ozel, "ozel_harf_pay_latin": round(100 * ozel / max(latin, 1), 2),
         "genis_harf_pay_latin": round(100 * genis / max(latin, 1), 2),
         "tr_kelime": trw, "tr_kelime_pay_latin": round(100 * trw / max(latin, 1), 2),
         "birlestirme": len(merges)}
    for n in (1000, 5000, 20000):
        ilk = [kelime_benzeri(m) or "" for m in merges[:n]]
        ilk_l = [w for w in ilk if w and re.fullmatch(r"[A-Za-zÀ-ɏ]+", w)]
        r[f"ilk{n}_ozel_pay"] = round(100 * sum(any(ch in OZEL for ch in w) for w in ilk_l) / max(len(ilk_l), 1), 2)
    sira = {}
    idx = {}
    for i, m in enumerate(merges):
        idx.setdefault(m, i)
    for s in SIMGELER:
        i = idx.get(s)
        sira[s] = None if i is None else {"sira": i, "yuzdelik": round(100 * i / max(len(merges), 1), 2)}
    r["simge_sira"] = sira
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gguf", action="append", default=[])
    ap.add_argument("--hf", action="append", default=[])
    ap.add_argument("--o200k", action="store_true", default=True)
    a = ap.parse_args()
    trc = tr_kelimeler(); trk = {w for w, n in trc.items() if n >= 3}
    en = en_kelimeler()
    print(f"TR referans kelime: {len(trk)}  EN referans kelime: {len(en)}", file=sys.stderr)
    sonuc = json.loads(CIKTI.read_text()) if CIKTI.exists() else {}
    isler = [(x.split("=", 1), gguf_yukle) for x in a.gguf] + [(x.split("=", 1), hf_yukle) for x in a.hf]
    if a.o200k:
        isler.append((["chatgpt-o200k", None], lambda _: o200k_yukle()))
    for (ad, yol), f in isler:
        toks, merges = f(yol)
        sonuc[ad] = olc(ad, toks, merges, trk, en)
        # sözlüğü sakla; daha önce kaydedilmiş sözlüklerle örtüşme (aynı tokenizer mı? → "sıfırdan mı, üstüne mi?")
        SOZ.mkdir(parents=True, exist_ok=True)
        (SOZ / f"{ad}.json").write_text(json.dumps(toks, ensure_ascii=False))
    for ad in sonuc:
        p = SOZ / f"{ad}.json"
        if not p.exists():
            continue
        A = set(json.loads(p.read_text()))
        sonuc[ad]["ortusme"] = {q.stem: round(100 * len(A & (B := set(json.loads(q.read_text())))) / len(A | B), 1)
                                for q in sorted(SOZ.glob("*.json")) if q.stem != ad}
        print(ad, json.dumps({k: v for k, v in sonuc[ad].items() if k != "simge_sira"}, ensure_ascii=False), file=sys.stderr)
    CIKTI.parent.mkdir(parents=True, exist_ok=True)
    CIKTI.write_text(json.dumps(sonuc, ensure_ascii=False, indent=1))
    print(json.dumps(sonuc, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
