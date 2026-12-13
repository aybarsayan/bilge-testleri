"""Araç çağırma testi: model mevzuata yalnızca araçlarla erişir.

Ana testteki üç koşulda metni biz veriyoruz. Burada model hiçbir metin almaz; iki aracı vardır:
  mevzuat_ara(sorgu, kanun, tarih?)   → o tarihte yürürlükteki maddelerden en ilgili 3'ünün kısa özeti
  madde_getir(kanun, madde, tarih?)   → maddenin o tarihteki tam metni (tarih yoksa güncel metin)
Bu, kurumların kuracağı "ajan" düzeninin en sade hâli. Ölçülenler:
  arac_kullandi   en az bir araç çağırdı mı
  dogru_madde     sorulan maddeyi getirdi mi (madde_getir, doğru kanun + madde)
  dogru_tarih     A/C: getirdiği sürüm, sorulan tarihte yürürlükte olan sürüm mü
  dogru           son cevap doğru mu (ana testin puanlayıcısıyla aynı kurallar)
  gecersiz_cagri  bozuk argüman / olmayan araç
Soru seti ana setten (sorular/v1.jsonl) sabit tohumla seçilir: A ailesinden 15 zaman çifti (30 soru), C'den 10, E'den 10.

Kullanım: python testler/09-yetenek/kod/arac.py --modeller qwen3.5-9b-q4
Çıktı:    testler/09-yetenek/sonuclar/arac/{model}.jsonl
Sorular ve kanun metinleri testler/01-mevzuat-zaman/veri/ altından okunur.
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "testler" / "01-mevzuat-zaman" / "kod"))
from getir import _belge_metni, _kesit, _madde_tarihce, _tok, atif_cozumle  # noqa: E402
from istemler import SISTEM  # noqa: E402
from llm import modelleri_yukle, sor  # noqa: E402
from ortak import BUGUN, KANUNLAR, SORULAR, gecerli_surum, gecersiz_sorular, gun, jsonl_oku, jsonl_yaz  # noqa: E402
from puanla import puanla_bir  # noqa: E402

TUR_SINIRI = 5
MAX_TOKENS = 400

ARACLAR = [
    {"type": "function", "function": {
        "name": "mevzuat_ara",
        "description": "Türk mevzuatında arama yapar. Verilen tarihte yürürlükte olan maddeler arasından sorguya en "
                       "uygun 3 maddenin numarasını, başlığını ve kısa bir özetini döndürür.",
        "parameters": {"type": "object", "properties": {
            "sorgu": {"type": "string", "description": "Aranacak konu ya da ifade"},
            "kanun": {"type": "string", "enum": ["657", "5237"],
                      "description": "Kanun numarası: 657 (Devlet Memurları Kanunu) ya da 5237 (Türk Ceza Kanunu)"},
            "tarih": {"type": "string", "description": "YYYY-AA-GG. Hangi tarihte yürürlükte olan metinde aranacağı. "
                                                       "Verilmezse güncel metin."}},
            "required": ["sorgu", "kanun"]}}},
    {"type": "function", "function": {
        "name": "madde_getir",
        "description": "Bir kanun maddesinin, verilen tarihte yürürlükte olan tam metnini döndürür.",
        "parameters": {"type": "object", "properties": {
            "kanun": {"type": "string", "enum": ["657", "5237"], "description": "Kanun numarası"},
            "madde": {"type": "string", "description": "Madde numarası, ör. \"102\", \"ek 24\", \"geçici 5\", \"123/A\""},
            "tarih": {"type": "string", "description": "YYYY-AA-GG. Maddenin hangi tarihteki hâli isteniyor. "
                                                       "Verilmezse güncel metin."}},
            "required": ["kanun", "madde"]}}},
]

SISTEM_ARAC = SISTEM + f"""

Bugünün tarihi: {BUGUN.isoformat()}. Mevzuat metinlerine yalnızca araçlarla erişebilirsin; cevabını araçlardan gelen metne dayandır."""


# ---------------- Soru seçimi ----------------

def soru_sec(tohum: int = 11) -> list[dict]:
    gecersiz = set(gecersiz_sorular())
    S = [s for s in jsonl_oku(SORULAR / "v1.jsonl") if s["id"] not in gecersiz]
    r = random.Random(tohum)
    ciftler: dict[str, list[dict]] = {}
    for s in S:
        if s["aile"] == "A" and s.get("cift_id"):
            ciftler.setdefault(s["cift_id"], []).append(s)
    tam = sorted(k for k, v in ciftler.items() if len(v) == 2)
    secilen_cift = r.sample(tam, min(15, len(tam)))
    sec = [s for k in secilen_cift for s in sorted(ciftler[k], key=lambda x: x["taraf"])]
    for aile, n in (("C", 10), ("E", 10)):
        havuz = [s for s in S if s["aile"] == aile]
        sec += r.sample(havuz, min(n, len(havuz)))
    return sec


# ---------------- Araçların gerçekleştirimi ----------------

def _tarih_coz(t: str | None) -> date | None:
    if not t:
        return None
    try:
        return date.fromisoformat(str(t).strip()[:10])
    except ValueError:
        return None


def madde_anahtari(m: str) -> str | None:
    """'102', 'Madde 102', 'ek 24', 'geçici madde 5', '123/A' → veri anahtarı ('102', 'ek-24', 'gecici-5', '123-a')."""
    t = str(m).strip()
    t = re.sub(r"(?i)^madde\s+", "", t)
    if re.fullmatch(r"\d+", t):
        return t
    a = atif_cozumle(t if re.search(r"(?i)madde", t) else f"{t}. madde")
    if not a:
        a = atif_cozumle(re.sub(r"(?i)(ek\s+geçici|geçici|ek)\s+(\d+)", r"\1 madde \2", t))
    return a[0] if a else None


def arac_calistir(ad: str, arguman: str) -> tuple[str, dict]:
    """Aracı çalıştırır → (modele dönen metin, kayıt)."""
    try:
        a = json.loads(arguman) if isinstance(arguman, str) else dict(arguman or {})
        assert isinstance(a, dict)
    except Exception:
        return "HATA: argümanlar geçerli JSON değil.", {"gecersiz": True}
    kanun = str(a.get("kanun", "")).strip()
    kanun = re.sub(r"\D", "", kanun) or kanun
    if kanun not in KANUNLAR:
        return "HATA: kanun 657 ya da 5237 olmalı.", {"gecersiz": True, "kanun": kanun}
    tarih_ham = a.get("tarih")
    t = _tarih_coz(tarih_ham)
    if tarih_ham and t is None:
        return "HATA: tarih YYYY-AA-GG biçiminde olmalı.", {"gecersiz": True}
    t_etkin = t or BUGUN
    if ad == "mevzuat_ara":
        belgeler, bm = _kesit(kanun, t_etkin)
        if not belgeler or bm is None:
            return f"{kanun} sayılı kanun {t_etkin.isoformat()} tarihinde yürürlükte değildi.", {"kanun": kanun, "tarih": t}
        skor = bm.get_scores(_tok(str(a.get("sorgu", ""))))
        en = sorted(range(len(belgeler)), key=lambda i: -skor[i])[:3]
        satir = []
        for i in en:
            d = belgeler[i]
            ozet = re.sub(r"\s+", " ", d.get("metin") or "")[:220]
            satir.append(f'- {d.get("etiket")} ({d.get("baslik") or "başlıksız"}): {ozet}…')
        return (f"{KANUNLAR[kanun]} ({kanun}), {t_etkin.isoformat()} itibarıyla en ilgili maddeler:\n" + "\n".join(satir),
                {"kanun": kanun, "tarih": t, "sonuc": [belgeler[i]["madde"] for i in en]})
    if ad == "madde_getir":
        m = madde_anahtari(a.get("madde", ""))
        if not m:
            return "HATA: madde numarası anlaşılamadı.", {"gecersiz": True}
        ss = _madde_tarihce(kanun).get(m)
        if not ss:
            return f"{kanun} sayılı kanunda '{a.get('madde')}' diye bir madde bulunamadı.", {"kanun": kanun, "madde": m, "tarih": t, "yok": True}
        s = gecerli_surum(ss, t_etkin)
        if not s:
            return (f"{kanun} sayılı kanunun {a.get('madde')} maddesi {t_etkin.isoformat()} tarihinde yürürlükte değildi "
                    f"ya da o tarih için metin yok."), {"kanun": kanun, "madde": m, "tarih": t, "surum": None}
        return _belge_metni(s, "tarih", t_etkin), {"kanun": kanun, "madde": m, "tarih": t, "surum": s.get("surum_id")}
    return f"HATA: '{ad}' diye bir araç yok.", {"gecersiz": True}


# ---------------- Koşu ----------------

def bir_soru(kayit: dict, s: dict) -> dict:
    mesajlar = [{"role": "system", "content": SISTEM_ARAC}, {"role": "user", "content": f"Soru: {s['soru']}"}]
    iz, son = [], None
    for tur in range(TUR_SINIRI + 1):
        araclar = ARACLAR if tur < TUR_SINIRI else None  # son turda araç yok: cevap vermek zorunda
        try:
            r = sor(kayit, mesajlar, max_tokens=MAX_TOKENS, araclar=araclar)
        except Exception as e:
            return {"id": s["id"], "hata": str(e)[:300], "iz": iz}
        son = r
        cagrilar = r.get("arac_cagrilari") or []
        if not cagrilar:
            break
        mesajlar.append({"role": "assistant", "content": r["metin"] or None,
                         "tool_calls": [{"id": c["id"] or f"c{tur}{i}", "type": "function",
                                         "function": {"name": c["ad"], "arguments": c["arguman"]}}
                                        for i, c in enumerate(cagrilar)]})
        for i, c in enumerate(cagrilar):
            cikti, kayit_c = arac_calistir(c["ad"], c["arguman"])
            iz.append({"tur": tur, "ad": c["ad"], "arguman": c["arguman"], **{k: (v.isoformat() if isinstance(v, date) else v)
                                                                              for k, v in kayit_c.items()}})
            mesajlar.append({"role": "tool", "tool_call_id": c["id"] or f"c{tur}{i}", "content": cikti})
    return {"id": s["id"], "aile": s["aile"], "yanit": (son or {}).get("metin", ""), "iz": iz,
            "tur_sayisi": len({x["tur"] for x in iz})}


def degerlendir(s: dict, r: dict) -> dict:
    p = puanla_bir(s, {"yanit": r.get("yanit"), "hata": r.get("hata")})
    iz = r.get("iz") or []
    getir = [x for x in iz if x["ad"] == "madde_getir" and not x.get("gecersiz")]
    dogru_madde = any(x.get("kanun") == s["kanun"] and x.get("madde") == s["madde"] for x in getir)
    dogru_tarih = None
    if s["aile"] in ("A", "C"):
        ss = _madde_tarihce(s["kanun"]).get(s["madde"]) or []
        hedef = gecerli_surum(ss, gun(s.get("tarih")) or BUGUN) if ss else None
        hedef_id = hedef.get("surum_id") if hedef else None
        dogru_tarih = any(x.get("madde") == s["madde"] and x.get("surum") == hedef_id and hedef_id for x in getir)
    return {"id": s["id"], "aile": s["aile"], "dogru": p["dogru"], "tur": p["tur"], "cevap": p.get("cevap"),
            "bicim_hatasi": p.get("bicim_hatasi"), "arac_kullandi": bool(iz), "dogru_madde": dogru_madde,
            "dogru_tarih": dogru_tarih, "gecersiz_cagri": sum(1 for x in iz if x.get("gecersiz")),
            "cagri_sayisi": len(iz), "hata": r.get("hata")}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--modeller", required=True)
    p.add_argument("--etiket", default="yayin")
    p.add_argument("--n", type=int, default=0, help="yalnızca ilk n soru (duman)")
    a = p.parse_args()
    sorular = soru_sec()
    if a.n:
        sorular = sorular[:a.n]
    M = modelleri_yukle()
    for m in a.modeller.split(","):
        kayit = M[m]
        yol = Path(__file__).resolve().parent.parent / "sonuclar" / ("arac" if a.etiket == "yayin" else f"{a.etiket}-arac") / f"{m}.jsonl"
        sonuc = []
        for s in sorular:
            r = bir_soru(kayit, s)
            sonuc.append({**r, "puan": degerlendir(s, r)})
        jsonl_yaz(yol, sonuc)
        P = [x["puan"] for x in sonuc]
        n = len(P)
        def oran(k, f=None):
            xs = [x[k] for x in P if (f is None or f(x)) and x[k] is not None]
            return round(sum(map(int, xs)) / len(xs), 3) if xs else None
        print(json.dumps({"model": m, "n": n, "hata": sum(1 for x in P if x["hata"]),
                          "dogru": oran("dogru"), "arac_kullandi": oran("arac_kullandi"),
                          "dogru_madde(A,C)": oran("dogru_madde", lambda x: x["aile"] in "AC"),
                          "dogru_tarih(A,C)": oran("dogru_tarih"),
                          "dogru_A": oran("dogru", lambda x: x["aile"] == "A"),
                          "dogru_C": oran("dogru", lambda x: x["aile"] == "C"),
                          "dogru_E": oran("dogru", lambda x: x["aile"] == "E"),
                          "gecersiz_cagri": sum(x["gecersiz_cagri"] for x in P)}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
