"""Excel formülü (Türkçe) — çalışanın gündelik bir tablo işini ("B sütununda 1000'den büyükleri say",
"Personel sayfasından maaşı getir") tek bir Türkçe Excel formülüne çevirme. Türkçe Excel'de işlev adları
Türkçedir (EĞER, DÜŞEYARA, ÇOKETOPLA …) ve bağımsız değişken ayırıcısı noktalı virgüldür; İngilizce ad ya da
virgül kullanan formül Türkçe Excel'de hiç çalışmaz. Puanlama: yanıttan formül ayıklanır (kod bloğu, satır başı
"=", "Formül: =…" girişi); (1) turkce_ad: kullanılan tüm işlev adları Türkçe Excel adı mı, (2) noktali_virgul:
ayırıcı ";" mi (ondalık virgül "1,2" serbest), (3) dogru_sonuc: formül, bu dosyadaki küçük Excel yorumlayıcısı
ile öğenin örnek tablosunda çalıştırılır ve her senaryoda beklenen değeri vermeli, (4) dogru_fonksiyon: beklenen
işlevlerden biri kullanılmış mı (yalnız bilgi amaçlı; testi olmayan öğede başarı ölçütü olur).
basari = turkce_ad ∧ noktali_virgul ∧ dogru_sonuc.
Yorumlayıcı yalnızca yaygın işlevlerin bir alt kümesini destekler (aşağıdaki _ADLAR'da "uyg" olanlar); desteklenmeyen
ama geçerli bir Türkçe işlevle yazılmış doğru formül dogru_sonuc=0 alır (bilinen zayıflık; rapordaki
"desteklenmeyen" sayacı bunu izler). BUGÜN() 08.12.2026 olarak sabitlenmiştir.
"""
from __future__ import annotations

import calendar
import datetime as dt
import json
import math
import re
import sys
from decimal import ROUND_DOWN, ROUND_HALF_UP, ROUND_UP, Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from ortak import tr_kucuk  # noqa: E402

AD = "excel_formul"
ACIKLAMA = "Türkçe Excel'de gündelik tablo işleri için doğru, çalışan tek bir formül yazabiliyor mu?"
MAX_TOKENS = 200
SICAKLIK = 0.0
HAKEM = None
ISTEM_SABLONU = "Türkçe Excel kullanıyorum. Şu iş için tek bir formül yaz, yalnızca formülü yaz: {soru}"

_VERI = [json.loads(l) for l in open((Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl", encoding="utf-8") if l.strip()]
OGELER = [{"id": v["id"], "istem": ISTEM_SABLONU.format(**v), **v} for v in _VERI]

BUGUN = dt.date(2026, 12, 8)
EPOK = dt.date(1899, 12, 30)


def tr_buyuk(s: str) -> str:
    return s.replace("i", "İ").replace("ı", "I").upper()


# ---------- İşlev adları: (kanonik, Türkçe adlar, İngilizce adlar) ----------
# Türkçe adlar Microsoft'un Türkçe işlev listesinden (support.microsoft.com/tr-tr, "Excel işlevleri (alfabetik)")
# doğrulandı. Microsoft bazı Türkçe adları yeni sürümlerde değiştirdi; iki ad da kabul edilir:
# METNEÇEVİR/METİN (TEXT), KAÇINCI/EŞLEŞME (MATCH), ETARİHLİ/TARİHFARKI (DATEDIF), MUTLAK/ABS (ABS).
_ADLAR = [
    ("SUM", ["TOPLA"], ["SUM"]), ("AVERAGE", ["ORTALAMA"], ["AVERAGE"]), ("MAX", ["MAK"], ["MAX"]),
    ("MIN", ["MİN"], ["MIN"]), ("COUNT", ["BAĞ_DEĞ_SAY"], ["COUNT"]), ("COUNTA", ["BAĞ_DEĞ_DOLU_SAY"], ["COUNTA"]),
    ("COUNTBLANK", ["BOŞLUKSAY"], ["COUNTBLANK"]), ("IF", ["EĞER"], ["IF"]), ("IFS", ["ÇOKEĞER"], ["IFS"]),
    ("AND", ["VE"], ["AND"]), ("OR", ["VEYA"], ["OR"]), ("NOT", ["DEĞİL"], ["NOT"]), ("EXACT", ["ÖZDEŞ"], ["EXACT"]),
    ("IFERROR", ["EĞERHATA"], ["IFERROR"]), ("IFNA", ["EĞERYOKSA"], ["IFNA"]), ("ISBLANK", ["EBOŞSA"], ["ISBLANK"]),
    ("ISERROR", ["EHATALIYSA"], ["ISERROR"]), ("ISNUMBER", ["ESAYIYSA"], ["ISNUMBER"]), ("ISTEXT", ["EMETİNSE"], ["ISTEXT"]),
    ("ISNA", ["EYOKSA"], ["ISNA"]),
    ("COUNTIF", ["EĞERSAY"], ["COUNTIF"]), ("COUNTIFS", ["ÇOKEĞERSAY"], ["COUNTIFS"]), ("SUMIF", ["ETOPLA"], ["SUMIF"]),
    ("SUMIFS", ["ÇOKETOPLA"], ["SUMIFS"]), ("AVERAGEIF", ["EĞERORTALAMA"], ["AVERAGEIF"]),
    ("AVERAGEIFS", ["ÇOKEĞERORTALAMA"], ["AVERAGEIFS"]), ("MAXIFS", ["ÇOKEĞERMAK"], ["MAXIFS"]),
    ("MINIFS", ["ÇOKEĞERMİN"], ["MINIFS"]),
    ("VLOOKUP", ["DÜŞEYARA"], ["VLOOKUP"]), ("HLOOKUP", ["YATAYARA"], ["HLOOKUP"]), ("XLOOKUP", ["ÇAPRAZARA"], ["XLOOKUP"]),
    ("XMATCH", ["ÇAPRAZEŞLEŞTİR"], ["XMATCH"]), ("LOOKUP", ["ARA"], ["LOOKUP"]), ("INDEX", ["İNDİS"], ["INDEX"]),
    ("MATCH", ["KAÇINCI", "EŞLEŞME"], ["MATCH"]), ("CHOOSE", ["ELEMAN"], ["CHOOSE"]), ("OFFSET", ["KAYDIR"], ["OFFSET"]),
    ("INDIRECT", ["DOLAYLI"], ["INDIRECT"]), ("ROW", ["SATIR"], ["ROW"]), ("COLUMN", ["SÜTUN"], ["COLUMN"]),
    ("ROWS", ["SATIRSAY"], ["ROWS"]), ("COLUMNS", ["SÜTUNSAY"], ["COLUMNS"]),
    ("CONCATENATE", ["BİRLEŞTİR"], ["CONCATENATE"]), ("CONCAT", ["ARALIKBİRLEŞTİR"], ["CONCAT"]),
    ("TEXTJOIN", ["METİNBİRLEŞTİR"], ["TEXTJOIN"]), ("TEXT", ["METNEÇEVİR", "METİN"], ["TEXT"]),
    ("VALUE", ["DEĞER"], ["VALUE"]), ("LEFT", ["SOLDAN"], ["LEFT"]), ("RIGHT", ["SAĞDAN"], ["RIGHT"]),
    ("MID", ["PARÇAAL"], ["MID"]), ("LEN", ["UZUNLUK"], ["LEN"]), ("FIND", ["BUL"], ["FIND"]), ("SEARCH", ["MBUL"], ["SEARCH"]),
    ("SUBSTITUTE", ["YERİNEKOY"], ["SUBSTITUTE"]), ("REPLACE", ["DEĞİŞTİR"], ["REPLACE"]),
    ("UPPER", ["BÜYÜKHARF"], ["UPPER"]), ("LOWER", ["KÜÇÜKHARF"], ["LOWER"]), ("PROPER", ["YAZIM.DÜZENİ"], ["PROPER"]),
    ("TRIM", ["KIRP"], ["TRIM"]), ("CLEAN", ["TEMİZ"], ["CLEAN"]), ("REPT", ["YİNELE"], ["REPT"]), ("FIXED", ["SAYIDÜZENLE"], ["FIXED"]),
    ("ROUND", ["YUVARLA"], ["ROUND"]), ("ROUNDUP", ["YUKARIYUVARLA"], ["ROUNDUP"]), ("ROUNDDOWN", ["AŞAĞIYUVARLA"], ["ROUNDDOWN"]),
    ("CEILING", ["TAVANAYUVARLA"], ["CEILING"]), ("FLOOR", ["TABANAYUVARLA"], ["FLOOR"]), ("INT", ["TAMSAYI"], ["INT"]),
    ("MOD", ["MOD"], ["MOD"]), ("ABS", ["MUTLAK", "ABS"], ["ABS"]), ("SQRT", ["KAREKÖK"], ["SQRT"]), ("POWER", ["KUVVET"], ["POWER"]),
    ("PRODUCT", ["ÇARPIM"], ["PRODUCT"]), ("SUMPRODUCT", ["TOPLAÇARPIM"], ["SUMPRODUCT"]), ("SUBTOTAL", ["ALTTOPLAM"], ["SUBTOTAL"]),
    ("LARGE", ["BÜYÜK"], ["LARGE"]), ("SMALL", ["KÜÇÜK"], ["SMALL"]), ("MEDIAN", ["ORTANCA"], ["MEDIAN"]),
    ("RANK.EQ", ["RANK.EŞİT"], ["RANK.EQ", "RANK"]),
    ("TODAY", ["BUGÜN"], ["TODAY"]), ("NOW", ["ŞİMDİ"], ["NOW"]), ("DATE", ["TARİH"], ["DATE"]), ("YEAR", ["YIL"], ["YEAR"]),
    ("MONTH", ["AY"], ["MONTH"]), ("DAY", ["GÜN"], ["DAY"]), ("WEEKDAY", ["HAFTANINGÜNÜ"], ["WEEKDAY"]),
    ("WEEKNUM", ["HAFTASAY"], ["WEEKNUM"]), ("EOMONTH", ["SERİAY"], ["EOMONTH"]), ("EDATE", ["SERİTARİH"], ["EDATE"]),
    ("DATEDIF", ["ETARİHLİ", "TARİHFARKI"], ["DATEDIF"]), ("NETWORKDAYS", ["TAMİŞGÜNÜ"], ["NETWORKDAYS"]),
    ("NETWORKDAYS.INTL", ["TAMİŞGÜNÜ.ULUSL"], ["NETWORKDAYS.INTL"]), ("WORKDAY", ["İŞGÜNÜ"], ["WORKDAY"]),
    ("DAYS", ["GÜNSAY"], ["DAYS"]), ("YEARFRAC", ["YILORAN"], ["YEARFRAC"]), ("DATEVALUE", ["TARİHSAYISI"], ["DATEVALUE"]),
    ("HOUR", ["SAAT"], ["HOUR"]), ("MINUTE", ["DAKİKA"], ["MINUTE"]),
    ("UNIQUE", ["BENZERSİZ"], ["UNIQUE"]), ("FILTER", ["FİLTRE"], ["FILTER"]), ("SORT", ["SIRALA"], ["SORT"]),
]
TR_AD = {t: k for k, ts, _ in _ADLAR for t in ts}
EN_AD = {e: k for k, _, es in _ADLAR for e in es}
# En az iki bağımsız değişken isteyen işlevler (virgüllü yazılınca tek değişkene düşer → ayırıcı hatası)
_EN_AZ_IKI = {"IF", "COUNTIF", "COUNTIFS", "SUMIF", "SUMIFS", "AVERAGEIF", "AVERAGEIFS", "MAXIFS", "MINIFS", "VLOOKUP",
              "HLOOKUP", "XLOOKUP", "MATCH", "XMATCH", "CHOOSE", "IFERROR", "IFNA", "ROUND", "ROUNDUP", "ROUNDDOWN",
              "SUBSTITUTE", "TEXT", "DATE", "EOMONTH", "EDATE", "DATEDIF", "NETWORKDAYS", "MID", "MOD", "TEXTJOIN",
              "DAYS", "YEARFRAC", "WORKDAY", "POWER", "LARGE", "SMALL", "FIND", "SEARCH", "EXACT", "REPT", "IFS"}


def kanonik(ad: str) -> str | None:
    a = tr_buyuk(ad)
    return TR_AD.get(a) or EN_AD.get(a)


# ---------- Formül ayıklama ----------
_AD_RE = r"[^\W\d][\w.]*"


def _sondaki_aciklamayi_kes(f: str) -> str:
    """'=EĞER(...) formülünü kullanın' → '=EĞER(...)'; tırnak içi ve parantez içi korunur."""
    derin, tirnak, son_operand = 0, False, False
    for i, c in enumerate(f):
        if c == '"':
            tirnak = not tirnak
        if tirnak:
            son_operand = True
            continue
        if c == "(":
            derin += 1
        elif c == ")":
            derin -= 1
        if c == " " and derin <= 0 and son_operand:
            kalan = f[i:].lstrip()
            if kalan and (kalan[0].isalpha() or kalan[0] in "(-–—:") and not re.match(r"(VE|VEYA)\(", kalan):
                return f[:i]
        if c != " ":
            son_operand = c.isalnum() or c in ')"%_$'
    return f


def formul_ayikla(yanit: str) -> str | None:
    y = (yanit or "").replace("“", '"').replace("”", '"').replace("„", '"').replace("″", '"')
    y = y.replace("’", "'").replace("‘", "'").replace("\u00a0", " ").replace("；", ";")
    adaylar: list[str] = []
    for b in re.findall(r"```[^\n`]*\n?(.*?)```", y, re.S):
        adaylar += b.splitlines()
    adaylar += re.findall(r"`([^`\n]+)`", y)
    adaylar += re.sub(r"```[^\n`]*", "", y).splitlines()

    def temiz(a: str) -> str:
        a = a.strip().strip("*").strip()
        a = re.sub(r"^(?:[-•>]\s*)?(?:\*\*)?(?:formül|formul|cevap|yanıt|çözüm|excel)\s*(?:\*\*)?\s*[:：]\s*", "", a, flags=re.I)
        return a.strip().strip("`*").strip()

    for a in adaylar:  # 1) "=" ile başlayan satır / kod
        a = temiz(a)
        if a.startswith("=") and len(a) > 1:
            return _bitir(a)
    for a in adaylar:  # 2) "=" unutulmuş: SATIR doğrudan İŞLEV( ile başlıyor
        a = temiz(a)
        m = re.match(rf"({_AD_RE})\s*\(", a)
        if m and kanonik(m.group(1)):
            return _bitir("=" + a)
    m = re.search(rf"(=\s*{_AD_RE}\s*\(.*)", y)  # 3) metnin içinde
    if m:
        return _bitir(m.group(1))
    return None


def _bitir(f: str) -> str:
    f = _sondaki_aciklamayi_kes(f.strip())
    f = f.rstrip().rstrip("`*").rstrip()
    if f.endswith(".") and not re.search(r"\d\.$", f):
        f = f[:-1]
    return f.strip()


# ---------- Biçim kontrolleri ----------
def _dizesiz(f: str) -> str:
    return re.sub(r'"(?:[^"]|"")*"', '""', f)


def kullanilan_adlar(f: str) -> list[str]:
    return re.findall(rf"({_AD_RE})\s*\(", _dizesiz(f))


def turkce_ad_mi(f: str) -> bool:
    return all(tr_buyuk(a) in TR_AD for a in kullanilan_adlar(f))


def _cagri_argumanlari(s: str):
    """(ad, argüman metinleri) — dizesiz formülde parantez taraması."""
    out = []
    for m in re.finditer(rf"({_AD_RE})\s*\(", s):
        i, derin, bas, args = m.end(), 1, m.end(), []
        while i < len(s) and derin:
            c = s[i]
            if c == "(":
                derin += 1
            elif c == ")":
                derin -= 1
                if derin == 0:
                    args.append(s[bas:i])
            elif c == ";" and derin == 1:
                args.append(s[bas:i])
                bas = i + 1
            i += 1
        out.append((m.group(1), args))
    return out


def noktali_virgul_mu(f: str) -> bool:
    s = _dizesiz(f)
    for m in re.finditer(",", s):
        once, sonra = s[m.start() - 1: m.start()], s[m.end(): m.end() + 1]
        if not (once.isdigit() and sonra.isdigit()):
            return False  # ondalık olmayan virgül = argüman ayırıcı
    for ad, args in _cagri_argumanlari(s):
        k = kanonik(ad)
        if k in _EN_AZ_IKI and len(args) == 1 and "," in args[0]:
            return False  # "EĞER(A2>5,1,0)": virgüller sayı içinde gibi görünse de ayırıcı
    return True


# ---------- Küçük Excel yorumlayıcısı ----------
class XHata(Exception):
    def __init__(self, kod: str = "#DEĞER!"):
        super().__init__(kod)
        self.kod = kod


class Desteksiz(Exception):
    pass


def seri(d: dt.date) -> float:
    return float((d - EPOK).days)


def gun_of(n) -> dt.date:
    return EPOK + dt.timedelta(days=int(math.floor(_sayi(n))))


def _sut_no(h: str) -> int:
    n = 0
    for c in h.upper():
        n = n * 26 + ord(c) - 64
    return n


_AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
_AYLAR_K = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]
_GUNLER = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]


def _metinden_sayi(s: str):
    s = s.strip()
    if re.fullmatch(r"-?\d{1,3}(\.\d{3})+(,\d+)?", s):
        return float(s.replace(".", "").replace(",", "."))
    if re.fullmatch(r"-?\d+([.,]\d+)?", s):
        return float(s.replace(",", "."))
    m = re.fullmatch(r"(\d{1,2})[./](\d{1,2})[./](\d{4})", s)
    if m:
        try:
            return seri(dt.date(int(m[3]), int(m[2]), int(m[1])))
        except ValueError:
            return None
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", s)
    if m:
        return seri(dt.date(int(m[1]), int(m[2]), int(m[3])))
    return None


def _sayi(v) -> float:
    if v is None:
        return 0.0
    if isinstance(v, bool):
        return 1.0 if v else 0.0
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        n = _metinden_sayi(v)
        if n is None:
            raise XHata("#DEĞER!")
        return n
    raise XHata("#DEĞER!")


def _metin(v) -> str:
    if v is None:
        return ""
    if isinstance(v, bool):
        return "DOĞRU" if v else "YANLIŞ"
    if isinstance(v, (int, float)):
        if float(v).is_integer():
            return str(int(v))
        return f"{v:.15g}".replace(".", ",")
    return str(v)


def _sayi_mi(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _duzlestir(v) -> list:
    if isinstance(v, list):
        return [x for satir in v for x in satir]
    return [v]


def _harita(f, *vals):
    diziler = [v for v in vals if isinstance(v, list)]
    if not diziler:
        return f(*vals)
    sat, sut = len(diziler[0]), len(diziler[0][0])
    for d in diziler:
        if len(d) != sat or len(d[0]) != sut:
            if len(d) == 1 and len(d[0]) == 1:
                continue
            raise XHata("#YOK")

    def al(v, i, j):
        if not isinstance(v, list):
            return v
        if len(v) == 1 and len(v[0]) == 1:
            return v[0][0]
        return v[i][j]
    return [[f(*[al(v, i, j) for v in vals]) for j in range(sut)] for i in range(sat)]


def _karsilastir(a, b) -> int:
    if a is None:
        a = "" if isinstance(b, str) else (False if isinstance(b, bool) else 0.0)
    if b is None:
        b = "" if isinstance(a, str) else (False if isinstance(a, bool) else 0.0)
    sira = lambda v: 2 if isinstance(v, bool) else (1 if isinstance(v, str) else 0)  # noqa: E731
    if sira(a) != sira(b):
        return -1 if sira(a) < sira(b) else 1
    if isinstance(a, str):
        a, b = tr_kucuk(a), tr_kucuk(b)
    else:
        a, b = float(a), float(b)
        if abs(a - b) < 1e-9:
            return 0
    return (a > b) - (a < b)


def _esit(a, b) -> bool:
    return _karsilastir(a, b) == 0


def _joker(rhs: str):
    return re.compile("^" + re.escape(tr_kucuk(rhs)).replace(r"\*", ".*").replace(r"\?", ".").replace("~.*", r"\*") + "$", re.S)


def _kriter(k):
    if isinstance(k, list):
        k = k[0][0]
    if isinstance(k, bool):
        return lambda v: isinstance(v, bool) and v == k
    if _sayi_mi(k):
        return lambda v: _sayi_mi(v) and abs(v - k) < 1e-9
    k = _metin(k)
    m = re.match(r"(<>|<=|>=|<|>|=)?(.*)$", k, re.S)
    op, rhs = m.group(1) or "", m.group(2)
    rn = _metinden_sayi(rhs) if rhs.strip() else None
    if rn is not None:
        ops = {"": lambda v: _sayi_mi(v) and abs(v - rn) < 1e-9, "=": lambda v: _sayi_mi(v) and abs(v - rn) < 1e-9,
               "<>": lambda v: not (_sayi_mi(v) and abs(v - rn) < 1e-9),
               "<": lambda v: _sayi_mi(v) and v < rn - 1e-9, ">": lambda v: _sayi_mi(v) and v > rn + 1e-9,
               "<=": lambda v: _sayi_mi(v) and v <= rn + 1e-9, ">=": lambda v: _sayi_mi(v) and v >= rn - 1e-9}
        return ops[op]
    if rhs == "":
        if op == "<>":
            return lambda v: v is not None and v != ""
        return lambda v: v is None or v == ""
    rx = _joker(rhs)
    if op in ("", "="):
        return lambda v: isinstance(v, str) and bool(rx.match(tr_kucuk(v)))
    if op == "<>":
        return lambda v: not (isinstance(v, str) and rx.match(tr_kucuk(v)))
    rl = tr_kucuk(rhs)
    cmp = {"<": lambda a: a < rl, ">": lambda a: a > rl, "<=": lambda a: a <= rl, ">=": lambda a: a >= rl}[op]
    return lambda v: isinstance(v, str) and cmp(tr_kucuk(v))


def _yuvarla(x, n, mod=ROUND_HALF_UP) -> float:
    n = int(_sayi(n))
    d = Decimal(repr(float(x)))
    return float(d.quantize(Decimal(1).scaleb(-n), rounding=mod))


def _tarih(y, m, d) -> float:
    y, m, d = int(_sayi(y)), int(_sayi(m)), int(_sayi(d))
    y += (m - 1) // 12
    m = (m - 1) % 12 + 1
    return seri(dt.date(y, m, 1) + dt.timedelta(days=d - 1))


def _ay_ekle(d: dt.date, k: int) -> dt.date:
    t = d.year * 12 + d.month - 1 + k
    y, m = divmod(t, 12)
    return dt.date(y, m + 1, min(d.day, calendar.monthrange(y, m + 1)[1]))


def _metne_cevir(v, fmt) -> str:
    f = tr_kucuk(_metin(fmt))
    if f in ("aaaa", "mmmm"):
        return _AYLAR[gun_of(v).month - 1]
    if f in ("aaa", "mmm"):
        return _AYLAR_K[gun_of(v).month - 1]
    if f in ("gggg", "dddd"):
        return _GUNLER[gun_of(v).weekday()]
    if f in ("yyyy", "yyyy"):
        return str(gun_of(v).year)
    if f in ("aa", "mm"):
        return f"{gun_of(v).month:02d}"
    if f in ("gg.aa.yyyy", "dd.mm.yyyy"):
        return gun_of(v).strftime("%d.%m.%Y")
    m = re.fullmatch(r"(#\.##)?0(?:,(0+))?", f)
    if m:
        ond = len(m.group(2) or "")
        x = _yuvarla(_sayi(v), ond)
        s = f"{abs(x):,.{ond}f}" if m.group(1) else f"{abs(x):.{ond}f}"
        s = s.replace(",", "_").replace(".", ",").replace("_", ".")
        return ("-" if x < 0 else "") + s
    raise Desteksiz(f"METNEÇEVİR biçimi: {fmt}")


def _tr_baslik(s: str) -> str:
    return re.sub(r"[^\W\d_]+", lambda m: tr_buyuk(m.group(0)[0]) + tr_kucuk(m.group(0)[1:]), s)


_SAYFA = rf"(?:'[^']+'|{_AD_RE})!"
_HUCRE = r"\$?[A-Za-z]{1,3}\$?\d+"
_TOK = re.compile(
    rf"""(?P<ws>\s+)
|(?P<str>"(?:[^"]|"")*")
|(?P<ref>(?:{_SAYFA})?{_HUCRE}(?::{_HUCRE})?(?![\w(]))
|(?P<col>(?:{_SAYFA})?\$?[A-Za-z]{{1,3}}:\$?[A-Za-z]{{1,3}}(?![\w(]))
|(?P<num>\d+(?:,\d+)?(?:[eE][-+]?\d+)?)
|(?P<func>{_AD_RE}(?=\s*\())
|(?P<name>{_AD_RE})
|(?P<op><>|<=|>=|[-+*/^&=<>%();])""", re.X)


def _jetonla(f: str) -> list[tuple[str, str]]:
    out, i = [], 0
    while i < len(f):
        m = _TOK.match(f, i)
        if not m:
            raise Desteksiz(f"jeton: {f[i:i + 10]!r}")
        if m.lastgroup != "ws":
            out.append((m.lastgroup, m.group(0)))
        i = m.end()
    return out


class _Ayristirici:
    def __init__(self, t):
        self.t, self.i = t, 0

    def bak(self):
        return self.t[self.i] if self.i < len(self.t) else (None, None)

    def al(self):
        x = self.bak()
        self.i += 1
        return x

    def _ikili(self, alt, ops):
        a = alt()
        while self.bak()[0] == "op" and self.bak()[1] in ops:
            op = self.al()[1]
            a = ("ikili", op, a, alt())
        return a

    def ifade(self):
        return self._ikili(self.birlestir, ("=", "<>", "<", ">", "<=", ">="))

    def birlestir(self):
        return self._ikili(self.topla, ("&",))

    def topla(self):
        return self._ikili(self.carp, ("+", "-"))

    def carp(self):
        return self._ikili(self.us, ("*", "/"))

    def us(self):
        return self._ikili(self.tekli, ("^",))

    def tekli(self):
        if self.bak()[0] == "op" and self.bak()[1] in ("-", "+"):
            return ("tekli", self.al()[1], self.tekli())
        a = self.temel()
        while self.bak() == ("op", "%"):
            self.al()
            a = ("yuzde", a)
        return a

    def temel(self):
        k, x = self.al()
        if k == "num":
            return ("sabit", float(x.replace(",", ".")))
        if k == "str":
            return ("sabit", x[1:-1].replace('""', '"'))
        if k in ("ref", "col"):
            return ("ref", x)
        if k == "name":
            u = tr_buyuk(x)
            if u in ("DOĞRU", "TRUE"):
                return ("sabit", True)
            if u in ("YANLIŞ", "FALSE"):
                return ("sabit", False)
            raise Desteksiz(f"ad: {x}")
        if k == "func":
            ad = x
            if self.al() != ("op", "("):
                raise Desteksiz("parantez")
            args = []
            if self.bak() == ("op", ")"):
                self.al()
                return ("fonk", ad, args)
            while True:
                if self.bak() in (("op", ";"), ("op", ")")):
                    args.append(("bos",))
                else:
                    args.append(self.ifade())
                s = self.al()
                if s == ("op", ";"):
                    continue
                if s == ("op", ")"):
                    break
                raise Desteksiz("argüman")
            return ("fonk", ad, args)
        if (k, x) == ("op", "("):
            e = self.ifade()
            if self.al() != ("op", ")"):
                raise Desteksiz("parantez")
            return e
        raise Desteksiz(f"beklenmeyen: {x}")


def ayristir(f: str):
    f = f.strip()
    if f.startswith("="):
        f = f[1:]
    p = _Ayristirici(_jetonla(f))
    a = p.ifade()
    if p.i != len(p.t):
        raise Desteksiz("fazla jeton")
    return a


def _tablo_yukle(sayfalar: dict) -> dict:
    T = {}
    for ad, sutunlar in sayfalar.items():
        h = {}
        for sut, degerler in sutunlar.items():
            for i, v in enumerate(degerler):
                if v is None:
                    continue
                if isinstance(v, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
                    v = seri(dt.date.fromisoformat(v))
                elif isinstance(v, int) and not isinstance(v, bool):
                    v = float(v)
                h[(i + 1, _sut_no(sut))] = v
        T[ad] = h
    return T


class Degerlendirici:
    def __init__(self, sayfalar: dict, aktif: str = "Sayfa1"):
        self.T = _tablo_yukle(sayfalar)
        self.aktif = aktif

    def _sayfa(self, ad: str | None) -> dict:
        if ad is None:
            return self.T.setdefault(self.aktif, {})
        ad = ad.strip("'")
        for k in self.T:
            if tr_kucuk(k) == tr_kucuk(ad):
                return self.T[k]
        raise XHata("#BAŞV!")

    def ref(self, x: str):
        sayfa = None
        if "!" in x:
            sayfa, x = x.rsplit("!", 1)
        h = self._sayfa(sayfa)
        x = x.replace("$", "")
        parca = x.split(":")
        m1 = re.fullmatch(r"([A-Za-z]+)(\d*)", parca[0])
        if len(parca) == 1:
            return h.get((int(m1[2]), _sut_no(m1[1])))
        m2 = re.fullmatch(r"([A-Za-z]+)(\d*)", parca[1])
        c1, c2 = _sut_no(m1[1]), _sut_no(m2[1])
        if m1[2]:
            r1, r2 = int(m1[2]), int(m2[2])
        else:
            r1, r2 = 1, max([r for (r, _c) in h] or [1])
        r1, r2, c1, c2 = min(r1, r2), max(r1, r2), min(c1, c2), max(c1, c2)
        # Dev aralıklar (ör. A1:XFD1048576) belleği patlatmasın: dolu bölgenin dışı zaten boş, oraya kadar kırp.
        r2 = min(r2, max([r for (r, _c) in h] or [1]) + 1)
        c2 = min(c2, max([c for (_r, c) in h] or [1]) + 1)
        if (r2 - r1 + 1) * (c2 - c1 + 1) > 200_000:
            raise XHata("#SAYI!")
        return [[h.get((r, c)) for c in range(c1, c2 + 1)] for r in range(r1, r2 + 1)]

    def ev(self, n):
        t = n[0]
        if t == "sabit":
            return n[1]
        if t == "bos":
            return None
        if t == "ref":
            return self.ref(n[1])
        if t == "tekli":
            v = self.ev(n[2])
            return _harita(lambda a: -_sayi(a) if n[1] == "-" else _sayi(a), v)
        if t == "yuzde":
            return _harita(lambda a: _sayi(a) / 100, self.ev(n[1]))
        if t == "ikili":
            return self.ikili(n[1], self.ev(n[2]), self.ev(n[3]))
        if t == "fonk":
            return self.fonk(n[1], n[2])
        raise Desteksiz(t)

    @staticmethod
    def ikili(op, a, b):
        def f(x, y):
            if op == "&":
                return _metin(x) + _metin(y)
            if op in ("=", "<>", "<", ">", "<=", ">="):
                c = _karsilastir(x, y)
                return {"=": c == 0, "<>": c != 0, "<": c < 0, ">": c > 0, "<=": c <= 0, ">=": c >= 0}[op]
            x, y = _sayi(x), _sayi(y)
            if op == "+":
                return x + y
            if op == "-":
                return x - y
            if op == "*":
                return x * y
            if op == "/":
                if y == 0:
                    raise XHata("#SAYI/0!")
                return x / y
            if op == "^":
                return x ** y
            raise Desteksiz(op)
        return _harita(f, a, b)

    # --- işlevler ---
    def fonk(self, ad: str, args: list):
        k = kanonik(ad)
        if k is None:
            raise Desteksiz(f"bilinmeyen işlev {ad}")
        E = self.ev
        if k == "IF":
            c = E(args[0])
            evet = args[1] if len(args) > 1 else ("sabit", True)
            hayir = args[2] if len(args) > 2 else ("sabit", False)
            if isinstance(c, list):
                return _harita(lambda cc, e, h: e if _dogru_mu(cc) else h, c, E(evet), E(hayir))
            sec = evet if _dogru_mu(c) else hayir
            v = E(sec)
            return 0.0 if sec[0] == "bos" else v
        if k == "IFS":
            for i in range(0, len(args) - 1, 2):
                if _dogru_mu(E(args[i])):
                    return E(args[i + 1])
            raise XHata("#YOK")
        if k in ("IFERROR", "IFNA"):
            try:
                v = E(args[0])
                return v
            except XHata as h:
                if k == "IFNA" and h.kod != "#YOK":
                    raise
                return E(args[1]) if len(args) > 1 and args[1][0] != "bos" else ""
        if k == "ISERROR":
            try:
                E(args[0])
                return False
            except XHata:
                return True
        if k == "ISNA":
            try:
                E(args[0])
                return False
            except XHata as h:
                return h.kod == "#YOK"
        a = [E(x) for x in args]
        return self._eager(k, a, args)

    def _eager(self, k, a, ham):  # noqa: C901
        n = len(a)
        if k == "SUM":
            return sum(_sayilar(a))
        if k == "AVERAGE":
            s = _sayilar(a)
            if not s:
                raise XHata("#SAYI/0!")
            return sum(s) / len(s)
        if k in ("MAX", "MIN"):
            s = _sayilar(a)
            return (max if k == "MAX" else min)(s) if s else 0.0
        if k == "MEDIAN":
            s = sorted(_sayilar(a))
            if not s:
                raise XHata("#SAYI!")
            m = len(s) // 2
            return s[m] if len(s) % 2 else (s[m - 1] + s[m]) / 2
        if k == "COUNT":
            return float(len(_sayilar(a)))
        if k == "COUNTA":
            return float(sum(1 for v in a for x in _duzlestir(v) if x is not None))
        if k == "COUNTBLANK":
            return float(sum(1 for x in _duzlestir(a[0]) if x is None or x == ""))
        if k == "AND":
            return all(_dogru_mu(x) for v in a for x in _duzlestir(v) if x is not None)
        if k == "OR":
            return any(_dogru_mu(x) for v in a for x in _duzlestir(v) if x is not None)
        if k == "NOT":
            return _harita(lambda x: not _dogru_mu(x), a[0])
        if k == "ISBLANK":
            return _harita(lambda x: x is None, a[0])
        if k == "ISNUMBER":
            return _harita(_sayi_mi, a[0])
        if k == "ISTEXT":
            return _harita(lambda x: isinstance(x, str), a[0])
        if k == "EXACT":
            return _harita(lambda x, y: _metin(x) == _metin(y), a[0], a[1])
        if k in ("COUNTIF", "COUNTIFS", "SUMIF", "SUMIFS", "AVERAGEIF", "AVERAGEIFS", "MAXIFS", "MINIFS"):
            return self._kosullu(k, a)
        if k == "VLOOKUP":
            tablo = a[1] if isinstance(a[1], list) else [[a[1]]]
            sut = int(_sayi(a[2]))
            yaklasik = True if n < 4 else _dogru_mu(a[3])
            if sut < 1 or sut > len(tablo[0]):
                raise XHata("#BAŞV!")
            satir = _bul([r[0] for r in tablo], a[0], 1 if yaklasik else 0)
            return tablo[satir][sut - 1]
        if k == "XLOOKUP":
            ara = _duzlestir(a[1])
            mod = int(_sayi(a[4])) if n > 4 and a[4] is not None else 0
            try:
                i = _bul(ara, a[0], {0: 0, 2: 0, -1: -2, 1: 2}.get(mod, 0))
            except XHata:
                if n > 3 and a[3] is not None:
                    return a[3]
                raise
            don = a[2] if isinstance(a[2], list) else [[a[2]]]
            if len(don) == len(ara):
                return don[i][0] if len(don[0]) == 1 else [don[i]]
            return don[0][i]
        if k == "INDEX":
            d = a[0] if isinstance(a[0], list) else [[a[0]]]
            r = int(_sayi(a[1])) if n > 1 and a[1] is not None else 0
            c = int(_sayi(a[2])) if n > 2 and a[2] is not None else 0
            if c == 0 and len(d) == 1 and len(d[0]) > 1 and n < 3:
                r, c = 1, r
            r, c = r or 1, c or 1
            if r > len(d) or c > len(d[0]):
                raise XHata("#BAŞV!")
            return d[r - 1][c - 1]
        if k == "MATCH":
            tip = int(_sayi(a[2])) if n > 2 else 1
            return float(_bul(_duzlestir(a[1]), a[0], tip) + 1)
        if k == "XMATCH":
            return float(_bul(_duzlestir(a[1]), a[0], 0) + 1)
        if k == "CHOOSE":
            i = int(_sayi(a[0]))
            if i < 1 or i >= n:
                raise XHata("#DEĞER!")
            return a[i]
        if k == "CONCATENATE":
            return _harita(lambda *xs: "".join(_metin(x) for x in xs), *a)
        if k == "CONCAT":
            return "".join(_metin(x) for v in a for x in _duzlestir(v))
        if k == "TEXTJOIN":
            ayr, bos_atla = _metin(a[0]), _dogru_mu(a[1])
            xs = [_metin(x) for v in a[2:] for x in _duzlestir(v)]
            return ayr.join(x for x in xs if x != "" or not bos_atla)
        if k == "TEXT":
            return _harita(_metne_cevir, a[0], a[1])
        if k == "VALUE":
            return _harita(lambda x: _sayi(x), a[0])
        if k in ("LEFT", "RIGHT"):
            say = a[1] if n > 1 else 1.0
            if k == "LEFT":
                return _harita(lambda x, s: _metin(x)[:int(_sayi(s))], a[0], say)
            return _harita(lambda x, s: _metin(x)[len(_metin(x)) - int(_sayi(s)):] if int(_sayi(s)) else "", a[0], say)
        if k == "MID":
            return _harita(lambda x, b, s: _metin(x)[int(_sayi(b)) - 1: int(_sayi(b)) - 1 + int(_sayi(s))], a[0], a[1], a[2])
        if k == "LEN":
            return _harita(lambda x: float(len(_metin(x))), a[0])
        if k in ("FIND", "SEARCH"):
            def bul(aranan, metin, bas=1.0):
                m_, s_ = _metin(metin), _metin(aranan)
                if k == "SEARCH":
                    m_, s_ = tr_kucuk(m_), tr_kucuk(s_)
                i = m_.find(s_, int(_sayi(bas)) - 1)
                if i < 0:
                    raise XHata("#DEĞER!")
                return float(i + 1)
            return _harita(bul, *a[:3])
        if k == "SUBSTITUTE":
            if n > 3:
                raise Desteksiz("YERİNEKOY 4. argüman")
            return _harita(lambda x, e, y: _metin(x).replace(_metin(e), _metin(y)) if _metin(e) else _metin(x), a[0], a[1], a[2])
        if k == "UPPER":
            return _harita(lambda x: tr_buyuk(_metin(x)), a[0])
        if k == "LOWER":
            return _harita(lambda x: tr_kucuk(_metin(x)), a[0])
        if k == "PROPER":
            return _harita(lambda x: _tr_baslik(_metin(x)), a[0])
        if k == "TRIM":
            return _harita(lambda x: re.sub(" +", " ", _metin(x).strip(" ")), a[0])
        if k == "ROUND":
            return _harita(lambda x, d: _yuvarla(_sayi(x), d), a[0], a[1] if n > 1 else 0.0)
        if k == "ROUNDUP":
            return _harita(lambda x, d: _yuvarla(_sayi(x), d, ROUND_UP), a[0], a[1] if n > 1 else 0.0)
        if k == "ROUNDDOWN":
            return _harita(lambda x, d: _yuvarla(_sayi(x), d, ROUND_DOWN), a[0], a[1] if n > 1 else 0.0)
        if k == "INT":
            return _harita(lambda x: float(math.floor(_sayi(x))), a[0])
        if k == "MOD":
            return _harita(lambda x, y: _sayi(x) - _sayi(y) * math.floor(_sayi(x) / _sayi(y)), a[0], a[1])
        if k == "ABS":
            return _harita(lambda x: abs(_sayi(x)), a[0])
        if k == "POWER":
            return _harita(lambda x, y: _sayi(x) ** _sayi(y), a[0], a[1])
        if k == "SQRT":
            return _harita(lambda x: math.sqrt(_sayi(x)), a[0])
        if k == "PRODUCT":
            return math.prod(_sayilar(a))
        if k == "SUMPRODUCT":
            ds = [v if isinstance(v, list) else [[v]] for v in a]
            duz = [_duzlestir(d) for d in ds]
            if len({len(d) for d in duz}) != 1:
                raise XHata("#DEĞER!")
            t = 0.0
            for i in range(len(duz[0])):
                p = 1.0
                for d in duz:
                    x = d[i]
                    p *= x if _sayi_mi(x) else 0.0
                t += p
            return t
        if k in ("LARGE", "SMALL"):
            s = sorted(_sayilar([a[0]]), reverse=(k == "LARGE"))
            i = int(_sayi(a[1]))
            if i < 1 or i > len(s):
                raise XHata("#SAYI!")
            return s[i - 1]
        if k == "TODAY":
            return seri(BUGUN)
        if k == "NOW":
            return seri(BUGUN) + 0.5
        if k == "DATE":
            return _harita(_tarih, a[0], a[1], a[2])
        if k == "YEAR":
            return _harita(lambda x: float(gun_of(x).year), a[0])
        if k == "MONTH":
            return _harita(lambda x: float(gun_of(x).month), a[0])
        if k == "DAY":
            return _harita(lambda x: float(gun_of(x).day), a[0])
        if k == "WEEKDAY":
            tip = int(_sayi(a[1])) if n > 1 else 1

            def hg(x):
                w = gun_of(x).weekday()  # Pzt=0
                if tip == 2:
                    return float(w + 1)
                if tip == 3:
                    return float(w)
                return float((w + 1) % 7 + 1)
            return _harita(hg, a[0])
        if k == "EOMONTH":
            def sa(x, m):
                d = _ay_ekle(gun_of(x).replace(day=1), int(_sayi(m)))
                return seri(d.replace(day=calendar.monthrange(d.year, d.month)[1]))
            return _harita(sa, a[0], a[1])
        if k == "EDATE":
            return _harita(lambda x, m: seri(_ay_ekle(gun_of(x), int(_sayi(m)))), a[0], a[1])
        if k == "DAYS":
            return _harita(lambda b, s: float(math.floor(_sayi(b)) - math.floor(_sayi(s))), a[0], a[1])
        if k == "DATEDIF":
            return _harita(_etarihli, a[0], a[1], a[2])
        if k == "YEARFRAC":
            return _harita(_yiloran, a[0], a[1])
        if k == "NETWORKDAYS":
            tatil = {math.floor(_sayi(x)) for x in _duzlestir(a[2])} if n > 2 and a[2] is not None else set()
            b, s = gun_of(a[0]), gun_of(a[1])
            isaret = 1
            if s < b:
                b, s, isaret = s, b, -1
            say = sum(1 for i in range((s - b).days + 1)
                      if (b + dt.timedelta(days=i)).weekday() < 5 and seri(b + dt.timedelta(days=i)) not in tatil)
            return float(isaret * say)
        raise Desteksiz(f"desteklenmeyen işlev {k}")

    def _kosullu(self, k, a):
        if k in ("COUNTIF", "SUMIF", "AVERAGEIF"):
            ciftler = [(a[0], a[1])]
            hedef = a[2] if len(a) > 2 and a[2] is not None else a[0]
        elif k == "COUNTIFS":
            ciftler = [(a[i], a[i + 1]) for i in range(0, len(a) - 1, 2)]
            hedef = None
        else:
            hedef = a[0]
            ciftler = [(a[i], a[i + 1]) for i in range(1, len(a) - 1, 2)]
        duzler = [(_duzlestir(r), _kriter(c)) for r, c in ciftler]
        uzun = len(duzler[0][0])
        if any(len(d) != uzun for d, _ in duzler):
            raise XHata("#DEĞER!")
        sec = [i for i in range(uzun) if all(p(d[i]) for d, p in duzler)]
        if k in ("COUNTIF", "COUNTIFS"):
            return float(len(sec))
        h = _duzlestir(hedef)
        vals = [h[i] for i in sec if i < len(h) and _sayi_mi(h[i])]
        if k in ("SUMIF", "SUMIFS"):
            return float(sum(vals))
        if k in ("AVERAGEIF", "AVERAGEIFS"):
            if not vals:
                raise XHata("#SAYI/0!")
            return sum(vals) / len(vals)
        if not vals:
            return 0.0
        return max(vals) if k == "MAXIFS" else min(vals)


def _dogru_mu(v) -> bool:
    if isinstance(v, list):
        v = v[0][0]
    if isinstance(v, str):
        u = tr_buyuk(v)
        if u in ("DOĞRU", "TRUE"):
            return True
        if u in ("YANLIŞ", "FALSE"):
            return False
        raise XHata("#DEĞER!")
    return bool(_sayi(v))


def _sayilar(args) -> list[float]:
    out = []
    for v in args:
        if isinstance(v, list):
            out += [float(x) for x in _duzlestir(v) if _sayi_mi(x)]
        elif v is None:
            continue
        else:
            out.append(_sayi(v))
    return out


def _bul(dizi: list, aranan, tip: int) -> int:
    """tip 0: tam eşleşme (metinde joker); 1: ≤ en büyük (sıralı); -1: ≥ en küçük; 2: ≥ en küçük (sırasız); -2: ≤ en büyük (sırasız)."""
    if isinstance(aranan, list):
        aranan = aranan[0][0]
    if tip == 0:
        if isinstance(aranan, str) and re.search(r"[*?]", aranan):
            rx = _joker(aranan)
            for i, x in enumerate(dizi):
                if isinstance(x, str) and rx.match(tr_kucuk(x)):
                    return i
        for i, x in enumerate(dizi):
            if x is not None and _esit(x, aranan):
                return i
        raise XHata("#YOK")
    aday = None
    for i, x in enumerate(dizi):
        if x is None or isinstance(x, bool) != isinstance(aranan, bool) or isinstance(x, str) != isinstance(aranan, str):
            continue
        c = _karsilastir(x, aranan)
        if tip in (1, -2) and c <= 0:
            if aday is None or _karsilastir(x, dizi[aday]) >= 0:
                aday = i
        elif tip in (-1, 2) and c >= 0:
            if aday is None or _karsilastir(x, dizi[aday]) <= 0:
                aday = i
    if aday is None:
        raise XHata("#YOK")
    return aday


def _etarihli(b, s, birim) -> float:
    d1, d2 = gun_of(b), gun_of(s)
    if d2 < d1:
        raise XHata("#SAYI!")
    u = tr_kucuk(_metin(birim))
    ay = (d2.year - d1.year) * 12 + d2.month - d1.month - (1 if d2.day < d1.day else 0)
    if u == "y":
        return float(ay // 12)
    if u == "m":
        return float(ay)
    if u == "d":
        return float((d2 - d1).days)
    if u == "ym":
        return float(ay % 12)
    raise Desteksiz(f"ETARİHLİ birimi {u}")


def _yiloran(b, s) -> float:  # esas 0 (ABD 30/360)
    d1, d2 = sorted([gun_of(b), gun_of(s)])
    g1, g2 = min(d1.day, 30), d2.day
    if g2 == 31 and g1 == 30:
        g2 = 30
    return ((d2.year - d1.year) * 360 + (d2.month - d1.month) * 30 + (g2 - g1)) / 360


def formul_calistir(f: str, sayfalar: dict, degistir: dict | None = None):
    sf = json.loads(json.dumps(sayfalar))
    for hucre, v in (degistir or {}).items():
        sayfa, h = hucre.split("!") if "!" in hucre else ("Sayfa1", hucre)
        m = re.fullmatch(r"([A-Z]+)(\d+)", h)
        sut = sf.setdefault(sayfa, {}).setdefault(m[1], [])
        r = int(m[2])
        while len(sut) < r:
            sut.append(None)
        sut[r - 1] = v
    d = Degerlendirici(sf)
    v = d.ev(ayristir(f))
    while isinstance(v, list) and len(v) == 1 and len(v[0]) == 1:
        v = v[0][0]
    return v


def _beklenene_uyar(v, b) -> bool:
    if isinstance(v, list):
        return False
    if b is None or b == "":
        return v is None or v == ""
    if isinstance(b, bool):
        return isinstance(v, bool) and v == b
    if isinstance(b, (int, float)):
        return _sayi_mi(v) and abs(v - b) <= 1e-6 * max(1.0, abs(b))
    return isinstance(v, str) and v.strip() == str(b).strip()


def sonuc_dogru_mu(f: str, oge: dict) -> tuple[bool, str]:
    try:
        for t in oge["testler"]:
            v = formul_calistir(f, oge["sayfalar"], t.get("degistir"))
            if not _beklenene_uyar(v, t["beklenen"]):
                return False, f"beklenen {t['beklenen']!r}, çıkan {v!r}"
        return True, ""
    except XHata as h:
        return False, h.kod
    except Desteksiz as d:
        return False, f"desteksiz: {d}"
    except (ValueError, OverflowError, ZeroDivisionError, IndexError, KeyError, TypeError, RecursionError) as e:
        return False, f"hata: {type(e).__name__}"


def kural_puan(oge: dict, yanit: str) -> dict:
    f = formul_ayikla(yanit)
    if not f:
        return {"basari": 0.0, "formul_var": 0, "turkce_ad": 0, "noktali_virgul": 0, "dogru_fonksiyon": 0, "dogru_sonuc": 0}
    turkce = turkce_ad_mi(f)
    nv = noktali_virgul_mu(f)
    beklenen = {kanonik(x) for x in oge["beklenen_fonksiyonlar"]}
    kullanilan = {kanonik(x) for x in kullanilan_adlar(f)}
    dogru_fonk = bool(beklenen & kullanilan)
    p = {"formul_var": 1, "turkce_ad": int(turkce), "noktali_virgul": int(nv), "dogru_fonksiyon": int(dogru_fonk)}
    if oge.get("testler"):
        ok, neden = sonuc_dogru_mu(f, oge)
        p["dogru_sonuc"] = int(ok)
        p["desteklenmeyen"] = int(neden.startswith("desteksiz"))
        anlam = ok
    else:
        anlam = dogru_fonk
    p["basari"] = float(turkce and nv and anlam)
    return p


if __name__ == "__main__":
    print(f"{AD}: {len(OGELER)} öğe")
    assert len(OGELER) == 30 and len({o["id"] for o in OGELER}) == 30
    # 1) altın formüller kendi tablolarında doğru sonucu vermeli
    for o in OGELER:
        ok, neden = sonuc_dogru_mu(o["altin"], o)
        assert ok, (o["id"], o["altin"], neden)
        for alt in o.get("alternatifler", []):
            ok, neden = sonuc_dogru_mu(alt, o)
            assert ok, (o["id"], "alternatif", alt, neden)
    gurultu = [
        lambda f: f,
        lambda f: f"```excel\n{f}\n```",
        lambda f: f"Formül: {f}\n\nBu formül istenen sonucu verir; aralıkları kendi tablonuza göre uyarlayın.",
        lambda f: f"Elbette! İşte formül:\n\n`{f}`\n\nAçıklama: hücre başvurularını değiştirebilirsiniz.",
        lambda f: f"**{f}**",
        lambda f: f"```\n{f}\n```\nNot: Türkçe Excel'de ayırıcı olarak noktalı virgül kullanılır.",
        lambda f: f"{f} formülünü kullanabilirsiniz.",
    ]
    for i, g in enumerate(gurultu):
        ps = [kural_puan(o, g(o["altin"])) for o in OGELER]
        ort = sum(p["basari"] for p in ps) / len(ps)
        print(f"  altın (gürültü {i}): basari={ort:.3f}")
        assert ort >= 0.9, [(o["id"], p) for o, p in zip(OGELER, ps) if p["basari"] < 1]
    for o in OGELER:  # alternatif doğru yazımlar da tam puan almalı
        for alt in o.get("alternatifler", []):
            assert kural_puan(o, alt)["basari"] == 1.0, (o["id"], alt)

    # 2) bozuk cevaplar: İngilizce ad + virgül; Türkçe ama virgüllü; anlamca yanlış; formül yok
    def ingilizce(f: str) -> str:
        def degis(m):
            k = kanonik(m.group(1))
            ens = [e for kk, _, es in _ADLAR if kk == k for e in es]
            return (ens[0] if ens else m.group(1)) + "("
        f = re.sub(rf"({_AD_RE})\s*\(", degis, f)
        f = re.sub(r'(?<=[^\d]);|;(?=[^\d])', ",", f).replace(";", ",")
        return f.replace("YANLIŞ", "FALSE").replace("DOĞRU", "TRUE")

    bozuklar = {
        "ingilizce": lambda o: ingilizce(o["altin"]),
        "virgullu": lambda o: o["altin"].replace(";", ","),
        "yanlis_mantik": lambda o: o["yanlis"],
        "formul_yok": lambda o: "Bunu yapmak için ilgili sütunu seçip Veri menüsünden filtre uygulayabilirsiniz.",
    }
    for ad, b in bozuklar.items():
        kume = [o for o in OGELER if ad != "virgullu" or ";" in o["altin"]]  # tek argümanlı formülde virgül farkı yok
        ps = [kural_puan(o, b(o)) for o in kume]
        ort = sum(p["basari"] for p in ps) / len(ps)
        print(f"  bozuk ({ad}, n={len(kume)}): basari={ort:.3f}")
        assert ort <= 0.05, [(o["id"], b(o)) for o, p in zip(kume, ps) if p["basari"] > 0]
    # İngilizce adlı formül biçim kontrollerinde düşmeli ama mantığı değerlendirilebilir olmalı
    p = kural_puan(OGELER[0], "=COUNTIF(B2:B11;\">1000\")")
    assert p["turkce_ad"] == 0 and p["noktali_virgul"] == 1 and p["basari"] == 0, p
    p = kural_puan(OGELER[0], "=EĞERSAY(B2:B11,\">1000\")")
    assert p["noktali_virgul"] == 0 and p["turkce_ad"] == 1, p
    assert noktali_virgul_mu("=EĞER(A2>5,1,0)") is False
    assert noktali_virgul_mu("=YUVARLA(B2*1,2;2)") is True
    print("öz sınama tamam")
