"""Token verimliliği: aynı Türkçe metin her modelin tokenizer'ında kaç parçaya bölünüyor?

Neden önemli (gündelik dille): token az olursa model aynı metni daha hızlı okur, bağlam penceresine daha uzun
belge sığar ve ücretli API'de daha az ödenir. Türkçe eklemeli bir dil; yabancı tokenizer'lar kelimeleri çok parçalayabilir.

Kaynaklar:
  - llama.cpp sunucusunun /tokenize uç noktası (GGUF modelleri; sunucu açık olmalı)  → --llama ad=port
  - HF tokenizer.json (Kumru, BİLGE'nin HF sürümü)                                   → --hf ad=klasör
  - tiktoken o200k_base (ChatGPT'nin güncel modellerinin tokenizer'ı; referans)       → her zaman eklenir
Kullanım:
  python testler/12-tokenizer/kod/token_verim.py --llama qwen3.5=8083 --hf kumru-2b=$MODELLER/kumru-2b-hf
Çıktı: testler/12-tokenizer/sonuclar/token_verim/<ad>.json  (her çağrıda yalnızca verilen tokenizer'lar yazılır/güncellenir)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))

METIN = json.loads(((Path(__file__).resolve().parent.parent / "veri") / "token_metinler.json").read_text(encoding="utf-8"))
CIKTI = (Path(__file__).resolve().parent.parent / "sonuclar") / "token_verim"


def kelime_say(s: str) -> int:
    return len(re.findall(r"\w+", s))


def llama_say(port: int):
    def f(s: str) -> list[str]:
        req = urllib.request.Request(f"http://localhost:{port}/tokenize",
                                     data=json.dumps({"content": s, "with_pieces": True}).encode(),
                                     headers={"Content-Type": "application/json"})
        d = json.loads(urllib.request.urlopen(req, timeout=60).read())
        out = []
        for t in d["tokens"]:
            out.append(t["piece"] if isinstance(t, dict) else str(t))
        return out
    return f


def hf_say(klasor: str):
    from tokenizers import Tokenizer
    tk = Tokenizer.from_file(str(Path(klasor) / "tokenizer.json"))

    def f(s: str) -> list[str]:
        e = tk.encode(s, add_special_tokens=False)
        return [tk.decode([i]) for i in e.ids]
    return f


def tiktoken_say():
    import tiktoken
    enc = tiktoken.get_encoding("o200k_base")

    def f(s: str) -> list[str]:
        return [enc.decode([i]) for i in enc.encode(s)]
    return f


def olc(ad: str, f) -> dict:
    sonuc = {"ad": ad, "metinler": {}, "kelimeler": {}}
    for tur, d in METIN.items():
        if tur == "tek_kelimeler":
            continue
        for dil, s in d.items():
            n = len(f(s))
            sonuc["metinler"][f"{tur}_{dil}"] = {"token": n, "kelime": kelime_say(s), "karakter": len(s),
                                                 "token_kelime": round(n / kelime_say(s), 3)}
    for k in METIN["tek_kelimeler"]:
        sonuc["kelimeler"][k] = f(k)
    tr = [v for k, v in sonuc["metinler"].items() if k.endswith("_tr") and not k.startswith("ascii")]
    sonuc["tr_token_kelime"] = round(sum(v["token"] for v in tr) / sum(v["kelime"] for v in tr), 3)
    en = [v for k, v in sonuc["metinler"].items() if k.endswith("_en")]
    if en:
        sonuc["en_token_kelime"] = round(sum(v["token"] for v in en) / sum(v["kelime"] for v in en), 3)
        sonuc["tr_en_orani"] = round(sum(sonuc["metinler"][f"{t}_tr"]["token"] for t in ("gundelik", "resmi"))
                                     / sum(sonuc["metinler"][f"{t}_en"]["token"] for t in ("gundelik", "resmi")), 3)
    return sonuc


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--llama", nargs="*", default=[], help="ad=port")
    p.add_argument("--hf", nargs="*", default=[], help="ad=klasör")
    p.add_argument("--tiktoken", action="store_true", default=True)
    a = p.parse_args()
    CIKTI.mkdir(parents=True, exist_ok=True)
    isler = [(x.split("=")[0], llama_say(int(x.split("=")[1]))) for x in a.llama]
    isler += [(x.split("=")[0], hf_say(x.split("=", 1)[1])) for x in a.hf]
    if a.tiktoken:
        isler.append(("chatgpt-o200k", tiktoken_say()))
    for ad, f in isler:
        s = olc(ad, f)
        (CIKTI / f"{ad}.json").write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
        print(json.dumps({"ad": ad, "tr_token_kelime": s["tr_token_kelime"], "en_token_kelime": s.get("en_token_kelime"),
                          "tr_en_orani": s.get("tr_en_orani"),
                          "ornek": "|".join(s["kelimeler"]["Çekoslovakyalılaştıramadıklarımızdan"])}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
