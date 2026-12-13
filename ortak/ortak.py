"""Ortak yardımcılar: veri yükleme, normalleştirme, sürüm seçimi, fark çıkarma."""
from __future__ import annotations

import difflib
import json
import re
import unicodedata
from datetime import date, timedelta
from pathlib import Path

import os

# Depo kökü (bu dosya: <depo>/ortak/ortak.py)
DEPO = Path(__file__).resolve().parent.parent
# Mevzuat testi klasörü: kanun sürümleri (veri/5237, veri/657), sorular (veri/sorular) ve sonuçlar burada.
# Başka bir yere taşımak için MEVZUAT_KOK ortam değişkeni kullanılabilir.
KOK = Path(os.environ.get("MEVZUAT_KOK", DEPO / "testler" / "01-mevzuat-zaman")).resolve()
VERI = KOK / "veri"
SORULAR = VERI / "sorular"

DOGRULANMIS = {"DogrulandiKapaliDevre", "DogrulandiCapraz", "EditorOnayli"}
GUNCEL_KABUL = DOGRULANMIS | {"KaynakMetni"}

KANUNLAR = {"657": "Devlet Memurları Kanunu", "5237": "Türk Ceza Kanunu"}

BUGUN = date(2026, 12, 6)


def soru_ozeti(s: dict) -> str:
    """Sorunun metni + tarihi için kısa özet. Ham cevaplarda saklanır: soru metni sonradan düzeltilirse
    eski cevap yeni soruya sayılmasın (kos.py yeniden sorar, puanla.py bayat cevabı puanlamaz)."""
    import hashlib
    return hashlib.sha1(f'{s["soru"]}|{s.get("tarih")}'.encode("utf-8")).hexdigest()[:12]


def jsonl_oku(yol: Path) -> list[dict]:
    with open(yol, encoding="utf-8") as f:
        return [json.loads(s) for s in f if s.strip()]


def jsonl_yaz(yol: Path, kayitlar: list[dict]) -> None:
    yol.parent.mkdir(parents=True, exist_ok=True)
    with open(yol, "w", encoding="utf-8") as f:
        for k in kayitlar:
            f.write(json.dumps(k, ensure_ascii=False) + "\n")


def surumler(no: str) -> list[dict]:
    return jsonl_oku(VERI / no / "surumler.jsonl")


def olaylar(no: str) -> list[dict]:
    return jsonl_oku(VERI / no / "olaylar.jsonl")


def gun(s: str | None) -> date | None:
    return date.fromisoformat(s) if s else None


def surum_guvenilir(s: dict) -> bool:
    if not s.get("metin"):
        return False
    if s.get("tutarsiz"):
        return False
    if s.get("gecerlilik_bitis") is None:
        return s["dogrulama"] in GUNCEL_KABUL
    return s["dogrulama"] in DOGRULANMIS


def madde_surumleri(tum: list[dict], madde: str) -> list[dict]:
    ss = [s for s in tum if s["madde"] == madde]
    return sorted(ss, key=lambda s: s.get("gecerlilik_baslangic") or "0000-00-00")


def gecerli_surum(ss: list[dict], tarih: date) -> dict | None:
    """Verilen tarihte yürürlükte olan sürüm (başlangıç ≤ tarih < bitiş)."""
    for s in ss:
        b = gun(s.get("gecerlilik_baslangic")) or date(1900, 1, 1)
        e = gun(s.get("gecerlilik_bitis")) or date(9999, 1, 1)
        if b <= tarih < e:
            return s
    return None


# ---------- Normalleştirme ----------

_TR_KUCUK = str.maketrans({"I": "ı", "İ": "i"})


def tr_kucuk(s: str) -> str:
    return s.translate(_TR_KUCUK).lower()


def normallestir(s: str | None) -> str:
    if not s:
        return ""
    s = unicodedata.normalize("NFC", s)
    s = tr_kucuk(s)
    s = s.replace("â", "a").replace("î", "i").replace("û", "u")
    s = re.sub(r"[’'`´\"“”«»]", "", s)
    s = re.sub(r"[^\w\s/.-]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


SAYI_SOZ = {
    "sıfır": 0, "bir": 1, "iki": 2, "üç": 3, "dört": 4, "beş": 5, "altı": 6, "yedi": 7, "sekiz": 8,
    "dokuz": 9, "on": 10, "yirmi": 20, "otuz": 30, "kırk": 40, "elli": 50, "altmış": 60, "yetmiş": 70,
    "seksen": 80, "doksan": 90, "yüz": 100, "bin": 1000, "milyon": 1_000_000,
}


def soz_sayi(metin: str) -> int | None:
    """'on beş' / 'onbeş' / 'yüz yirmi' → sayı. Tanınmazsa None."""
    t = normallestir(metin).replace(" ", "")
    if not t:
        return None
    if t.isdigit():
        return int(t)
    # Bitişik yazımı parçalara ayır (en uzun eşleşme)
    anahtarlar = sorted(SAYI_SOZ, key=len, reverse=True)
    parcalar, i = [], 0
    while i < len(t):
        for k in anahtarlar:
            if t.startswith(k, i):
                parcalar.append(k)
                i += len(k)
                break
        else:
            return None
    toplam, ara = 0, 0
    for p in parcalar:
        v = SAYI_SOZ[p]
        if v == 100:
            ara = (ara or 1) * 100
        elif v >= 1000:
            toplam += (ara or 1) * v
            ara = 0
        else:
            ara += v
    return toplam + ara


# ---------- Fark çıkarma ----------

_KELIME = re.compile(r"\w+|[^\w\s]", re.UNICODE)


def kelimeler(s: str) -> list[str]:
    return _KELIME.findall(s)


def ibare_farklari(eski: str, yeni: str, en_fazla: int = 8) -> list[dict]:
    """İki metin arasında yer değiştiren kısa ibare çiftleri (eski→yeni) ve bağlamları."""
    a, b = kelimeler(eski), kelimeler(yeni)
    sm = difflib.SequenceMatcher(a=[normallestir(x) for x in a], b=[normallestir(x) for x in b], autojunk=False)
    sonuc = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != "replace":
            continue
        ea, yb = a[i1:i2], b[j1:j2]
        if not (1 <= len(ea) <= en_fazla and 1 <= len(yb) <= en_fazla):
            continue
        e_txt, y_txt = " ".join(ea), " ".join(yb)
        if normallestir(e_txt) == normallestir(y_txt):
            continue
        if not re.search(r"\w", e_txt) or not re.search(r"\w", y_txt):
            continue
        sonuc.append({
            "eski": e_txt,
            "yeni": y_txt,
            "sol_baglam": " ".join(a[max(0, i1 - 25):i1]),
            "sag_baglam": " ".join(a[i2:i2 + 15]),
        })
    return sonuc


def metinde_var(ibare: str, metin: str) -> bool:
    n_ib, n_m = normallestir(ibare), normallestir(metin)
    if not n_ib:
        return False
    return re.search(r"(?<!\w)" + re.escape(n_ib) + r"(?!\w)", n_m) is not None


def orta_tarih(baslangic: date, bitis: date, kenar: int = 30) -> date | None:
    """Aralığın ortası; aralık kenar*2 günden kısaysa None."""
    if (bitis - baslangic).days < kenar * 2 + 1:
        return None
    return baslangic + (bitis - baslangic) / 2


# ---------- Geçersiz sorular ----------

def gecersiz_sorular() -> dict[str, str]:
    """Puanlamadan çıkarılan sorular → gerekçe.

    veri/sorular/denetim.jsonl — otomatik kalite denetimi (kod/soru_denetle.py) + bağlam kuralı
    veri/sorular/elle.jsonl    — elle incelemede gerekçesiyle çıkarılanlar
    """
    sonuc: dict[str, str] = {}
    for ad in ("denetim.jsonl", "elle.jsonl"):
        yol = SORULAR / ad
        if yol.exists():
            for d in jsonl_oku(yol):
                if not d.get("gecerli", True):
                    sonuc[d["id"]] = d.get("neden") or ad
    return sonuc
