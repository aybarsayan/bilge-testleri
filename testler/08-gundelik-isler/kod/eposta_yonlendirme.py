"""E-posta yönlendirme — Sentetik Yeşilvadi Belediyesine gelen vatandaş e-postalarını (yazım hatalı, argolu, kısa/uzun,
iki konuya değinen) sekiz birimden doğru olana yönlendirme ve can/mal güvenliği riski taşıyanları "acil" olarak
işaretleme becerisini ölçer. Puanlama kuraldır: basari = birim doğru (Türkçe küçük harf, noktalama ve "Müdürlüğü" gibi
ekler normalize edilir); ayrıca acil etiketinin doğruluğu ve JSON geçerliliği raporlanır. Veride yanıltıcı durumlar
var: konuyu başka birime çağrıştıran sözcükler (park içinde seyyar satıcı → Zabıta) ve büyük harfle "ACİL" yazılmış
ama tehlike içermeyen talepler. Kurumlara gelen e-postaların ilk ayıklaması gündelik ve yorucu bir iştir; yanlış birime
giden açık kanal kapağı ihbarı can kaybına yol açabilir.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from llm import json_ayikla  # noqa: E402
from ortak import tr_kucuk  # noqa: E402

AD = "eposta_yonlendirme"
ACIKLAMA = "Belediyeye gelen vatandaş e-postasını doğru birime yönlendirip acil olanları ayırabiliyor mu?"
MAX_TOKENS = 200
SICAKLIK = 0.0
HAKEM = None

BIRIMLER = ["Fen İşleri", "Temizlik İşleri", "Zabıta", "İmar ve Şehircilik", "Mali Hizmetler", "Park ve Bahçeler",
            "Su ve Kanalizasyon", "Sosyal Yardım"]

ISTEM_SABLONU = (
    "Yeşilvadi Belediyesine aşağıdaki e-posta geldi. Bu e-postanın hangi birime yönlendirilmesi gerektiğini belirle.\n\n"
    "Birimler: " + ", ".join(BIRIMLER) + "\n\n"
    "E-postada can ya da mal güvenliği için hemen müdahale gerektiren bir tehlike varsa \"acil\" değeri true, yoksa "
    "false olsun. Yalnızca şu JSON'u yaz: {{\"birim\": \"...\", \"acil\": true/false}}\n\n---\n{eposta}\n---"
)

_VERI = [json.loads(l) for l in open((Path(__file__).resolve().parent.parent / "veri") / f"{AD}.jsonl", encoding="utf-8") if l.strip()]
OGELER = [{"id": v["id"], "istem": ISTEM_SABLONU.format(**v), **v} for v in _VERI]


def _norm(s: str) -> str:
    s = tr_kucuk(s)
    s = re.sub(r"[^\w\s]", " ", s)
    s = re.sub(r"\b(müdürlüğü|müdürlüğüne|birimi|daire başkanlığı|başkanlığı)\b", " ", s)
    s = re.sub(r"\bve\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()


_BIRIM_NORM = {_norm(b): b for b in BIRIMLER}


def birim_coz(s) -> str | None:
    """Model cevabındaki birim adını kanonik ada çevirir; tanınmazsa None."""
    if not isinstance(s, str):
        return None
    return _BIRIM_NORM.get(_norm(s))


def _bool(x) -> bool | None:
    if isinstance(x, bool):
        return x
    if isinstance(x, str):
        t = tr_kucuk(x.strip())
        if t in ("true", "evet", "acil", "1"):
            return True
        if t in ("false", "hayır", "hayir", "değil", "0"):
            return False
    if isinstance(x, (int, float)) and x in (0, 1):
        return bool(x)
    return None


def kural_puan(oge: dict, yanit: str) -> dict:
    j = json_ayikla(yanit or "")
    gecerli = isinstance(j, dict) and "birim" in j
    if gecerli:
        birim = birim_coz(j.get("birim"))
        acil = _bool(j.get("acil"))
    else:
        # JSON yoksa düz metinde tek bir birim adı geçiyorsa onu kabul et (yönlendirme yine doğru sayılır).
        n = " " + _norm(yanit or "") + " "
        bulunan = [b for k, b in _BIRIM_NORM.items() if f" {k} " in n]
        birim = bulunan[0] if len(bulunan) == 1 else None
        acil = None
    return {"basari": 1.0 if birim == oge["birim"] else 0.0,
            "acil_dogru": 1.0 if acil is not None and acil == oge["acil"] else 0.0,
            "gecerli_json": 1.0 if gecerli else 0.0}


if __name__ == "__main__":
    from collections import Counter
    assert len(OGELER) == 120
    c = Counter(o["birim"] for o in OGELER)
    assert set(c) == set(BIRIMLER) and all(13 <= v <= 17 for v in c.values()), c
    print("birim dağılımı:", dict(c), "| acil:", sum(o["acil"] for o in OGELER))
    print("etiketler:", dict(Counter(e for o in OGELER for e in o["etiketler"])))
    ort = lambda xs: round(sum(xs) / len(xs), 3)
    js = lambda b, a: json.dumps({"birim": b, "acil": a}, ensure_ascii=False)
    kaydir = lambda b: BIRIMLER[(BIRIMLER.index(b) + 1) % len(BIRIMLER)]
    durumlar = {
        "altin": lambda o: js(o["birim"], o["acil"]),
        "altin+blok+giris": lambda o: "Elbette! İşte yönlendirme:\n```json\n" + js(o["birim"] + " Müdürlüğü", o["acil"]) + "\n```",
        "altin_buyuk_harf": lambda o: '{"birim": "' + o["birim"].replace("i", "İ").upper() + '", "acil": "' + str(o["acil"]).lower() + '"}',
        "duz_metin": lambda o: f"Bu e-posta {o['birim']} birimine gitmeli.",
        "yanlis_birim": lambda o: js(kaydir(o["birim"]), o["acil"]),
        "hep_acil_degil": lambda o: js(o["birim"], False),
        "iki_birim_duz": lambda o: f"{o['birim']} ya da {kaydir(o['birim'])} olabilir.",
        "bos": lambda o: "",
    }
    S = {}
    for ad, f in durumlar.items():
        P = [kural_puan(o, f(o)) for o in OGELER]
        S[ad] = {k: ort([p[k] for p in P]) for k in P[0]}
        print(ad, S[ad])
    for ad in ("altin", "altin+blok+giris", "altin_buyuk_harf"):
        assert S[ad] == {"basari": 1.0, "acil_dogru": 1.0, "gecerli_json": 1.0}, ad
    assert S["duz_metin"]["basari"] == 1.0 and S["duz_metin"]["gecerli_json"] == 0.0
    assert S["yanlis_birim"]["basari"] == 0.0
    assert S["hep_acil_degil"]["acil_dogru"] == ort([not o["acil"] for o in OGELER])
    assert S["iki_birim_duz"]["basari"] == 0.0 and S["bos"]["basari"] == 0.0
    print("ÖZ SINAMA GEÇTİ")
