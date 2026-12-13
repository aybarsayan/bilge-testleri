"""Türkçe karakter düzeltme — Türkçe karakterleri kullanılmadan (ç→c, ğ→g, ı→i, İ→I, ö→o, ş→s, ü→u) yazılmış
gündelik mesajları modelin doğru Türkçe karakterli hâline getirip getiremediğini ölçer. Puan kelime düzeyindedir:
"basari" mesajın bütün kelimeleri harfi harfine doğruysa 1, değilse 0; "kelime_dogruluk" doğru kelime oranı;
"fazla_degisiklik" değişmemesi gereken (zaten doğru olan) kelimelere yapılan dokunuş sayısı. Noktalama ve boşluk
farkı önemsenmez, harf farkı (I/İ, büyük/küçük dahil) önemsenir. Telefon klavyesinden ya da yabancı klavyeden yazılan
mesajları düzeltmek gündelik yazışmada çok sık istenen bir iştir.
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

AD = "turkce_karakter"
ACIKLAMA = "Türkçe karakterleri olmadan yazılmış mesajı doğru Türkçe karakterlerle yeniden yazma."
MAX_TOKENS = 300
SICAKLIK = 0.0
HAKEM = None

ISTEM_SABLONU = (
    "Arkadaşım bu mesajı Türkçe karakter kullanmadan yazmış. Mesajı doğru Türkçe karakterlerle "
    "(ç, ğ, ı, İ, ö, ş, ü) yeniden yaz; kelimeleri, büyük/küçük harf kullanımını ve noktalamayı değiştirme. "
    "Yalnızca düzeltilmiş mesajı yaz.\n\n{girdi}"
)

_VERI = [json.loads(l) for l in open((Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl", encoding="utf-8") if l.strip()]
OGELER = [{"id": v["id"], "istem": ISTEM_SABLONU.format(**v), **v} for v in _VERI]

_KATLA = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
_IYI_ETIKET = re.compile(r"^(?:[-*>#]+\s*)?(?:\*\*)?\s*(?:düzeltilmiş|duzeltilmis|doğru|düzeltme|cevap|yanıt|sonuç|çıktı)"
                         r"[^:\n]{0,40}:\s*(?:\*\*)?\s*", re.I)
_KOTU_ETIKET = re.compile(r"^(?:[-*>#]+\s*)?(?:\*\*)?\s*(?:orijinal|asıl|girdi|hatalı|eski|açıklama|not)\b[^:\n]{0,40}:", re.I)
_TIRNAK_AC, _TIRNAK_KAPA = "\"“«‘'", "\"”»’'"


def katla(s: str) -> str:
    """Türkçe karakterleri ASCII karşılığına indirger (veri üretiminde kullanılan dönüşüm)."""
    return s.translate(_KATLA)


def _satir_temizle(s: str) -> str:
    s = s.strip().strip("*_`").strip()
    if len(s) >= 2 and s[0] in _TIRNAK_AC and s.rstrip(".")[-1] in _TIRNAK_KAPA:
        s = s.rstrip(".")[1:-1].strip()
    return s


def ayikla(yanit: str, girdi: str) -> str:
    """Model cevabından düzeltilmiş mesaj satırını seçer: etiketleri ("Düzeltilmiş mesaj:"), tırnakları, kod bloğunu
    ve açıklama satırlarını ayıklar; birden çok aday varsa girdiye (ASCII'ye indirgenmiş hâliyle) en çok benzeyeni,
    eşitlikte sonrakini seçer. "Orijinal:" gibi etiketli satırlar aday olmaz."""
    y = re.sub(r"```[\w-]*", "\n", unicodedata.normalize("NFC", yanit or ""))
    iyi, diger = [], []
    for s in y.splitlines():
        if not s.strip() or _KOTU_ETIKET.match(s.strip()):
            continue
        m = _IYI_ETIKET.match(s.strip())
        if m:
            t = _satir_temizle(s.strip()[m.end():])
            if t:
                iyi.append(t)
        else:
            t = _satir_temizle(s)
            if t:
                diger.append(t)
    adaylar = iyi or diger
    if not adaylar:
        return ""
    hedef = katla(tr_kucuk(girdi))
    puanlar = [SequenceMatcher(None, hedef, katla(tr_kucuk(a)), autojunk=False).ratio() for a in adaylar]
    eniyi = max(puanlar)
    return [a for a, p in zip(adaylar, puanlar) if p == eniyi][-1]


def _kelimeler(s: str) -> list[str]:
    # kesme işareti yok sayılır: "İstanbul'daki" ile "İstanbuldaki" aynı kelimeyi verir (harf farkı yok)
    return re.findall(r"\w+", re.sub(r"['’`´](?=\w)", "", unicodedata.normalize("NFC", s)))


def kural_puan(oge: dict, yanit: str) -> dict:
    cevap = ayikla(yanit, oge["girdi"])
    G, H, M = _kelimeler(oge["girdi"]), _kelimeler(oge["hedef"]), _kelimeler(cevap)
    anahtar = lambda w: katla(tr_kucuk(w))  # noqa: E731 — hizalama harf büyüklüğünden ve Türkçe karakterden bağımsız
    sm = SequenceMatcher(None, [anahtar(w) for w in G], [anahtar(w) for w in M], autojunk=False)
    es = {}
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            es[a + k] = b + k
    dogru = [i in es and M[es[i]] == H[i] for i in range(len(H))]
    gerekli = [i for i in range(len(H)) if G[i] != H[i]]
    fazla = sum(1 for i in range(len(G)) if G[i] == H[i] and (i not in es or M[es[i]] != G[i]))
    tam = all(dogru) and len(M) == len(H)
    return {
        "basari": 1.0 if tam else 0.0,
        "kelime_dogruluk": round(sum(dogru) / len(H), 4),
        "gerekli_dogruluk": round(sum(dogru[i] for i in gerekli) / len(gerekli), 4) if gerekli else 1.0,
        "fazla_degisiklik": fazla,
    }


if __name__ == "__main__":
    assert len(OGELER) == 40, len(OGELER)
    for o in OGELER:
        assert katla(o["hedef"]) == o["girdi"], o["id"]
        assert len(_kelimeler(o["girdi"])) == len(_kelimeler(o["hedef"])), o["id"]
        assert o["girdi"] != o["hedef"], o["id"]

    def ort(f, anahtar="basari"):
        return sum(kural_puan(o, f(o))[anahtar] for o in OGELER) / len(OGELER)

    sonuc = {
        "altin": ort(lambda o: o["hedef"]),
        "etiketli": ort(lambda o: "Düzeltilmiş mesaj: " + o["hedef"]),
        "tirnakli": ort(lambda o: f"“{o['hedef']}”"),
        "elbette+not": ort(lambda o: f"Elbette! İşte düzeltilmiş hâli:\n\n{o['hedef']}\n\nNot: Türkçe karakterleri ekledim."),
        "orijinal+duzeltilmis": ort(lambda o: f"Orijinal: {o['girdi']}\nDüzeltilmiş: {o['hedef']}"),
        "kod_blogu": ort(lambda o: f"```\n{o['hedef']}\n```"),
        "noktalamasiz": ort(lambda o: re.sub(r"[,!?:'’]|\.$", "", o["hedef"])),
        "bozuk_aynen": ort(lambda o: o["girdi"]),
        "bozuk_aynen_kelime": ort(lambda o: o["girdi"], "kelime_dogruluk"),
        "bozuk_kucuk_harf": ort(lambda o: tr_kucuk(o["hedef"])),
        "bozuk_sadece_aciklama": ort(lambda o: "Mesajda Türkçe karakter eksik, düzeltmemi ister misin?"),
    }
    for k, v in sonuc.items():
        print(f"{k:24s} {v:.3f}")
    for k in ("altin", "etiketli", "tirnakli", "elbette+not", "orijinal+duzeltilmis", "kod_blogu", "noktalamasiz"):
        assert sonuc[k] >= 0.9, k
    assert sonuc["bozuk_aynen"] == 0.0 and sonuc["bozuk_sadece_aciklama"] == 0.0
    assert sonuc["bozuk_kucuk_harf"] < 0.9  # büyük harfli öğeler ve cümle başları düşer
    # Tek tek ince durumlar
    O = {o["id"].split("-", 2)[2]: o for o in OGELER}
    p = kural_puan(O["toplanti"], "Toplantı çok uzun sürdü, açıkçası biraz şıkıldım.")
    assert p["basari"] == 0 and p["kelime_dogruluk"] > 0.8, p
    p = kural_puan(O["buyuk-islak"], "DİKKAT: İSLAK ZEMİN, KAYMA TEHLİKESİ!")  # ISLAK zaten doğruydu
    assert p["basari"] == 0 and p["fazla_degisiklik"] == 1, p
    p = kural_puan(O["igdir"], "İğdır'dan gelen misafirler için otelde iki oda ayırttım.")  # Iğdır → İğdır yanlış
    assert p["basari"] == 0, p
    p = kural_puan(O["ofis"], "Yarın öğleden sonra ofise uğrayacağım ve dosyayı masana bırakırım.")  # kelime ekledi
    assert p["basari"] == 0 and p["kelime_dogruluk"] == 1.0, p
    print("öz sınama tamam")
