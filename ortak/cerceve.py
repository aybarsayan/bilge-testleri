"""Gündelik iş ve çeviri testleri için ortak çerçeve.

Akış iki aşamalı (GPU'da aynı anda tek model açık olduğu için):
  1) uret   — her model için test öğelerine cevap üretilir:  <test klasörü>/sonuclar/<test>/uretim/<model>.jsonl
  2) hakem  — hakem modeli açılır; cevaplar model adı gizlenerek puanlanır: <test klasörü>/sonuclar/<test>/hakem/<model>.jsonl
Kural ile puanlanabilen testler hakeme gitmez; puan uretim kaydına yazılır.

Her test modülü (<test klasörü>/kod/<test>.py) şunları tanımlar:
  AD: str                 — test adı (klasör adı)
  OGELER: list[dict]      — her biri {"id", "mesajlar" | "istem", ...ek alanlar}
  MAX_TOKENS: int
  kural_puan(oge, yanit) -> dict | None     — kural tabanlı puan (yoksa None)
  HAKEM: dict | None      — {"olcut": "...", "olcek": "1-5 açıklaması"}; None ise hakeme gitmez
Kullanım:
  python ortak/cerceve.py uret  --kok testler/08-gundelik-isler --testler a,b --modeller qwen3.5-9b-q4
  python ortak/cerceve.py hakem --kok testler/08-gundelik-isler --testler a,b --hakem qwen3.8-27b-q4
  python ortak/cerceve.py ozet  --kok testler/08-gundelik-isler --testler a,b
  python ortak/cerceve.py puanla --kok testler/08-gundelik-isler --testler a,b   # kayıtlı cevapları yeniden puanla
"""
from __future__ import annotations

import argparse
import importlib
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from llm import json_ayikla, modelleri_yukle, sor  # noqa: E402
from ortak import jsonl_oku, jsonl_yaz  # noqa: E402

# Test klasörü (ör. testler/08-gundelik-isler): içinde kod/, veri/, sonuclar/ bulunur.
TEST_KOK = Path(os.environ.get("TEST_KOK", Path.cwd())).resolve()
SONUC = TEST_KOK / "sonuclar"


def kok_ayarla(kok: str | Path) -> None:
    global TEST_KOK, SONUC
    TEST_KOK = Path(kok).resolve()
    SONUC = TEST_KOK / "sonuclar"
    sys.path.insert(0, str(TEST_KOK / "kod"))


kok_ayarla(TEST_KOK)
SISTEM = "Sen Türkçe konuşan, bir kurumda çalışanlara yardım eden bir asistansın."


def modul(ad: str):
    return importlib.import_module(ad)


def mesajlar(oge: dict) -> list[dict]:
    if "mesajlar" in oge:
        return oge["mesajlar"]
    return [{"role": "system", "content": oge.get("sistem", SISTEM)}, {"role": "user", "content": oge["istem"]}]


def temizle(y: str) -> str:
    y = re.sub(r"<think>.*?</think>", "", y or "", flags=re.S)
    return y.strip()


def uret(testler: list[str], modeller: list[str]) -> None:
    M = modelleri_yukle()
    for m in modeller:
        kayit = M[m]
        for t in testler:
            T = modul(t)
            out = []
            for o in T.OGELER:
                try:
                    r = sor(kayit, mesajlar(o), max_tokens=getattr(T, "MAX_TOKENS", 600),
                            temperature=getattr(T, "SICAKLIK", 0.0))
                    y, hata = temizle(r["metin"]), None
                    ek = {"sure_sn": r.get("sure_sn"), "cikis_token": r.get("cikis_token"), "giris_token": r.get("giris_token")}
                except Exception as e:  # sunucu hatası: kayda geçer, puanlanmaz
                    y, hata, ek = "", str(e)[:300], {}
                kp = None if hata else T.kural_puan(o, y)
                out.append({"id": o["id"], "yanit": y, "hata": hata, "kural": kp, **ek})
            jsonl_yaz(SONUC / T.AD / "uretim" / f"{m}.jsonl", out)
            n_h = sum(1 for x in out if x["hata"])
            print(json.dumps({"test": T.AD, "model": m, "n": len(out), "hata": n_h}, ensure_ascii=False), flush=True)


HAKEM_SISTEM = (
    "Sen tarafsız bir değerlendiricisin. Sana bir görev, (varsa) beklenen cevap ya da ölçüt ve bir asistanın cevabı verilecek. "
    "Asistanın hangi model olduğunu bilmiyorsun ve bu önemli değil. Uzunluğa göre puan verme; ölçüte göre puan ver. "
    "Yalnızca şu JSON'u döndür: {\"gerekce\": \"en fazla 2 cümle\", \"puan\": 1-5 arası tam sayı}"
)


def yeniden_puanla(testler: list[str]) -> None:
    """Kural puanlamasını, model yeniden çağrılmadan, kayıtlı cevaplar üzerinden yeniden hesaplar."""
    for t in testler:
        T = modul(t)
        ogeler = {o["id"]: o for o in T.OGELER}
        for yol in sorted((SONUC / T.AD / "uretim").glob("*.jsonl")):
            out = [{**r, "kural": None if r["hata"] else T.kural_puan(ogeler[r["id"]], r["yanit"])} for r in jsonl_oku(yol)]
            jsonl_yaz(yol, out)
            print(json.dumps({"test": T.AD, "model": yol.stem, "basari": round(sum(x["kural"]["basari"] for x in out if x["kural"]) / len(out), 3)}), flush=True)


def hakem(testler: list[str], hakem_ad: str) -> None:
    M = modelleri_yukle()
    hk = M[hakem_ad]
    for t in testler:
        T = modul(t)
        H = getattr(T, "HAKEM", None)
        if not H:
            continue
        ogeler = {o["id"]: o for o in T.OGELER}
        for yol in sorted((SONUC / T.AD / "uretim").glob("*.jsonl")):
            out = []
            for r in jsonl_oku(yol):
                o = ogeler.get(r["id"])
                if o is None or r["hata"]:
                    continue
                gorev = o.get("istem") or o["mesajlar"][-1]["content"]
                beklenen = o.get("beklenen", "")
                icerik = (f"## Görev\n{gorev}\n\n" + (f"## Beklenen / referans\n{beklenen}\n\n" if beklenen else "")
                          + f"## Ölçüt\n{H['olcut']}\n\n## Puan ölçeği\n{H['olcek']}\n\n## Asistanın cevabı\n{r['yanit'][:6000]}")
                try:
                    h = sor(hk, [{"role": "system", "content": HAKEM_SISTEM}, {"role": "user", "content": icerik}], max_tokens=300)
                    j = json_ayikla(temizle(h["metin"])) or {}
                    puan = int(j.get("puan")) if str(j.get("puan", "")).strip().isdigit() else None
                    out.append({"id": r["id"], "puan": puan, "gerekce": j.get("gerekce"), "hakem": hakem_ad})
                except Exception as e:
                    out.append({"id": r["id"], "puan": None, "gerekce": None, "hata": str(e)[:200], "hakem": hakem_ad})
            jsonl_yaz(SONUC / T.AD / "hakem" / yol.name, out)
            ps = [x["puan"] for x in out if x["puan"] is not None]
            print(json.dumps({"test": T.AD, "model": yol.stem, "n": len(out),
                              "ort": round(sum(ps) / len(ps), 2) if ps else None}, ensure_ascii=False), flush=True)


def ozet(testler: list[str]) -> dict:
    sonuc = {}
    for t in testler:
        T = modul(t)
        d = SONUC / T.AD
        for yol in sorted((d / "uretim").glob("*.jsonl")):
            m = yol.stem
            R = jsonl_oku(yol)
            s = {"n": len(R), "hata": sum(1 for r in R if r["hata"])}
            ks = [r["kural"] for r in R if r.get("kural")]
            if ks:
                anahtarlar = list(dict.fromkeys(k for x in ks for k in x))  # bazı ölçüler yalnız bazı öğelerde var
                for k in anahtarlar:
                    vs = [x[k] for x in ks if isinstance(x.get(k), (int, float, bool))]
                    if vs:
                        s[k] = round(sum(float(v) for v in vs) / len(vs), 3)
            hy = d / "hakem" / yol.name
            if hy.exists():
                ps = [x["puan"] for x in jsonl_oku(hy) if x.get("puan") is not None]
                if ps:
                    s["hakem_ort"] = round(sum(ps) / len(ps), 2)
                    s["hakem_4ve5"] = round(sum(p >= 4 for p in ps) / len(ps), 3)
            sonuc.setdefault(T.AD, {})[m] = s
    return sonuc


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("is_", choices=["uret", "hakem", "ozet", "puanla"])
    p.add_argument("--kok", default=None, help="test klasörü (varsayılan: TEST_KOK ortam değişkeni ya da çalışma dizini)")
    p.add_argument("--testler", required=True)
    p.add_argument("--modeller", default="")
    p.add_argument("--hakem", default="qwen3.8-27b-q4")
    a = p.parse_args()
    if a.kok:
        kok_ayarla(a.kok)
    ts = [x for x in a.testler.split(",") if x]
    if a.is_ == "uret":
        uret(ts, [x for x in a.modeller.split(",") if x])
    elif a.is_ == "puanla":
        yeniden_puanla(ts)
    elif a.is_ == "hakem":
        hakem(ts, a.hakem)
    else:
        print(json.dumps(ozet(ts), ensure_ascii=False, indent=1))
