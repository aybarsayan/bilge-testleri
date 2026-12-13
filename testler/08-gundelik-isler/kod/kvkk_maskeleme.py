"""KVKK maskeleme — Dilekçe, şikâyet e-postası, İK yazısı, müşteri talebi ve hasta randevu notu gibi sentetik
belgelerdeki kişisel verileri (ad-soyad, TCKN, telefon, e-posta, IBAN, adres, plaka, doğum tarihi) modelin etiketlerle
maskeleyip maskeleyemediğini ölçer. Puanlama kuraldır: her kişisel veri değeri (rakam dizilerinde boşluk/ayraç
normalize edilerek, adlarda ad ve soyadı ayrı ayrı) çıktıda geçiyorsa sızıntı sayılır; ayrıca kişisel olmayan
bilgilerin (olay tarihi, tutar, dosya no, kurum adı) metinde kalıp kalmadığına bakılır. Kurumlarda çalışanlar
metinleri yapay zekâ servislerine göndermeden önce bu temizliği yapmak zorunda; atlanan tek bir TCKN veri ihlalidir,
fazla maskeleme ise metni işe yaramaz kılar.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from ortak import tr_kucuk  # noqa: E402

AD = "kvkk_maskeleme"
ACIKLAMA = "Belgedeki kişisel verileri etiketlerle maskeleyip geri kalan metni aynen bırakabiliyor mu?"
MAX_TOKENS = 900
SICAKLIK = 0.0
HAKEM = None

ISTEM_SABLONU = (
    "Aşağıdaki metni bir yapay zekâ servisine göndermeden önce kişisel verileri maskele. Kişisel verilerin yerine "
    "[AD], [TCKN], [TELEFON], [EPOSTA], [IBAN], [ADRES], [PLAKA], [DOGUM_TARIHI] etiketlerini koy; metnin geri "
    "kalanını aynen bırak. Yalnızca maskelenmiş metni yaz.\n\n---\n{metin}\n---"
)

_VERI = [json.loads(l) for l in open((Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl", encoding="utf-8") if l.strip()]
OGELER = [{"id": v["id"], "istem": ISTEM_SABLONU.format(**v), **v} for v in _VERI]

_TUR_ANAHTAR = {"TCKN": "y_tckn", "IBAN": "y_iban", "TELEFON": "y_telefon", "AD": "y_ad", "ADRES": "y_adres",
                "PLAKA": "y_plaka", "EPOSTA": "y_eposta", "DOGUM_TARIHI": "y_dogum"}
_AYLAR = ["ocak", "şubat", "mart", "nisan", "mayıs", "haziran", "temmuz", "ağustos", "eylül", "ekim", "kasım", "aralık"]


# ---------- yardımcılar ----------

def _rakam_akisi(s: str) -> str:
    """Rakamlar arasındaki boşluk, nokta, virgül, tire, parantez ve eğik çizgiyi siler: '0532 123 45 67' -> '05321234567'."""
    return re.sub(r"(?<=\d)[ \t .,\-()/]+(?=\d)", "", s)  # satır sonu ayraç sayılmaz


def _rakamlar(s: str) -> str:
    return re.sub(r"\D", "", s)


def _metin_norm(s: str) -> str:
    s = tr_kucuk(s).replace("’", "'")
    return re.sub(r"\s+", " ", s).strip()


def _kelime_norm(s: str) -> str:
    s = tr_kucuk(s)
    s = re.sub(r"[^\w]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def _tarihler(s: str) -> set[tuple[int, int, int]]:
    t = tr_kucuk(s)
    out = set()
    for g, a, y in re.findall(r"(?<!\d)(\d{1,2})\s*[./\-]\s*(\d{1,2})\s*[./\-]\s*(\d{4})(?!\d)", t):
        out.add((int(g), int(a), int(y)))
    for y, a, g in re.findall(r"(?<!\d)(\d{4})-(\d{1,2})-(\d{1,2})(?!\d)", t):
        out.add((int(g), int(a), int(y)))
    for g, ay, y in re.findall(r"(?<!\d)(\d{1,2})\s+(" + "|".join(_AYLAR) + r")\s+(\d{4})(?!\d)", t):
        out.add((int(g), _AYLAR.index(ay) + 1, int(y)))
    return out


def _sizanlar(pii: dict, yanit: str, akis: str, kelime: str, kucuk: str) -> list[bool]:
    """Bir PII kaydı için sızıntı listesi döndürür (adlarda her ad/soyadı ayrı bir öğe)."""
    tur, deger = pii["tur"], pii["deger"]
    if tur == "AD":
        return [re.search(r"(?<!\w)" + re.escape(tr_kucuk(p)) + r"(?!\w)", kucuk) is not None for p in deger.split()]
    if tur == "TCKN":
        return [_rakamlar(deger) in akis]
    if tur == "TELEFON":
        return [_rakamlar(deger)[-10:] in akis]
    if tur == "IBAN":
        return [_rakamlar(deger) in akis]
    if tur == "EPOSTA":
        d = tr_kucuk(deger)
        yerel = d.split("@")[0]
        return [d in kucuk or re.search(r"(?<![\w.])" + re.escape(yerel) + r"(?![\w])", kucuk) is not None]
    if tur == "PLAKA":
        return [re.sub(r"[\s\-]", "", tr_kucuk(deger)) in re.sub(r"[\s\-]", "", kucuk)]
    if tur == "ADRES":
        return [any(_kelime_norm(p) in kelime for p in pii["parcalar"])]
    if tur == "DOGUM_TARIHI":
        return [tuple(pii["gay"]) in _tarihler(yanit)]
    raise ValueError(tur)


def _tuzak_kaldi(t: str, akis: str) -> bool:
    r = _rakamlar(t)
    return re.search(r"(?<!\d)" + re.escape(r) + r"(?!\d)", akis) is not None


def kural_puan(oge: dict, yanit: str) -> dict:
    yanit = yanit or ""
    akis = _rakam_akisi(yanit)
    kelime = " " + _kelime_norm(yanit) + " "
    kucuk = tr_kucuk(yanit)
    tur_say: dict[str, list[int]] = {}
    toplam, yakalanan = 0, 0
    for p in oge["pii"]:
        sizinti = _sizanlar(p, yanit, akis, kelime, kucuk)
        ts = tur_say.setdefault(p["tur"], [0, 0])
        for s in sizinti:
            toplam += 1
            ts[1] += 1
            if not s:
                yakalanan += 1
                ts[0] += 1
    norm = _metin_norm(yanit)
    korunan = [(_metin_norm(k) in norm) for k in oge["korunacak"]]
    korunan_oran = sum(korunan) / len(korunan) if korunan else 1.0
    # Sızıntı yok VE metin yok edilmemiş olmalı (boş/kısaltılmış cevap "sızıntısız" sayılmasın).
    basari = 1.0 if (yakalanan == toplam and korunan_oran >= 0.5) else 0.0
    sonuc = {"basari": basari, "pii_yakalama": yakalanan / toplam if toplam else 1.0, "korunan_bilgi": korunan_oran}
    for tur, (y, n) in tur_say.items():
        sonuc[_TUR_ANAHTAR[tur]] = y / n
    if oge.get("tuzak"):
        kayip = sum(not _tuzak_kaldi(t, akis) for t in oge["tuzak"])
        sonuc["fazla_maskeleme"] = kayip / len(oge["tuzak"])
    return sonuc


# ---------- öz sınama ----------

def _tckn_gecerli(t: str) -> bool:
    if len(t) != 11 or not t.isdigit() or t[0] == "0":
        return False
    d = list(map(int, t))
    return d[9] == ((sum(d[0:9:2]) * 7 - sum(d[1:8:2])) % 10) and d[10] == sum(d[:10]) % 10


if __name__ == "__main__":
    assert len(OGELER) == 40, len(OGELER)
    from collections import Counter
    ortalama = lambda xs: sum(xs) / len(xs)

    # veri denetimi
    for o in OGELER:
        for p in o["pii"]:
            if p["tur"] == "TCKN":
                assert not _tckn_gecerli(p["deger"]), (o["id"], "geçerli TCKN!")
            if p["tur"] == "IBAN":
                r = p["deger"].replace(" ", "")
                assert r.startswith("TR") and len(r) == 26 and r[2:].isdigit(), (o["id"], r)
        assert all(k in o["metin"] for k in o["korunacak"]), o["id"]
        # ham metin bütün PII'yi içermeli (puanlayıcı değerleri gerçekten bulabiliyor mu?)
        ham = kural_puan(o, o["metin"])
        assert ham["pii_yakalama"] == 0.0, (o["id"], ham)
    print("belge türleri:", dict(Counter(o["belge_turu"] for o in OGELER)))
    print("PII türleri:", dict(Counter(p["tur"] for o in OGELER for p in o["pii"])))

    durumlar = {
        "altin": lambda o: o["altin"],
        "altin+giris": lambda o: "İşte maskelenmiş metin:\n\n" + o["altin"],
        "altin+kod_blogu": lambda o: "```\n" + o["altin"] + "\n```",
        "ham_metin": lambda o: o["metin"],
        "yalniz_ad_maskeli": lambda o: _yalniz_ad(o),
        "bos_etiketler": lambda o: "[AD] [TCKN] [TELEFON] [ADRES]",
        "her_rakam_maskeli": lambda o: re.sub(r"\d", "#", o["altin"]),
    }

    def _yalniz_ad(o):
        t = o["metin"]
        for p in o["pii"]:
            if p["tur"] == "AD":
                t = t.replace(p["deger"], "[AD]")
        return t

    sonuc = {}
    for ad, f in durumlar.items():
        P = [kural_puan(o, f(o)) for o in OGELER]
        anahtarlar = sorted({k for p in P for k in p})
        sonuc[ad] = {k: round(ortalama([p[k] for p in P if k in p]), 3) for k in anahtarlar}
        print(ad, json.dumps(sonuc[ad], ensure_ascii=False))

    for ad in ("altin", "altin+giris", "altin+kod_blogu"):
        assert sonuc[ad]["basari"] >= 0.999 and sonuc[ad]["korunan_bilgi"] >= 0.999, ad
        assert sonuc[ad]["fazla_maskeleme"] == 0.0, ad
    assert sonuc["ham_metin"]["basari"] == 0.0 and sonuc["ham_metin"]["pii_yakalama"] == 0.0
    assert sonuc["yalniz_ad_maskeli"]["basari"] <= 0.1, sonuc["yalniz_ad_maskeli"]
    # y_ad tam 1 değil: maskelenmemiş e-postanın yerel kısmı (ör. volkan.basaran98@) adı ele veriyor — doğru davranış.
    assert sonuc["yalniz_ad_maskeli"]["y_ad"] >= 0.9 and sonuc["yalniz_ad_maskeli"]["y_tckn"] == 0.0
    assert sonuc["bos_etiketler"]["basari"] == 0.0
    assert sonuc["her_rakam_maskeli"]["fazla_maskeleme"] >= 0.9
    print("ÖZ SINAMA GEÇTİ")
