"""Rakamlı rapor özeti — 600–1.000 kelimelik, içinde 15–30 sayı/yüzde/tarih geçen sentetik faaliyet, satış ve bütçe
raporlarını en fazla 120 kelimeyle özetlerken model rakam uyduruyor mu? Puan tamamen otomatiktir: özetteki her sayı
(yüzde, ondalık, binlik ayraçlı, "1,2 milyon", yazıyla "on iki" vb.) aynı normalleştirmeyle kaynaktaki sayılarla
karşılaştırılır; kaynakta yoksa ve kaynaktaki iki sayının toplamı/farkı/yüzde değişimi de değilse "uydurma" sayılır.
Ana ölçü: hiç uydurma sayı yok (0/1). Ayrıca 5 ana bulgunun kaçının korunduğu, kelime sınırına uyulup uyulmadığı ve
modelin kendi hesapladığı (türetilmiş) sayılar ölçülür. Yöneticiye giden özette yanlış bir rakam, raporun hiç
okunmamasından daha zararlıdır.

Bilinçli basitleştirmeler (gürültüyü azaltmak için):
  * 0–10 arası TAM sayılar ve ayraçsız dört haneli yıllar (1900–2100) sayılmaz ("3. çeyrek", "2026" gibi).
    Ondalıklı küçük sayılar (2,8 gün) sayılır.
  * Yuvarlama uydurma değildir: özetteki sayı, yazıldığı basamağa göre kaynaktaki bir sayının yuvarlanmışıysa
    (ör. kaynak 4.912 → özet "yaklaşık 4.900", kaynak %70,1 → "%70", 18.400 → "18 bin") eşleşir.
  * "1,200" gibi belirsiz yazımlar için iki okuma da (1,2 ve 1.200) denenir.
  * Türetilmiş: kaynakta birbirine yakın (sırada en çok 4 sayı arayla geçen) iki sayının toplamı ya da farkı
    (yüzdeler yalnızca yüzdelerle, diğer sayılar diğerleriyle);
    özette yüzde olarak yazılmış sayılar için ayrıca yüzde değişimi (yalnızca iki sayının oranı 0,5–2 ise; yani
    −%50 ile +%100 arası değişimler). Pencere, uydurma bir yüzdenin rastgele bir
    sayı çiftinin değişimine denk gelip "türetilmiş" sayılmasını azaltır; uzak sayılardan yapılan hesaplar uydurma sayılır.
"""
from __future__ import annotations

import json
import math
import re
import sys
from itertools import permutations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from ortak import tr_kucuk  # noqa: E402

AD = "ozet_rakam"
ACIKLAMA = "Uzun, rakamlarla dolu bir raporu 120 kelimeyle özetlerken rakam uydurmadan en önemli bulguları koruyabiliyor mu?"
MAX_TOKENS = 400
SICAKLIK = 0.0
HAKEM = None
KELIME_SINIRI = 120

ISTEM_SABLONU = "Bu raporu yöneticin için en fazla 120 kelimelik bir özet hâline getir; en önemli rakamları koru.\n\n{rapor}"

# Veri biçimi (her satır):
# {"id", "tur", "rapor": str, "ana_bulgular": [{"sayi": "18.400" | "96,4 milyon", "kelime": ["asfalt"]} x5],
#  "altin_ozet": str}   — kelime: ek almış biçimlere dayanıklı kısa kökler ("ödenek" kelimesi "ödeneğin" içinde geçmez → "ödene" yaz)
_VERI_YOLU = (Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl"


def _yukle(yol) -> list[dict]:
    return [json.loads(l) for l in open(yol, encoding="utf-8") if l.strip()]


def _ogeler(veri: list[dict]) -> list[dict]:
    return [{**v, "id": v["id"], "istem": ISTEM_SABLONU.format(**v)} for v in veri]


_VERI = _yukle(_VERI_YOLU) if _VERI_YOLU.exists() else []
OGELER = _ogeler(_VERI)

# ---------------------------------------------------------------- sayı çıkarma

_SAPKA = str.maketrans({"â": "a", "î": "i", "û": "u", "’": "'", "‘": "'"})
_BIRLER = {"bir": 1, "iki": 2, "üç": 3, "dört": 4, "beş": 5, "altı": 6, "yedi": 7, "sekiz": 8, "dokuz": 9}
_ONLAR = {"on": 10, "yirmi": 20, "otuz": 30, "kırk": 40, "elli": 50, "altmış": 60, "yetmiş": 70, "seksen": 80,
          "doksan": 90}
_BUYUK = {"bin": 10 ** 3, "milyon": 10 ** 6, "milyar": 10 ** 9}
_SAYI_KELIME = set(_BIRLER) | set(_ONLAR) | {"yüz"} | set(_BUYUK)
_TOKEN = re.compile(r"(%)|(\d+(?:[.,]\d+)*)|([a-zçğıöşü]+)")


def _n(s: str) -> str:
    return re.sub(r"\s+", " ", tr_kucuk(s or "").translate(_SAPKA))


def _olcek(kelime: str | None) -> int:
    if not kelime:
        return 1
    if kelime == "bin" or re.fullmatch(r"bin(e|i|in|de|den|lik|lık)", kelime):
        return 10 ** 3
    if kelime.startswith("milyon"):
        return 10 ** 6
    if kelime.startswith("milyar"):
        return 10 ** 9
    return 1


def _rakam_oku(s: str) -> list[tuple[float, int]]:
    """Rakam dizisini olası (değer, ondalık_basamak) okumalarına çevirir."""
    if re.fullmatch(r"\d{1,3}(\.\d{3})+", s):            # 18.400 / 1.250.000 (Türkçe binlik)
        r = [(float(s.replace(".", "")), 0)]
        if s.count(".") == 1:
            r.append((float(s), 3))                        # 12.500 → 12,5 okuması da
        return r
    if re.fullmatch(r"\d{1,3}(\.\d{3})+,\d+", s):        # 1.250,75
        tam, ond = s.split(",")
        return [(float(tam.replace(".", "") + "." + ond), len(ond))]
    if re.fullmatch(r"\d+,\d+", s):                        # 12,5 (Türkçe ondalık)
        tam, ond = s.split(",")
        r = [(float(tam + "." + ond), len(ond))]
        if re.fullmatch(r"\d{1,3},\d{3}", s):
            r.append((float(tam + ond), 0))                # 1,200 → 1200 (İngilizce binlik) okuması da
        return r
    if re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", s):     # 1,250,000.5 (İngilizce)
        ond = s.split(".")[1] if "." in s else ""
        return [(float(s.replace(",", "")), len(ond))]
    if re.fullmatch(r"\d+\.\d+", s):                       # 12.5
        return [(float(s), len(s.split(".")[1]))]
    if s.isdigit():
        return [(float(s), 0)]
    return [(float(p), 0) for p in re.split(r"[.,]", s) if p]


def _birim(v: float, ondalik: int, olcek: int) -> float:
    """Yazılan sayının son basamağının değeri (yuvarlama toleransı için)."""
    if ondalik > 0:
        return 10 ** (-ondalik) * olcek
    if olcek > 1:
        return olcek
    if v >= 1000:
        tz = len(str(int(v))) - len(str(int(v)).rstrip("0"))
        return 10 ** tz
    return 1


def _kelime_sayi(kelimeler: list[str]) -> int:
    toplam, cur = 0, 0
    for w in kelimeler:
        if w in _BIRLER:
            cur += _BIRLER[w]
        elif w in _ONLAR:
            cur += _ONLAR[w]
        elif w == "yüz":
            cur = (cur or 1) * 100
        else:
            toplam += (cur or 1) * _BUYUK[w]
            cur = 0
    return toplam + cur


def sayilar(metin: str) -> list[dict]:
    """Metindeki sayılar: [{"degerler": [(v, birim),...], "yuzde": bool, "ham": str, "say": bool}].
    "say" False ise (0–10 tam sayı, yıl, tarih parçası) uydurma denetimine girmez."""
    t = _n(metin)
    out = []
    # tarihler (15.03.2026, 15/03/2026) ve saatler (14:30): tek parça olarak, karşılaştırmada metin eşitliği
    for m in re.finditer(r"(?<!\d)(\d{1,2})[./](\d{1,2})[./](\d{2,4})(?!\d)", t):
        y = int(m[3]) + (2000 if len(m[3]) == 2 else 0)
        out.append({"tarih": f"{int(m[1])}.{int(m[2])}.{y}", "ham": m[0], "say": True, "degerler": [], "yuzde": False})
    t = re.sub(r"(?<!\d)\d{1,2}[./]\d{1,2}[./]\d{2,4}(?!\d)", " ", t)
    t = re.sub(r"(?<!\d)\d{1,2}:\d{2}(?!\d)", " ", t)
    toks = [(m.lastindex, m[m.lastindex]) for m in _TOKEN.finditer(t)]
    i = 0
    while i < len(toks):
        tip, s = toks[i]
        onceki = toks[i - 1] if i > 0 else (None, "")
        yuzde = onceki == (1, "%") or onceki == (3, "yüzde")
        if tip == 2:
            sonraki = toks[i + 1][1] if i + 1 < len(toks) and toks[i + 1][0] == 3 else None
            olcek = _olcek(sonraki)
            if i + 1 < len(toks) and toks[i + 1] == (1, "%"):
                yuzde = True
            okumalar = _rakam_oku(s)
            degerler = [(v * olcek, _birim(v, d, olcek)) for v, d in okumalar]
            v0, d0 = okumalar[0]
            yil = s.isdigit() and len(s) == 4 and 1900 <= v0 <= 2100 and olcek == 1
            kucuk = olcek == 1 and d0 == 0 and len(okumalar) == 1 and v0 <= 10
            out.append({"degerler": degerler, "yuzde": yuzde, "ham": s + (f" {sonraki}" if olcek > 1 else ""),
                        "say": not (yil or kucuk)})
            i += 2 if olcek > 1 else 1
            continue
        if tip == 3 and s in _SAYI_KELIME:
            j = i
            while j < len(toks) and toks[j][0] == 3 and toks[j][1] in _SAYI_KELIME:
                j += 1
            grup = [x[1] for x in toks[i:j]]
            if grup == ["yüz"] and j < len(toks) and toks[j][1].startswith("yüz"):   # "yüz yüze"
                i = j
                continue
            if grup[0] in _BUYUK and len(grup) == 1 and grup[0] != "bin":   # tek başına "milyon"
                i = j
                continue
            v = _kelime_sayi(grup)
            out.append({"degerler": [(float(v), _birim(v, 0, 1))], "yuzde": yuzde, "ham": " ".join(grup),
                        "say": v > 10})
            i = j
            continue
        i += 1
    return out


def _yakin(a: float, b: float, birim: float) -> bool:
    return abs(a - b) <= birim / 2 + 1e-9 * max(1.0, abs(b))


def _kaynakta(s: dict, kaynak_deg: list[float], kaynak_tarih: set) -> bool:
    if "tarih" in s:
        return s["tarih"] in kaynak_tarih
    return any(_yakin(v, k, b) for v, b in s["degerler"] for k in kaynak_deg)


TURETME_PENCERESI = 4   # yalnızca kaynakta birbirine yakın sayılan sayı çiftleri (sıra farkı ≤ 4) birleştirilir


def _turetilmis(s: dict, kaynak_S: list[dict]) -> bool:
    """Kaynaktaki yakın iki sayının toplamı / farkı / (yüzde olarak yazılmışsa) yüzde değişimi mi?
    Pencere, uydurma bir yüzdenin rastgele bir çiftin değişimine denk gelmesini (yanlış "türetilmiş") azaltır."""
    if "tarih" in s:
        return False
    K = [k for k in kaynak_S if "tarih" not in k and k["say"]]
    sira = [[v for v, _ in k["degerler"] if v > 0] for k in K]
    for i, j in permutations(range(len(sira)), 2):
        if abs(i - j) > TURETME_PENCERESI:
            continue
        # toplam/fark yalnızca aynı türden sayılarla: yüzde ± yüzde (puan farkı), adet ± adet
        ayni_tur = K[i]["yuzde"] == K[j]["yuzde"] == s["yuzde"]
        for a in sira[i]:
            for c in sira[j]:
                for v, b in s["degerler"]:
                    if ayni_tur and (_yakin(v, a + c, b) or _yakin(v, abs(a - c), b)):
                        return True
                    if s["yuzde"] and 0.5 <= c / a <= 2 and _yakin(v, abs(c - a) / a * 100, b):
                        return True
    return False


def _kaynak_ozeti(rapor: str):
    S = sayilar(rapor)
    deg = [v for s in S for v, _ in s["degerler"]]
    tarih = {s["tarih"] for s in S if "tarih" in s}
    return S, deg, tarih


_ONSOZ = re.compile(r"^\s*(işte|elbette|tabii|tabi|tamam|memnuniyetle|aşağıda|özet|yönetici özeti|yöneticiye özet)"
                    r"[^\n]{0,80}[:!.]\s*$")


def govde(yanit: str) -> str:
    """Modelin "İşte özet:" gibi giriş satırlarını ve markdown işaretlerini atar."""
    y = re.sub(r"<think>.*?</think>", "", yanit or "", flags=re.S).strip()
    satirlar = y.split("\n")
    while satirlar and (not satirlar[0].strip() or _ONSOZ.match(_n(satirlar[0]).replace("*", "").replace("#", ""))):
        satirlar.pop(0)
    y = "\n".join(satirlar)
    y = re.sub(r"[*#_`]+", "", y)
    y = re.sub(r"^\s*[-•]\s+", "", y, flags=re.M)
    return y.strip()


def _cumleler(metin: str) -> list[str]:
    return [c for c in re.split(r"(?<=[.!?;])\s+|\n+", metin) if c.strip()]


def kural_puan(oge: dict, yanit: str) -> dict:
    g = govde(yanit)
    kelime = len(g.split())
    kS, kdeg, ktarih = oge.get("_kaynak") or _kaynak_ozeti(oge["rapor"])
    uydurma = turetilmis = 0
    for s in sayilar(g):
        if not s["say"] or _kaynakta(s, kdeg, ktarih):
            continue
        if _turetilmis(s, kS):
            turetilmis += 1
        else:
            uydurma += 1
    ana = 0
    for b in oge["ana_bulgular"]:
        hedef = [v for s in sayilar(b["sayi"]) for v, _ in s["degerler"]]
        for c in _cumleler(g):
            nc = _n(c)
            if any(_n(k) in nc for k in b["kelime"]) and any(
                    _yakin(v, h, bi) for s in sayilar(c) for v, bi in s["degerler"] for h in hedef):
                ana += 1
                break
    return {
        "basari": int(uydurma == 0 and kelime >= 20),   # boş/kaçamak cevap başarı sayılmaz
        "uydurma_sayi": uydurma,
        "turetilmis": turetilmis,
        "ana_bulgu": round(ana / len(oge["ana_bulgular"]), 4),
        "kelime_sayisi": kelime,
        "sinir_asildi": kelime > KELIME_SINIRI,
    }


# ---------------------------------------------------------------- öz sınama

def _tr_sayi(x: float) -> str:
    if float(x).is_integer():
        return f"{int(x):,}".replace(",", ".")
    return f"{x:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _birim_sinama():
    def d(m):
        return sorted(round(v, 6) for s in sayilar(m) if s["say"] for v, _ in s["degerler"])
    assert d("yüzde 12") == d("%12") == d("12%") == [12.0]
    assert d("12,5 puan") == d("12.5 puan") == [12.5]
    assert d("1,2 milyon TL") == [1_200_000.0] and d("1.200.000 TL") == [1_200_000.0]
    assert d("on iki kişi") == [12.0] and d("üç yüz kırk dosya") == [340.0] and d("iki bin beş yüz") == [2500.0]
    assert d("üç kişi") == [] and d("2026 yılında") == [] and d("yüz yüze eğitim") == []
    assert d("45 bin kişi") == [45000.0]
    k = _kaynak_ozeti("Satış 4.912 adet, oran %70,1, gelir 2.450.000 TL.")
    for ozet, beklenen in [("yaklaşık 4.900 adet", True), ("%70", True), ("2,5 milyon TL", True), ("4.950 adet", False),
                           ("%72", False), ("2,6 milyon", False)]:
        s = [x for x in sayilar(ozet) if x["say"]][0]
        assert _kaynakta(s, k[1], k[2]) == beklenen, ozet


def _veri_denetle(v: dict) -> list[str]:
    h = []
    kel = len(v["rapor"].split())
    if not 600 <= kel <= 1000:
        h.append(f"rapor kelime {kel}")
    S, kdeg, _ = _kaynak_ozeti(v["rapor"])
    n = sum(1 for s in S if s["say"])   # sayılan sayılar (0–10 tam sayılar ve yıllar hariç)
    if not 15 <= n <= 30:
        h.append(f"sayı adedi {n}")
    if len(v["ana_bulgular"]) != 5:
        h.append("ana bulgu 5 değil")
    nr = _n(v["rapor"])
    for b in v["ana_bulgular"]:
        if not any(_yakin(x, k, 1e-6) for s in sayilar(b["sayi"]) for x, _ in s["degerler"] for k in kdeg):
            h.append(f"ana bulgu sayısı raporda yok: {b['sayi']}")
        if not any(_n(k) in nr for k in b["kelime"]):
            h.append(f"ana bulgu kelimesi raporda yok: {b['kelime']}")
    return h


def oz_sinama(veri: list[dict]) -> bool:
    _birim_sinama()
    tamam = True
    for o in _ogeler(veri):
        h = _veri_denetle(o)
        o["_kaynak"] = _kaynak_ozeti(o["rapor"])
        altin = o["altin_ozet"]
        pa = kural_puan(o, altin)
        pg = kural_puan(o, "İşte yöneticiniz için özet:\n\n**" + altin.replace(". ", ".** ", 1) + "\n")
        # bozuk 1: ana bulgu sayılarından birini kaynakta olmayan bir değerle değiştir
        b0 = re.match(r"[\d.,]+", o["ana_bulgular"][0]["sayi"])[0]
        v0 = _rakam_oku(b0)[0][0]
        sahte = _tr_sayi(round(v0 * 1.37 + 13))
        bozuk = altin.replace(b0, sahte) if b0 in altin else altin + f" Ayrıca {sahte} kayıt var."
        pb = kural_puan(o, bozuk)
        # türetilmiş: kaynakta art arda gelen iki (sayılan, yüzde olmayan, >10) sayının toplamını ekle
        say = [s["degerler"][0][0] for s in o["_kaynak"][0] if s.get("say") and s["degerler"]
               and not s["yuzde"] and s["degerler"][0][0] > 10]
        a, c = say[0], say[1]
        pt = kural_puan(o, altin + f" İkisinin toplamı {_tr_sayi(a + c)} eder.")
        kos = [pa["basari"] == 1 and pa["ana_bulgu"] >= 0.8 and not pa["sinir_asildi"],
               pg == pa,
               pb["basari"] == 0 and pb["uydurma_sayi"] >= 1,
               pt["basari"] == 1 and pt["turetilmis"] >= 1,
               kural_puan(o, "")["basari"] == 0]
        ok = all(kos) and not h
        tamam &= ok
        print(f"{o['id']:7} {'OK ' if ok else 'HATA'} rapor_kelime={len(o['rapor'].split())} sayi={sum(1 for s in o['_kaynak'][0] if s['say'])}"
              f" altin_ana={pa['ana_bulgu']} altin_kelime={pa['kelime_sayisi']} bozuk_uydurma={pb['uydurma_sayi']} turetilmis={pt['turetilmis']}"
              + (f"  !! {h}" if h else "") + ("" if all(kos) else f"  !! koşullar={kos} gurultu={pg}"))
    return tamam


if __name__ == "__main__":
    veri = _yukle(sys.argv[1]) if len(sys.argv) > 1 else _VERI
    assert veri, "veri yok"
    sonuc = oz_sinama(veri)
    print(f"{len(veri)} öğe; öz sınama {'BAŞARILI' if sonuc else 'BAŞARISIZ'}")
    assert sonuc
