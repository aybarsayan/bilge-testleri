"""Fatura → JSON — Dağınık fatura, fiş, dilekçe ve e-postaya yapıştırılmış fatura metinlerinden satıcı, VKN, fatura no,
tarih, ara toplam, KDV oranı, KDV ve toplam alanlarını yapılandırılmış JSON olarak çıkarma becerisini ölçer.
Puanlama kuraldır: sayılarda 0,01 tolerans, tarih biçimi normalize, metinlerde Türkçe küçük harf ve boşluk
normalizasyonu; satıcı adında "Ltd. Şti./A.Ş." gibi şirket türü ekleri yok sayılır. Belgelerde alıcı VKN'si, son ödeme
tarihi, irsaliye/sipariş no gibi çeldiriciler var. Muhasebe ve satın almada her gün yapılan elle veri girişinin
otomasyonu tam olarak budur; tek yanlış rakam muhasebe kaydını bozar.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from llm import json_ayikla  # noqa: E402
from ortak import tr_kucuk  # noqa: E402

AD = "fatura_json"
ACIKLAMA = "Dağınık bir fatura metninden satıcı, VKN, tarih ve tutarları doğru JSON'a dökebiliyor mu?"
MAX_TOKENS = 400
SICAKLIK = 0.0
HAKEM = None

ISTEM_SABLONU = (
    "Aşağıdaki metinden fatura bilgilerini çıkar. Yalnızca şu JSON'u yaz, başka açıklama ekleme:\n"
    '{{"satici": "satıcı firma adı", "vkn": "satıcının 10 haneli vergi kimlik numarası", "fatura_no": "...", '
    '"tarih": "GG.AA.YYYY", "ara_toplam": sayı, "kdv_orani": yüzde olarak sayı, "kdv": sayı, "toplam": sayı}}\n'
    "Tutarları nokta ondalık ayraçlı sayı olarak yaz (ör. 12450.75).\n\n---\n{metin}\n---"
)

_VERI = [json.loads(l) for l in open((Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl", encoding="utf-8") if l.strip()]
OGELER = [{"id": v["id"], "istem": ISTEM_SABLONU.format(**v), **v} for v in _VERI]

ALANLAR = ["satici", "vkn", "fatura_no", "tarih", "ara_toplam", "kdv_orani", "kdv", "toplam"]
_AYLAR = ["ocak", "şubat", "mart", "nisan", "mayıs", "haziran", "temmuz", "ağustos", "eylül", "ekim", "kasım", "aralık"]
_SIRKET_EKI = {"tic", "ticaret", "ltd", "limited", "şti", "şirketi", "a", "ş", "aş", "anonim", "san", "sanayi", "ve",
               "ltd.şti", "a.ş"}


# ---------- normalleştiriciler ----------

def sayi(x) -> float | None:
    """JSON sayısı ya da Türkçe/İngilizce biçimli dize -> float. '12.450,75 TL' -> 12450.75; '%20' -> 20."""
    if isinstance(x, bool) or x is None:
        return None
    if isinstance(x, (int, float)):
        return float(x)
    if not isinstance(x, str):
        return None
    s = re.sub(r"(?i)\s*(tl|try|₺|%|yüzde)\s*", "", x.strip()).replace(" ", "")
    if not re.fullmatch(r"-?[\d.,]+", s or "x"):
        return None
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".") if re.fullmatch(r"-?\d+,\d{1,2}", s) else s.replace(",", "")
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    try:
        return float(s)
    except ValueError:
        return None


def tarih(x) -> tuple[int, int, int] | None:
    if not isinstance(x, str):
        return None
    t = tr_kucuk(x.strip())
    m = re.fullmatch(r"(\d{1,2})\s*[./\-]\s*(\d{1,2})\s*[./\-]\s*(\d{4})", t)
    if m:
        return int(m[1]), int(m[2]), int(m[3])
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", t)
    if m:
        return int(m[3]), int(m[2]), int(m[1])
    m = re.fullmatch(r"(\d{1,2})\s+(" + "|".join(_AYLAR) + r")\s+(\d{4})", t)
    if m:
        return int(m[1]), _AYLAR.index(m[2]) + 1, int(m[3])
    return None


def firma(x) -> str:
    if not isinstance(x, str):
        return ""
    # i/ı farkı yok sayılır: Türkçe bilmeyen büyük harf dönüşümü ("TIC") doğru adı yanlış saydırmasın.
    t = tr_kucuk(x).replace("â", "a").replace("i̇", "i")
    t = re.sub(r"[^\w\s]", " ", t)
    return " ".join(w for w in t.replace("ı", "i").split() if w not in _SIRKET_EKI)


def kimlik(x) -> str:
    """VKN ve fatura no: büyük harf, boşluk/tire yok."""
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        x = str(int(x))
    if not isinstance(x, str):
        return ""
    return re.sub(r"[\s\-_/]", "", x).upper()


def alan_dogru(alan: str, model, dogru) -> bool:
    if alan == "satici":
        return firma(model) != "" and firma(model) == firma(dogru)
    if alan in ("vkn", "fatura_no"):
        return kimlik(model) != "" and kimlik(model) == kimlik(dogru)
    if alan == "tarih":
        return tarih(model) is not None and tarih(model) == tarih(dogru)
    s = sayi(model)
    return s is not None and abs(s - float(dogru)) <= 0.01 + 1e-9


def kural_puan(oge: dict, yanit: str) -> dict:
    j = json_ayikla(yanit or "")
    if not isinstance(j, dict):
        return {"basari": 0.0, "gecerli_json": 0.0, "alan_dogrulugu": 0.0, "toplam_tutarli": 0.0}
    j = {tr_kucuk(str(k)).strip(): v for k, v in j.items()}
    d = oge["dogru"]
    dogru_sayi = sum(alan_dogru(a, j.get(a), d[a]) for a in ALANLAR)
    a_, k_, t_ = sayi(j.get("ara_toplam")), sayi(j.get("kdv")), sayi(j.get("toplam"))
    tutarli = a_ is not None and k_ is not None and t_ is not None and abs(a_ + k_ - t_) <= 0.01 + 1e-9
    return {"basari": 1.0 if dogru_sayi == len(ALANLAR) else 0.0, "gecerli_json": 1.0,
            "alan_dogrulugu": dogru_sayi / len(ALANLAR), "toplam_tutarli": 1.0 if tutarli else 0.0}


# ---------- öz sınama ----------

if __name__ == "__main__":
    from collections import Counter
    assert len(OGELER) == 40
    ort = lambda xs: round(sum(xs) / len(xs), 3)
    for o in OGELER:  # veri denetimi
        d = o["dogru"]
        assert re.fullmatch(r"\d{10}", d["vkn"]) and d["vkn"] != o["alici_vkn"], o["id"]
        assert abs(d["ara_toplam"] + d["kdv"] - d["toplam"]) < 0.005, o["id"]
        assert abs(round(d["ara_toplam"] * d["kdv_orani"] / 100, 2) - d["kdv"]) <= 0.011, o["id"]
        assert d["vkn"] in o["metin"] and d["fatura_no"] in o["metin"], o["id"]
    print("belge türleri:", dict(Counter(o["belge_turu"] for o in OGELER)))
    print("KDV oranları:", dict(Counter(o["dogru"]["kdv_orani"] for o in OGELER)))

    def tr_para(x):
        t, k = f"{x:.2f}".split(".")
        g = ""
        while len(t) > 3:
            g, t = "." + t[-3:] + g, t[:-3]
        return f"{t}{g},{k}"

    js = lambda d: json.dumps(d, ensure_ascii=False)
    durumlar = {
        "altin": lambda o: js(o["dogru"]),
        "altin+giris+blok": lambda o: "İşte faturadan çıkardığım bilgiler:\n```json\n" + json.dumps(o["dogru"], ensure_ascii=False, indent=2) + "\n```\nBaşka bir şey gerekirse söyleyin.",
        "altin_turkce_dize": lambda o: js({**o["dogru"], "satici": o["dogru"]["satici"].upper(),
                                           "tarih": o["dogru"]["tarih"].replace(".", "/"),
                                           "ara_toplam": tr_para(o["dogru"]["ara_toplam"]) + " TL",
                                           "kdv_orani": f"%{o['dogru']['kdv_orani']}",
                                           "kdv": tr_para(o["dogru"]["kdv"]), "toplam": tr_para(o["dogru"]["toplam"])}),
        "alici_vkn": lambda o: js({**o["dogru"], "vkn": o["alici_vkn"]}),
        "kdv_orani_ondalik": lambda o: js({**o["dogru"], "kdv_orani": o["dogru"]["kdv_orani"] / 100}),
        "binlik_hatasi": lambda o: js({**o["dogru"], "toplam": o["dogru"]["toplam"] / 1000}),
        "gecersiz": lambda o: "Satıcı: " + o["dogru"]["satici"] + ", toplam " + str(o["dogru"]["toplam"]),
    }
    S = {}
    for ad, f in durumlar.items():
        P = [kural_puan(o, f(o)) for o in OGELER]
        S[ad] = {k: ort([p[k] for p in P]) for k in P[0]}
        print(ad, S[ad])
    for ad in ("altin", "altin+giris+blok", "altin_turkce_dize"):
        assert S[ad]["basari"] >= 0.9 and S[ad]["toplam_tutarli"] == 1.0, ad
    assert S["alici_vkn"]["basari"] == 0 and abs(S["alici_vkn"]["alan_dogrulugu"] - 7 / 8) < 1e-9
    assert S["kdv_orani_ondalik"]["basari"] <= 0.1  # %1 → 0.01 de yanlış sayılır
    assert S["binlik_hatasi"]["basari"] == 0 and S["binlik_hatasi"]["toplam_tutarli"] == 0
    assert S["gecersiz"]["gecerli_json"] == 0 and S["gecersiz"]["basari"] == 0
    # birim sınamaları
    assert sayi("12.450,75 TL") == 12450.75 and sayi("₺1.234") == 1234 and sayi("1,234.50") == 1234.5
    assert sayi("12450.75") == 12450.75 and sayi("%10") == 10 and sayi("abc") is None
    assert tarih("5 Mart 2026") == (5, 3, 2026) == tarih("2026-03-05") == tarih("05.03.2026")
    assert firma("KARDELEN OFİS MALZEMELERİ TİC. LTD. ŞTİ.") == firma("Kardelen Ofis Malzemeleri")
    assert firma("Kardelen Ofis") != firma("Kardelen Ofis Malzemeleri")
    print("ÖZ SINAMA GEÇTİ")
