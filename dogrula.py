"""Videodaki başlık sayılarını depodaki sonuç dosyalarından yeniden hesaplar (model çağırmaz, ağ kullanmaz).

Kullanım:  python dogrula.py            → ekrana yazar
           python dogrula.py --md       → DOGRULAMA.md dosyasını yeniden yazar
Yalnız Python standart kütüphanesi gerekir.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

DEPO = Path(__file__).resolve().parent
T = DEPO / "testler"
SATIRLAR: list[str] = []


def yaz(s: str = "") -> None:
    SATIRLAR.append(s)
    print(s)


def jl(p: Path) -> list[dict]:
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def yuzde(a: float, b: float, n: int = 1) -> float:
    return round(100 * a / b, n) if b else float("nan")


def tablo(baslik: list[str], satirlar: list[list]) -> None:
    yaz("| " + " | ".join(baslik) + " |")
    yaz("|" + "---|" * len(baslik))
    for s in satirlar:
        yaz("| " + " | ".join(str(x) for x in s) + " |")
    yaz()


KONTROL: list[tuple[str, object, object]] = []


def kontrol(ad: str, hesap, beklenen) -> None:
    KONTROL.append((ad, hesap, beklenen))


# ---------------------------------------------------------------- 01 mevzuat
def t01() -> None:
    yaz("## 01 · Mevzuat: aynı soru, üç koşul")
    d = T / "01-mevzuat-zaman"
    gec = set()
    for ad in ("denetim.jsonl", "elle.jsonl"):
        gec |= {x["id"] for x in jl(d / "veri" / "sorular" / ad) if not x.get("gecerli", True)}
    S = defaultdict(list)
    for p in jl(d / "sonuclar" / "yayin" / "puanlar.jsonl"):
        if p["id"] not in gec:
            S[(p["model"], p["kosul"])].append(p["dogru"])
    satir = []
    for m in ["bilge-ceviri-27b", "gemma3-27b-q4", "qwen3.5-27b-q4", "qwen3.8-27b-q4", "kumru-2b-tf", "qwen3.5-2b-q4"]:
        r = [m] + [f"{yuzde(sum(S[(m, k)]), len(S[(m, k)]))} (n={len(S[(m, k)])})" for k in ("kapali", "duz", "tarih")]
        satir.append(r)
    tablo(["Model", "Doğrudan (kapali)", "Kanun metniyle (duz)", "Metin + tarih (tarih)"], satir)
    b = [yuzde(sum(S[("bilge-ceviri-27b", k)]), len(S[("bilge-ceviri-27b", k)])) for k in ("kapali", "duz", "tarih")]
    kontrol("01 BİLGE doğrudan %", b[0], 25.5)
    kontrol("01 BİLGE kanun metniyle %", b[1], 79.4)
    kontrol("01 BİLGE metin+tarih %", b[2], 97.1)


# ---------------------------------------------------------------- 02 EA-MT
def t02() -> None:
    yaz("## 02 · EA-MT özel ad çevirisi")
    d = T / "02-ea-mt-ozel-ad" / "sonuclar"
    rows = list(csv.DictReader(open(d / "puanli.csv", encoding="utf-8")))
    modeller = [k for k in rows[0] if k not in ("id", "alt_1375")]
    alt = [r for r in rows if r["alt_1375"] == "1"]

    def oran(m, R):
        v = [int(r[m]) for r in R if r[m] != ""]
        return yuzde(sum(v), len(v), 2), len(v)

    satir = [[m, *oran(m, alt), *oran(m, rows)] for m in sorted(modeller, key=lambda m: -oran(m, alt)[0])]
    tablo(["Model", "1.375 alt küme %", "n", "Tam set %", "n"], satir)
    b, g = "bilge-ceviri-27b-q4", "gemma3-27b-q4"
    yb = sum(1 for r in alt if r[b] == "1" and r[g] == "0")
    yg = sum(1 for r in alt if r[g] == "1" and r[b] == "0")
    ik = sum(1 for r in alt if r[g] == "1" and r[b] == "1")
    hic = sum(1 for r in alt if r[g] == "0" and r[b] == "0")
    acik = [g, "qwen3.5-27b-fp8", "qwen3.8-27b-fp8", "translategemma-27b-q4"]
    yalniz = sum(1 for r in alt if r[b] == "1" and all(r[a] == "0" for a in acik))
    yaz(f"BİLGE ve Gemma 3 (ikisi de Q4, aynı 1.375 soru): yalnız BİLGE doğru **{yb}**, yalnız Gemma doğru **{yg}**, "
        f"ikisi de doğru {ik}, ikisi de yanlış {hic} (oran {yb}/{yg} = {round(yb / yg, 2)}).")
    yaz(f"Beş açık model içinde yalnız BİLGE'nin doğru çevirdiği soru: **{yalniz}**.")
    yaz()
    kontrol("02 BİLGE Q4 alt küme %", oran(b, alt)[0], 43.56)
    kontrol("02 Gemma Q4 alt küme %", oran(g, alt)[0], 32.95)
    kontrol("02 Qwen3.8 alt küme %", oran("qwen3.8-27b-fp8", alt)[0], 32.22)
    kontrol("02 Qwen3.5 alt küme %", oran("qwen3.5-27b-fp8", alt)[0], 31.93)
    kontrol("02 TranslateGemma alt küme %", oran("translategemma-27b-q4", alt)[0], 28.8)
    kontrol("02 Gemini alt küme %", oran("gemini-3.8-flash", alt)[0], 56.95)
    kontrol("02 GPT alt küme %", oran("gpt-6.2-sol", alt)[0], 53.16)
    kontrol("02 Opus alt küme %", oran("opus-5.5", alt)[0], 47.85)
    kontrol("02 BİLGE Q8 alt küme %", oran("bilge-ceviri-27b-q8", alt)[0], 43.2)
    kontrol("02 yalnız BİLGE / yalnız Gemma", f"{yb}/{yg}", "199/53")
    kontrol("02 beş açık model içinde yalnız BİLGE", yalniz, 88)
    q4 = {r["id"]: r["cikti"] for r in jl(d / "bilge-ceviri-27b-q4.jsonl")}
    q8 = {r["id"]: r["cikti"] for r in jl(d / "bilge-ceviri-27b-q8.jsonl")}
    yaz(f"Ejderha örneği (96c9b58d89f274ef): Q8 → {q8['96c9b58d89f274ef']!r} · Q4 → {q4['96c9b58d89f274ef']!r}")
    yaz()


# ---------------------------------------------------------------- 03 gidiş-dönüş
def t03() -> None:
    yaz("## 03 · Kanun maddesi gidiş-dönüş (TR → EN → TR)")
    d = T / "03-gidis-donus"
    M = {m["id"]: m for m in json.load(open(d / "veri" / "maddeler.json", encoding="utf-8"))}
    say = lambda s: sorted(re.findall(r"\d+", s))
    H = defaultdict(list)
    for r in jl(d / "sonuclar" / "hakem_llm.jsonl"):
        for m, v in r["sonuc"].items():
            if isinstance(v.get("puan"), (int, float)):
                H[m].append(v["puan"])
    satir = []
    for p in sorted((d / "sonuclar").glob("*.jsonl")):
        if p.name.startswith("hakem"):
            continue
        R = [r for r in jl(p) if r.get("geri")]
        k = sum(say(r["geri"]) == say(M[r["id"]]["metin"]) for r in R)
        h = H.get(p.stem, [])
        satir.append([p.stem, f"{round(k / len(R), 2)} ({k}/{len(R)})", round(sum(h) / len(h), 2) if h else "-", len(h)])
        if p.stem == "bilge-ceviri-27b-q4":
            kontrol("03 BİLGE sayı koruma (geri)", round(k / len(R), 2), 0.98)
            kontrol("03 BİLGE anlam (hakem 1-5)", round(sum(h) / len(h), 2), 3.5)
        if p.stem == "qwen3.8-27b-fp8":
            kontrol("03 Qwen3.8 anlam (hakem 1-5)", round(sum(h) / len(h), 2), 3.7)
    tablo(["Model", "Sayılar aynen korundu (oran)", "Anlam, LLM hakem (1-5)", "n"], satir)


# ---------------------------------------------------------------- 04 çeviri kalitesi
def t04() -> None:
    yaz("## 04 · Genel çeviri kalitesi (60 metin)")
    d = T / "04-ceviri-kalitesi" / "sonuclar" / "ceviri"
    satir = []
    for p in sorted((d / "uretim").glob("*.jsonl")):
        U = jl(p)
        kb = sum(r["kural"]["basari"] for r in U if r.get("kural")) / len(U)
        hl = [x["puan"] for x in jl(d / "hakem_llm" / p.name) if isinstance(x.get("puan"), (int, float))]
        hq = [x["puan"] for x in jl(d / "hakem" / p.name) if isinstance(x.get("puan"), (int, float))]
        satir.append([p.stem, round(sum(hl) / len(hl), 2), round(sum(hq) / len(hq), 2), yuzde(kb, 1), len(U)])
        if p.stem == "bilge-ceviri-27b-q8":
            kontrol("04 BİLGE karşılaştırmalı hakem", round(sum(hl) / len(hl), 2), 3.95)
        if p.stem == "translategemma-27b-q8":
            kontrol("04 TranslateGemma karşılaştırmalı hakem", round(sum(hl) / len(hl), 2), 4.2)
    satir.sort(key=lambda r: -r[1])
    tablo(["Model", "Karşılaştırmalı LLM hakem (1-5)", "Tek cevaplı hakem Qwen3.8 (1-5)", "Kural kontrolleri %", "n"], satir)


# ---------------------------------------------------------------- 05 kültür
def t05() -> None:
    yaz("## 05 · Kültür çevirisi (63 madde)")
    d = T / "05-kultur"
    sys.path.insert(0, str(d / "kod"))
    import kultur  # noqa: E402  (yalnız listeler ve otomatik puan işlevi kullanılır)
    D = {x[0]: x for x in kultur.M}
    H = {r["id"]: (r.get("sonuc") or {}) for r in jl(d / "sonuclar" / "hakem_llm.jsonl")}
    satir = []
    for p in sorted((d / "sonuclar").glob("*.jsonl")):
        if p.name.startswith("hakem"):
            continue
        R = {}
        for r in jl(p):
            if r.get("cikti") is not None:
                R[r["id"]] = r["cikti"]  # aynı madde tekrar üretildiyse son cevap
        top = n = eksik = 0
        for i, c in R.items():
            x = D[i]
            puan = kultur.otomatik(c, x[3], x[4], x[5] if len(x) > 5 else ())
            if puan is None:
                h = H.get(i, {}).get(p.stem)
                if h is None:
                    eksik += 1
                    continue
                puan = h["puan"]
            top += puan
            n += 1
        satir.append([p.stem, yuzde(top, n), n, eksik])
    satir.sort(key=lambda r: -r[1])
    tablo(["Model", "Puan %", "n", "hakemsiz"], satir)
    s = {r[0]: r[1] for r in satir}
    kontrol("05 BİLGE %", s["bilge-ceviri-27b-q4"], 88.1)
    kontrol("05 TranslateGemma %", s["translategemma-27b-q4"], 94.4)
    kontrol("05 Gemma %", s["gemma3-27b-q4"], 87.3)


# ---------------------------------------------------------------- 06 sosyal
def t06() -> None:
    yaz("## 06 · Sosyal medya / argo (48 kurgusal paylaşım)")
    H = json.load(open(T / "06-sosyal-medya" / "sonuclar" / "hakem_llm.json", encoding="utf-8"))
    P = defaultdict(list)
    for h in H:
        for m, v in (h["puan"] or {}).items():
            P[m].append(v)
    satir = sorted([[m, round(sum(v) / len(v), 2), len(v)] for m, v in P.items()], key=lambda r: -r[1])
    yaz(f"Hakem cevabı okunamayan madde: {sum(1 for h in H if not h['puan'])} / {len(H)}")
    yaz()
    tablo(["Model", "LLM hakem ortalaması (1-5)", "n"], satir)
    kontrol("06 BİLGE ortalama", dict((r[0], r[1]) for r in satir)["bilge-ceviri-27b-q4"], 3.67)


# ---------------------------------------------------------------- 07 Osmanlıca
def t07() -> None:
    yaz("## 07 · Osmanlıca kelime → bugünkü Türkçe")
    rows = list(csv.DictReader(open(T / "07-osmanlica" / "sonuclar" / "puanli.csv", encoding="utf-8")))
    modeller = [k for k in rows[0] if k not in ("id", "yon")]
    satir = []
    for m in modeller:
        r = [m]
        for y in ("tur", "eng"):
            v = [int(x[m]) for x in rows if x["yon"] == y and x[m] != ""]
            r += [yuzde(sum(v), len(v)), len(v)]
        satir.append(r)
    satir.sort(key=lambda r: -r[1])
    tablo(["Model", "Latin harfli → bugünkü Türkçe %", "n", "Arap harfli → İngilizce %", "n"], satir)
    s = {r[0]: r[1] for r in satir}
    kontrol("07 BİLGE %", s["bilge-ceviri-27b-q4"], 34.7)
    kontrol("07 Gemma %", s["gemma3-27b-q4"], 31.0)


# ---------------------------------------------------------------- 08 gündelik
def t08() -> None:
    yaz("## 08 · Gündelik ofis işleri (14 test, kural puanı %)")
    d = T / "08-gundelik-isler" / "sonuclar"
    mods = ["bilge-ceviri-27b", "gemma3-27b-q4", "qwen3.5-27b-q4", "qwen3.8-27b-q4", "kumru-2b-tf", "qwen3.5-2b-q4"]
    satir = []
    B = {}
    for t in sorted(x.name for x in d.iterdir() if x.is_dir()):
        r = [t]
        for m in mods:
            p = d / t / "uretim" / f"{m}.jsonl"
            if not p.exists():
                r.append("-")
                continue
            U = jl(p)
            v = yuzde(sum(x["kural"]["basari"] for x in U if x.get("kural")), len(U))
            r.append(v)
            B[(t, m)] = v
        r.append(len(jl(d / t / "uretim" / "bilge-ceviri-27b.jsonl")))
        satir.append(r)
    tablo(["Test", "BİLGE Çeviri 27B", "Gemma 3 27B", "Qwen3.5 27B", "Qwen3.8 27B", "Kumru 2B", "Qwen3.5 2B", "n"], satir)
    hk = {m: [x["puan"] for x in jl(d / "sadelestirme" / "hakem" / f"{m}.jsonl") if x.get("puan")] for m in mods[:4]}
    yaz("Sadeleştirme, tek cevaplı hakem (Qwen3.8 Q4, 1-5): " + ", ".join(f"{m} {round(sum(v) / len(v), 2)}" for m, v in hk.items()))
    kop = sum(1 for x in jl(d / "sadelestirme" / "uretim" / "bilge-ceviri-27b.jsonl") if x["kural"].get("kopya"))
    yaz(f"Sadeleştirmede BİLGE'nin metni kopyaladığı (kopya bayrağı) öğe: {kop}/30")
    yaz()
    for t, m, b in [("eposta_yonlendirme", "bilge-ceviri-27b", 96.7), ("turkce_karakter", "bilge-ceviri-27b", 92.5),
                    ("excel_formul", "bilge-ceviri-27b", 53.3), ("excel_formul", "gemma3-27b-q4", 36.7),
                    ("sadelestirme", "bilge-ceviri-27b", 26.7), ("sadelestirme", "gemma3-27b-q4", 83.3),
                    ("kvkk_maskeleme", "bilge-ceviri-27b", 60.0), ("kvkk_maskeleme", "qwen3.8-27b-q4", 100.0),
                    ("bilmiyorum", "bilge-ceviri-27b", 47.5), ("bilmiyorum", "qwen3.8-27b-q4", 62.5),
                    ("eposta_yonlendirme", "kumru-2b-tf", 10.8), ("fatura_json", "kumru-2b-tf", 0.0)]:
        kontrol(f"08 {t} {m}", B[(t, m)], b)
    U = {m: {x["id"]: x for x in jl(d / "bilmiyorum" / "uretim" / f"{m}.jsonl")} for m in mods[:4]}
    for i in ("BU-U05-TCK-512", "BU-U02-ILCE-IL"):
        yaz(f"Örnek {i}:")
        for m in mods[:4]:
            yaz(f"- {m}: {U[m][i]['yanit'][:140].replace(chr(10), ' ')}")
        yaz()


# ---------------------------------------------------------------- 09 yetenek
def t09() -> None:
    yaz("## 09 · Araç kullanma ve talimata uyma")
    d = T / "09-yetenek" / "sonuclar"
    satir = []
    for p in sorted((d / "arac").glob("*.jsonl")):
        R = jl(p)
        ak = sum(r["puan"]["arac_kullandi"] for r in R if r.get("puan"))
        dg = sum(r["puan"]["dogru"] for r in R if r.get("puan"))
        tp = d / "talimat" / p.name
        ta = jl(tp) if tp.exists() else []
        satir.append([p.stem, yuzde(ak, len(R), 0), yuzde(dg, len(R), 0), len(R),
                      yuzde(sum(1 for x in ta if x.get("kati")), len(ta), 0) if ta else "-", len(ta)])
    tablo(["Model", "Araç kullandı %", "Doğru cevap %", "n", "Talimata tam uyum %", "n"], satir)
    s = {r[0]: r for r in satir}
    kontrol("09 BİLGE araç kullanımı %", s["bilge-ceviri-27b"][1], 0)
    kontrol("09 Kumru talimat %", s["kumru-2b-tf"][4], 20)
    kontrol("09 Qwen3.5 2B talimat %", s["qwen3.5-2b-q4"][4], 77)


# ---------------------------------------------------------------- 10 base
def t10() -> None:
    yaz("## 10 · Base modeller (9B)")
    d = T / "10-base-9b" / "sonuclar"
    satir = []
    for m in ("bilge-9b-base", "qwen3.5-9b-base"):
        j = json.load(open(d / f"{m}.json", encoding="utf-8"))
        satir.append([m, j["turkishmmlu"]["dogruluk"], j["belebele"]["dogruluk"], j["atasozu"]["dogruluk"]])
    tablo(["Model", "TurkishMMLU % (n=900)", "Belebele TR % (n=897)", "Atasözü % (n=97)"], satir)
    kontrol("10 BİLGE 9B TurkishMMLU %", satir[0][1], 45.67)
    kontrol("10 Qwen3.5 9B TurkishMMLU %", satir[1][1], 69.0)


# ---------------------------------------------------------------- 11 embedding
def t11() -> None:
    yaz("## 11 · Embedding: İngilizce ↔ Türkçe eşleştirme (4.471 aday)")
    j = json.load(open(T / "11-embedding" / "sonuclar" / "ozet.json", encoding="utf-8"))
    tablo(["Model", "EN→TR acc@1 %", "TR→EN acc@1 %", "n"],
          [[m, v["t1_en_tr_acc1"], v["t1_tr_en_acc1"], v["t1_n"]] for m, v in j.items()])
    kontrol("11 BİLGE-emb EN→TR %", j["bilge-embedding-1b"]["t1_en_tr_acc1"], 93.63)


# ---------------------------------------------------------------- 12 tokenizer
def t12() -> None:
    yaz("## 12 · Tokenizer: Türkçe harf payı ve parça sayısı")
    d = T / "12-tokenizer" / "sonuclar"
    j = json.load(open(d / "turkce_payi.json", encoding="utf-8"))
    tablo(["Tokenizer", "ğ/ı/ş/İ içeren Latin parçaların payı %"], [[m, v["ozel_harf_pay_latin"]] for m, v in j.items()])
    k = "Çekoslovakyalılaştıramadıklarımızdan"
    satir = []
    for p in sorted((d / "token_verim").glob("*.json")):
        w = json.load(open(p, encoding="utf-8")).get("kelimeler", {}).get(k)
        if w:
            satir.append([p.stem, len(w), " | ".join(w)])
    tablo(["Tokenizer", f"'{k}' parça sayısı", "Parçalar"], satir)
    s = {r[0]: r[1] for r in satir}
    kontrol("12 o200k parça", s.get("chatgpt-o200k"), 15)
    kontrol("12 Kumru parça", s.get("kumru-2b"), 10)
    kontrol("12 BİLGE 9B parça", s.get("bilge-9b-base"), 7)


if __name__ == "__main__":
    yaz("# DOĞRULAMA: başlık sayılarının sonuç dosyalarından yeniden hesaplanması")
    yaz()
    yaz("Bu dosya `python dogrula.py --md` ile üretildi. Model çağrılmadı; yalnız `testler/*/sonuclar` ve")
    yaz("`testler/*/veri` altındaki dosyalar okundu. En altta videodaki (yuvarlanmış) sayılarla karşılaştırma var.")
    yaz()
    for f in (t01, t02, t03, t04, t05, t06, t07, t08, t09, t10, t11, t12):
        f()
    yaz("## Karşılaştırma")
    yaz()
    yaz("| Ölçü | Yeniden hesap | Beklenen (kayıtlı) | Durum |")
    yaz("|---|---|---|---|")
    hata = 0
    for ad, h, b in KONTROL:
        ok = (abs(float(h) - float(b)) <= 0.051) if isinstance(b, (int, float)) and isinstance(h, (int, float)) else str(h) == str(b)
        hata += not ok
        yaz(f"| {ad} | {h} | {b} | {'tutuyor' if ok else 'TUTMUYOR'} |")
    yaz()
    yaz(f"Toplam {len(KONTROL)} kontrol, {len(KONTROL) - hata} tutuyor, {hata} tutmuyor.")
    if "--md" in sys.argv:
        (DEPO / "DOGRULAMA.md").write_text("\n".join(SATIRLAR) + "\n", encoding="utf-8")
