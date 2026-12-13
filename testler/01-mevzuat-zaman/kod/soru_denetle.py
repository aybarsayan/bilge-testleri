"""Otomatik soru kalite denetimi (A ve C aileleri) → sorular/denetim.jsonl

Her soru, kaynak sürüm metinleriyle birlikte üretici modele (test listesinde değil) ikinci bir gözle sorulur:
  - Soru tek ve net bir cevaba sahip mi?
  - Altın cevap, o tarihteki metne göre doğru mu? (A: yasak ibare öteki sürümde mi?)
  - Doğru bir cevap, öteki sürümün ibaresini doğal olarak içerir mi? (içerirse ayırt edemez → geçersiz)
  - Altın cevap anlamlı bir ifade mi (dipnot işareti, kesik parça değil)?
Ayrıca kural tabanlı ön süzgeç: altın/yasak içinde işaretleme artığı ("^", "[", "]") varsa doğrudan geçersiz.

A ailesinde çiftin bir tarafı geçersizse çiftin ikisi de çıkarılır (zaman çifti metrikleri bozulmasın).
puanla.py bu dosyayı okur; geçersiz sorular puanlamaya girmez, sayıları rapora yazılır.

Kullanım: .venv/bin/python kod/soru_denetle.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from llm import json_ayikla, modelleri_yukle, sor
from ortak import KOK, jsonl_oku, jsonl_yaz, SORULAR, VERI

URETICI = modelleri_yukle()["uretici"]
ARTIK = re.compile(r"[\^\[\]]")

A_ISTEM = """Bir hukuk soru setinin kalite denetçisisin. Aşağıda bir kanun maddesinin İKİ sürümü ve bu iki sürümü ayırt etmek için yazılmış bir soru var. Soru, iki farklı tarih için sorulur; ESKİ tarihte doğru cevap ESKİ ibare, YENİ tarihte YENİ ibaredir.

ESKİ SÜRÜM ({eski_aralik}):
{eski_metin}

YENİ SÜRÜM ({yeni_aralik}):
{yeni_metin}

SORU (tarih yer tutuculu): {soru}
ESKİ ibare (eski tarihteki doğru cevap): {eski}
YENİ ibare (yeni tarihteki doğru cevap): {yeni}

Şunları denetle:
1. Soru, her iki sürümde de tek ve net bir cevaba sahip mi?
2. Eski sürüme göre doğru cevap ESKİ ibareyi, yeni sürüme göre YENİ ibareyi kapsıyor mu?
3. Bir sürüme göre DOĞRU ve doğal bir cevap, öteki sürümün ibaresini de kendiliğinden içerir mi? (ör. yeni ibare "bir kat artırılır", eski ibare "bir yıldan üç yıla kadar hapis" ise yeni cevap ikisini de söyler → ayırt edemez)
4. İbareler anlamlı mı (dipnot işareti, kesik kelime, noktalama artığı değil)?

Hepsi sağlanıyorsa gecerli=true. Yalnızca JSON döndür:
{{"gecerli": true/false, "neden": "kısa gerekçe"}}"""

C_ISTEM = """Bir hukuk soru setinin kalite denetçisisin. Aşağıda bir kanun maddesinin güncel metni ve bu metinden yazılmış bir soru var.

MADDE METNİ:
{metin}

SORU: {soru}
ALTIN CEVAP (metindeki aynen ibare): {cevap}

Şunları denetle:
1. Soru tek ve net bir cevaba sahip mi; altın cevap metne göre doğru ve yeterli mi?
2. Metni okuyan biri başka, eşit derecede doğru bir cevap verebilir mi (ör. altın cevap uzun bir ibarenin yalnızca bir parçası)?
3. Altın cevap anlamlı bir ifade mi?

Hepsi sağlanıyorsa gecerli=true. Yalnızca JSON döndür:
{{"gecerli": true/false, "neden": "kısa gerekçe"}}"""


def _kisalt(m: str, n: int = 3500) -> str:
    return m if len(m) <= n else m[:n] + " …"


def main():
    sorular = jsonl_oku(SORULAR / "v1.jsonl")
    surum = {}
    for no in ("657", "5237"):
        for s in jsonl_oku(VERI / no / "surumler.jsonl"):
            surum[s["surum_id"]] = s

    ciftler: dict[str, dict] = {}
    for q in sorular:
        if q["aile"] == "A":
            ciftler.setdefault(q["cift_id"], {})[q["taraf"]] = q
    isler = [("A", cid, c) for cid, c in ciftler.items() if "eski" in c and "yeni" in c]
    isler += [("C", q["id"], q) for q in sorular if q["aile"] == "C"]

    def isle(is_):
        aile, anahtar, x = is_
        if aile == "A":
            e, y = x["eski"], x["yeni"]
            if ARTIK.search(e["cevap"]) or ARTIK.search(y["cevap"]):
                return anahtar, aile, {"gecerli": False, "neden": "işaretleme artığı (kural)"}
            se, sy = surum.get(e["kaynak_surum_id"]) or {}, surum.get(y["kaynak_surum_id"]) or {}
            soru = e["soru"].replace(e["soru"].split(" tarihinde")[0], "{TARIH}", 1)
            istem = A_ISTEM.format(
                eski_aralik=f'{se.get("gecerlilik_baslangic")} – {se.get("gecerlilik_bitis")}',
                yeni_aralik=f'{sy.get("gecerlilik_baslangic")} – {sy.get("gecerlilik_bitis") or "bugün"}',
                eski_metin=_kisalt(se.get("metin") or ""), yeni_metin=_kisalt(sy.get("metin") or ""),
                soru=soru, eski=e["cevap"], yeni=y["cevap"])
        else:
            if ARTIK.search(x["cevap"]):
                return anahtar, aile, {"gecerli": False, "neden": "işaretleme artığı (kural)"}
            s = surum.get(x["kaynak_surum_id"]) or {}
            istem = C_ISTEM.format(metin=_kisalt(s.get("metin") or ""), soru=x["soru"], cevap=x["cevap"])
        r = sor(URETICI, [{"role": "user", "content": istem}], max_tokens=3000, json_bicim=False)
        j = json_ayikla(r["metin"]) or {}
        if "gecerli" not in j:
            j = {"gecerli": True, "neden": "denetçi cevabı çözülemedi — varsayılan geçerli"}
        return anahtar, aile, j

    kayitlar, say = [], Counter()
    with ThreadPoolExecutor(8) as ex:
        for anahtar, aile, j in ex.map(isle, isler):
            gec = bool(j.get("gecerli"))
            say[(aile, gec)] += 1
            if aile == "A":
                for taraf in ("eski", "yeni"):
                    kayitlar.append({"id": f"{anahtar}-{taraf}", "aile": "A", "gecerli": gec, "neden": j.get("neden")})
            else:
                kayitlar.append({"id": anahtar, "aile": "C", "gecerli": gec, "neden": j.get("neden")})
    # Bağlam kuralı: altın cevap tarih ayarlı bağlamın karakter bütçesine sığmıyorsa (çok uzun madde) soru
    # bağlamlı koşullarda cevaplanamaz → çıkarılır (A'da çiftin iki tarafı birlikte)
    from getir import baglam
    from ortak import normallestir
    gecerli_say = {k["id"]: k for k in kayitlar}
    for q in sorular:
        if q["aile"] not in "AC":
            continue
        if normallestir(q["cevap"]) in normallestir(baglam(q, "tarih")[0]):
            continue
        hedef = [f'{q["cift_id"]}-eski', f'{q["cift_id"]}-yeni'] if q["aile"] == "A" else [q["id"]]
        for h in hedef:
            gecerli_say[h] = {"id": h, "aile": q["aile"], "gecerli": False,
                              "neden": "altın cevap bağlam bütçesinin dışında (madde çok uzun) — kural"}
            say[(q["aile"], "baglam")] += 1
    kayitlar = list(gecerli_say.values())
    jsonl_yaz(SORULAR / "denetim.jsonl", kayitlar)
    print({f"{a}_{g if isinstance(g, str) else ('gecerli' if g else 'gecersiz')}": n for (a, g), n in say.items()})


if __name__ == "__main__":
    main()
