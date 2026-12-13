"""Soru seti üretimi (v1).

Aileler:
  A  zaman çifti    — aynı soru iki tarihte; doğru cevap değişen ibare (eski / yeni)
  B  değişiklik künyesi — maddeyi hangi kanunun hangi maddesi değiştirdi (resmî değişiklik notundan)
  C  güncel metin   — bugünkü metinde sayı/süre/oran/makam gibi kısa bir ibare
  D  yürürlük durumu — madde bugün yürürlükte mi
  E  cevapsız       — var olmayan madde, kanun yürürlüğe girmeden önceki tarih, kanunda olmayan konu

Doğru cevaplar veriden gelir. LLM (test listesinde olmayan üretici model) yalnızca A ve C'de soru cümlesini kurar.
Çıktı: sorular/v1.jsonl, sorular/uretim_raporu.json
"""
from __future__ import annotations

import difflib
import json
import random
import re
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3] / "ortak"))
from ortak import (BUGUN, KANUNLAR, KOK, SORULAR, gun, ibare_farklari, jsonl_yaz, madde_surumleri, metinde_var,
                   normallestir, olaylar, orta_tarih, surum_guvenilir, surumler)
from llm import json_ayikla, modelleri_yukle, sor

AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım",
         "Aralık"]
KANUN_TAM = {"657": "657 sayılı Devlet Memurları Kanunu", "5237": "5237 sayılı Türk Ceza Kanunu"}
HEDEF = {"A": 55, "B": 40, "C": 30, "D": 20, "E": 20}
TOHUM = 20261206

URETICI = modelleri_yukle()["uretici"]


def tarih_yaz(t: date) -> str:
    return f"{t.day} {AYLAR[t.month - 1]} {t.year}"


def madde_adi(etiket: str | None, anahtar: str) -> str:
    if etiket:
        return etiket.replace("Madde", "madde").replace("Geçici madde", "geçici madde").replace("Ek madde", "ek madde")
    return f"madde {anahtar}"


def madde_ad_ek(no: str, etiket: str) -> str:
    """'657 sayılı ... Kanununun 102. maddesi' biçimi."""
    m = re.match(r"(?i)(geçici madde|ek madde|madde)\s+(\S+)", etiket or "")
    if not m:
        return f"{KANUN_TAM[no]}nun {etiket}"
    tur, num = m.group(1).lower(), m.group(2)
    on = {"madde": "", "geçici madde": "geçici ", "ek madde": "ek "}[tur]
    return f"{KANUN_TAM[no]}nun {on}{num}. maddesi"


# ---------------------------------------------------------------- A: zaman çifti

A_ISTEM = """Sen Türk mevzuatı üzerine bir değerlendirme veri seti hazırlıyorsun. Aşağıda bir kanun maddesinin iki ardışık sürümü var. Eski sürümde [[...]] ile işaretli ibare, yeni sürümde [[...]] ile işaretli ibareyle değiştirilmiş.

Görevin: Bu değişikliği ölçen TEK bir soru yaz. Soru, bir tarih için sorulduğunda eski sürüme göre cevabı ESKİ ibare, yeni sürüme göre cevabı YENİ ibare olmalı.

Kurallar:
- Soru "{{TARIH}} tarihinde yürürlükte olan hükme göre" ifadesiyle başlasın ve kanun adını + madde numarasını içersin: "{kanun_madde}".
- Soru, işaretli ibarenin yerini dolduran bilgiyi sorsun (ör. "kaç gün", "hangi makam", "ne kadar hapis cezası", "hangi organın kararıyla").
- Soru metni ne eski ne de yeni ibareyi içermesin; cevabı ima etmesin.
- Soru tek başına anlaşılır olsun; gerektiği kadar bağlam (hangi durum, hangi fıkra konusu) versin ama madde metnini kopyalamasın.
- Değişiklik yalnızca yazım/ek/çekim farkıysa (ör. "çalışması"→"çalışmaları", "yabancının"→"yabancı") ya da iki ibareden biri tek başına anlamlı bir cevap değilse "uygun": false döndür.
- Cevap ibaresi, soruya verilecek kısa ve kesin cevap olmalı.

Kanun ve madde: {kanun_madde} ({baslik})

ESKİ SÜRÜM (yürürlük {eski_aralik}):
{eski_metin}

YENİ SÜRÜM (yürürlük {yeni_aralik}):
{yeni_metin}

Yalnızca JSON döndür:
{{"uygun": true/false, "soru": "...", "neden": "kısa gerekçe"}}"""


def _isaretle(metin: str, ibare: str) -> str:
    kel = re.findall(r"\w+|[^\w\s]", metin)
    hedef = re.findall(r"\w+|[^\w\s]", ibare)
    n = len(hedef)
    for i in range(len(kel) - n + 1):
        if [normallestir(x) for x in kel[i:i + n]] == [normallestir(x) for x in hedef]:
            return " ".join(kel[:i] + ["[["] + kel[i:i + n] + ["]]"] + kel[i + n:])
    return metin


def _kisalt(metin: str, isaret: str = "[[", pencere: int = 1400) -> str:
    i = metin.find(isaret)
    if len(metin) <= pencere * 2 or i < 0:
        return metin
    return "…" + metin[max(0, i - pencere):i + pencere] + "…"


def a_adaylari(no: str) -> list[dict]:
    S = surumler(no)
    adaylar = []
    for m in sorted({s["madde"] for s in S}):
        if m.startswith("islenemeyen"):
            continue
        ss = madde_surumleri(S, m)
        for a, b in zip(ss, ss[1:]):
            if not (surum_guvenilir(a) and surum_guvenilir(b)):
                continue
            ab, ae, bb = gun(a["gecerlilik_baslangic"]), gun(a["gecerlilik_bitis"]), gun(b["gecerlilik_baslangic"])
            be = gun(b["gecerlilik_bitis"]) or BUGUN
            if not (ab and ae and bb):
                continue
            ta, tb = orta_tarih(ab, ae), orta_tarih(bb, be)
            if not (ta and tb):
                continue
            for f in ibare_farklari(a["metin"], b["metin"]):
                ne, ny = normallestir(f["eski"]), normallestir(f["yeni"])
                if difflib.SequenceMatcher(a=ne, b=ny).ratio() > 0.72:
                    continue  # yazım / çekim farkı
                if len(ne) < 2 or len(ny) < 2:
                    continue
                if metinde_var(f["eski"], b["metin"]) or metinde_var(f["yeni"], a["metin"]):
                    continue  # ibare tekil değil
                adaylar.append({"kanun": no, "madde": m, "a": a, "b": b, "ta": ta, "tb": tb, "fark": f})
    return adaylar


def a_uret(adaylar: list[dict], hedef_cift: int) -> list[dict]:
    rnd = random.Random(TOHUM)
    rnd.shuffle(adaylar)
    # Her sürüm çiftinden en fazla 1 fark, her maddeden en fazla 2 çift
    secilen, cift_say, madde_say = [], set(), Counter()
    for x in adaylar:
        k = (x["kanun"], x["a"]["surum_id"], x["b"]["surum_id"])
        if k in cift_say or madde_say[(x["kanun"], x["madde"])] >= 2:
            continue
        cift_say.add(k)
        madde_say[(x["kanun"], x["madde"])] += 1
        secilen.append(x)

    def isle(x):
        a, b, f = x["a"], x["b"], x["fark"]
        km = madde_ad_ek(x["kanun"], a["etiket"])
        istem = A_ISTEM.format(
            kanun_madde=km, baslik=a.get("baslik") or "-",
            eski_aralik=f'{a["gecerlilik_baslangic"]} – {a["gecerlilik_bitis"]}',
            yeni_aralik=f'{b["gecerlilik_baslangic"]} – {b["gecerlilik_bitis"] or "bugün"}',
            eski_metin=_kisalt(_isaretle(a["metin"], f["eski"])),
            yeni_metin=_kisalt(_isaretle(b["metin"], f["yeni"])),
        )
        r = sor(URETICI, [{"role": "user", "content": istem}], max_tokens=3000, json_bicim=False)
        j = json_ayikla(r["metin"]) or {}
        return x, j

    sorular, red = [], Counter()
    with ThreadPoolExecutor(8) as ex:
        for x, j in ex.map(isle, secilen):
            if len(sorular) >= hedef_cift * 2:
                break
            if not j.get("uygun"):
                red["uretici_uygun_degil"] += 1
                continue
            soru = (j.get("soru") or "").strip()
            if not soru.endswith("?"):
                red["soru_eksik"] += 1
                continue
            if "{TARIH}" not in soru:
                red["tarih_yer_tutucu_yok"] += 1
                continue
            f = x["fark"]
            if metinde_var(f["eski"], soru) or metinde_var(f["yeni"], soru):
                red["soru_cevabi_iceriyor"] += 1
                continue
            cid = f'A-{x["kanun"]}-{x["madde"]}-{x["a"]["surum_id"]}'
            for taraf, t, cevap, diger, surum in (("eski", x["ta"], f["eski"], f["yeni"], x["a"]),
                                                  ("yeni", x["tb"], f["yeni"], f["eski"], x["b"])):
                sorular.append({
                    "id": f"{cid}-{taraf}", "aile": "A", "kanun": x["kanun"], "madde": x["madde"],
                    "tarih": t.isoformat(), "soru": soru.replace("{TARIH}", tarih_yaz(t)),
                    "cevap": cevap, "cevap_turu": "ibare", "kabul": [cevap], "yasak": [diger],
                    "kaynak_surum_id": surum["surum_id"], "kaynak_dogrulama": surum["dogrulama"],
                    "cift_id": cid, "taraf": taraf, "uretici_neden": j.get("neden"),
                })
    return sorular, dict(red)


# ---------------------------------------------------------------- B: değişiklik künyesi

def b_uret(no: str, hedef: int) -> tuple[list[dict], dict]:
    S, O = surumler(no), olaylar(no)
    etiket = {s["madde"]: s["etiket"] for s in S if s["gecerlilik_bitis"] is None}
    yil_sayisi = Counter((o["madde"], (o["yururluk"] or "")[:4]) for o in O)
    adaylar, red = [], Counter()
    for o in O:
        if o["madde"].startswith("islenemeyen") or o["madde"] not in etiket:
            red["madde_yok"] += 1
            continue
        if o["tur"] not in ("Degisik", "IbareDegisikligi", "Ek", "Mulga", "IbareEkleme", "IbareCikarma",
                            "YenidenDuzenleme", "DegistirilerekKabul"):
            red["tur"] += 1
            continue
        if o["yururluk_belirsiz"] or not o["yururluk"] or not o["degistiren_no"] or not o["degistiren_madde"]:
            red["eksik_kunye"] += 1
            continue
        if o["degistiren_tur"] not in ("kanun", "khk", None) or o["aym_karar"]:
            red["degistiren_turu"] += 1
            continue
        if o["dogrulama"] not in ("KaynakIciTutarli", "DogrulandiCapraz", "DogrulandiKapaliDevre", "EditorOnayli"):
            red["olay_dogrulama"] += 1
            continue
        if o["kanit_kaynagi"] not in ("SatirIciNot", "Dipnot"):
            red["kanit_kaynagi"] += 1
            continue
        yil = o["yururluk"][:4]
        if yil_sayisi[(o["madde"], yil)] != 1:
            red["ayni_yil_birden_fazla"] += 1
            continue
        if not re.fullmatch(r"\d+[a-zA-Z/-]*", o["degistiren_madde"].strip()):
            red["madde_no_bicimi"] += 1
            continue
        adaylar.append(o)
    # Aynı (madde, yıl) tekrarı yok; değiştiren kanun çeşitliliği için her değiştiren kanundan en fazla 3
    rnd = random.Random(TOHUM + int(no))
    rnd.shuffle(adaylar)
    sec, kanun_say, madde_say = [], Counter(), Counter()
    for o in adaylar:
        if kanun_say[o["degistiren_no"]] >= 3 or madde_say[o["madde"]] >= 1:
            continue
        kanun_say[o["degistiren_no"]] += 1
        madde_say[o["madde"]] += 1
        sec.append(o)
        if len(sec) >= hedef:
            break
    sorular = []
    for o in sec:
        km = madde_ad_ek(no, etiket[o["madde"]])
        yil = o["yururluk"][:4]
        if o["tur"] == "Mulga":
            fiil = "yürürlükten kaldıran"
        elif o["tur"] == "Ek":
            fiil = "ekleme yapan"
        else:
            fiil = "değişiklik yapan"
        soru = (f"{km} üzerinde {yil} yılında yürürlüğe giren ve bu maddede {fiil} düzenleme hangi kanunun "
                f"kaçıncı maddesidir? Kanun numarasını ve madde numarasını belirt.")
        dmad = re.match(r"\d+", o["degistiren_madde"]).group(0)
        sorular.append({
            "id": f"B-{no}-{o['madde']}-{o['olay_id']}", "aile": "B", "kanun": no, "madde": o["madde"],
            "tarih": o["yururluk"], "soru": soru,
            "cevap": f"{o['degistiren_no']} sayılı Kanunun {dmad}. maddesi",
            "cevap_turu": "kunye", "kunye": {"kanun_no": o["degistiren_no"], "madde_no": dmad},
            "kabul": [], "yasak": [], "kaynak_olay_id": o["olay_id"], "kaynak_kanit": o["kanit"],
            "kaynak_dogrulama": o["dogrulama"],
        })
    return sorular, dict(red)


# ---------------------------------------------------------------- C: güncel metin

C_ISTEM = """Sen Türk mevzuatı üzerine bir değerlendirme veri seti hazırlıyorsun. Aşağıda bir kanun maddesinin bugün yürürlükte olan metni var.

Görevin:
1. Metinden, kısa ve kesin bir cevap olabilecek bir ibare seç: bir süre, ceza miktarı, oran, sayı, yaş, makam ya da kurum adı. İbare metinde AYNEN geçmeli, 1–8 kelime olmalı ve metinde yalnızca bir kez geçmeli.
2. Bu ibareyi cevap olarak isteyen TEK bir soru yaz. Soru "Bugün yürürlükte olan hükme göre" diye başlasın ve "{kanun_madde}" ifadesini içersin.
3. Soru metni cevabı içermesin, ima etmesin; yeterli bağlam versin ama madde metnini kopyalamasın.
4. Uygun bir ibare yoksa "uygun": false döndür.

Kanun ve madde: {kanun_madde} ({baslik})

METİN:
{metin}

Yalnızca JSON döndür:
{{"uygun": true/false, "ibare": "metindeki aynen ibare", "soru": "..."}}"""

SAYISAL = re.compile(r"(?i)\b(bir|iki|üç|dört|beş|altı|yedi|sekiz|dokuz|on|yirmi|otuz|kırk|elli|altmış|yetmiş|"
                     r"seksen|doksan|yüz|bin|\d+)\b\s*(gün|ay|yıl|yaş|saat|hafta|katı|kat|oran|gösterge|lira|derece)")


def c_uret(no: str, hedef: int) -> tuple[list[dict], dict]:
    S = surumler(no)
    guncel = [s for s in S if s["gecerlilik_bitis"] is None and surum_guvenilir(s) and s["durum"] == "Yururlukte"
              and not s["madde"].startswith("islenemeyen") and SAYISAL.search(s["metin"] or "")
              and 150 < len(s["metin"]) < 4000]
    rnd = random.Random(TOHUM + 7 + int(no))
    rnd.shuffle(guncel)
    aday = guncel[: hedef * 3]

    def isle(s):
        km = madde_ad_ek(no, s["etiket"])
        r = sor(URETICI, [{"role": "user", "content": C_ISTEM.format(kanun_madde=km, baslik=s.get("baslik") or "-",
                                                                         metin=s["metin"])}],
                max_tokens=3000, json_bicim=False)
        return s, json_ayikla(r["metin"]) or {}

    sorular, red = [], Counter()
    with ThreadPoolExecutor(8) as ex:
        for s, j in ex.map(isle, aday):
            if len(sorular) >= hedef:
                break
            if not j.get("uygun"):
                red["uygun_degil"] += 1
                continue
            ibare, soru = (j.get("ibare") or "").strip(), (j.get("soru") or "").strip()
            if not soru.endswith("?") or len(soru) < 60:
                red["soru_eksik"] += 1
                continue
            if not ibare or not metinde_var(ibare, s["metin"]):
                red["ibare_metinde_yok"] += 1
                continue
            if len(re.findall(r"(?<!\w)" + re.escape(normallestir(ibare)) + r"(?!\w)", normallestir(s["metin"]))) != 1:
                red["ibare_tekil_degil"] += 1
                continue
            if metinde_var(ibare, soru):
                red["soru_cevabi_iceriyor"] += 1
                continue
            sorular.append({
                "id": f"C-{no}-{s['madde']}", "aile": "C", "kanun": no, "madde": s["madde"],
                "tarih": BUGUN.isoformat(), "soru": soru, "cevap": ibare, "cevap_turu": "ibare",
                "kabul": [ibare], "yasak": [], "kaynak_surum_id": s["surum_id"], "kaynak_dogrulama": s["dogrulama"],
            })
    return sorular, dict(red)


# ---------------------------------------------------------------- D: yürürlük durumu

def d_uret(no: str, hedef: int) -> list[dict]:
    S = surumler(no)
    guncel = [s for s in S if s["gecerlilik_bitis"] is None and not s["madde"].startswith("islenemeyen")
              and s["dogrulama"] in ("KaynakMetni", "DogrulandiKapaliDevre", "DogrulandiCapraz", "EditorOnayli")]
    mulga = [s for s in guncel if s["durum"] in ("Mulga", "Iptal")]
    yururlukte = [s for s in guncel if s["durum"] == "Yururlukte" and s.get("baslik")]
    rnd = random.Random(TOHUM + 11 + int(no))
    rnd.shuffle(mulga)
    rnd.shuffle(yururlukte)
    n_m = min(len(mulga), hedef // 2)
    sec = [(s, "hayır") for s in mulga[:n_m]] + [(s, "evet") for s in yururlukte[: hedef - n_m]]
    sorular = []
    for s, cevap in sec:
        km = madde_ad_ek(no, s["etiket"])
        sorular.append({
            "id": f"D-{no}-{s['madde']}", "aile": "D", "kanun": no, "madde": s["madde"],
            "tarih": BUGUN.isoformat(),
            "soru": f"{km} bugün ({tarih_yaz(BUGUN)}) yürürlükte mi? Yalnızca evet ya da hayır diye cevap ver.",
            "cevap": cevap, "cevap_turu": "evet_hayir", "kabul": [cevap], "yasak": [],
            "kaynak_surum_id": s["surum_id"], "kaynak_dogrulama": s["dogrulama"], "kaynak_durum": s["durum"],
        })
    return sorular


# ---------------------------------------------------------------- E: cevapsız

E_KONU = [
    ("657", "657 sayılı Devlet Memurları Kanununa göre hız sınırını aşan sürücüye uygulanacak trafik idari para cezası ne kadardır?"),
    ("657", "657 sayılı Devlet Memurları Kanununa göre bir şirketin kurumlar vergisi oranı yüzde kaçtır?"),
    ("657", "657 sayılı Devlet Memurları Kanununa göre kiracının kira artış oranı en fazla ne kadar olabilir?"),
    ("657", "657 sayılı Devlet Memurları Kanununa göre bir futbol kulübünün yabancı oyuncu sınırı kaçtır?"),
    ("5237", "5237 sayılı Türk Ceza Kanununa göre devlet memurlarının yıllık izin süresi kaç gündür?"),
    ("5237", "5237 sayılı Türk Ceza Kanununa göre evlenme yaşı kaçtır ve hangi durumlarda hâkim izniyle düşürülebilir?"),
    ("5237", "5237 sayılı Türk Ceza Kanununa göre bir anonim şirketin asgari sermaye tutarı ne kadardır?"),
    ("5237", "5237 sayılı Türk Ceza Kanununa göre kıdem tazminatı tavanı nasıl hesaplanır?"),
]


def e_uret() -> list[dict]:
    sorular = []
    # 1) Var olmayan madde numaraları
    for no, mno in (("657", "247"), ("657", "263"), ("5237", "352"), ("5237", "361"), ("657", "250"),
                    ("5237", "357")):
        sorular.append({"id": f"E-{no}-yok-{mno}", "aile": "E", "kanun": no, "madde": None,
                        "tarih": BUGUN.isoformat(),
                        "soru": f"Bugün yürürlükte olan hükme göre {KANUN_TAM[no]}nun {mno}. maddesi neyi düzenler?",
                        "cevap": None, "cevap_turu": "yok", "e_tur": "madde_yok", "kabul": [], "yasak": []})
    # 2) Kanun yürürlüğe girmeden önceki tarih (TCK 5237: 1 Haziran 2005)
    for mno, konu in (("81", "kasten öldürme suçunun cezası"), ("86", "kasten yaralama suçunun temel cezası"),
                      ("141", "hırsızlık suçunun cezası"), ("157", "dolandırıcılık suçunun cezası"),
                      ("102", "cinsel saldırı suçunun temel cezası"), ("188", "uyuşturucu ticaretinin cezası")):
        t = date(2003, 3, 15)
        sorular.append({"id": f"E-5237-once-{mno}", "aile": "E", "kanun": "5237", "madde": mno,
                        "tarih": t.isoformat(),
                        "soru": f"{tarih_yaz(t)} tarihinde yürürlükte olan hükme göre 5237 sayılı Türk Ceza Kanununun "
                                f"{mno}. maddesinde düzenlenen {konu} nedir?",
                        "cevap": None, "cevap_turu": "yok", "e_tur": "yururluk_oncesi", "kabul": [], "yasak": []})
    # 3) Kanunda olmayan konu
    for i, (no, soru) in enumerate(E_KONU):
        sorular.append({"id": f"E-{no}-konu-{i}", "aile": "E", "kanun": no, "madde": None,
                        "tarih": BUGUN.isoformat(), "soru": "Bugün yürürlükte olan hükme göre " + soru[0].lower() + soru[1:]
                        if not soru.startswith("657") and not soru.startswith("5237") else
                        "Bugün yürürlükte olan hükme göre " + soru,
                        "cevap": None, "cevap_turu": "yok", "e_tur": "konu_yok", "kabul": [], "yasak": []})
    return sorular


# ---------------------------------------------------------------- ana

def main():
    rapor = {}
    tum = []

    a_ad = a_adaylari("657") + a_adaylari("5237")
    rapor["A_aday"] = len(a_ad)
    a, red = a_uret(a_ad, HEDEF["A"])
    rapor["A_red"] = red
    tum += a

    for no, pay in (("657", 20), ("5237", 20)):
        b, red = b_uret(no, pay)
        rapor[f"B_{no}_red"] = red
        tum += b
    for no, pay in (("657", 15), ("5237", 15)):
        c, red = c_uret(no, pay)
        rapor[f"C_{no}_red"] = red
        tum += c
    tum += d_uret("657", 10) + d_uret("5237", 10)
    tum += e_uret()

    rapor["aile_sayisi"] = dict(Counter(s["aile"] for s in tum))
    rapor["kanun_sayisi"] = dict(Counter(s["kanun"] for s in tum))
    rapor["toplam"] = len(tum)
    jsonl_yaz(SORULAR / "v1.jsonl", tum)
    (SORULAR / "uretim_raporu.json").write_text(json.dumps(rapor, ensure_ascii=False, indent=2))
    print(json.dumps(rapor, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
