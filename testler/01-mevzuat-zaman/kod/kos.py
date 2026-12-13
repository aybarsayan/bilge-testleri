"""Koşucu: soru seti × modeller × koşullar.

Kullanım:
  python kod/kos.py --modeller qwen3.5-9b,gpt-6.2-sol --kosullar kapali,duz,tarih --etiket on
  python kod/kos.py --modeller bilge-27b --etiket yayin --sorular sorular/v1.jsonl
  python kod/kos.py --duman 5 --modeller bilge-kucuk     # her aileden ~1 soru

Çıktı: sonuclar/{etiket}/ham/{model}__{kosul}.jsonl (soru başına bir satır, önbellekli; yarım kalırsa kaldığı yerden sürer)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from getir import baglam
from istemler import mesajlar
from llm import TavanAsildi, modelleri_yukle, sor
from ortak import KOK, jsonl_oku, soru_ozeti, SORULAR

MAX_TOKENS = 300
_BOZUK = re.compile(r"[-\d.\s]{30,}")


def bozuk_mu(yanit: str | None) -> bool:
    """Sağlayıcının JSON modu bozulmasıyla gelen anlamsız rakam dizisi (ör. '-4012345678901234…')."""
    return bool(yanit) and _BOZUK.fullmatch(yanit.strip()) is not None


def duman_sec(sorular: list[dict], n: int) -> list[dict]:
    from ortak import gecersiz_sorular
    gecersiz = set(gecersiz_sorular())
    sec, goruldu = [], set()
    for s in sorular:
        if s["id"] in gecersiz:
            continue
        if s["aile"] not in goruldu:
            sec.append(s)
            goruldu.add(s["aile"])
        if len(sec) >= n:
            break
    return sec


def kos(model_ad: str, kosul: str, sorular: list[dict], cikti: Path, esz: int) -> dict:
    M = modelleri_yukle()
    kayit = M[model_ad]
    yol = cikti / "ham" / f"{model_ad}__{kosul}.jsonl"
    yol.parent.mkdir(parents=True, exist_ok=True)
    bitmis = {}
    ozet = {s["id"]: soru_ozeti(s) for s in sorular}
    if yol.exists():
        for r in jsonl_oku(yol):
            # Soru metni değiştiyse (elle düzeltme) eski cevap geçersiz → yeniden sorulur
            if not r.get("hata") and not bozuk_mu(r.get("yanit")) and r.get("soru_ozeti") == ozet.get(r["id"]):
                bitmis[r["id"]] = r
    yapilacak = [s for s in sorular if s["id"] not in bitmis]

    def isle(s):
        b, getirilen = baglam(s, kosul)
        try:
            r = sor(kayit, mesajlar(s["soru"], kosul, b), max_tokens=MAX_TOKENS, json_bicim=True)
            yedek = False
            if bozuk_mu(r["metin"]) and kayit.get("json_destek", True):
                # Kural (tüm modeller): bozuk çıktıda aynı istek bir kez JSON modu kapalı tekrarlanır
                r = sor(kayit, mesajlar(s["soru"], kosul, b), max_tokens=MAX_TOKENS, json_bicim=False)
                yedek = True
            return {"id": s["id"], "soru_ozeti": ozet[s["id"]], "model": model_ad, "kosul": kosul, "yanit": r["metin"],
                    "json_yedek": yedek,
                    "getirilen": getirilen,
                    "giris_token": r["giris_token"], "cikis_token": r["cikis_token"], "usd": r["usd"],
                    "sure_sn": r["sure_sn"], "bitis": r.get("bitis")}
        except TavanAsildi as e:
            return {"id": s["id"], "model": model_ad, "kosul": kosul, "hata": f"tavan: {e}"}
        except Exception as e:
            if "repeat limit" in str(e):
                # Model tekrar döngüsüne girdi (sıcaklık 0'da yeniden denemek aynı sonucu verir):
                # bu, modelin cevabıdır → boş yanıt olarak kaydedilir, puanlamada biçim hatası sayılır.
                return {"id": s["id"], "soru_ozeti": ozet[s["id"]], "model": model_ad, "kosul": kosul, "yanit": "",
                        "getirilen": getirilen,
                        "giris_token": None, "cikis_token": None, "usd": 0.0, "sure_sn": None,
                        "bitis": "tekrar_dongusu"}
            return {"id": s["id"], "model": model_ad, "kosul": kosul, "hata": str(e)[:500]}

    yeni = []
    with ThreadPoolExecutor(esz) as ex:
        for r in ex.map(isle, yapilacak):
            yeni.append(r)
    tum = list(bitmis.values()) + yeni
    sira = {s["id"]: i for i, s in enumerate(sorular)}
    tum = [r for r in tum if r["id"] in sira]
    tum.sort(key=lambda r: sira[r["id"]])
    with open(yol, "w", encoding="utf-8") as f:
        for r in tum:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    hata = sum(1 for r in tum if r.get("hata"))
    return {"model": model_ad, "kosul": kosul, "soru": len(tum), "hata": hata,
            "usd": round(sum(r.get("usd") or 0 for r in yeni), 4)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--modeller", required=True)
    p.add_argument("--kosullar", default="kapali,duz,tarih")
    p.add_argument("--sorular", default=str(SORULAR / "v1.jsonl"))
    p.add_argument("--etiket", default="on")
    p.add_argument("--duman", type=int, default=0)
    p.add_argument("--esz", type=int, default=0, help="eşzamanlılık (0: model kaydına göre)")
    a = p.parse_args()
    sorular = jsonl_oku(Path(a.sorular))
    if a.duman:
        sorular = duman_sec(sorular, a.duman)
    cikti = KOK / "sonuclar" / (a.etiket if not a.duman else f"{a.etiket}-duman")
    M = modelleri_yukle()
    for m in a.modeller.split(","):
        kayit = M[m]
        esz = a.esz or kayit.get("esz") or (1 if "localhost" in kayit["base_url"] else 8)
        for k in a.kosullar.split(","):
            print(json.dumps(kos(m, k, sorular, cikti, esz), ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
