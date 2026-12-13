"""Getirme (retrieval): madde bazlı BM25 + madde atfı çözümü.

Koşullar:
  duz   — yalnızca bugünkü (güncel) sürümler; bugünkü chatbotların çoğu böyle çalışır
  tarih — sorudaki tarihte yürürlükte olan sürümler (mevzuat-bilgi-sistemi tarihçesi)

Her iki koşulda da aynı kurallar: getirme sorudaki kanunla sınırlı, sorudaki madde atfı önce gelir, top-k=3,
madde başına aynı karakter bütçesi.

Değişiklik notları: Resmî metinde (mevzuat.gov.tr) değişiklik notları — satır içi "(Değişik: …)" notları ve
dipnotlar — madde metniyle birlikte yayımlanır. Tarihçe sürümleri notsuz saklandığı için, getirilen her maddeye
o tarihe (duz: bugüne) kadar yürürlüğe girmiş not kayıtları en yeniden eskiye, madde başına DIPNOT_BUTCE
karakterle eklenir. Soruda atıf yapılan madde için o tarihte metin yoksa (tarihçe boşluğu / henüz eklenmemiş),
yalnızca notları getirilir. Kural iki koşulda da aynıdır.
"""
from __future__ import annotations

import re
from datetime import date
from functools import lru_cache

from rank_bm25 import BM25Okapi

from ortak import BUGUN, KANUNLAR, gecerli_surum, gun, madde_surumleri, normallestir, olaylar, surumler

TOP_K = 3
MADDE_BUTCE = 2200  # karakter
DIPNOT_BUTCE = 1500  # karakter, madde başına
_TOKEN = re.compile(r"\w+", re.UNICODE)


def _tok(s: str) -> list[str]:
    # Basit Türkçe kök yaklaşımı: ilk 6 karakter
    return [t[:6] for t in _TOKEN.findall(normallestir(s)) if len(t) > 1]


@lru_cache(maxsize=4)
def _madde_tarihce(no: str) -> dict[str, list[dict]]:
    S = surumler(no)
    return {m: madde_surumleri(S, m) for m in {s["madde"] for s in S} if not m.startswith("islenemeyen")}


@lru_cache(maxsize=512)
def _kesit(no: str, tarih: date) -> tuple[list[dict], BM25Okapi | None]:
    """Verilen tarihte yürürlükte olan sürümler ve BM25 dizini."""
    belgeler = []
    for m, ss in _madde_tarihce(no).items():
        s = gecerli_surum(ss, tarih)
        if s and (s.get("metin") or s.get("durum") != "Yururlukte"):
            belgeler.append(s)
    if not belgeler:
        return [], None
    korpus = [_tok(f'{d.get("etiket") or ""} {d.get("baslik") or ""} {d.get("metin") or ""}') for d in belgeler]
    return belgeler, BM25Okapi(korpus)


@lru_cache(maxsize=4)
def _dipnotlar(no: str) -> dict[str, list[tuple[str, str]]]:
    """madde → [(yürürlük, dipnot metni)], en yeniden eskiye; tekrarlar ayıklanmış."""
    d: dict[str, list[tuple[str, str]]] = {}
    for o in olaylar(no):
        if o.get("kanit_kaynagi") not in ("Dipnot", "SatirIciNot") or not (o.get("kanit") or "").strip():
            continue
        d.setdefault(o["madde"], []).append((o.get("yururluk") or "", o["kanit"].strip()))
    for m, xs in d.items():
        gorulen, tek = set(), []
        for y, k in sorted(xs, key=lambda x: x[0], reverse=True):
            if k not in gorulen:
                gorulen.add(k)
                tek.append((y, k))
        d[m] = tek
    return d


def _dipnot_metni(no: str, madde: str, tarih: date) -> str:
    satirlar, toplam = [], 0
    for y, k in _dipnotlar(no).get(madde, []):
        if y and y > tarih.isoformat():
            continue
        if toplam + len(k) > DIPNOT_BUTCE:
            break
        satirlar.append(f"- {k}")
        toplam += len(k)
    return ("\nDeğişiklik notları:\n" + "\n".join(satirlar)) if satirlar else ""


_SIRA = r"(?:\s*\.?\s*(?:inci|ıncı|üncü|uncu|nci|ncı|ncü|ncu))?"
_ATIF_KALIPLARI = [
    # "Ek Geçici Madde 31", "Geçici Madde 5", "Ek Madde 3"
    (re.compile(r"(?i)\b(ek\s+geçici|geçici|ek)\s+madde\s+(\d+)(?:\s*/\s*([a-zçğıöşü]))?"), True),
    # "ek geçici 31. maddesi", "geçici 21. madde", "ek 38. maddesi", "123/A maddesi", "67. maddesi", "5 inci madde"
    (re.compile(r"(?i)(?:\b(ek\s+geçici|geçici|ek)\s+)?\b(\d+)(?:\s*/\s*([a-zçğıöşü]))?" + _SIRA + r"\s*\.?\s*madde"), True),
]


def atif_cozumle(soru: str) -> list[str]:
    anahtarlar: list[str] = []
    for kalip, _ in _ATIF_KALIPLARI:
        for m in kalip.finditer(soru):
            on = re.sub(r"\s+", " ", (m.group(1) or "").lower())
            num, harf = m.group(2), (m.group(3) or "").lower()
            k = {"ek geçici": f"ek-gecici-{num}", "geçici": f"gecici-{num}", "ek": f"ek-{num}"}.get(on, num)
            if harf:
                k += f"-{harf}"
            if k not in anahtarlar:
                anahtarlar.append(k)
    return anahtarlar


def _belge_metni(s: dict, kosul: str, tarih: date) -> str:
    if s.get("_yalniz_not"):
        return (f'{KANUNLAR.get(s["kanun"], s["kanun"])} ({s["kanun"]}) — madde {s["madde"]}\n'
                f'[Bu tarih için madde metni elde yok; yalnızca değişiklik notları.]'
                f'{_dipnot_metni(s["kanun"], s["madde"], tarih)}')
    metin = s.get("metin") or ""
    if not metin.strip():
        metin = "(Bu madde bu tarihte yürürlükte değildir / mülgadır.)" if s.get("durum") != "Yururlukte" else ""
    if len(metin) > MADDE_BUTCE:
        metin = metin[:MADDE_BUTCE] + " …"
    bas = s.get("gecerlilik_baslangic") or "ilk yürürlük"
    bit = s.get("gecerlilik_bitis") or "bugün"
    ust = f'{KANUNLAR.get(s["kanun"], s["kanun"])} ({s["kanun"]}) — {s.get("etiket")}'
    if s.get("baslik"):
        ust += f' — {s["baslik"]}'
    if kosul == "tarih":
        ust += f"\n[Bu metin {bas} – {bit} arasında yürürlükteydi.]"
    else:
        ust += f"\n[Güncel metin, {BUGUN.isoformat()} itibarıyla.]"
    return f"{ust}\n{metin}{_dipnot_metni(s['kanun'], s['madde'], tarih)}"


def baglam(soru: dict, kosul: str) -> tuple[str, list[str]]:
    """Koşula göre bağlam metni ve getirilen madde anahtarları."""
    if kosul == "kapali":
        return "", []
    no = soru["kanun"]
    tarih = BUGUN if kosul == "duz" else (gun(soru.get("tarih")) or BUGUN)
    belgeler, bm = _kesit(no, tarih)
    if not belgeler:
        return (f"[{KANUNLAR.get(no, no)} ({no}) bu tarihte ({tarih.isoformat()}) yürürlükte değildi; "
                f"getirilecek metin bulunamadı.]"), []
    secilen: list[dict] = []
    atiflar = atif_cozumle(soru["soru"])
    for a in atiflar:
        bulundu = False
        for d in belgeler:
            if d["madde"] == a and d not in secilen:
                secilen.append(d)
                bulundu = True
        if not bulundu and _dipnot_metni(no, a, tarih):
            # Tarihçede bu tarih için metin yok: yalnızca değişiklik notları
            secilen.append({"kanun": no, "madde": a, "etiket": a, "metin": "", "durum": "MetinYok",
                            "gecerlilik_baslangic": None, "gecerlilik_bitis": None, "_yalniz_not": True})
    if bm is not None and len(secilen) < TOP_K:
        skorlar = bm.get_scores(_tok(soru["soru"]))
        for i in sorted(range(len(belgeler)), key=lambda i: -skorlar[i]):
            if len(secilen) >= TOP_K:
                break
            if belgeler[i] not in secilen:
                secilen.append(belgeler[i])
    secilen = secilen[:TOP_K]
    return "\n\n---\n\n".join(_belge_metni(d, kosul, tarih) for d in secilen), [d["madde"] for d in secilen]
