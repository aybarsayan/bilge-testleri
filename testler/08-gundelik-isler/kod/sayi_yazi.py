"""Tutarı yazıyla yazma — çek, makbuz ve faturada rakamla verilen tutarın ("1.250,50 TL") yazıyla karşılığını
("bin iki yüz elli Türk lirası elli kuruş") yazma. Kuruşsuz tutarlar, bin/milyon basamakları, "yüz" ve "bin" önüne
"bir" konmaması, sıfır kuruş ve yalnız kuruş durumları sınanır. Puan: "basari" = eşleşme; karşılaştırmada boşluklar,
büyük/küçük harf, noktalama, baştaki "Yalnız" ve "#" işaretleri yok sayılır (bitişik "#BinİkiYüz...#" yazım da kabul);
"Türk lirası" yerine "TL"/"lira" ve ",00" tutarlarda "sıfır kuruş" eklenmesi veri içindeki "kabul" listesindedir.
Yanlış tutarı yazıyla yazmak çek ve makbuzda doğrudan maddi sonuç doğurur.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from ortak import tr_kucuk  # noqa: E402

AD = "sayi_yazi"
ACIKLAMA = "Çek, makbuz ve faturadaki tutarı yazıyla doğru yazma."
MAX_TOKENS = 200
SICAKLIK = 0.0
HAKEM = None

ISTEM_SABLONU = ("Bir {belge} dolduruyorum. {tutar} tutarını yazıyla nasıl yazmalıyım? "
                 "Yalnızca tutarın yazıyla hâlini yaz.")

_VERI = [json.loads(l) for l in open((Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl", encoding="utf-8") if l.strip()]
OGELER = [{"id": v["id"], "istem": ISTEM_SABLONU.format(**v), **v} for v in _VERI]

_PARA = re.compile(r"lira|kuruş|\btl\b")


def norm(s: str) -> str:
    """Yalnızca harfler kalır (Türkçe küçük harfe çevrilmiş); baştaki "yalnız" atılır."""
    s = tr_kucuk(unicodedata.normalize("NFC", s))
    s = re.sub(r"[^a-zçğıöşü]", "", s)
    return re.sub(r"^yalnız", "", s)


def ayikla(yanit: str) -> str:
    """Tutarın yazıyla hâlinin bulunduğu ilk satırı seçer: içinde rakam olmayan ve "lira/TL/kuruş" geçen ilk satır
    (ya da satırın son iki noktadan sonraki kısmı, ya da tırnak içi). Böylece "1.250,50 TL yazıyla şöyle yazılır:"
    gibi giriş satırları ve sonraki açıklamalar atlanır."""
    y = re.sub(r"```[\w-]*", "\n", unicodedata.normalize("NFC", yanit or ""))
    for satir in y.splitlines():
        parca = satir.split(":")[-1]
        q = re.search(r"[\"“«]([^\"”»]+)[\"”»]", parca)
        if q:
            parca = q.group(1)
        if re.search(r"\d", parca) or not parca.strip():
            continue
        if _PARA.search(tr_kucuk(parca)):
            return parca.strip()
    return ""


def kural_puan(oge: dict, yanit: str) -> dict:
    c = norm(ayikla(yanit))
    kabul = {norm(oge["hedef"])} | {norm(k) for k in oge.get("kabul", [])}
    return {"basari": 1.0 if c and c in kabul else 0.0}


if __name__ == "__main__":
    assert len(OGELER) == 30

    def ort(f):
        return sum(kural_puan(o, f(o))["basari"] for o in OGELER) / len(OGELER)

    def basharf(s):  # "Bin İki Yüz Elli Türk Lirası" biçimi
        return " ".join(w[:1].replace("i", "İ").replace("ı", "I").upper() + w[1:] for w in s.split())

    sonuc = {
        "altin": ort(lambda o: o["hedef"]),
        "bas_harfler": ort(lambda o: "Yazıyla: " + basharf(o["hedef"])),
        "cek_bicimi": ort(lambda o: "#" + basharf(o["hedef"]).replace(" ", "") + "#"),
        "yalniz": ort(lambda o: "Yalnız " + o["hedef"] + "."),
        "giris+kalin+aciklama": ort(lambda o: f"{o['tutar']} yazıyla şöyle yazılır:\n\n**{o['hedef']}**\n\n"
                                              "Not: Çekte tutarın başına ve sonuna # koymanız önerilir."),
        "tirnakli_cumle": ort(lambda o: f"Bu tutarı \"{o['hedef']}\" diye yazmalısınız."),
        "kabul_TL": ort(lambda o: o["hedef"].replace("Türk lirası", "TL")),
        "bozuk_rakam": ort(lambda o: o["tutar"]),
        "bozuk_bir_yuz": ort(lambda o: re.sub(r"(^| )(yüz|bin)", r"\1bir \2", o["hedef"])),
        "bozuk_kurussuz": ort(lambda o: o["hedef"].split(" Türk lirası")[0] + " Türk lirası"),
    }
    for k, v in sonuc.items():
        print(f"{k:22s} {v:.3f}")
    for k in ("altin", "bas_harfler", "cek_bicimi", "yalniz", "giris+kalin+aciklama", "tirnakli_cumle", "kabul_TL"):
        assert sonuc[k] >= 0.9, k
    assert sonuc["bozuk_rakam"] == 0.0
    assert sonuc["bozuk_bir_yuz"] < 0.25, sonuc["bozuk_bir_yuz"]  # "yüz/bin" içermeyen birkaç öğe etkilenmez
    assert sonuc["bozuk_kurussuz"] < 0.7
    O = {o["tutar"]: o for o in OGELER}
    assert kural_puan(O["1.000.000 TL"], "milyon Türk lirası")["basari"] == 0.0      # milyonun önüne "bir" gerekir
    assert kural_puan(O["1.000.000 TL"], "bir milyon Türk lirası")["basari"] == 1.0
    assert kural_puan(O["1.000 TL"], "bir bin Türk lirası")["basari"] == 0.0
    assert kural_puan(O["250,00 TL"], "iki yüz elli Türk lirası sıfır kuruş")["basari"] == 1.0
    assert kural_puan(O["0,75 TL"], "sıfır lira yetmiş beş kuruş")["basari"] == 1.0
    assert kural_puan(O["1.250,50 TL"], "bin iki yüz elli Türk lirası beş kuruş")["basari"] == 0.0
    assert kural_puan(O["11.011 TL"], "onbirbinonbir TL")["basari"] == 1.0
    print("öz sınama tamam")
