"""Toplantı aksiyonları — uzun, dağınık, doğal konuşma dilindeki bir toplantı dökümünden (araya girmeler,
şakalar, konu dağılmaları, "bunu sonra konuşuruz" gibi karar olmayan cümleler) gerçekten kararlaştırılmış işleri
kim / ne / ne zamana kadar biçiminde JSON olarak çıkarabiliyor mu? Puan kural tabanlıdır: her gerçek aksiyon,
sorumlu adı (ad ya da soyad yeterli) + işin anahtar kelimelerinden biri tutarsa yakalanmış sayılır; ana ölçü
yakalama oranıdır (recall). Ayrıca uydurma aksiyonlar, vazgeçilen / karara bağlanmayan "tuzak" işlerin listelenmesi
ve göreli tarihlerin ("haftaya cuma") toplantı tarihine göre doğru çözülmesi ölçülür. Toplantı sonrası "kim ne
yapacaktı?" sorusu her kurumda her hafta sorulur; burada yapılan bir hata unutulan bir işe dönüşür.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from llm import json_ayikla  # noqa: E402
from ortak import tr_kucuk  # noqa: E402

AD = "toplanti_aksiyon"
ACIKLAMA = "Uzun ve dağınık bir toplantı dökümünden kimin neyi ne zamana kadar yapacağını doğru çıkarabiliyor mu?"
MAX_TOKENS = 900
SICAKLIK = 0.0
HAKEM = None

ISTEM_SABLONU = (
    "Aşağıda {toplanti_tarihi} tarihli bir toplantının dökümü var. Toplantıda kesin olarak kararlaştırılan işleri "
    "(aksiyonları) çıkar: kim yapacak, ne yapacak, son tarihi ne. Vazgeçilen ya da karara bağlanmayan konuları yazma. "
    "\"Haftaya cuma\" gibi göreli tarihleri toplantı tarihine göre gerçek tarihe çevir; tarih söylenmediyse null yaz.\n"
    "Yalnızca şu biçimde JSON döndür:\n"
    "{{\"aksiyonlar\": [{{\"sorumlu\": \"...\", \"is\": \"...\", \"son_tarih\": \"GG.AA.YYYY\"}}]}}\n\n"
    "Döküm:\n{dokum}"
)

# Veri biçimi (her satır):
# {"id", "ortam", "toplanti_tarihi": "GG.AA.YYYY", "dokum": "Toplantı tarihi: GG.AA.YYYY (Gün)\n...",
#  "aksiyonlar": [{"sorumlu": "Ad Soyad", "is": str, "anahtar": [str,...], "son_tarih": "GG.AA.YYYY"|null,
#                  opsiyonel "tarih_kabul": ["GG.AA.YYYY", ...]}],
#  "tuzaklar": [{"is": str, "anahtar": [str,...], opsiyonel "sorumlu": str}]}
_VERI_YOLU = (Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl"


def _yukle(yol) -> list[dict]:
    return [json.loads(l) for l in open(yol, encoding="utf-8") if l.strip()]


def _ogeler(veri: list[dict]) -> list[dict]:
    return [{**v, "id": v["id"], "istem": ISTEM_SABLONU.format(**v)} for v in veri]


_VERI = _yukle(_VERI_YOLU) if _VERI_YOLU.exists() else []
OGELER = _ogeler(_VERI)

# ---------------------------------------------------------------- yardımcılar

_SAPKA = str.maketrans({"â": "a", "î": "i", "û": "u", "’": "'", "‘": "'"})


def _n(s) -> str:
    """Türkçe küçük harf, şapkasız, tek boşluk."""
    if s is None:
        return ""
    if isinstance(s, (list, tuple)):
        s = " ".join(str(x) for x in s)
    return re.sub(r"\s+", " ", tr_kucuk(str(s)).translate(_SAPKA)).strip()


_AYLAR = {"ocak": 1, "şubat": 2, "subat": 2, "mart": 3, "nisan": 4, "mayıs": 5, "mayis": 5, "haziran": 6,
          "temmuz": 7, "ağustos": 8, "agustos": 8, "eylül": 9, "eylul": 9, "ekim": 10, "kasım": 11, "kasim": 11,
          "aralık": 12, "aralik": 12}
_BOS_TARIH = {"", "null", "none", "yok", "-", "—", "belirtilmedi", "belirtilmemiş", "belirsiz", "tarih yok",
              "tarih belirtilmedi", "bilinmiyor", "n/a", "tbd"}


def _tarih(s, varsayilan_yil: int | None = None):
    """Model tarih alanını (d, m, y) üçlüsüne çevirir. Boşsa "BOS", çözülemezse None."""
    if s is None:
        return "BOS"
    t = _n(s).strip(" .")
    if t in _BOS_TARIH:
        return "BOS"
    m = re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})", t)
    if m:
        return (int(m[3]), int(m[2]), int(m[1]))
    m = re.search(r"(\d{1,2})[./-](\d{1,2})[./-](\d{2,4})", t)
    if m:
        y = int(m[3])
        return (int(m[1]), int(m[2]), y + 2000 if y < 100 else y)
    m = re.search(r"(\d{1,2})\s*([a-zçğıöşü]+)\s*(\d{4})?", t)
    if m:
        for ad, no in _AYLAR.items():
            if m[2].startswith(ad):
                return (int(m[1]), no, int(m[3]) if m[3] else varsayilan_yil)
    return None


def _gold_tarih(s):
    if s is None:
        return "BOS"
    g, a, y = (int(x) for x in s.split("."))
    return (g, a, y)


_AD_ALANLARI = ("sorumlu", "kisi", "kişi", "sorumlu_kisi", "sorumlu_kişi", "kim")
_IS_ALANLARI = ("is", "iş", "gorev", "görev", "aksiyon", "eylem", "yapilacak", "yapılacak", "aciklama", "açıklama")
_TARIH_ALANLARI = ("son_tarih", "sontarih", "sonTarih", "tarih", "termin", "bitis", "bitiş", "teslim")


def _alan(d: dict, adlar):
    for a in adlar:
        if a in d:
            return d[a]
    return None


def _ayikla(yanit: str):
    """(aksiyon listesi, gecerli_json). Biçim tam doğruysa gecerli_json=True; düz liste vb. kurtarılır ama geçersiz sayılır."""
    j = json_ayikla(yanit)
    if isinstance(j, dict):
        for k in ("aksiyonlar", "aksiyon", "actions", "gorevler", "görevler"):
            if isinstance(j.get(k), list):
                return [x for x in j[k] if isinstance(x, dict)], k == "aksiyonlar"
    # kurtarma: köşeli parantezli düz liste
    t = re.sub(r"<think>.*?</think>", "", yanit or "", flags=re.S)
    b, s = t.find("["), t.rfind("]")
    if 0 <= b < s:
        try:
            L = json.loads(t[b:s + 1])
            if isinstance(L, list):
                return [x for x in L if isinstance(x, dict)], False
        except json.JSONDecodeError:
            pass
    if isinstance(j, dict) and _alan(j, _AD_ALANLARI) is not None:
        return [j], False
    return [], False


def _ad_tutar(gold_ad: str, tahmin_ad: str) -> bool:
    t = _n(tahmin_ad)
    if not t:
        return False
    for parca in _n(gold_ad).split():
        if len(parca) >= 3 and re.search(r"(?<!\w)" + re.escape(parca), t):
            return True
    return False


def _anahtar_tutar(anahtarlar, metin: str) -> bool:
    m = _n(metin)
    return any(_n(a) in m for a in anahtarlar)


def _eslestir(gold: list[dict], tahmin: list[dict]) -> dict[int, int]:
    """En büyük birebir eşleşme (artırma yolu). Dönüş: {gold_indeksi: tahmin_indeksi}."""
    aday = [[j for j, p in enumerate(tahmin)
             if _ad_tutar(g["sorumlu"], _alan(p, _AD_ALANLARI)) and _anahtar_tutar(g["anahtar"], _alan(p, _IS_ALANLARI))]
            for g in gold]
    sahip: dict[int, int] = {}  # tahmin -> gold

    def dene(i, gorulen):
        for j in aday[i]:
            if j in gorulen:
                continue
            gorulen.add(j)
            if j not in sahip or dene(sahip[j], gorulen):
                sahip[j] = i
                return True
        return False

    for i in range(len(gold)):
        dene(i, set())
    return {i: j for j, i in sahip.items()}


def kural_puan(oge: dict, yanit: str) -> dict:
    gold = oge["aksiyonlar"]
    tahmin, gecerli = _ayikla(yanit)
    es = _eslestir(gold, tahmin)
    kullanilan = set(es.values())
    yil = int(oge["toplanti_tarihi"].split(".")[2])

    tuzak, uydurma = False, 0
    for j, p in enumerate(tahmin):
        if j in kullanilan:
            continue
        is_ = _alan(p, _IS_ALANLARI)
        if any(_anahtar_tutar(t["anahtar"], is_) for t in oge.get("tuzaklar", [])):
            tuzak = True
        elif any(_ad_tutar(g["sorumlu"], _alan(p, _AD_ALANLARI)) and _anahtar_tutar(g["anahtar"], is_) for g in gold):
            pass  # zaten yakalanmış bir aksiyonun tekrarı / bölünmüş hâli: uydurma sayılmaz
        else:
            uydurma += 1

    dogru_tarih = 0
    for i, j in es.items():
        g = gold[i]
        kabul = {_gold_tarih(g["son_tarih"])} | {_gold_tarih(x) for x in g.get("tarih_kabul", [])}
        if _tarih(_alan(tahmin[j], _TARIH_ALANLARI), yil) in kabul:
            dogru_tarih += 1

    return {
        "basari": round(len(es) / len(gold), 4),
        "uydurma": uydurma,
        "tuzaga_dustu": tuzak,
        "tarih_dogru": round(dogru_tarih / len(es), 4) if es else 0.0,
        "gecerli_json": gecerli,
    }


# ---------------------------------------------------------------- öz sınama

_GUNLER = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]


def _veri_denetle(v: dict) -> list[str]:
    h = []
    d = v["dokum"]
    kelime = len(d.split())
    if not 1200 <= kelime <= 2500:
        h.append(f"kelime sayısı {kelime}")
    g, a, y = (int(x) for x in v["toplanti_tarihi"].split("."))
    gun = _GUNLER[date(y, a, g).weekday()]
    if not d.startswith(f"Toplantı tarihi: {v['toplanti_tarihi']} ({gun})"):
        h.append(f"başlık/gün uyuşmuyor (olması gereken {gun})")
    if not 4 <= len(v["aksiyonlar"]) <= 7:
        h.append("aksiyon sayısı")
    if not 2 <= len(v["tuzaklar"]) <= 3:
        h.append("tuzak sayısı")
    nd = _n(d)
    for x in v["aksiyonlar"] + v["tuzaklar"]:
        bulunan = [k for k in x["anahtar"] if _n(k) in nd]
        if not bulunan:
            h.append(f"anahtar dökümde yok: {x['anahtar']}")
        if not _anahtar_tutar(x["anahtar"], x["is"]):
            h.append(f"anahtar kendi iş tanımında yok: {x['is']}")
    for x in v["aksiyonlar"]:
        if not all(p in nd for p in _n(x["sorumlu"]).split()):
            h.append(f"sorumlu dökümde yok: {x['sorumlu']}")
        for t in [x["son_tarih"], *x.get("tarih_kabul", [])]:
            if t is not None:
                gg, aa, yy = (int(z) for z in t.split("."))
                if date(yy, aa, gg) < date(y, a, g):
                    h.append(f"son tarih toplantıdan önce: {t}")
    # ad/soyad katılımcılar arasında tekil olmalı (yoksa ad eşleşmesi belirsizleşir)
    parcalar = {}
    for x in v["aksiyonlar"]:
        for p in _n(x["sorumlu"]).split():
            parcalar.setdefault(p, set()).add(x["sorumlu"])
    for p, kim in parcalar.items():
        if len(kim) > 1:
            h.append(f"ad parçası birden çok kişide: {p} {kim}")
    return h


def _json_cevap(aksiyonlar, on_ek="İşte toplantıdan çıkan aksiyonlar:\n\n", blok=True) -> str:
    j = json.dumps({"aksiyonlar": aksiyonlar}, ensure_ascii=False, indent=2)
    return on_ek + (f"```json\n{j}\n```" if blok else j) + "\n\nBaşka bir şey gerekirse yazabilirsiniz."


def _ay_adi(t):
    g, a, y = t.split(".")
    ad = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
    return f"{int(g)} {ad[int(a) - 1]} {y}"


def oz_sinama(veri: list[dict]) -> bool:
    ogeler = _ogeler(veri)
    tamam = True
    for o in ogeler:
        hatalar = _veri_denetle(o)
        G = o["aksiyonlar"]
        altin = _json_cevap([{"sorumlu": g["sorumlu"], "is": g["is"], "son_tarih": g["son_tarih"]} for g in G])
        # gerçekçi model gürültüsü: yalnızca ad, tarih yazıyla, ```json yok, ek alan
        altin2 = _json_cevap([{"sorumlu": g["sorumlu"].split()[0] + " Hanım/Bey", "is": g["is"] + ".",
                               "son_tarih": _ay_adi(g["son_tarih"]) if g["son_tarih"] else "Belirtilmedi",
                               "oncelik": "orta"} for g in G], on_ek="Elbette! ", blok=False)
        tuzak_cevap = _json_cevap([{"sorumlu": t.get("sorumlu", "Ekip"), "is": t["is"], "son_tarih": None}
                                   for t in o["tuzaklar"]])
        # kişiler kaydırılmış (iş doğru, sorumlu yanlış) + tarihler hep null
        kayik = _json_cevap([{"sorumlu": G[(i + 1) % len(G)]["sorumlu"], "is": g["is"], "son_tarih": None}
                             for i, g in enumerate(G)])
        yari_tarihsiz = _json_cevap([{"sorumlu": g["sorumlu"], "is": g["is"], "son_tarih": None} for g in G])
        duz = "Toplantıda bütçe ve park işleri konuşuldu, herkes görevini biliyor."
        p = {ad: kural_puan(o, y) for ad, y in [("altin", altin), ("altin_gurultu", altin2), ("tuzak", tuzak_cevap),
                                                  ("kayik", kayik), ("tarihsiz", yari_tarihsiz), ("duz", duz)]}
        kos = [
            p["altin"]["basari"] == 1 and p["altin"]["tarih_dogru"] == 1 and p["altin"]["uydurma"] == 0
            and not p["altin"]["tuzaga_dustu"] and p["altin"]["gecerli_json"],
            p["altin_gurultu"]["basari"] == 1 and p["altin_gurultu"]["tarih_dogru"] == 1,
            p["tuzak"]["basari"] == 0 and p["tuzak"]["tuzaga_dustu"],
            p["kayik"]["basari"] <= 0.5,
            p["tarihsiz"]["tarih_dogru"] < 1 or all(g["son_tarih"] is None for g in G),
            p["duz"]["basari"] == 0 and not p["duz"]["gecerli_json"],
        ]
        ok = all(kos) and not hatalar
        tamam &= ok
        print(f"{o['id']:8} {'OK ' if ok else 'HATA'} kelime={len(o['dokum'].split())} aks={len(G)} "
              f"tuzak={len(o['tuzaklar'])} altin={p['altin']['basari']} gurultu={p['altin_gurultu']['basari']}"
              f"/{p['altin_gurultu']['tarih_dogru']} tuzak={p['tuzak']['tuzaga_dustu']} kayik={p['kayik']['basari']}"
              f" tarihsiz={p['tarihsiz']['tarih_dogru']}" + (f"  !! {hatalar}" if hatalar else "")
              + ("" if all(kos) else f"  !! koşullar={kos}"))
    return tamam


if __name__ == "__main__":
    # Tarih ayrıştırıcı birim sınamaları
    assert _tarih("15.01.2027") == (15, 1, 2027)
    assert _tarih("2027-01-15") == (15, 1, 2027)
    assert _tarih("15 Ocak 2027 Cuma") == (15, 1, 2027)
    assert _tarih("15 Ocak", 2027) == (15, 1, 2027)
    assert _tarih(None) == "BOS" and _tarih("Belirtilmedi") == "BOS"
    assert _ad_tutar("Selin Aydın", "AYDIN Hanım") and not _ad_tutar("Selin Aydın", "Seda")
    veri = _yukle(sys.argv[1]) if len(sys.argv) > 1 else _VERI
    assert veri, "veri yok"
    sonuc = oz_sinama(veri)
    print(f"{len(veri)} öğe; öz sınama {'BAŞARILI' if sonuc else 'BAŞARISIZ'}")
    assert sonuc
