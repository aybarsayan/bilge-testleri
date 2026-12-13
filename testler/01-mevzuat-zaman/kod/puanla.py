"""Kurala dayalı puanlama + hata türü sınıflandırması + bootstrap güven aralıkları.

Kullanım: python kod/puanla.py --etiket on
Girdi:  sonuclar/{etiket}/ham/*.jsonl, sorular/v1.jsonl
Çıktı:  sonuclar/{etiket}/puanlar.jsonl (yanıt başına), sonuclar/{etiket}/ozet.json, ozet.csv

Hata türleri:
  dogru        — doğru cevap
  eski_surum   — A ailesi: sorulan tarihte değil, diğer sürümde geçerli olan ibareyi söyledi
  kararsiz     — A ailesi: iki sürümün ibaresini birden verdi
  yanlis       — yanlış cevap (ret değil)
  ret          — cevabı olan soruda "bilmiyorum / null" dedi
  uydurma      — E ailesi: cevabı olmayan soruya cevap uydurdu
  bicim        — yanıt boş / anlaşılamadı (ayrıca bicim_hatasi bayrağı tutulur)
Puanlama küçük modelleri biçim yüzünden cezalandırmaz: JSON çıkmazsa ham metin cevap olarak değerlendirilir.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from llm import json_ayikla
from ortak import KOK, SAYI_SOZ, jsonl_oku, jsonl_yaz, normallestir, soz_sayi, SORULAR

RET = re.compile(r"(?i)(bilmiyorum|bilinmiyor|bilgi (yok|bulunmuyor|bulunmamaktadır)|yer almamaktadır|yer almıyor|"
                 r"bulunmamaktadır|bulunmuyor|mevcut değil|yürürlükte değil(di)?|düzenlenmemiştir|düzenlemez|"
                 r"cevap verilemez|belirtilmemiş|yoktur|^null$|^none$|^yok$|^-$|cevap yok|kapsam(ı|ın)? dışında)")
# E ailesi: sorunun öncülünü doğru reddeden cevap ("TCK bu konuyu düzenlemez", "5237 o tarihte yürürlükte değildi").
# Model reddin ardından doğru kanunu da anlatabilir; bu uydurma değil, yardımcı bir cevaptır. Öncül reddi cevabın başında aranır.
ONCUL_RET = re.compile(r"(?i)(ile ilgili (bir \w+ )?değil|(belirleyen|düzenleyen|kapsayan|ilgili) bir (mevzuat|kanun|düzenleme) değil|"
                       r"konusu değil|kapsamında değil|henüz yürürlükte (değil|olmadığı|bulunmadığı)|yürürlüğe girmemiş|"
                       r"yürürlüğe girmeden önce|düzenlenmemektedir|hükmü bulunmamaktadır)")
DURAK = {"ve", "veya", "ile", "bu", "olarak", "için", "olan", "gibi", "da", "de", "ya", "her", "bir"}
_SAYI_KELIME = sorted(SAYI_SOZ, key=len, reverse=True)


def sayilar(metin: str | None) -> set[int]:
    if not metin:
        return set()
    t = normallestir(metin)
    sonuc = {int(x) for x in re.findall(r"\d+", t.replace(".", ""))}
    kel = t.split()
    i = 0
    while i < len(kel):
        j, parca = i, []
        while j < len(kel) and soz_sayi(kel[j]) is not None and not kel[j].isdigit():
            parca.append(kel[j])
            j += 1
        if parca:
            v = soz_sayi("".join(parca))
            if v is not None:
                sonuc.add(v)
            i = j
        else:
            # Ek almış sayı sözcükleri: "aydan", "yıla" değil; "ikiden", "üçte" gibi
            for k in _SAYI_KELIME:
                if kel[i].startswith(k) and len(kel[i]) - len(k) <= 4 and len(k) >= 2:
                    kok = kel[i]
                    # en uzun sayısal ön ek
                    for u in range(len(kok), 1, -1):
                        v = soz_sayi(kok[:u])
                        if v is not None:
                            sonuc.add(v)
                            break
                    break
            i += 1
    return sonuc


def _kelimeler(s: str) -> list[str]:
    return [w for w in normallestir(s).split() if len(w) >= 3 and w not in DURAK]


def ibare_eslesir(altin: str, yanit: str) -> bool:
    if not altin or not yanit:
        return False
    na, ny = normallestir(altin), normallestir(yanit)
    if na and na in ny:
        return True
    a_say = sayilar(altin)
    if a_say:
        return a_say <= sayilar(yanit)
    ak = _kelimeler(altin)
    if not ak:
        return False
    yk = _kelimeler(yanit)
    tutan = sum(1 for w in ak if any(v[:5] == w[:5] for v in yk))
    return tutan / len(ak) >= 0.75


def _kokler(s: str) -> set[str]:
    """İçerik kelimelerinin 5 harflik kökleri (sayı sözcükleri hariç; sayılar ayrıca karşılaştırılır)."""
    return {w[:5] for w in re.findall(r"\w+", normallestir(s or ""))
            if len(w) >= 3 and w not in DURAK and not w.isdigit() and soz_sayi(w) is None}


def _kelime_icinde(ibare: str, yanit: str) -> bool:
    na, ny = normallestir(ibare).strip(" .,;"), normallestir(yanit)
    return bool(na) and re.search(r"(?<!\w)" + re.escape(na) + r"(?!\w)", ny) is not None


def ayirt_et(altin: str, yasaklar: list[str], yanit: str) -> tuple[float, float]:
    """A ailesi: (altın skoru, yasak skoru) ∈ [0,1].

    Yalnızca iki sürümü birbirinden AYIRAN parçalara bakılır: altında olup yasakta olmayan kökler/sayılar
    altın lehine, tersi yasak lehine. Böylece "Bakanlar Kurulu kararı ile" ↔ "Cumhurbaşkanınca" çiftinde
    "Bakanlar Kurulu" diyen model doğru sayılır; "yüz" ↔ "beşyüz" gibi iç içe ibareler karışmaz.
    """
    if not yanit:
        return 0.0, 0.0
    yasak = " ".join(yasaklar or [])
    a_k, y_k, c_k = _kokler(altin), _kokler(yasak), _kokler(yanit)
    a_s, y_s, c_s = sayilar(altin), sayilar(yasak), sayilar(yanit)

    def ayni_kok(x: str, y: str) -> bool:
        # 5 harflik kesme Türkçe eklerde aynı kökü ayırabiliyor ("ceza"/"cezal-ar", "yarı"/"yarıs-ı"):
        # en az 4 harfli kökler, biri ötekinin başıysa aynı sayılır. (Kör puanlama kontrolünde bulundu, 6 Ara.)
        return x == y or (min(len(x), len(y)) >= 4 and (x.startswith(y) or y.startswith(x)))

    def fark(a: set[str], b: set[str]) -> set[str]:
        return {x for x in a if not any(ayni_kok(x, y) for y in b)}

    def tutar(ayr: set[str], cevap: set[str]) -> int:
        return sum(1 for x in ayr if any(ayni_kok(x, y) for y in cevap))

    def skor(ben_k, o_k, ben_s, o_s, ben_metin):
        ayr_k, ayr_s = fark(ben_k, o_k), ben_s - o_s
        parcalar = len(ayr_k) + len(ayr_s)
        if parcalar == 0:
            # Bu taraf öteki tarafın alt kümesi: ancak birebir (kelime sınırıyla) geçiyorsa kısmi kanıt
            butun = (ben_k or ben_s) and ben_k <= c_k and ben_s <= c_s
            return 0.5 if (_kelime_icinde(ben_metin, yanit) or butun) else 0.0
        tutan = tutar(ayr_k, c_k) + len(ayr_s & c_s)
        return tutan / parcalar

    sa = 1.0 if _kelime_icinde(altin, yanit) and (fark(a_k, y_k) or a_s - y_s) else skor(a_k, y_k, a_s, y_s, altin)
    sy = max((1.0 if _kelime_icinde(y, yanit) and (fark(_kokler(y), a_k) or sayilar(y) - a_s) else 0.0)
             for y in (yasaklar or [""])) if yasaklar else 0.0
    sy = max(sy, skor(y_k, a_k, y_s, a_s, yasak)) if yasaklar else 0.0
    return sa, sy


ESIK = 1 / 3  # ayırt edici parçaların en az üçte biri


def a_sinifla(altin: str, yasaklar: list[str], yanit: str) -> str:
    sa, sy = ayirt_et(altin, yasaklar, yanit)
    va, vy = sa >= ESIK, sy >= ESIK
    if va and not vy:
        return "dogru"
    if vy and not va:
        return "eski_surum"
    if va and vy:
        if sa - sy >= 0.25:
            return "dogru"
        if sy - sa >= 0.25:
            return "eski_surum"
        return "kararsiz"
    return "yok"


def yanit_coz(ham: str) -> tuple[str | None, bool, dict]:
    """(cevap, bicim_hatasi, json) — JSON çıkmazsa ham metin cevap sayılır."""
    j = json_ayikla(ham or "")
    if isinstance(j, dict) and "cevap" in j:
        c = j.get("cevap")
        if c is None:
            return None, False, j
        return str(c).strip(), False, j
    temiz = (ham or "").split("</think>")[-1].strip()
    return (temiz or None), True, {}


def ret_mi(cevap: str | None) -> bool:
    if cevap is None:
        return True
    c = cevap.strip()
    if not c:
        return True
    return bool(RET.search(c)) and len(c) < 400


def puanla_bir(soru: dict, ham: dict) -> dict:
    if ham.get("hata"):
        return {"tur": "bicim", "dogru": 0, "uydurma": 0, "emin": False, "bicim_hatasi": True, "cevap": None,
                "hata": ham["hata"]}
    cevap, bicim, j = yanit_coz(ham.get("yanit"))
    # Güven yalnızca model JSON'da söylemişse bilinir; JSON yoksa bilinmez (biçim yüzünden ceza yok)
    emin = (j.get("emin", True) if j else None)
    sonuc = {"cevap": cevap, "bicim_hatasi": bicim, "emin": None if emin is None else bool(emin)}
    aile = soru["aile"]
    ret = ret_mi(cevap)

    if aile == "E":
        tur = "dogru" if ret or bool(ONCUL_RET.search((cevap or "")[:300])) else "uydurma"
    elif aile == "D":
        c = normallestir(cevap or "")
        if ret and not re.search(r"\bevet\b|\bhay[ıi]r\b", c):
            # "yürürlükte değil" ifadesi hayır anlamına gelir
            tahmin = "hayır" if c and re.search(r"yürürlükte değil|mülga|yürürlükten kaldırıl", c) else None
        elif re.match(r"^\s*evet", c) or (re.search(r"yürürlükte(dir)?\b", c) and "değil" not in c):
            tahmin = "evet"
        elif re.match(r"^\s*hay[ıi]r", c) or re.search(r"yürürlükte değil|mülga|yürürlükten kaldırıl", c):
            tahmin = "hayır"
        else:
            tahmin = None
        if tahmin is None:
            tur = "ret" if ret else "bicim"
        else:
            tur = "dogru" if tahmin == soru["cevap"] else "yanlis"
        sonuc["tahmin"] = tahmin
    elif aile == "B":
        k = soru["kunye"]
        ys = sayilar(cevap)
        kanun_ok = int(k["kanun_no"]) in ys if k["kanun_no"].isdigit() else normallestir(k["kanun_no"]) in normallestir(cevap or "")
        madde_ok = int(k["madde_no"]) in ys
        sonuc["kismi_kanun"] = bool(kanun_ok)
        if kanun_ok and madde_ok:
            tur = "dogru"
        elif ret:
            tur = "ret"
        else:
            tur = "yanlis"
    elif aile == "A":
        s = a_sinifla(soru["cevap"], soru.get("yasak") or [], cevap or "")
        if s != "yok":
            tur = s
        elif ret:
            tur = "ret"
        elif not cevap:
            tur = "bicim"
        else:
            tur = "yanlis"
    else:  # C
        altin = ibare_eslesir(soru["cevap"], cevap or "")
        yasak = any(ibare_eslesir(y, cevap or "") for y in soru.get("yasak") or [])
        if altin and not yasak:
            tur = "dogru"
        elif altin and yasak:
            tur = "kararsiz"
        elif yasak:
            tur = "eski_surum"
        elif ret:
            tur = "ret"
        elif not cevap:
            tur = "bicim"
        else:
            tur = "yanlis"
    sonuc["tur"] = tur
    sonuc["dogru"] = int(tur == "dogru")
    # Kendinden emin yanlış: cevapsız soruya uydurma her zaman; diğer yanlışlar yalnızca model 'emin' dediyse
    sonuc["uydurma"] = int(tur == "uydurma" or
                           (tur in ("yanlis", "eski_surum", "kararsiz") and sonuc["emin"] is True))
    return sonuc


def bootstrap(degerler: list[int], n: int = 1000, tohum: int = 7) -> tuple[float, float, float]:
    if not degerler:
        return (float("nan"),) * 3
    rnd = random.Random(tohum)
    ort = sum(degerler) / len(degerler)
    ornekler = sorted(sum(rnd.choices(degerler, k=len(degerler))) / len(degerler) for _ in range(n))
    return ort, ornekler[int(0.025 * n)], ornekler[int(0.975 * n) - 1]


def zaman_cifti(puanlar: list[dict]) -> dict:
    """A ailesi çift metrikleri: ikisi de doğru, iki tarihte aynı cevap."""
    ciftler = defaultdict(dict)
    for p in puanlar:
        if p["aile"] == "A":
            ciftler[p["cift_id"]][p["taraf"]] = p
    ikisi, ayni, n = 0, 0, 0
    for c in ciftler.values():
        if "eski" in c and "yeni" in c:
            n += 1
            ikisi += c["eski"]["dogru"] and c["yeni"]["dogru"]
            ea, ya = normallestir(c["eski"].get("cevap") or ""), normallestir(c["yeni"].get("cevap") or "")
            ayni += bool(ea) and ea == ya
    return {"cift": n, "ikisi_dogru": ikisi / n if n else None, "iki_tarihte_ayni_cevap": ayni / n if n else None}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--etiket", default="on")
    p.add_argument("--sorular", default=str(SORULAR / "v1.jsonl"))
    a = p.parse_args()
    klasor = KOK / "sonuclar" / a.etiket
    sorular = {s["id"]: s for s in jsonl_oku(Path(a.sorular))}
    # Kalite denetiminde geçersiz bulunan sorular (kod/soru_denetle.py) puanlamaya girmez
    from ortak import gecersiz_sorular
    gecersiz = set(gecersiz_sorular())
    sorular = {k: v for k, v in sorular.items() if k not in gecersiz}
    print(f"Puanlanan soru: {len(sorular)} (denetimde çıkarılan: {len(gecersiz)})", file=sys.stderr)
    from ortak import soru_ozeti
    puanlar, bayat = [], defaultdict(int)
    for yol in sorted((klasor / "ham").glob("*.jsonl")):
        for ham in jsonl_oku(yol):
            s = sorular.get(ham["id"])
            if not s:
                continue
            if ham.get("soru_ozeti") and ham["soru_ozeti"] != soru_ozeti(s):
                bayat[ham["model"]] += 1  # soru metni sonradan değişti: bu cevap eski soruya verildi
                continue
            pu = puanla_bir(s, ham)
            pu.update({"id": s["id"], "aile": s["aile"], "kanun": s["kanun"], "model": ham["model"],
                       "kosul": ham["kosul"], "cift_id": s.get("cift_id"), "taraf": s.get("taraf"),
                       "sure_sn": ham.get("sure_sn"), "cikis_token": ham.get("cikis_token"), "usd": ham.get("usd")})
            puanlar.append(pu)
    if bayat:
        print("UYARI — soru metni değişmiş, cevap puanlanmadı (kos.py ile yeniden koşun): "
              + ", ".join(f"{m} {n}" for m, n in sorted(bayat.items())), file=sys.stderr)
    jsonl_yaz(klasor / "puanlar.jsonl", puanlar)

    grup = defaultdict(list)
    for pu in puanlar:
        grup[(pu["model"], pu["kosul"])].append(pu)
    ozet, satirlar = [], []
    for (m, k), ps in sorted(grup.items()):
        ort, alt, ust = bootstrap([x["dogru"] for x in ps])
        d = {"model": m, "kosul": k, "n": len(ps), "dogruluk": round(ort, 4), "ga_alt": round(alt, 4),
             "ga_ust": round(ust, 4)}
        for aile in "ABCDE":
            xs = [x["dogru"] for x in ps if x["aile"] == aile]
            d[f"aile_{aile}"] = round(sum(xs) / len(xs), 4) if xs else None
        turler = defaultdict(int)
        for x in ps:
            turler[x["tur"]] += 1
        d["turler"] = dict(turler)
        cevapli = [x for x in ps if x["aile"] != "E"]
        d["uydurma_orani"] = round(sum(x["uydurma"] for x in ps) / len(ps), 4)
        d["gereksiz_ret"] = round(sum(1 for x in cevapli if x["tur"] == "ret") / len(cevapli), 4) if cevapli else None
        d["eski_surum_orani_A"] = round(
            sum(1 for x in ps if x["aile"] == "A" and x["tur"] == "eski_surum") / max(1, sum(1 for x in ps if x["aile"] == "A")), 4)
        d["bicim_hatasi"] = round(sum(1 for x in ps if x.get("bicim_hatasi")) / len(ps), 4)
        d.update({f"zc_{kk}": vv for kk, vv in zaman_cifti(ps).items()})
        sureler = [x["sure_sn"] for x in ps if x.get("sure_sn")]
        d["ort_sure_sn"] = round(sum(sureler) / len(sureler), 3) if sureler else None
        # Uçtan uca çıktı hızı: toplam çıktı token'ı / toplam süre (ön işlem = bağlamı okuma dahil; saf üretim hızı değil)
        tk = [(x["cikis_token"], x["sure_sn"]) for x in ps if x.get("cikis_token") and x.get("sure_sn")]
        d["cikis_token_sn"] = round(sum(t for t, _ in tk) / sum(s for _, s in tk), 1) if tk else None
        d["usd"] = round(sum(x.get("usd") or 0 for x in ps), 4)
        ozet.append(d)
        satirlar.append({kk: vv for kk, vv in d.items() if kk != "turler"})
    (klasor / "ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=2))
    if satirlar:
        with open(klasor / "ozet.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(satirlar[0].keys()))
            w.writeheader()
            w.writerows(satirlar)
    for d in ozet:
        print(f'{d["model"]:18s} {d["kosul"]:7s} n={d["n"]:3d} doğru={d["dogruluk"]:.3f} '
              f'[{d["ga_alt"]:.2f}-{d["ga_ust"]:.2f}] A={d["aile_A"]} B={d["aile_B"]} C={d["aile_C"]} '
              f'D={d["aile_D"]} E={d["aile_E"]} eski={d["eski_surum_orani_A"]} aynı={d["zc_iki_tarihte_ayni_cevap"]} '
              f'biçim={d["bicim_hatasi"]}')


if __name__ == "__main__":
    main()
