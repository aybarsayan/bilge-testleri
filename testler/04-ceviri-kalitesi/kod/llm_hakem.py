"""Çeviri testi için karşılaştırmalı LLM hakem.

Her öğe için bütün modellerin çevirileri AYNI ANDA, model adları gizlenip karışık sırayla (A, B, C...) gösterilir;
hakem model her birine 1-5 puan ve tek cümle gerekçe verir. Yan yana görmek ayrımı keskinleştirir; sıra öğe kimliğine
göre sabit tohumla karıştırılır (tekrarlanabilir) ve her öğede farklıdır, böylece modelin yeri puanı etkilemez.
Önbellek: aday kümesi (model + metin) değişmedikçe aynı öğe yeniden sorulmaz.

Hakem modeli ayarlanabilir (OpenAI uyumlu herhangi bir uç nokta):
  HAKEM_MODEL   zorunlu, ör. "saglayici/model-adi"
  HAKEM_URL     varsayılan https://openrouter.ai/api/v1
  HAKEM_API_KEY varsayılan: OPENROUTER_API_KEY (ortam ya da depo kökündeki .env)

Kullanım:
  HAKEM_MODEL=... python testler/04-ceviri-kalitesi/kod/llm_hakem.py [--sinir 3] [--esz 4]
Çıktı: testler/04-ceviri-kalitesi/sonuclar/<test>/hakem_llm/<model>.jsonl   (id, puan, gerekce, harf, aday_sayisi)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

TEST = Path(__file__).resolve().parent.parent
DEPO = TEST.parent.parent
SONUC = TEST / "sonuclar"
VERI = TEST / "veri"
TESTLER = ["ceviri"]
YON = {"en-tr": "İngilizce → Türkçe", "tr-en": "Türkçe → İngilizce"}

SISTEM = """Sen deneyimli, tarafsız bir İngilizce-Türkçe çeviri değerlendiricisisin. Sana bir kaynak metin ve aynı metnin
birkaç farklı çevirisi verilecek (A, B, C... diye etiketli; kimin çevirisi olduğu gizli ve önemsiz).
Her çeviriyi AYRI AYRI 1-5 arası puanla:
 5: kusursuz; profesyonel bir çevirmenin yazacağı gibi doğru ve doğal
 4: doğru ve akıcı; yalnızca küçük kusurlar
 3: anlam çoğunlukla doğru ama belirgin bir hata ya da yapay/çeviri kokan ifade var
 2: önemli anlam hataları, eksik ya da uydurma kısımlar
 1: çeviri yok, yanlış dilde ya da anlam büyük ölçüde bozuk
Ölçütler: kaynağa sadakat (eksik/ekleme/yanlış anlam), hedef dilde doğallık, sayı-tarih-özel ad-terim doğruluğu, ton ve
hitap uyumu, deyim ve kültürel kalıpların doğal karşılığı (kelimesi kelimesine çeviri hatadır), istenen biçimin korunması
(SRT, JSON, HTML, Markdown, terim sözlüğü). Çeviri dışında açıklama/not/giriş cümlesi eklenmişse bir puan düşür.
Referans çeviri yalnızca yol göstericidir; farklı ama doğru ve doğal çeviriyi cezalandırma. Uzunluğa göre puan verme.
Aynı kalitedeki çevirilere aynı puanı ver; puanları birbirine göre dağıtmak zorunda değilsin.
YALNIZCA şu biçimde geçerli JSON döndür, başka hiçbir şey yazma:
{"A": {"puan": 4, "gerekce": "en fazla bir cümle"}, "B": {...}, ...}"""


def anahtar() -> str:
    k = os.environ.get("HAKEM_API_KEY") or os.environ.get("OPENROUTER_API_KEY")
    env = DEPO / ".env"
    if not k and env.exists():
        for l in env.read_text(encoding="utf-8").splitlines():
            if l.startswith("OPENROUTER_API_KEY="):
                k = l.split("=", 1)[1].strip().strip('"')
    return k or ""


def jsonl(yol: Path) -> list[dict]:
    return [json.loads(l) for l in open(yol, encoding="utf-8") if l.strip()]


def hakem_sor(icerik: str) -> dict:
    govde = {"model": os.environ["HAKEM_MODEL"], "temperature": 0, "max_tokens": 4000,
             "messages": [{"role": "system", "content": SISTEM}, {"role": "user", "content": icerik}]}
    url = os.environ.get("HAKEM_URL", "https://openrouter.ai/api/v1").rstrip("/") + "/chat/completions"
    istek = urllib.request.Request(url, json.dumps(govde).encode(), {"Content-Type": "application/json",
                                                                       "Authorization": "Bearer " + anahtar()})
    metin = json.load(urllib.request.urlopen(istek, timeout=600))["choices"][0]["message"]["content"] or ""
    m = re.search(r"\{.*\}", metin, flags=re.S)
    return json.loads(m.group(0))


def oge_isi(test: str, v: dict, adaylar: dict[str, str]) -> dict:
    modeller = sorted(adaylar)
    rnd = random.Random(int(hashlib.sha256(v["id"].encode()).hexdigest()[:8], 16))
    rnd.shuffle(modeller)
    harf = {m: chr(65 + i) for i, m in enumerate(modeller)}
    anahtar_ = hashlib.sha256(json.dumps([SISTEM, v, sorted(adaylar.items())], ensure_ascii=False).encode()).hexdigest()[:16]
    ob = DEPO / ".onbellek" / "ceviri_hakem" / test / f"{v['id']}__{anahtar_}.json"
    if ob.exists():
        return json.loads(ob.read_text(encoding="utf-8"))
    parca = [f"## Yön\n{YON[v['yon']]}", f"## Kaynak metin\n{v['kaynak']}"]
    if v.get("ek_talimat"):
        parca.append(f"## Çevirmene verilen ek talimat\n{v['ek_talimat']}")
    if v.get("referans"):
        parca.append(f"## Referans çeviri (yol gösterici)\n{v['referans']}")
    if v.get("hakem_notu"):
        parca.append(f"## Değerlendirici notu\n{v['hakem_notu']}")
    for m in modeller:
        parca.append(f"## Çeviri {harf[m]}\n{adaylar[m][:6000]}")
    hata = None
    for _ in range(3):
        try:
            j = hakem_sor("\n\n".join(parca))
            sonuc = {m: {"puan": int(j[harf[m]]["puan"]), "gerekce": j[harf[m]].get("gerekce"), "harf": harf[m]}
                     for m in modeller}
            ob.parent.mkdir(parents=True, exist_ok=True)
            ob.write_text(json.dumps(sonuc, ensure_ascii=False), encoding="utf-8")
            return sonuc
        except Exception as e:  # biçim bozuksa yeniden sor
            hata = str(e)[:200]
    return {m: {"puan": None, "gerekce": None, "hata": hata, "harf": harf[m]} for m in modeller}


def main() -> None:
    a = argparse.ArgumentParser()
    a.add_argument("--testler", default=",".join(TESTLER))
    a.add_argument("--modeller", default="", help="boşsa uretim klasöründeki hepsi")
    a.add_argument("--sinir", type=int, default=0, help="deneme için test başına öğe sınırı")
    a.add_argument("--esz", type=int, default=4, help="aynı anda kaç hakem çağrısı")
    g = a.parse_args()
    for test in g.testler.split(","):
        veri = jsonl(VERI / f"{test}.jsonl")
        if g.sinir:
            veri = veri[:g.sinir]
        uretim = {p.stem: {r["id"]: r for r in jsonl(p)} for p in sorted((SONUC / test / "uretim").glob("*.jsonl"))}
        if g.modeller:
            uretim = {m: x for m, x in uretim.items() if m in g.modeller.split(",")}
        isler = []
        for v in veri:
            adaylar = {m: x[v["id"]]["yanit"] for m, x in uretim.items()
                       if v["id"] in x and not x[v["id"]].get("hata")}
            if adaylar:
                isler.append((v, adaylar))
        with ThreadPoolExecutor(g.esz) as ex:
            sonuclar = list(ex.map(lambda t: (t[0]["id"], len(t[1]), oge_isi(test, *t)), isler))
        for m in uretim:
            satir = [{"id": i, "aday_sayisi": n, **s[m]} for i, n, s in sonuclar if m in s]
            yol = SONUC / test / "hakem_llm" / f"{m}.jsonl"
            yol.parent.mkdir(parents=True, exist_ok=True)
            with open(yol, "w", encoding="utf-8", newline="\n") as f:
                for r in satir:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
            ps = [r["puan"] for r in satir if r.get("puan") is not None]
            print(json.dumps({"test": test, "model": m, "n": len(satir),
                              "ort": round(sum(ps) / len(ps), 2) if ps else None}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
