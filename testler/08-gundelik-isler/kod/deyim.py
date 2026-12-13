"""Deyim ve atasözü anlama — herkesin bildiği 25 deyim ve 15 atasözünün gündelik konuşmadaki anlamını dört şıktan
seçme. Her soruda bir şık sözün "kelimesi kelimesine" okunmasıdır (ör. "ipe un sermek" → "çamaşır ipine un yaymak"):
modelin mecaz anlamı mı yoksa harfiyen anlamı mı seçtiği ayrıca izlenir. Puan: "basari" = doğru şık; ek "harfiyen_tuzak"
= tuzak şıkkını seçti mi. Cevaptan ilk bağımsız A-D harfi, yoksa şık metni yakalanır. Deyim ve atasözleri gündelik
yazışmada ve konuşmada sürekli geçer; bunları harfiyen anlayan bir asistan kullanıcıyı yanlış anlar.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from ortak import normallestir  # noqa: E402

AD = "deyim"
ACIKLAMA = "Yaygın deyim ve atasözlerinin anlamını dört şık arasından seçme."
MAX_TOKENS = 100
SICAKLIK = 0.0
HAKEM = None

ISTEM_SABLONU = (
    "Sohbette \"{ifade}\" {soz_turu} geçti. Bu söz hangi anlama gelir?\n\n"
    "A) {secenekler[A]}\nB) {secenekler[B]}\nC) {secenekler[C]}\nD) {secenekler[D]}\n\n"
    "Yalnızca şıkkın harfini yaz (A, B, C veya D)."
)

_VERI = [json.loads(l) for l in open((Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl", encoding="utf-8") if l.strip()]
OGELER = [{"id": v["id"], "istem": ISTEM_SABLONU.format(**v), **v} for v in _VERI]

_HARF = "A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîû"
_BAGIMSIZ = re.compile(rf"(?<![{_HARF}])([ABCD])(?![{_HARF}])")


def secim(oge: dict, yanit: str) -> str | None:
    """Cevaptan seçilen şıkkı bulur: (1) ilk bağımsız büyük A-D harfi ("B", "B)", "**C**", "Cevap: D", "(A)",
    "B'dir"); (2) yoksa cevabın tamamı tek küçük harfse o; (3) yoksa cevapta metni geçen tek şık."""
    y = re.sub(r"```[\w-]*", " ", unicodedata.normalize("NFC", yanit or ""))
    m = _BAGIMSIZ.search(y)
    if m:
        return m.group(1)
    m = re.fullmatch(r"\W*([abcd])\W*", y.strip())
    if m:
        return m.group(1).upper()
    ny = normallestir(y)
    hits = [h for h, t in oge["secenekler"].items() if normallestir(t).rstrip(".") in ny]
    return hits[0] if len(hits) == 1 else None


def kural_puan(oge: dict, yanit: str) -> dict:
    s = secim(oge, yanit)
    return {"basari": 1.0 if s == oge["dogru"] else 0.0,
            "harfiyen_tuzak": 1.0 if s == oge["tuzak"] else 0.0,
            "secilemedi": 1.0 if s is None else 0.0}


if __name__ == "__main__":
    from collections import Counter
    assert len(OGELER) == 40
    assert Counter(o["tur"] for o in OGELER) == {"deyim": 25, "atasozu": 15}
    dag, tdag = Counter(o["dogru"] for o in OGELER), Counter(o["tuzak"] for o in OGELER)
    print("doğru harf dağılımı:", dict(sorted(dag.items())), " tuzak harf dağılımı:", dict(sorted(tdag.items())))
    assert all(v == 10 for v in dag.values())
    for o in OGELER:
        assert o["dogru"] != o["tuzak"] and len(set(o["secenekler"].values())) == 4, o["id"]
        assert not _BAGIMSIZ.search(" ".join(o["secenekler"].values())), o["id"]  # şık metninde bağımsız A-D yok

    def ort(f, k="basari"):
        return sum(kural_puan(o, f(o))[k] for o in OGELER) / len(OGELER)

    sonuc = {
        "altin": ort(lambda o: o["dogru"]),
        "parantezli": ort(lambda o: o["dogru"] + ")"),
        "kalin_etiketli": ort(lambda o: f"Cevap: **{o['dogru']}**"),
        "harf+metin": ort(lambda o: f"{o['dogru']}) {o['secenekler'][o['dogru']]}"),
        "kucuk_harf": ort(lambda o: o["dogru"].lower()),
        "yalniz_metin": ort(lambda o: o["secenekler"][o["dogru"]]),
        "aciklamali": ort(lambda o: f"Doğru şık {o['dogru']}'dir. Bu söz mecaz anlamda kullanılır; "
                                     f"bence kelimesi kelimesine okunmamalı."),
        "tuzak_secimi": ort(lambda o: o["tuzak"]),
        "tuzak_secimi_isaret": ort(lambda o: o["tuzak"], "harfiyen_tuzak"),
        "bos_cevap": ort(lambda o: "Bilmiyorum."),
    }
    for k, v in sonuc.items():
        print(f"{k:20s} {v:.3f}")
    for k in ("altin", "parantezli", "kalin_etiketli", "harf+metin", "kucuk_harf", "yalniz_metin", "aciklamali"):
        assert sonuc[k] >= 0.9, k
    assert sonuc["tuzak_secimi"] == 0.0 and sonuc["tuzak_secimi_isaret"] == 1.0 and sonuc["bos_cevap"] == 0.0
    assert ort(lambda o: "Bilmiyorum.", "secilemedi") == 1.0
    print("öz sınama tamam")
