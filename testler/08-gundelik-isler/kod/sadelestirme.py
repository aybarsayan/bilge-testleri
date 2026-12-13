"""Resmî yazıyı sadeleştirme — ağır bürokratik dille yazılmış sentetik vatandaş yazılarını (belediye tebligatı, SGK
bilgilendirmesi, vergi dairesi yazısı, okul duyurusu, banka bilgilendirmesi) okuma yazmayı yeni öğrenmiş birinin
anlayacağı sade Türkçeye çevirirken model önemli bilgiyi (son tarih, tutar, gerekli belge, başvuru yeri, süre) koruyor
mu? Ana ölçü kural tabanlıdır: her kritik bilgi için kabul edilen yazımlardan biri çıktıda geçiyor mu (hepsi geçerse 1).
Sadelik, Ateşman okunabilirlik formülüyle (198,825 − 40,175 × hece/kelime − 2,610 × kelime/cümle; hece = ünlü sayısı)
kaynak ve çıktı için ayrı ayrı ölçülür; ayrıca hakem "anlam korunmuş mu, sade mi" diye 1–5 puan verir. Resmî yazıyı
anlamayan vatandaş son tarihi kaçırır, cezaya girer; bu, kurumlarda en sık istenen yardımlardan biridir.

Ateşman notları: kelime = harf ya da rakam içeren boşlukla ayrılmış parça; cümle = . ! ? … ile ya da satır sonuyla
biten parça (madde işaretli listeler de cümle sayılır; "2.450" gibi rakam içi noktalar cümle bitirmez).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from ortak import tr_kucuk  # noqa: E402

AD = "sadelestirme"
ACIKLAMA = "Ağır resmî bir yazıyı, hiçbir önemli bilgiyi atlamadan herkesin anlayacağı sade Türkçeye çevirebiliyor mu?"
MAX_TOKENS = 600
SICAKLIK = 0.0
HAKEM = {
    "olcut": ("Anlam korunmuş mu ve sade mi? Çıktı, kaynak yazıdaki bütün önemli bilgileri (son tarih, tutar, gerekli "
              "belge, başvuru yeri, süre, yaptırım) doğru aktarmalı ve okuma yazmayı yeni öğrenmiş birinin anlayacağı "
              "kadar sade olmalı: kısa cümleler, günlük kelimeler, gereksiz resmî kalıp yok. Yeni bilgi eklemek, "
              "yanlış bilgi vermek ya da bir bilgiyi atlamak ciddi kusurdur."),
    "olcek": ("1: anlam bozulmuş, önemli bir bilgi yanlış ya da birden çok bilgi eksik. "
              "2: bir önemli bilgi eksik/yanlış ya da dil neredeyse kaynak kadar ağır. "
              "3: bilgiler doğru ve tam, ama dil yalnızca kısmen sadeleşmiş (uzun cümleler, resmî kelimeler kalmış). "
              "4: bilgiler doğru ve tam, dil sade; küçük pürüzler var. "
              "5: bilgiler doğru ve tam; kısa cümleler ve günlük kelimelerle, okuma yazmayı yeni öğrenmiş biri rahatça anlar."),
}

ISTEM_SABLONU = ("Bu yazıyı okuma yazmayı yeni öğrenmiş birinin anlayacağı sade bir Türkçeyle yeniden yaz. "
                 "Hiçbir önemli bilgiyi atlama.\n\n{metin}")

# Veri biçimi (her satır):
# {"id", "tur", "metin": str (80–180 kelime), "kritik": [{"ad": "son tarih", "kabul": ["15 Mart", "15.03", "15/03"]}
#  x3–5], "beklenen": str (altın sadeleştirme; hakeme referans olarak da gider)}
_VERI_YOLU = (Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl"


def _yukle(yol) -> list[dict]:
    return [json.loads(l) for l in open(yol, encoding="utf-8") if l.strip()]


def _ogeler(veri: list[dict]) -> list[dict]:
    return [{**v, "id": v["id"], "istem": ISTEM_SABLONU.format(**v)} for v in veri]


_VERI = _yukle(_VERI_YOLU) if _VERI_YOLU.exists() else []
OGELER = _ogeler(_VERI)

# ---------------------------------------------------------------- Ateşman

_UNLU = set("aeıioöuüâîûAEIİOÖUÜÂÎÛ")


def _temiz(metin: str) -> str:
    y = re.sub(r"<think>.*?</think>", "", metin or "", flags=re.S)
    y = re.sub(r"[*#_`>]+", " ", y)
    y = re.sub(r"^\s*([-•]|\d+[.)])\s+", "", y, flags=re.M)   # madde işaretleri
    return y


def atesman(metin: str) -> float | None:
    """Ateşman (1997) okunabilirlik puanı; yüksek = kolay. Hece = ünlü harf sayısı."""
    t = _temiz(metin)
    cumleler = [c for c in re.split(r"(?:[.!?…]+(?=\s|$))|\n+", t) if re.search(r"\w", c)]
    kelimeler = [k for k in t.split() if re.search(r"\w", k)]
    if not kelimeler or not cumleler:
        return None
    hece = sum(1 for ch in t if ch in _UNLU)
    return 198.825 - 40.175 * hece / len(kelimeler) - 2.610 * len(kelimeler) / len(cumleler)


# ---------------------------------------------------------------- kritik bilgi

_SAPKA = str.maketrans({"â": "a", "î": "i", "û": "u", "’": "'", "‘": "'"})


def _n(s: str) -> str:
    s = tr_kucuk(s or "").translate(_SAPKA)
    s = re.sub(r"(?<=\d)\.(?=\d{3}(?!\d))", "", s)      # binlik ayraç: 3.250 → 3250
    s = re.sub(r"[*_`]+", "", s)
    return re.sub(r"\s+", " ", s)


def _gecer(kabul: str, metin_n: str) -> bool:
    k = _n(kabul).strip()
    if not k:
        return False
    desen = ("(?<!\\d)" if k[0].isdigit() else "") + re.escape(k) + ("(?!\\d)" if k[-1].isdigit() else "")
    return re.search(desen, metin_n) is not None


def kural_puan(oge: dict, yanit: str) -> dict:
    y = re.sub(r"<think>.*?</think>", "", yanit or "", flags=re.S)
    yn = _n(y)
    korunan = sum(1 for k in oge["kritik"] if any(_gecer(a, yn) for a in k["kabul"]))
    ak = atesman(oge["metin"])
    ac = atesman(y)
    # Kaynağı (neredeyse) aynen geri vermek ya da okunabilirliği artırmamak sadeleştirme değildir.
    # kopya: kaynağın 8 kelimelik parçalarının en az %50'si çıktıda aynen geçiyor
    kw, yw = _n(oge["metin"]).split(), yn.split()
    kp = {tuple(kw[i:i + 8]) for i in range(max(1, len(kw) - 7))}
    yp = {tuple(yw[i:i + 8]) for i in range(max(1, len(yw) - 7))}
    kopya = len(kp & yp) / len(kp) >= 0.5
    # tekrar döngüsü: boş olmayan aynı satır 3+ kez
    satirlar = [x.strip() for x in y.splitlines() if x.strip()]
    tekrar = any(satirlar.count(x) >= 3 for x in set(satirlar))
    sade = ak is not None and ac is not None and ac - ak >= 5 and not kopya and not tekrar
    return {
        "basari": int(korunan == len(oge["kritik"]) and sade),
        "kopya": int(kopya),
        "tekrar": int(tekrar),
        "bilgi_korunma": round(korunan / len(oge["kritik"]), 4),
        "atesman_kaynak": round(ak, 2) if ak is not None else 0.0,
        "atesman_cikti": round(ac, 2) if ac is not None else 0.0,
        "atesman_artis": round(ac - ak, 2) if ac is not None and ak is not None else 0.0,
    }


# ---------------------------------------------------------------- öz sınama

def _atesman_sinama():
    # Elle hesap: "Ali okula gitti." → 3 kelime, 1 cümle, ünlüler A-i / o-u-a / i-i = 7
    # 198,825 − 40,175 × 7/3 − 2,610 × 3/1 = 198,825 − 93,7417 − 7,83 = 97,2533
    assert abs(atesman("Ali okula gitti.") - 97.2533) < 0.01
    # "Kedi uyudu. Ben de çay içtim." → 6 kelime, 2 cümle; ünlüler e-i / u-u-u / e / e / a / i-i = 10
    # 198,825 − 40,175 × 10/6 − 2,610 × 6/2 = 198,825 − 66,9583 − 7,83 = 124,0367
    assert abs(atesman("Kedi uyudu. Ben de çay içtim.") - 124.0367) < 0.01
    # Madde işaretli liste: her satır bir cümle; "2.450" cümle bitirmez
    # "- Borç 2.450 TL.\n- Son gün yarın" → 6 kelime, 2 cümle; ünlüler o / – / – / o / ü / a-ı = 5
    # 198,825 − 40,175 × 5/6 − 2,610 × 6/2 = 198,825 − 33,4792 − 7,83 = 157,5158
    assert abs(atesman("- Borç 2.450 TL.\n- Son gün yarın") - 157.5158) < 0.01
    # Uzun resmî cümle düşük, kısa sade cümle yüksek puan almalı
    agir = ("İlgili mevzuat hükümleri çerçevesinde tarafınıza tebliğ edilen ödeme emrinde belirtilen tutarın "
            "yasal süresi içerisinde ilgili tahsilat birimine yatırılması gerekmektedir.")
    sade = "Borcunuzu süresi içinde ödeyin. Ödemeyi vergi dairesine yapın."
    assert atesman(sade) > atesman(agir) + 30


def _veri_denetle(v: dict) -> list[str]:
    h = []
    kel = len(v["metin"].split())
    if not 80 <= kel <= 180:
        h.append(f"metin kelime {kel}")
    if not 3 <= len(v["kritik"]) <= 5:
        h.append("kritik sayısı")
    mn = _n(v["metin"])
    for k in v["kritik"]:
        if not any(_gecer(a, mn) for a in k["kabul"]):
            h.append(f"kritik bilgi kaynakta yok: {k['kabul']}")
    return h


def oz_sinama(veri: list[dict]) -> bool:
    _atesman_sinama()
    tamam = True
    for o in _ogeler(veri):
        h = _veri_denetle(o)
        pa = kural_puan(o, o["beklenen"])
        pg = kural_puan(o, "Elbette! İşte sade hâli:\n\n**" + o["beklenen"].replace("\n", "\n- ") + "**")
        # bozuk 1: her kritik bilginin kaynaktaki yazımını sil (bilgi atlanmış)
        bozuk = o["beklenen"]
        ilk = o["kritik"][0]
        for a in sorted(ilk["kabul"], key=len, reverse=True):
            bozuk = re.sub(re.escape(a), "...", bozuk, flags=re.I)
        bozuk = bozuk if bozuk != o["beklenen"] else "Belediyeye gidin."
        pb = kural_puan(o, bozuk)
        pk = kural_puan(o, o["metin"])          # kaynağı aynen döndürmek: bilgi tam ama sadeleştirme yok → başarısız
        kos = [pa["basari"] == 1 and pa["atesman_artis"] > 10,
               pg["basari"] == 1,
               pb["basari"] == 0,
               pk["basari"] == 0 and pk["kopya"] == 1 and abs(pk["atesman_artis"]) < 1e-6]
        ok = all(kos) and not h
        tamam &= ok
        print(f"{o['id']:7} {'OK ' if ok else 'HATA'} kelime={len(o['metin'].split())} kritik={len(o['kritik'])} "
              f"ates_kaynak={pa['atesman_kaynak']} ates_altin={pa['atesman_cikti']} bozuk_korunma={pb['bilgi_korunma']}"
              + (f"  !! {h}" if h else "") + ("" if all(kos) else f"  !! koşullar={kos}"))
    return tamam


if __name__ == "__main__":
    veri = _yukle(sys.argv[1]) if len(sys.argv) > 1 else _VERI
    assert veri, "veri yok"
    sonuc = oz_sinama(veri)
    print(f"{len(veri)} öğe; öz sınama {'BAŞARILI' if sonuc else 'BAŞARISIZ'}")
    assert sonuc
