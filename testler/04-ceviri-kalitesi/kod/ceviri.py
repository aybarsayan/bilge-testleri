"""Çeviri (ana set) — İngilizce↔Türkçe 60 kısa metin: içerik üreticisi metinleri (YouTube açılışı, video açıklaması,
sponsor okuması), iş yazışması, ürün/e-ticaret, müşteri desteği, sözleşme, deyim (harfiyen çeviri tuzağı), özel ada
gelen Türkçe ekler, kültürel kalıplar (kolay gelsin, geçmiş olsun, başınız sağ olsun) ve dil bilgisi belirsizliği
(-miş kipi, cinsiyetsiz 'o'). Kural ölçüleri ve chrF kod/ceviri_ortak.py'de; anlam kalitesi hakemde.
Bütün modellere birebir aynı istem gider (TranslateGemma model kartındaki çevirmen istemi kalıbı, sistem mesajı yok).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from ceviri_ortak import HAKEM, kural, oge_yap, oz_sinama  # noqa: E402,F401

AD = "ceviri"
ACIKLAMA = "İngilizce↔Türkçe gündelik ve iş metinleri çevirisi (60 metin)."
MAX_TOKENS = 600
SICAKLIK = 0.0
_VERI = [json.loads(l) for l in open((Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl", encoding="utf-8") if l.strip()]
OGELER = [oge_yap(v) for v in _VERI]


def kural_puan(oge: dict, yanit: str) -> dict:
    return kural(oge, yanit)


if __name__ == "__main__":
    from collections import Counter
    assert len(OGELER) == 60
    print(Counter(o["yon"] for o in OGELER), Counter(o["kategori"] for o in OGELER))

    def bozuk():
        # deyim tuzağı: harfiyen çeviri yakalanmalı
        o = next(x for x in OGELER if x["id"] == "ET-24")
        assert kural_puan(o, "Sunum için endişelenme. Bacağını kır!")["harfiyen"] == 1.0
        o = next(x for x in OGELER if x["id"] == "ET-28")
        assert kural_puan(o, "Ekibimiz Berlin'den Ankara'ya gidecek ve Izmir'de görüşecek.")["desen_ok"] == 0.0
        o = next(x for x in OGELER if x["id"] == "ET-11")
        assert kural_puan(o, "2,350.00 dolarlık 4471 numaralı fatura 15 gün gecikti; lütfen bildirin.")["sayi_ok"] == 1.0
        assert kural_puan(o, "2.350 dolarlık 4471 numaralı fatura 15 gün gecikti; lütfen bildirin.")["sayi_ok"] == 1.0
        assert kural_puan(o, "2.530 dolarlık 4471 numaralı fatura 15 gün gecikti; lütfen bildirin.")["sayi_ok"] == 0.0
        o = next(x for x in OGELER if x["id"] == "TE-12")
        assert kural_puan(o, "Health to your hands for the meal!")["harfiyen"] == 1.0
        assert kural_puan(o, "Yemek için ellerinize sağlık!")["dil_ok"] == 0.0
        print("bozuk cevap kontrolleri tamam")
    oz_sinama(OGELER, kural_puan, bozuk)
