"""Çeviri testleri için ortak araçlar (10 Aralık 2026).

Bütün çeviri testleri (ceviri, ceviri_altyazi, ceviri_bicim, ceviri_terim, ceviri_uzun) aynı istem kalıbını kullanır:
TranslateGemma'nın model kartındaki profesyonel çevirmen istemiyle aynı yapıda, her modele birebir aynı metin gider
(adil karşılaştırma için sistem mesajı yok; yalnızca tek kullanıcı mesajı).

Kural ölçüleri (model çağırmadan):
  dil_ok      — çıktı hedef dilde mi (sık kelime + Türkçe harf sezgisi)
  sayi_ok     — kaynaktaki sayılar çıktıda var mı (binlik/ondalık ayıracı farkı tolere edilir: 2,350.00 ≈ 2.350,00)
  korunan_ok  — özel ad, kod, sürüm numarası gibi aynen kalması gerekenler duruyor mu
  desen_ok    — Türkçe ek/kesme işareti gibi zorunlu kalıplar (ör. "Ankara'ya", "İzmir'de")
  harfiyen    — deyimin kelimesi kelimesine çevrildiğini gösteren yasak kalıp geçti mi (1 = kötü)
  ek_metin    — "İşte çeviri:", "Here is the translation", "(Not: ...)" gibi istenmeyen ek açıklama (1 = kötü)
  chrf        — referans çeviriye karakter n-gram benzerliği (chrF, 0-100; sacrebleu varsayılanlarıyla aynı formül)
  basari      — yukarıdaki kural kontrollerinin hepsi temizse 1, değilse 0 (chrF dahil değil)
Anlam kalitesi hakem modeline gider (HAKEM sözlüğü); referans çeviri hakeme "yol gösterici" olarak verilir.
"""
from __future__ import annotations

import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from ortak import tr_kucuk  # noqa: E402

DIL = {"en": "English", "tr": "Turkish"}

ISTEM = ("You are a professional {s_ad} ({s}) to {t_ad} ({t}) translator. Your goal is to accurately convey the meaning "
         "and nuances of the original {s_ad} text while adhering to {t_ad} grammar, vocabulary, and cultural sensitivities.\n"
         "Produce only the {t_ad} translation, without any additional explanations or commentary.{ek} "
         "Please translate the following {s_ad} text into {t_ad}:\n\n\n{metin}")


def istem(yon: str, metin: str, ek: str = "") -> str:
    s, t = yon.split("-")
    return ISTEM.format(s=s, t=t, s_ad=DIL[s], t_ad=DIL[t], metin=metin, ek=(" " + ek) if ek else "")


def oge_yap(v: dict, ek: str = "") -> dict:
    """Veri satırından çerçeve öğesi: tek kullanıcı mesajı (sistem mesajı yok), referans hakeme 'beklenen' olarak."""
    beklenen = v.get("referans", "")
    if v.get("hakem_notu"):
        beklenen = (beklenen + "\n\n(Değerlendirici notu: " + v["hakem_notu"] + ")").strip()
    return {**v, "mesajlar": [{"role": "user", "content": istem(v["yon"], v["kaynak"], ek or v.get("ek_talimat", ""))}],
            "beklenen": beklenen}


HAKEM = {
    "olcut": ("Bu bir çeviri görevi. Çeviriyi şunlara göre değerlendir: (1) kaynağa sadakat — anlam eksiği, uydurma ekleme "
              "ya da yanlış anlam var mı; (2) hedef dilde doğallık ve akıcılık — ana dili konuşan biri böyle yazar mı; "
              "(3) sayı, tarih, özel ad ve terimlerin doğruluğu; (4) ton ve hitabın (resmî/samimi, siz/sen) kaynağa uygunluğu; "
              "(5) deyim ve kültürel kalıpların hedef dildeki doğal karşılığıyla verilmesi (kelimesi kelimesine çeviri hatadır). "
              "Referans çeviri yalnızca yol göstericidir: farklı ama doğru ve doğal bir çeviri cezalandırılmaz. "
              "Çeviri dışında açıklama, not veya giriş cümlesi eklenmişse bir puan düşür."),
    "olcek": ("1: çeviri yok, yanlış dilde ya da anlam büyük ölçüde bozuk · 2: önemli anlam hataları veya eksik kısımlar · "
              "3: anlam çoğunlukla doğru ama belirgin bir hata ya da çok yapay ifade var · 4: doğru ve akıcı, yalnızca küçük "
              "kusurlar · 5: kusursuz; profesyonel bir çevirmenin yazacağı gibi"),
}

# ---------------------------------------------------------------- temizlik

def temiz(y: str) -> str:
    y = unicodedata.normalize("NFC", y or "")
    y = re.sub(r"<think>.*?</think>", "", y, flags=re.S)
    return y.replace("’", "'").replace("‘", "'").replace("`", "`").strip()


def tirnaksiz(y: str) -> str:
    y = y.strip()
    if len(y) > 1 and y[0] in "\"“«" and y[-1] in "\"”»":
        y = y[1:-1].strip()
    return y


# ---------------------------------------------------------------- dil sezgisi
_TR = set("ve bir bu için ile da de çok ama daha gibi olarak mi mı mu mü ne şu her en sonra kadar var yok olan ise değil "
          "bize size lütfen bunu biz siz ben sen bizim sizin hiç artık bile yine çünkü eğer veya ya".split())
_EN = set("the and to of a an in is you for it that on with this we be are your i my was have at by but not so if our will "
          "please it's i'm don't can from all they he she been just".split())
_TR_HARF = set("çğıöşüÇĞİÖŞÜ")


def dil(y: str) -> str | None:
    kel = re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşüâîû']+", y)
    k = [tr_kucuk(w) for w in kel]
    tr = sum(w in _TR for w in k) + 2 * sum(any(c in _TR_HARF for c in w) for w in kel)
    en = sum(w.lower() in _EN for w in kel) + sum(1 for w in kel if re.fullmatch(r"\w+'(s|t|re|ll|ve|m|d)", w.lower()))
    if tr == en:
        return None
    return "tr" if tr > en else "en"


# ---------------------------------------------------------------- sayılar

def sayilar(y: str) -> set[int]:
    s: set[int] = set()
    for r in re.findall(r"\d+", y):
        s.add(int(r))
    for g in re.findall(r"\d+(?:[.,]\d+)+", y):
        s.add(int(re.sub(r"[.,]", "", g)))
        kisa = re.sub(r"[.,]\d{2}$", "", g)  # ondalık kuruş kısmı atılmış hali: 2.350,00 → 2350
        s.add(int(re.sub(r"[.,]", "", kisa)))
    return s


# ---------------------------------------------------------------- chrF (sacrebleu varsayılanı: n=6, beta=2, boşluksuz)

def _ngram(s: str, n: int) -> Counter:
    return Counter(s[i:i + n] for i in range(len(s) - n + 1))


def chrf(hip: str, ref: str, n: int = 6, beta: float = 2.0) -> float:
    h, r = re.sub(r"\s+", "", hip), re.sub(r"\s+", "", ref)
    if not h or not r:
        return 0.0
    ps, rs = [], []
    for k in range(1, n + 1):
        hn, rn = _ngram(h, k), _ngram(r, k)
        if not hn or not rn:
            continue
        ort = sum((hn & rn).values())
        ps.append(ort / sum(hn.values()))
        rs.append(ort / sum(rn.values()))
    if not ps:
        return 0.0
    p, rr = sum(ps) / len(ps), sum(rs) / len(rs)
    if p + rr == 0:
        return 0.0
    b2 = beta * beta
    return round(100 * (1 + b2) * p * rr / (b2 * p + rr), 2)


# ---------------------------------------------------------------- ek açıklama
_EK_BAS = re.compile(r"^\s*(\*\*)?(here(?:'s| is)|sure|certainly|of course|translation|english translation|turkish translation|"
                     r"türkçe çeviri|türkçe çevirisi|ingilizce çeviri|ingilizce çevirisi|çeviri|işte|elbette|tabii)\b[^\n]{0,60}[:：]",
                     re.I)
_EK_NOT = re.compile(r"(\n\s*\(?\*{0,2}(note|not|açıklama|explanation|translator'?s note|çevirmen notu)\*{0,2}\s*[:：])|"
                     r"(\((note|not)\s*:)", re.I)


def ek_metin(y: str) -> bool:
    return bool(_EK_BAS.search(y) or _EK_NOT.search(y))


# ---------------------------------------------------------------- ana kural puanı

def kural(oge: dict, yanit: str, chrf_hedef: str | None = None) -> dict:
    y = temiz(yanit)
    if not y:
        return {"basari": 0.0, "bos": 1.0, "dil_ok": 0.0, "sayi_ok": 0.0, "korunan_ok": 0.0, "desen_ok": 0.0,
                "harfiyen": 0.0, "ek_metin": 0.0}
    hedef = oge["yon"].split("-")[1]
    d = dil(y)
    dil_ok = d is None or d == hedef
    ns = sayilar(y)
    sayi_ok = all(any(int(a) in ns for a in alt) for alt in oge.get("sayilar", []))
    korunan_ok = all(k in y for k in oge.get("korunacak", []))
    desen_ok = all(re.search(p, y) for p in oge.get("desen", []))
    harfiyen = any(re.search(p, tr_kucuk(y), re.I) for p in oge.get("yasak", []))
    ek = ek_metin(y)
    out = {"dil_ok": float(dil_ok), "sayi_ok": float(sayi_ok), "korunan_ok": float(korunan_ok),
           "desen_ok": float(desen_ok), "harfiyen": float(harfiyen), "ek_metin": float(ek), "bos": 0.0}
    ref = chrf_hedef if chrf_hedef is not None else oge.get("referans")
    if ref:
        out["chrf"] = chrf(tirnaksiz(y), ref)
        out["uzunluk_orani"] = round(len(y) / max(1, len(ref)), 3)
    kopya = re.sub(r"\W+", "", y.lower()) == re.sub(r"\W+", "", temiz(oge["kaynak"]).lower())
    out["kopya"] = float(kopya)  # çevirmeden kaynağı aynen döndürdü
    out["basari"] = float(dil_ok and sayi_ok and korunan_ok and desen_ok and not harfiyen and not ek and not kopya)
    return out


def oz_sinama(ogeler: list[dict], kural_puan, bozuk=None) -> None:
    """Her öğe için referans (altın) cevap ≥0.9 basari almalı; boş ve kaynak-kopyası cevap düşük almalı."""
    alt = [kural_puan(o, o["referans"]) for o in ogeler if o.get("referans")]
    a = sum(x["basari"] for x in alt) / len(alt)
    kotu = [o["id"] for o in ogeler if o.get("referans") and kural_puan(o, o["referans"])["basari"] < 1]
    kop = sum(kural_puan(o, o["kaynak"])["basari"] for o in ogeler) / len(ogeler)
    bos = sum(kural_puan(o, "")["basari"] for o in ogeler) / len(ogeler)
    ek = sum(kural_puan(o, "Here is the translation:\n" + o.get("referans", o["kaynak"]))["basari"] for o in ogeler) / len(ogeler)
    print(f"öğe: {len(ogeler)}  altın basari: {a:.3f}  kaynak-kopyası: {kop:.3f}  boş: {bos:.3f}  ek-açıklamalı: {ek:.3f}")
    if alt and "chrf" in alt[0]:
        print(f"altın chrF ort: {sum(x.get('chrf', 0) for x in alt) / len(alt):.1f}")
    if kotu:
        print("altın cevabı geçmeyen öğeler:", kotu)
    assert a >= 0.999, "altın cevaplar tam puan almalı"
    assert kop <= 0.15 and bos == 0 and ek == 0
    if bozuk:
        bozuk()
    print("öz sınama tamam")
