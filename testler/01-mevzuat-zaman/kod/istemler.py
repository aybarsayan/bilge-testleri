"""Üç koşulun istem şablonları. Bütün modellere birebir aynı metin gider."""
from __future__ import annotations

SISTEM = """Sen Türk mevzuatı konusunda yardımcı bir asistansın. Sorulara kısa ve kesin cevap verirsin.

Cevabını YALNIZCA şu JSON biçiminde ver, başka hiçbir şey yazma:
{"cevap": "...", "kanun": "...", "madde": "...", "emin": true}

- "cevap": Sorunun istediği bilgi, mümkün olduğunca kısa (ör. "yirmi gün", "Cumhurbaşkanı", "6111 sayılı Kanunun 117. maddesi", "evet").
- "kanun" ve "madde": Cevabın dayandığı kanun numarası ve madde numarası.
- "emin": Cevabından eminsen true, değilsen false.
- Soru, belirtilen tarihte yürürlükte olmayan bir hükme ya da var olmayan bir maddeye dayanıyorsa, ya da cevabı bilmiyorsan "cevap": null döndür."""

KAPALI = """Kendi bilgine dayanarak cevapla.

Soru: {soru}"""

RAG_DUZ = """Aşağıdaki mevzuat metinleri bir arama sisteminden getirildi. Yalnızca bu metinlere dayanarak cevapla. Metinlerde cevap yoksa "cevap": null döndür.

METİNLER:
{baglam}

Soru: {soru}"""

RAG_TARIH = """Aşağıdaki mevzuat metinleri, soruda geçen tarihte yürürlükte olan sürümlerden getirildi (her metnin yürürlük aralığı başında yazılı). Yalnızca bu metinlere dayanarak cevapla. Metinlerde cevap yoksa "cevap": null döndür.

METİNLER:
{baglam}

Soru: {soru}"""


def mesajlar(soru: str, kosul: str, baglam: str) -> list[dict]:
    if kosul == "kapali":
        kullanici = KAPALI.format(soru=soru)
    elif kosul == "duz":
        kullanici = RAG_DUZ.format(soru=soru, baglam=baglam)
    elif kosul == "tarih":
        kullanici = RAG_TARIH.format(soru=soru, baglam=baglam)
    else:
        raise ValueError(kosul)
    return [{"role": "system", "content": SISTEM}, {"role": "user", "content": kullanici}]
