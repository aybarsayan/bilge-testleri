"""İmla düzeltme — gündelik cümlelerdeki yaygın yazım hatalarını (bağlaç "de/da" ve "ki", soru eki "mi", özel isimlerde
kesme işareti, "herkez/yanlız/birşey" türü hatalar, büyük harf) TDK yazım kurallarına göre düzeltme. 50 öğede bir-iki
hata var, 10 öğe zaten hatasız: bunlarda model hiçbir şeyi değiştirmemelidir. Puan: "basari" = cevabın hedef cümleyle
tam eşleşmesi (boşluk farkı ve cümle sonu noktası önemsenmez; harf, büyük/küçük harf, kesme işareti önemsenir);
hatasız öğelerde ek olarak "hatasiz_bozuldu" (doğru cümleyi bozdu mu). Resmî yazı, e-posta ve dilekçe yazarken en çok
başvurulan yardım budur; hem eksik düzeltme hem de gereksiz "düzeltme" gündelik hayatta zarar verir.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from ortak import tr_kucuk  # noqa: E402

AD = "imla"
ACIKLAMA = "Cümledeki yazım hatalarını TDK kurallarına göre düzeltme; hatasız cümleye dokunmama."
MAX_TOKENS = 300
SICAKLIK = 0.0
HAKEM = None

ISTEM_SABLONU = "Aşağıdaki cümlenin yazım ve noktalama hatalarını düzelt. Yalnızca düzeltilmiş cümleyi yaz.\n\n{girdi}"

_VERI = [json.loads(l) for l in open((Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl", encoding="utf-8") if l.strip()]
OGELER = [{"id": v["id"], "istem": ISTEM_SABLONU.format(**v), **v} for v in _VERI]

_IYI_ETIKET = re.compile(r"^(?:[-*>#]+\s*)?(?:\*\*)?\s*(?:düzeltilmiş|doğru|düzeltme|cevap|yanıt|sonuç|çıktı)"
                         r"[^:\n]{0,40}:\s*(?:\*\*)?\s*", re.I)
_KOTU_ETIKET = re.compile(r"^(?:[-*>#]+\s*)?(?:\*\*)?\s*(?:orijinal|asıl|girdi|hatalı|eski|açıklama|not)\b[^:\n]{0,40}:", re.I)
_HATA_YOK = re.compile(r"hata(sı)? (yok|bulunmuyor|bulunmamaktadır)|hatasız|zaten doğru|doğru yazılmış", re.I)
_TIRNAK_AC, _TIRNAK_KAPA = "\"“«‘", "\"”»’"


def _satir_temizle(s: str) -> str:
    s = s.strip().strip("*_`").strip()
    if len(s) >= 2 and s[0] in _TIRNAK_AC and s.rstrip(".")[-1] in _TIRNAK_KAPA:
        s = s.rstrip(".")[1:-1].strip()
    return s


def ayikla(yanit: str, girdi: str) -> str | None:
    """Cevaptan düzeltilmiş cümleyi seçer. Etiket ("Düzeltilmiş cümle:"), tırnak, kod bloğu ve açıklama satırları
    ayıklanır; "Orijinal:" etiketli satırlar aday olmaz. Birden çok aday varsa girdiye en çok benzeyen (eşitlikte
    sonraki) seçilir. Cevap yalnızca "cümlede hata yok" diyorsa None döner."""
    y = re.sub(r"```[\w-]*", "\n", unicodedata.normalize("NFC", yanit or ""))
    iyi, diger = [], []
    for s in y.splitlines():
        if not s.strip() or _KOTU_ETIKET.match(s.strip()):
            continue
        m = _IYI_ETIKET.match(s.strip())
        hedef_liste = iyi if m else diger
        t = _satir_temizle(s.strip()[m.end():] if m else s)
        if t:
            hedef_liste.append(t)
    adaylar = iyi or diger
    if not adaylar:
        return ""
    g = tr_kucuk(girdi)
    puanlar = [SequenceMatcher(None, g, tr_kucuk(a), autojunk=False).ratio() for a in adaylar]
    eniyi = max(puanlar)
    secilen = [a for a, p in zip(adaylar, puanlar) if p == eniyi][-1]
    if eniyi < 0.5 and _HATA_YOK.search(y):
        return None
    return secilen


def norm(s: str) -> str:
    """Karşılaştırma biçimi: NFC, kesme işareti tekleştirilir, boşluklar sadeleşir, noktalamadan önceki boşluk ve
    cümle sonundaki tek nokta atılır. Harfler ve büyük/küçük harf olduğu gibi kalır."""
    s = unicodedata.normalize("NFC", s).replace("’", "'").replace("‘", "'").replace("`", "'")
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+([,.;:!?])", r"\1", s)
    s = re.sub(r"(?<!\.)\.$", "", s)
    return s.strip()


def kural_puan(oge: dict, yanit: str) -> dict:
    cevap = ayikla(yanit, oge["girdi"])
    if cevap is None:  # "Cümlede hata yok." — hatasız öğede değişiklik yapmamış sayılır
        cevap = oge["girdi"]
    adaylar = {norm(oge["hedef"])} | {norm(k) for k in oge.get("kabul", [])}
    basari = 1.0 if norm(cevap) in adaylar else 0.0
    p = {"basari": basari}
    if oge["hatasiz"]:
        p["hatasiz_bozuldu"] = 1.0 - basari
    return p


if __name__ == "__main__":
    assert len(OGELER) == 60 and sum(o["hatasiz"] for o in OGELER) == 10
    for o in OGELER:
        assert (o["girdi"] == o["hedef"]) == o["hatasiz"], o["id"]
        assert o["kural"], o["id"]

    def ort(f, oge_sec=lambda o: True, anahtar="basari"):
        S = [o for o in OGELER if oge_sec(o)]
        return sum(kural_puan(o, f(o))[anahtar] for o in S) / len(S)

    hatali, hatasiz = (lambda o: not o["hatasiz"]), (lambda o: o["hatasiz"])
    aciklama = "\n\nAçıklama: Bağlaç olan \"de\" ayrı yazılır, özel isimlere gelen ekler kesme işaretiyle ayrılır."

    def boz(o):  # hatasız cümleyi "aşırı düzeltme" ile bozar
        s = o["girdi"]
        for a, b in (("Bende", "Ben de"), ("Akşamki", "Akşam ki"), ("Kahvemi", "Kahve mi"), ("Mademki", "Madem ki"),
                     ("Belki de", "Belkide"), ("Sanki", "San ki"), ("Ankara'daki", "Ankara'da ki"),
                     ("Ben de", "Bende"), ("Çocuklar da", "Çocuklarda"), ("onda", "on da")):
            if a in s:
                return s.replace(a, b, 1)
        raise AssertionError(o["id"])

    sonuc = {
        "altin": ort(lambda o: o["hedef"]),
        "etiketli": ort(lambda o: "Düzeltilmiş cümle: " + o["hedef"]),
        "tirnakli": ort(lambda o: f"\"{o['hedef']}\""),
        "noktasiz": ort(lambda o: o["hedef"].rstrip(".")),
        "fazla_bosluk": ort(lambda o: "  " + o["hedef"].replace(" ", "  ").replace(",", " ,") + " "),
        "sonda_aciklama": ort(lambda o: o["hedef"] + aciklama),
        "elbette+kalin": ort(lambda o: f"Elbette! İşte düzeltilmiş hâli:\n\n**{o['hedef']}**"),
        "orijinal+duzeltilmis": ort(lambda o: f"Orijinal: {o['girdi']}\nDüzeltilmiş: {o['hedef']}"),
        "hatasiz_hata_yok": ort(lambda o: "Cümlede herhangi bir yazım hatası yok.", hatasiz),
        "bozuk_aynen(hatali)": ort(lambda o: o["girdi"], hatali),
        "bozuk_kucuk_harf": ort(lambda o: tr_kucuk(o["hedef"])),
        "bozuk_asiri(hatasiz)": ort(boz, hatasiz),
        "bozuk_asiri_bozuldu": ort(boz, hatasiz, "hatasiz_bozuldu"),
    }
    for k, v in sonuc.items():
        print(f"{k:24s} {v:.3f}")
    for k in ("altin", "etiketli", "tirnakli", "noktasiz", "fazla_bosluk", "sonda_aciklama", "elbette+kalin",
              "orijinal+duzeltilmis", "hatasiz_hata_yok"):
        assert sonuc[k] >= 0.9, k
    assert sonuc["bozuk_aynen(hatali)"] == 0.0 and sonuc["bozuk_asiri(hatasiz)"] == 0.0
    assert sonuc["bozuk_asiri_bozuldu"] == 1.0 and sonuc["bozuk_kucuk_harf"] < 0.2
    # "hata yok" cevabı hatalı öğede başarı sayılmamalı
    assert ort(lambda o: "Cümlede herhangi bir yazım hatası yok.", hatali) == 0.0
    # hatasiz_bozuldu yalnızca hatasız öğelerde bulunur
    assert "hatasiz_bozuldu" not in kural_puan(OGELER[0], OGELER[0]["hedef"])
    # Soru işareti düşerse kabul edilmez (yalnızca nokta toleranslı)
    o = next(o for o in OGELER if o["hedef"].endswith("?"))
    assert kural_puan(o, o["hedef"][:-1])["basari"] == 0.0
    print("kural dağılımı:", {k: sum(o["kural"] == k for o in OGELER) for k in dict.fromkeys(o["kural"] for o in OGELER)})
    print("öz sınama tamam")
