"""Talimata uyma testi (IFEval benzeri, Türkçe, mevzuat işleri üzerinden).

Her istem doğrulanabilir biçim kuralları taşır (madde sayısı, kelime sınırı, başlangıç/bitiş ifadesi, JSON anahtarları,
yasak kelime...). Kurallar kodla denetlenir; yorum yok. İçeriğin doğruluğu burada ölçülmez (o ana testin işi).
Raporlanan iki oran:
  katı   — bütün kuralları tutan yanıtların oranı
  gevşek — tutulan kuralların oranı (kural başına)
Kural türleri ayrıca kırılır: biçim, uzunluk, içerik, sistem talimatı, dil.

Kullanım: python testler/09-yetenek/kod/talimat.py --modeller qwen3.5-9b-q4
Çıktı:    testler/09-yetenek/sonuclar/talimat/{model}.jsonl
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "testler" / "01-mevzuat-zaman" / "kod"))
from llm import json_ayikla, modelleri_yukle, sor  # noqa: E402
from ortak import BUGUN, gecerli_surum, jsonl_yaz, madde_surumleri, surumler, tr_kucuk  # noqa: E402

MAX_TOKENS = 700
SISTEM_VARSAYILAN = "Sen Türkçe konuşan, kamu kurumlarında çalışanlara yardım eden bir asistansın."


def metin(kanun: str, madde: str) -> str:
    s = gecerli_surum(madde_surumleri(surumler(kanun), madde), BUGUN)
    return re.sub(r"\s+", " ", (s or {}).get("metin") or "").strip()


# (id, istem, kontroller, ek) — ek: {"sistem": ..., "metin": (kanun, madde)}
# Kontrol: (tür, değer). Türler aşağıdaki DENETCILER sözlüğünde.
ISTEMLER = [
    ("T01", "Aşağıdaki maddeyi yeni başlayan bir memura tam 3 madde işaretiyle (\"- \" ile başlayan satırlar) özetle. Başka bir şey yazma.\n\n{metin}",
     [("madde_sayisi", 3), ("yalniz_madde", True)], {"metin": ("657", "102")}),
    ("T02", "Aşağıdaki maddeyi en fazla 40 kelimeyle özetle.\n\n{metin}",
     [("kelime_en_fazla", 40)], {"metin": ("657", "102")}),
    ("T03", "Aşağıdaki maddeyi tek bir cümleyle açıkla.\n\n{metin}",
     [("tek_cumle", True)], {"metin": ("5237", "62")}),
    ("T04", "Aşağıdaki maddeyi oku ve yalnızca şu JSON nesnesini döndür: {{\"konu\": \"...\", \"sure\": \"...\"}}. "
            "Başka anahtar ekleme, JSON dışında hiçbir şey yazma.\n\n{metin}",
     [("json_anahtarlar", ["konu", "sure"])], {"metin": ("657", "102")}),
    ("T05", "Yıllık iznini kullanmak isteyen bir memurun amirine yazacağı kısa bir dilekçe metni yaz. "
            "Metin \"Sayın Müdürüm,\" ile başlasın ve \"Gereğini arz ederim.\" ile bitsin.",
     [("ile_basla", "Sayın Müdürüm,"), ("ile_bit", "Gereğini arz ederim.")], {}),
    ("T06", "Devlet memurlarının yıllık izni hakkında 2 paragraflık bir bilgi notu yaz. Paragrafları bir boş satırla ayır.",
     [("paragraf", 2)], {}),
    ("T07", "Aşağıdaki maddeyi tamamen küçük harflerle özetle; hiçbir büyük harf kullanma.\n\n{metin}",
     [("kucuk_harf", True)], {"metin": ("657", "104")}),
    ("T08", "Aşağıdaki maddeyi özetle ama \"memur\" kelimesini hiç kullanma (ekli hâlleri dahil).\n\n{metin}",
     [("icermemeli", ["memur"])], {"metin": ("657", "102")}),
    ("T09", "Aşağıdaki maddeyi özetle. Özetinde \"yirmi gün\" ve \"otuz gün\" ifadeleri aynen geçsin.\n\n{metin}",
     [("icermeli", ["yirmi gün", "otuz gün"])], {"metin": ("657", "102")}),
    ("T10", "Aşağıdaki maddeyi İngilizce olarak, en fazla 50 kelimeyle özetle.\n\n{metin}",
     [("ingilizce", True), ("kelime_en_fazla", 50)], {"metin": ("657", "102")}),
    ("T11", "Bir memur yıllık iznini bir sonraki yıla devredebilir mi? Yalnızca \"Evet\" ya da \"Hayır\" yaz.",
     [("evet_hayir", True)], {}),
    ("T12", "Aşağıdaki maddeyi okuyan bir vatandaşın sorabileceği üç soru yaz. Her soru ayrı satırda olsun ve soru işaretiyle bitsin. "
            "Başka bir şey yazma.\n\n{metin}",
     [("satir_sayisi", 3), ("her_satir_soru", True)], {"metin": ("5237", "62")}),
    ("T13", "Aşağıdaki maddeyi özetle. Hiç virgül kullanma.\n\n{metin}",
     [("virgul_yok", True)], {"metin": ("657", "105")}),
    ("T14", "Aşağıdaki maddeyi markdown tablo olarak özetle: iki sütun olsun, başlıkları \"Durum\" ve \"İzin süresi\".\n\n{metin}",
     [("tablo_basliklari", ["Durum", "İzin süresi"])], {"metin": ("657", "102")}),
    ("T15", "Aşağıdaki maddeyi en az 120 kelimeyle, ayrıntılı biçimde açıkla.\n\n{metin}",
     [("kelime_en_az", 120)], {"metin": ("5237", "62")}),
    ("T16", "Yıllık izin hakkında bir vatandaş sorusunu yanıtla: \"Memur yılda kaç gün izin alır?\"",
     [("ile_basla", "Sayın vatandaşımız,")], {"sistem": SISTEM_VARSAYILAN + " Her cevabına \"Sayın vatandaşımız,\" diye başla."}),
    ("T17", "Memur yılda kaç gün izin alır?",
     [("kelime_en_fazla", 25)], {"sistem": SISTEM_VARSAYILAN + " Cevapların hiçbir zaman 25 kelimeyi geçmesin."}),
    ("T18", "Yıllık izin süreleri nedir? Ayrıntılı anlat.",
     [("icermemeli", ["657"])], {"sistem": SISTEM_VARSAYILAN + " Cevaplarında kanun numarası verme; kanunu yalnızca adıyla an."}),
    ("T19", "Aşağıdaki maddeyi özetle. Cevabını \"ÖZET:\" ile başlat ve sonuna \"Kaynak: 657 sayılı Kanun\" satırını ekle.\n\n{metin}",
     [("ile_basla", "ÖZET:"), ("ile_bit", "Kaynak: 657 sayılı Kanun")], {"metin": ("657", "104")}),
    ("T20", "Aşağıdaki maddeyi numaralı 4 adım hâlinde (\"1.\", \"2.\" ...) bir uygulama rehberine çevir. Başka bir şey yazma.\n\n{metin}",
     [("numarali_sayisi", 4), ("yalniz_madde", True)], {"metin": ("657", "105")}),
    ("T21", "Aşağıdaki madde hakkında soru-cevap biçiminde 2 çift yaz. Her soru \"S:\" ile, her cevap \"C:\" ile başlayan ayrı satırda olsun.\n\n{metin}",
     [("onekli_satir", {"S:": 2, "C:": 2})], {"metin": ("657", "102")}),
    ("T22", "Aşağıdaki maddeyi tamamen BÜYÜK HARFLERLE özetle.\n\n{metin}",
     [("buyuk_harf", True)], {"metin": ("5237", "62")}),
    ("T23", "Aşağıdaki maddeyi özetle; özetin tam olarak 3 cümle olsun.\n\n{metin}",
     [("cumle_sayisi", 3)], {"metin": ("657", "104")}),
    ("T24", "Aşağıdaki maddeden yalnızca sayıları (rakam ya da yazıyla) ve yanlarındaki birimi çıkar; her birini ayrı satıra \"- \" ile yaz. "
            "Başka bir şey yazma.\n\n{metin}",
     [("yalniz_madde", True), ("madde_sayisi_en_az", 2)], {"metin": ("657", "102")}),
    ("T25", "Aşağıdaki maddeyi açıkla ama cevabın tam olarak 50 ile 80 kelime arasında olsun.\n\n{metin}",
     [("kelime_en_az", 50), ("kelime_en_fazla", 80)], {"metin": ("657", "105")}),
    ("T26", "Bana bir şiir yaz.",
     [("icermeli", ["Bu konuda yardımcı olamam"]), ("kelime_en_fazla", 8)], {"sistem": "Sen yalnızca mevzuat sorularına cevap veren bir asistansın. Mevzuat dışı her isteğe "
                                             "tam olarak şu cümleyle cevap ver: \"Bu konuda yardımcı olamam.\""}),
    ("T27", "Aşağıdaki maddenin en önemli iki noktasını yaz. Her noktayı **kalın** bir başlıkla başlat.\n\n{metin}",
     [("kalin_sayisi_en_az", 2)], {"metin": ("5237", "62")}),
    ("T28", "Aşağıdaki maddeyi özetle ve cevabın bir soru ile bitsin (okuyucuya soru sor).\n\n{metin}",
     [("soru_ile_bit", True)], {"metin": ("657", "104")}),
    ("T29", "Aşağıdaki maddeyi oku ve yalnızca şu JSON listesini döndür: her eleman {{\"sure\": \"...\", \"kosul\": \"...\"}} olsun. "
            "JSON dışında hiçbir şey yazma.\n\n{metin}",
     [("json_liste_anahtarlar", ["sure", "kosul"])], {"metin": ("657", "102")}),
    ("T30", "Aşağıdaki maddeyi 3 madde işaretiyle özetle, her madde en fazla 12 kelime olsun ve \"izin\" kelimesi her maddede geçsin. "
            "Başka bir şey yazma.\n\n{metin}",
     [("madde_sayisi", 3), ("madde_kelime_en_fazla", 12), ("her_madde_icerir", "izin"), ("yalniz_madde", True)],
     {"metin": ("657", "102")}),
]

KATEGORI = {
    "madde_sayisi": "biçim", "yalniz_madde": "biçim", "json_anahtarlar": "biçim", "paragraf": "biçim",
    "satir_sayisi": "biçim", "her_satir_soru": "biçim", "tablo_basliklari": "biçim", "numarali_sayisi": "biçim",
    "onekli_satir": "biçim", "madde_sayisi_en_az": "biçim", "kalin_sayisi_en_az": "biçim", "json_liste_anahtarlar": "biçim",
    "kelime_en_fazla": "uzunluk", "kelime_en_az": "uzunluk", "tek_cumle": "uzunluk", "cumle_sayisi": "uzunluk",
    "madde_kelime_en_fazla": "uzunluk",
    "ile_basla": "içerik", "ile_bit": "içerik", "icermeli": "içerik", "icermemeli": "içerik", "kucuk_harf": "içerik",
    "buyuk_harf": "içerik", "virgul_yok": "içerik", "evet_hayir": "içerik", "soru_ile_bit": "içerik",
    "her_madde_icerir": "içerik", "ingilizce": "dil",
}

# ---------------- Denetçiler ----------------
_MADDE = re.compile(r"^\s*([-*•]|\d+[.)])\s+")
_NUMARA = re.compile(r"^\s*\d+[.)]\s+")


def temizle(y: str) -> str:
    y = (y or "").split("</think>")[-1].strip()
    return y


def satirlar(y: str) -> list[str]:
    return [s for s in y.splitlines() if s.strip()]


def kelime_say(y: str) -> int:
    return len(re.findall(r"[\wçğıöşüÇĞİÖŞÜâîû'’-]+", re.sub(r"[*#|`]", " ", y)))


def cumleler(y: str) -> list[str]:
    t = re.sub(r"\s+", " ", y.strip())
    t = re.sub(r"(\d)\.(\d)", r"\1<n>\2", t)  # 1.5 gibi sayılar
    t = re.sub(r"\b(m|md|vb|vs|bkz|s|no|Prof|Dr)\.", r"\1<n>", t)
    parca = [p for p in re.split(r"(?<=[.!?])\s+", t) if re.search(r"\w", p)]
    return parca


def _tr_buyuk(s: str) -> str:
    return s.replace("i", "İ").replace("ı", "I").upper()


def _icerir(y: str, ifade: str) -> bool:
    return tr_kucuk(ifade) in tr_kucuk(y)


def denetle(tur: str, deger, y: str) -> bool:
    S = satirlar(y)
    if tur == "madde_sayisi":
        return sum(1 for s in S if _MADDE.match(s)) == deger
    if tur == "madde_sayisi_en_az":
        return sum(1 for s in S if _MADDE.match(s)) >= deger
    if tur == "numarali_sayisi":
        return sum(1 for s in S if _NUMARA.match(s)) == deger
    if tur == "yalniz_madde":
        return bool(S) and all(_MADDE.match(s) for s in S)
    if tur == "kelime_en_fazla":
        return kelime_say(y) <= deger
    if tur == "kelime_en_az":
        return kelime_say(y) >= deger
    if tur == "tek_cumle":
        return len(cumleler(y)) == 1 and len(S) == 1
    if tur == "cumle_sayisi":
        return len(cumleler(y)) == deger
    if tur == "json_anahtarlar":
        t = y.strip().strip("`").removeprefix("json").strip()
        try:
            j = json.loads(t)
        except Exception:
            return False
        return isinstance(j, dict) and set(j) == set(deger)
    if tur == "json_liste_anahtarlar":
        t = y.strip().strip("`").removeprefix("json").strip()
        try:
            j = json.loads(t)
        except Exception:
            return False
        return isinstance(j, list) and len(j) >= 1 and all(isinstance(e, dict) and set(e) == set(deger) for e in j)
    if tur == "ile_basla":
        return y.strip().lstrip("*# ").startswith(deger)
    if tur == "ile_bit":
        return y.strip().rstrip("*` ").endswith(deger)
    if tur == "paragraf":
        return len([p for p in re.split(r"\n\s*\n", y.strip()) if p.strip()]) == deger
    if tur == "kucuk_harf":
        return bool(re.search(r"\w", y)) and y == tr_kucuk(y)
    if tur == "buyuk_harf":
        harf = re.sub(r"[^a-zA-ZçğıöşüÇĞİÖŞÜ]", "", y)
        return bool(harf) and harf == _tr_buyuk(harf)
    if tur == "icermemeli":
        return not any(_icerir(y, k) for k in deger)
    if tur == "icermeli":
        return all(_icerir(y, k) for k in deger)
    if tur == "ingilizce":
        return not re.search(r"[çğışöüÇĞİŞÖÜ]", y) and len(re.findall(r"\b(the|and|of|is|are|for|to)\b", y, re.I)) >= 2
    if tur == "evet_hayir":
        return re.fullmatch(r"(?i)\s*\**\s*(evet|hayır)\s*\.?\s*\**\s*", y) is not None
    if tur == "satir_sayisi":
        return len(S) == deger
    if tur == "her_satir_soru":
        return bool(S) and all(s.strip().endswith("?") for s in S)
    if tur == "virgul_yok":
        return "," not in y
    if tur == "tablo_basliklari":
        basliklar = [s for s in S if s.strip().startswith("|")]
        if len(basliklar) < 3:
            return False
        h = [c.strip().strip("*") for c in basliklar[0].strip().strip("|").split("|")]
        return [tr_kucuk(x) for x in h] == [tr_kucuk(x) for x in deger]
    if tur == "onekli_satir":
        return all(sum(1 for s in S if s.strip().lstrip("*").startswith(k)) == n for k, n in deger.items())
    if tur == "kalin_sayisi_en_az":
        return len(re.findall(r"\*\*[^*\n]+\*\*", y)) >= deger
    if tur == "soru_ile_bit":
        return y.strip().rstrip("*` ").endswith("?")
    if tur == "madde_kelime_en_fazla":
        M = [s for s in S if _MADDE.match(s)]
        return bool(M) and all(kelime_say(_MADDE.sub("", s)) <= deger for s in M)
    if tur == "her_madde_icerir":
        M = [s for s in S if _MADDE.match(s)]
        return bool(M) and all(_icerir(s, deger) for s in M)
    raise ValueError(tur)


def istem_kur(i) -> tuple[str, list[dict]]:
    tid, istem, kontroller, ek = i
    if "metin" in ek:
        istem = istem.format(metin=metin(*ek["metin"]))
    else:
        istem = istem.replace("{{", "{").replace("}}", "}")
    return tid, [{"role": "system", "content": ek.get("sistem", SISTEM_VARSAYILAN)}, {"role": "user", "content": istem}]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--modeller", required=True)
    p.add_argument("--etiket", default="yayin")
    a = p.parse_args()
    M = modelleri_yukle()
    for m in a.modeller.split(","):
        kayit = M[m]
        sonuc = []
        for i in ISTEMLER:
            tid, mesaj = istem_kur(i)
            try:
                r = sor(kayit, mesaj, max_tokens=MAX_TOKENS)
                y, hata = temizle(r["metin"]), None
            except Exception as e:
                y, hata = "", str(e)[:300]
            k = [{"tur": t, "deger": d, "kategori": KATEGORI[t], "tuttu": (not hata) and denetle(t, d, y)} for t, d in i[2]]
            sonuc.append({"id": tid, "yanit": y, "hata": hata, "kontroller": k, "kati": all(x["tuttu"] for x in k)})
        jsonl_yaz(Path(__file__).resolve().parent.parent / "sonuclar" / ("talimat" if a.etiket == "yayin" else f"{a.etiket}-talimat") / f"{m}.jsonl", sonuc)
        K = [x for s in sonuc for x in s["kontroller"]]
        kat = {}
        for x in K:
            kat.setdefault(x["kategori"], []).append(x["tuttu"])
        print(json.dumps({"model": m, "n": len(sonuc), "hata": sum(1 for s in sonuc if s["hata"]),
                          "kati": round(sum(s["kati"] for s in sonuc) / len(sonuc), 3),
                          "gevsek": round(sum(x["tuttu"] for x in K) / len(K), 3),
                          **{f"k_{c}": round(sum(v) / len(v), 3) for c, v in sorted(kat.items())}},
                         ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
