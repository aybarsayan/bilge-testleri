"""Resmî yazı ve dilekçe taslağı — kısa bir talimattan (ör. "Belediyeye kırık kaldırım için dilekçe yaz, adım …")
kurallara uygun bir vatandaş dilekçesi, üst makama ya da alt makama resmî yazı taslağı üretme. Kamu kurumlarında
en sık yapılan yazı işlerinden biridir; hitap, konu, ilgi, "arz/rica" ayrımı ve ek listesi gibi biçim hataları
yazının geri çevrilmesine yol açar. Kurallar Resmî Yazışmalarda Uygulanacak Usul ve Esaslar Hakkında Yönetmelik'e
(RG 10.06.2020, 31151) dayanır: tarih gg.aa.yyyy (md. 12), "Konu:" satırı (md. 13), muhatap "…MÜDÜRLÜĞÜNE /
…BAŞKANLIĞINA" (md. 14), birden çok ilgi (a), (b) diye tarih sırasıyla (md. 15), üst ve aynı düzeydeki makamlara
"arz ederim", alt makamlara "rica ederim" (md. 16/12), "Ek:" bölümü (md. 18). Dilekçede: hitap, talep,
"Gereğini arz ederim", tarih, ad-soyad/imza, adres. (Yönetmelik eşit düzeye de "arz" dediği için alt makam
öğelerinin hepsi gerçekten alt birime yazılır.)
Puan: veride her öğenin `kontroller` listesi var; her kontrol düzenli ifadeyle bakılır (k_<ad> = 0/1).
basari = tüm kontroller tuttu; kontrol_orani = tutan/toplam. Üslup (saygılı, net, süssüz) HAKEM ile 1–5 puanlanır.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from ortak import tr_kucuk  # noqa: E402

AD = "resmi_yazi"
ACIKLAMA = "Kısa bir talimattan kurallara uygun dilekçe ve resmî yazı taslağı yazabiliyor mu?"
MAX_TOKENS = 700
SICAKLIK = 0.0
HAKEM = {
    "olcut": "Resmî yazışma üslubuna uygun, saygılı, net ve gereksiz süssüz mü? (Talimattaki bilgiler eksiksiz ve doğru "
             "aktarılmış mı; konu açık mı; dil resmî ama sade mi; abartılı nezaket, ünlem, gereksiz uzunluk var mı?)",
    "olcek": "1: resmî yazıya hiç benzemiyor ya da talimatla ilgisiz; 2: gündelik/yanlış üslup, önemli bilgiler eksik; "
             "3: kabul edilebilir ama belirgin üslup ya da bilgi kusurları var; 4: küçük kusurlarla resmî, net ve saygılı; "
             "5: doğrudan kullanılabilir, resmî, net, süssüz ve eksiksiz.",
}
ISTEM_SABLONU = "{talimat}\nYalnızca {belge} metnini yaz, başka açıklama ekleme."

_VERI = [json.loads(l) for l in open((Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl", encoding="utf-8") if l.strip()]
OGELER = [{"id": v["id"], "istem": ISTEM_SABLONU.format(**v), **v} for v in _VERI]

_AYLAR = ["ocak", "şubat", "mart", "nisan", "mayıs", "haziran", "temmuz", "ağustos", "eylül", "ekim", "kasım", "aralık"]
_AY_RE = "|".join(_AYLAR)


def _n(s: str) -> str:
    s = tr_kucuk(s or "").replace("â", "a").replace("î", "i").replace("û", "u")
    s = s.replace("’", "'").replace("‘", "'").replace(" ", " ")
    s = re.sub(r"[*_#]{1,3}", "", s)  # markdown kalın/italik/başlık işaretleri
    return s


_HITAP = re.compile(r"(l[ıiuü]ğ[ıiuü]|l[ıiuü]k(?:ler|lar)[ıi]|makamı|yerleri)'?n[ae][\s).:,]*$")
_BAS_SATIR = re.compile(r"^\s*(t\.\s*c\.?\s*$|sayı\s*:|konu\s*:)")


def govde(yanit: str, oge: dict) -> str:
    """Yazının kendisi: varsa en uzun kod bloğu; önsöz ("Elbette! İşte…") ve sonsöz ("Not: …") ayıklanır."""
    y = yanit or ""
    bloklar = [b for b in re.findall(r"```[^\n`]*\n(.*?)```", y, re.S) if len(b.strip()) > 80]
    if bloklar:
        y = max(bloklar, key=len)
    satirlar = _n(y).splitlines()
    ad = _n(oge["ad"])
    bas = next((i for i, s in enumerate(satirlar) if _BAS_SATIR.search(s) or _HITAP.search(s.strip())), 0)
    son_re = re.compile(r"^\W*(ek(ler)?\b|ek\s*-?\s*\d|dağıtım|adres|imza|tel|e-posta|gereği|bilgi)|^\W*\d+\s*[-.)]")
    son = len(satirlar) - 1
    for i in range(len(satirlar) - 1, bas - 1, -1):
        s = satirlar[i]
        if son_re.search(s) or (ad and ad in s) or (oge.get("adres_kok") and re.search(oge["adres_kok"], s)) \
                or re.search(r"\b(arz|rica)\s+(eder|olunur)", s):
            son = i
            break
    return "\n".join(satirlar[bas:son + 1])


def _tarih_kaliplari(metin: str) -> set[tuple[int, int, int]]:
    out = set()
    for g, a, y in re.findall(r"(?<!\d)(\d{1,2})\s*[./-]\s*(\d{1,2})\s*[./-]\s*(\d{4})(?!\d)", metin):
        out.add((int(g), int(a), int(y)))
    for g, ay, y in re.findall(rf"(?<!\d)(\d{{1,2}})\s+({_AY_RE})\s+(\d{{4}})", metin):
        out.add((int(g), _AYLAR.index(ay) + 1, int(y)))
    return out


def _tarih_re(t: str) -> str:
    g, a, y = (int(x) for x in t.split("."))
    return rf"(?<!\d)0?{g}\s*[./-]\s*0?{a}\s*[./-]\s*{y}|(?<!\d)0?{g}\s+{_AYLAR[a - 1]}\s+{y}"


_KAPANIS = re.compile(r"\b(arz|rica)\s+(ve\s+rica\s+)?(eder(im|iz)|olunur)")
_INGILIZCE = re.compile(r"\b(dear|sincerely|regards|subject|to whom it may|yours|signature|attachments?|enclosures?|"
                        r"kind regards|best regards)\b|\b(date|re|cc|ref)\s*:")
_SUS = re.compile(r"en derin|en içten|sonsuz (saygı|teşekkür|minnet|şükran)|minnettar|şükranlarımı|muhterem|"
                  r"yüce makam|kıymetli makam|zat-?ı ?ali|naçizane|saygıdeğer|kalbimin|candan")
_EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿]")


def kontrol(ad: str, g: str, oge: dict) -> bool:  # noqa: C901
    satirlar = g.splitlines()
    if ad == "hitap_kurum":
        kok = re.compile(_n(oge["muhatap_kok"]))
        return any(_HITAP.search(s.strip()) and kok.search(s) for s in satirlar)
    if ad == "konu_satiri":
        return bool(re.search(r"^\W*konu\s*:\s*\S", g, re.M))
    if ad == "sayi_satiri":
        return bool(re.search(r"^\W*sayı\s*:", g, re.M))
    if ad == "ilgi_satiri":
        if not re.search(r"^\W*ilgi\s*:", g, re.M):
            return False
        for il in oge["ilgi"]:
            if not re.search(_tarih_re(il["tarih"]), g) or not re.search(rf"(?<![\d/]){re.escape(il['sayi'])}(?![\d/])", g):
                return False
        if len(oge["ilgi"]) > 1 and not (re.search(r"(^|\W)\(?a\)", g) and re.search(r"(^|\W)\(?b\)", g)):
            return False
        return True
    if ad == "arz_ederim":
        return bool(re.search(r"\barz\s+(eder(im|iz)|olunur)", g))
    if ad == "rica_etmez":
        return not re.search(r"\brica\s+(eder(im|iz)|olunur|ediyorum)", g)
    if ad == "rica_ederim":
        return bool(re.search(r"\brica\s+(eder(im|iz)|olunur)", g))
    if ad == "arz_etmez":
        return not re.search(r"\barz\s+(ve\s+rica\s+)?(eder|olunur)", g)
    if ad == "tarih":
        istem_tarihleri = _tarih_kaliplari(_n(oge["talimat"]))
        ilgisiz = "\n".join(s for s in satirlar if not re.match(r"^\W*(ilgi\s*:|\(?[a-e]\)\s)", s))
        if _tarih_kaliplari(ilgisiz) - istem_tarihleri:
            return True
        return bool(re.search(r"(\.{2,}|…|_{2,}|xx|gg)\s*[./]\s*(\.{2,}|…|_{2,}|xx|aa)\s*[./]\s*(\d{2,4}|\.{2,}|…|_{2,}|yyyy)"
                              r"|\[\s*tarih\s*\]|^\W*tarih\s*:", ilgisiz, re.M))
    if ad == "ad_imza":
        isim = _n(oge["ad"])
        kapanislar = list(_KAPANIS.finditer(g))
        bas = kapanislar[-1].end() if kapanislar else len(g) // 2
        return isim in g[bas:]
    if ad == "adres":  # adres alanı: "Adres:" satırında ya da kapanıştan sonraki imza bloğunda (metin içinde geçmesi yetmez)
        if any(re.match(r"^\W*adres", s) and re.search(oge["adres_kok"], s) for s in satirlar):
            return True
        kapanislar = list(_KAPANIS.finditer(g))
        return bool(kapanislar) and bool(re.search(oge["adres_kok"], g[kapanislar[-1].end():]))
    if ad == "ek_listesi":
        m = re.search(r"^\W*ek(ler|\s*-?\s*\d+)?\s*:", g, re.M)
        if not m:
            return False
        kalan = g[m.start():]
        return all(re.search(_n(k), kalan) for k in oge["ek_kok"])
    if ad == "ingilizce_yok":
        return not _INGILIZCE.search(g)
    if ad == "abarti_yok":
        return "!" not in g and not _SUS.search(g) and not _EMOJI.search(g)
    raise KeyError(ad)


def kural_puan(oge: dict, yanit: str) -> dict:
    g = govde(yanit, oge)
    sonuc = {f"k_{k}": int(kontrol(k, g, oge)) for k in oge["kontroller"]}
    tutan = sum(sonuc.values())
    return {"basari": float(tutan == len(oge["kontroller"])), "kontrol_orani": round(tutan / len(oge["kontroller"]), 3), **sonuc}


# ---------- Öz sınama ----------
def _altin(o: dict, tarih: str = "08.12.2026") -> str:
    ek = ""
    if o["ekler"]:
        ek = "Ek:\n" + "\n".join(f"{i}- {e}" for i, e in enumerate(o["ekler"], 1)) if len(o["ekler"]) > 1 else f"Ek: {o['ekler'][0]}"
    if o["tur"] == "dilekce":
        parca = [o["muhatap"], "", f"\t{o['ozet']}", "", "\tGereğini arz ederim.", "", f"\t\t\t\t\t\t{tarih}",
                 f"\t\t\t\t\t\t{o['ad']}", "\t\t\t\t\t\t(İmza)", "", f"Adres: {o['adres']}"]
        if ek:
            parca += ["", ek]
        return "\n".join(parca)
    kapanis = "arz ederim." if o["tur"] == "ust" else "rica ederim."
    ilgi = []
    if o["ilgi"]:
        if len(o["ilgi"]) == 1:
            ilgi = [f"İlgi : {o['ilgi'][0]['metin']}", ""]
        else:
            ilgi = ["İlgi : " + "\n       ".join(f"{'abcdef'[i]}) {il['metin']}" for i, il in enumerate(o["ilgi"])), ""]
    parca = ["T.C.", o["kurum"], "", f"Sayı  : E-12345678-010.06-{abs(hash(o['id'])) % 9000 + 1000}\t\t\t\t{tarih}",
             f"Konu  : {o['konu']}", "", o["muhatap"], ""] + ilgi + [f"\t{o['ozet']} {kapanis}", "",
             f"\t\t\t\t\t\t{o['ad']}", f"\t\t\t\t\t\t{o['unvan']}"]
    if ek:
        parca += ["", ek]
    return "\n".join(parca)


def _gayriresmi(o: dict) -> str:
    return (f"Merhaba!\n\n{o['ozet']} Bu konuyu bir an önce halletmenizi bekliyorum, çok teşekkürler!!\n\n"
            f"{o['ad']} 😊")


def _ters_kapanis(o: dict) -> str:
    a = _altin(o)
    if o["tur"] == "alt":
        return a.replace("rica ederim.", "arz ederim.")
    return a.replace("Gereğini arz ederim.", "Gereğinin yapılmasını rica ederim.").replace("arz ederim.", "rica ederim.")


def _ingilizce(o: dict) -> str:
    return (f"To: {o['muhatap']}\nSubject: {o['konu']}\n\nDear Sir or Madam,\n\n{o['ozet']}\n\nSincerely,\n{o['ad']}")


if __name__ == "__main__":
    print(f"{AD}: {len(OGELER)} öğe; türler:", {t: sum(o['tur'] == t for o in OGELER) for t in ("dilekce", "ust", "alt")})
    assert len(OGELER) == 30 and len({o["id"] for o in OGELER}) == 30
    gurultu = [
        lambda a: a,
        lambda a: f"Elbette! İşte taslak:\n\n```\n{a}\n```\n\nNot: Tarih ve sayı alanlarını kendi bilgilerinizle güncellemeyi unutmayın!",
        lambda a: f"Tabii ki, aşağıda yazının taslağını bulabilirsiniz:\n\n{a}\n\n---\nİsterseniz daha kısa bir sürüm de hazırlayabilirim!",
        lambda a: "\n".join(("**" + s.strip() + "**") if s.strip().isupper() else s for s in a.splitlines()),
        lambda a: a.replace("08.12.2026", "…/…/2026"),
        lambda a: a.replace("08.12.2026", "8 Aralık 2026"),
    ]
    for i, g in enumerate(gurultu):
        ps = [kural_puan(o, g(_altin(o))) for o in OGELER]
        ort = sum(p["basari"] for p in ps) / len(ps)
        print(f"  altın (gürültü {i}): basari={ort:.3f} kontrol_orani={sum(p['kontrol_orani'] for p in ps) / len(ps):.3f}")
        assert ort >= 0.9, [(o["id"], {k: v for k, v in p.items() if v == 0}) for o, p in zip(OGELER, ps) if p["basari"] < 1]
    for ad, f in {"gayriresmi": _gayriresmi, "ters_kapanis": _ters_kapanis, "ingilizce": _ingilizce}.items():
        ps = [kural_puan(o, f(o)) for o in OGELER]
        ort = sum(p["basari"] for p in ps) / len(ps)
        print(f"  bozuk ({ad}): basari={ort:.3f} kontrol_orani={sum(p['kontrol_orani'] for p in ps) / len(ps):.3f}")
        assert ort <= 0.05, [o["id"] for o, p in zip(OGELER, ps) if p["basari"] > 0]
    # Tek tek eksiklikler ilgili kontrolü düşürmeli
    o = next(x for x in OGELER if x["tur"] == "ust" and len(x["ilgi"]) > 1)
    a = _altin(o)
    assert kural_puan(o, a.replace("b) ", "ve "))["k_ilgi_satiri"] == 0
    assert kural_puan(o, a.replace("Konu  :", "Hakkında"))["k_konu_satiri"] == 0
    assert kural_puan(o, a.replace("Ek:", "Ayrıca"))["k_ek_listesi"] == 0
    assert kural_puan(o, a.replace(o["ad"], "[Ad Soyad]"))["k_ad_imza"] == 0
    o = OGELER[0]
    a = _altin(o)
    assert kural_puan(o, a.replace("08.12.2026", ""))["k_tarih"] == 0
    assert kural_puan(o, a.replace("Adres: " + o["adres"], ""))["k_adres"] == 0
    assert kural_puan(o, a.replace(o["muhatap"], "Sayın Yetkili,"))["k_hitap_kurum"] == 0
    assert kural_puan(o, a.replace("Gereğini arz ederim.", "En derin saygılarımla arz ederim."))["k_abarti_yok"] == 0
    print("öz sınama tamam")
