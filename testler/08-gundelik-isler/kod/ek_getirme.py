"""Ek getirme — özel isim, kısaltma, rakamla yazılmış sayı ve yerleşik yabancı adlara hâl eklerinin (yönelme, bulunma,
ayrılma, belirtme, ilgi) kesme işaretiyle ve okunuşa göre doğru ses uyumuyla getirilmesi: Kars'a, TBMM'den, 3'e,
Bordeaux'ya. Model bir cümledeki boşluğa gelecek tek kelimeyi yazar. Puan: "basari" = tam eşleşme (harf ve büyük/küçük
harf önemli; ' ile ’ eşit sayılır; veri içindeki "kabul" listesi de geçerli). Öğelerde "tur" alanı (yer_adi, kisaltma,
sayi, yabanci_ad) türlere göre kırılım verir. Resmî yazıda, e-postada, randevu mesajında en sık yapılan hatalardan biridir.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from ortak import tr_kucuk  # noqa: E402

AD = "ek_getirme"
ACIKLAMA = "Özel isim, kısaltma ve sayılara hâl ekini kesme işaretiyle doğru getirme."
MAX_TOKENS = 100
SICAKLIK = 0.0
HAKEM = None

# 9 Ara: ilk sürüm yalnızca dilbilgisi terimini veriyordu ("ilgi hâli eki"); küçük modeller terimi kelime sanıp
# "ilgili" yazdı. Test terim bilgisini değil yazımı ölçsün diye ekin biçimi ve çözülmüş bir örnek eklendi.
EK_BICIM = {"yönelme": "-e / -a", "bulunma": "-de / -da / -te / -ta", "ayrılma": "-den / -dan / -ten / -tan",
            "ilgi": "-in / -ın / -un / -ün", "belirtme": "-i / -ı / -u / -ü"}
ISTEM_SABLONU = (
    "Şu cümledeki boşluğa, parantezde verilen kelimeyi verilen ekle birlikte doğru yazımıyla yaz. "
    "Kelimeyi olduğu gibi koru (rakamsa rakamla, kısaltmaysa kısaltma olarak). Yalnızca boşluğa gelen kelimeyi yaz.\n\n"
    "Örnek: Bu yaz ____ gideceğiz. (İzmir + -e / -a eki) → İzmir'e\n\n"
    "{cumle} ({kelime} + {bicim} eki)"
)

_VERI = [json.loads(l) for l in open((Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl", encoding="utf-8") if l.strip()]
OGELER = [{"id": v["id"], "istem": ISTEM_SABLONU.format(bicim=EK_BICIM[v["ek"]], **v), **v} for v in _VERI]

_ETIKET = re.compile(r"^(?:[-*>#]+\s*)?(?:\*\*)?\s*(?:cevap|yanıt|doğru(?: yazım| kelime| biçim)?|kelime|boşluk[^:\n]{0,20}|sonuç)"
                     r"\s*:\s*", re.I)
_TIRNAK = "\"“”«»‘"


def _kesme(s: str) -> str:
    return re.sub(r"[’‘`´ʼ′]", "'", unicodedata.normalize("NFC", s))


def _temizle(s: str) -> str:
    s = re.sub(r"\s*\([^)]*\)", "", s)        # "Kars'a (yönelme hâli)" → "Kars'a"
    s = s.strip().strip("*_`").strip().strip(_TIRNAK).strip()
    s = re.sub(r"[.,;:!?]+$", "", s).strip().strip(_TIRNAK).strip("*").strip()
    return s


def ayikla(oge: dict, yanit: str) -> str:
    """Cevaptan boşluğa gelen kelimeyi çıkarır:
    1) ilk anlamlı satır (etiket/tırnak/kalın yazı/parantez ayıklanmış) hedef kadar kelimeyse odur;
    2) model cümlenin tamamını yazdıysa boşluğun öncesi/sonrasındaki kelimelere bakarak boşluğa geleni alır;
    3) yoksa ilk satırda verilen kelimeyle (büyük/küçük harf duyarsız) başlayan ilk parça."""
    y = _kesme(re.sub(r"```[\w-]*", "\n", yanit or ""))
    satirlar = [s for s in (l.strip() for l in y.splitlines()) if s]
    if not satirlar:
        return ""
    ilk = _ETIKET.sub("", satirlar[0])
    ilk = _temizle(ilk)
    n = len(oge["hedef"].split())
    if ilk and len(ilk.split()) <= n:
        return ilk
    once, sonra = oge["cumle"].split("____")
    once_k = once.split()[-1] if once.split() else ""
    sonra_k = re.sub(r"[.,;:!?]+$", "", sonra.split()[0]) if sonra.split() else ""
    if once_k and sonra_k:
        desen = r"(?:^|\s)" + re.escape(once_k) + r"\s+\**(.+?)\**\s+" + re.escape(sonra_k) + r"(?=[\s.,;:!?]|$)"
        m = re.search(desen, y)
        if m and len(m.group(1).split()) <= n:
            return _temizle(m.group(1))
    k = tr_kucuk(_kesme(oge["kelime"]))
    i = tr_kucuk(ilk).find(k)  # tr_kucuk uzunluğu korur
    if i >= 0:
        m = re.match(r"[^\s.,;:!?)\"”»*]+", ilk[i + len(k):])
        return ilk[i:i + len(k) + (m.end() if m else 0)]
    return ilk


def kural_puan(oge: dict, yanit: str) -> dict:
    cevap = ayikla(oge, yanit)
    kabul = {_kesme(oge["hedef"])} | {_kesme(k) for k in oge.get("kabul", [])}
    return {"basari": 1.0 if cevap in kabul else 0.0}


if __name__ == "__main__":
    assert len(OGELER) == 50
    for o in OGELER:
        assert o["cumle"].count("____") == 1 and o["hedef"].startswith(o["kelime"] + "'"), o["id"]
        assert not o["cumle"].startswith("____"), o["id"]
    print("tür dağılımı:", {t: sum(o["tur"] == t for o in OGELER) for t in dict.fromkeys(o["tur"] for o in OGELER)})

    def ort(f):
        return sum(kural_puan(o, f(o))["basari"] for o in OGELER) / len(OGELER)

    def dolu(o, w):
        return o["cumle"].replace("____", w)

    sonuc = {
        "altin": ort(lambda o: o["hedef"]),
        "kivrik_kesme": ort(lambda o: o["hedef"].replace("'", "’")),
        "etiketli": ort(lambda o: "Cevap: " + o["hedef"]),
        "tirnak+kalin": ort(lambda o: f"**\"{o['hedef']}\"**"),
        "noktali": ort(lambda o: o["hedef"] + "."),
        "parantezli": ort(lambda o: f"{o['hedef']} ({o['ek']} hâli)"),
        "tam_cumle": ort(lambda o: dolu(o, o["hedef"])),
        "tam_cumle_kalin": ort(lambda o: "Cümle şöyle olur: " + dolu(o, "**" + o["hedef"] + "**")),
        "sonda_aciklama": ort(lambda o: f"{o['hedef']}\n\nAçıklama: Özel adlara gelen ekler kesme işaretiyle ayrılır."),
        "ifade_icinde": ort(lambda o: f"Doğru yazım {o['hedef']} şeklindedir."),
        "bozuk_kesmesiz": ort(lambda o: o["hedef"].replace("'", "")),
        "bozuk_kucuk": ort(lambda o: tr_kucuk(o["hedef"])),
        "bozuk_yalin": ort(lambda o: o["kelime"]),
        "bozuk_tam_cumle_kesmesiz": ort(lambda o: dolu(o, o["hedef"].replace("'", ""))),
    }
    for k, v in sonuc.items():
        print(f"{k:26s} {v:.3f}")
    for k in ("altin", "kivrik_kesme", "etiketli", "tirnak+kalin", "noktali", "parantezli", "tam_cumle",
              "tam_cumle_kalin", "sonda_aciklama", "ifade_icinde"):
        assert sonuc[k] >= 0.9, k
    for k in ("bozuk_kesmesiz", "bozuk_yalin", "bozuk_tam_cumle_kesmesiz"):
        assert sonuc[k] == 0.0, k
    assert sonuc["bozuk_kucuk"] < 0.25  # yalnızca rakamla başlayanlar etkilenmez
    O = {o["kelime"]: o for o in OGELER}
    for k, yanlis in (("Kars", "Kars'e"), ("Sinop", "Sinob'a"), ("Bordeaux", "Bordeaux'a"),  # SGK'ya bilerek kabul (yaygın okunuş)
                     
                      ("TBMM", "TBMM'dan"), ("3", "3'a"), ("Bitlis", "Bitlis'den"), ("New York", "New York'da"),
                      ("2026", "2026'nin"), ("Iğdır", "İğdır'ın")):
        assert kural_puan(O[k], yanlis)["basari"] == 0.0, (k, yanlis)
    assert kural_puan(O["İŞKUR"], "İşkur'a")["basari"] == 1.0
    print("öz sınama tamam")
