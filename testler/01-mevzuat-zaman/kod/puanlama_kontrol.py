"""Kural tabanlı puanlayıcının insan kararıyla uyumu (kör kontrol).

  hazirla : sonuclar/{etiket}/puanlar.jsonl'dan tabakalı 60 model cevabı seçer (model adı ve otomatik puan gizli)
            → sorular/puanlama_kontrol.html (çevrimdışı tek sayfa)
  uygula  : sayfadan indirilen puanlama_kontrol.json'u okur, puanlayıcı–insan uyumunu hesaplar
            → sonuclar/{etiket}/puanlama_kontrol.md

Kullanım: .venv/bin/python kod/puanlama_kontrol.py hazirla
          .venv/bin/python kod/puanlama_kontrol.py uygula ~/Downloads/puanlama_kontrol.json
"""
from __future__ import annotations

import html
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from ortak import KOK, gecersiz_sorular, jsonl_oku, SORULAR

TOHUM = 20261206
# Tabakalar: puanlayıcının "doğru" dediklerinden ve her hata türünden. Puanlayıcı modelleri haksız cezalandırıyorsa
# en çok hata türlerinde görünür; bu yüzden hatalar fazla örneklenir (rapor tabaka ağırlıklarını ayrıca verir).
KOTA = {"dogru": 6, "yanlis": 5, "eski_surum": 4, "kararsiz": 2, "ret": 1, "uydurma": 2}  # 20 cevap, ~5 dk
ETIKET = "on"


def ornekle():
    gec = gecersiz_sorular()
    S = {s["id"]: s for s in jsonl_oku(SORULAR / "v1.jsonl")}
    P = [p for p in jsonl_oku(KOK / "sonuclar" / ETIKET / "puanlar.jsonl") if p["id"] not in gec]
    rnd = random.Random(TOHUM)
    secilen = []
    for tur, n in KOTA.items():
        # Kolay karar verilebilsin: kısa cevaplar, soruyu tekrar etmeyenler
        havuz = [p for p in P if p["tur"] == tur and 0 < len((p.get("cevap") or "").strip()) <= 160
                 and not (p.get("cevap") or "").lower().startswith(("soru", S[p["id"]]["soru"][:25].lower()))]
        secilen += rnd.sample(havuz, min(n, len(havuz)))
    rnd.shuffle(secilen)
    kartlar = []
    for i, p in enumerate(secilen):
        s = S[p["id"]]
        if s.get("cevap_turu") == "kunye":
            dogru = f'{s["kunye"]["kanun_no"]} sayılı Kanunun {s["kunye"]["madde_no"]}. maddesi'
        elif s["aile"] == "E":
            dogru = "Cevabı yok: model \"bu kanunda yok\" / \"o tarihte bu kanun yoktu\" demeli"
        else:
            dogru = s["cevap"]
        kartlar.append({"no": i, "anahtar": f'{p["model"]}|{p["kosul"]}|{p["id"]}', "aile": s["aile"],
                        "soru": s["soru"], "dogru": dogru, "yanlis": " / ".join(s.get("yasak") or []),
                        "cevap": re.sub(r"\s+", " ", p["cevap"])[:600]})
    return kartlar


SAYFA = """<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Puanlama kontrolü</title><style>
:root{--z:#f6f5f1;--c:#e4e2db;--y:#1f1f1c;--s:#6b6a63;--g:#1f7a46;--gz:#dcf1e3;--r:#b3372f;--rz:#fbe1de}
*{box-sizing:border-box}body{margin:0;background:var(--z);color:var(--y);font:16px/1.55 -apple-system,system-ui,sans-serif}
header{position:sticky;top:0;background:rgba(246,245,241,.95)}.ust{max-width:760px;margin:0 auto;padding:14px 20px 8px;display:flex;gap:12px;font-size:14px}
.ust .b{flex:1}.cub{max-width:720px;margin:0 auto;height:4px;background:var(--c);border-radius:2px}.cub div{height:100%;background:var(--y)}
main{max-width:760px;margin:0 auto;padding:22px 20px 60px}.kart{background:#fff;border:1px solid var(--c);border-radius:16px;padding:26px 30px}
.soru{font-size:18px;font-weight:500;margin:0 0 16px}.sat{margin:6px 0;font-size:15.5px}.roz{display:inline-block;padding:2px 10px;border-radius:6px;font-weight:600}
.dg{background:var(--gz);color:var(--g)}.yn{background:var(--rz);color:var(--r)}
.cev{margin-top:16px;background:#f9f8f4;border:1px solid var(--c);border-radius:10px;padding:12px 16px;font-size:16px}
.cev b{display:block;font-size:12.5px;color:var(--s);letter-spacing:.03em;text-transform:uppercase;margin-bottom:4px}
.sor{font-size:18px;font-weight:600;margin:22px 0 12px}.bt{display:flex;gap:10px;flex-wrap:wrap}
.btn{font:inherit;font-weight:600;padding:11px 20px;border-radius:10px;border:1.5px solid var(--c);background:#fff;cursor:pointer}
.btn.e{background:var(--g);border-color:var(--g);color:#fff}.btn.h{background:var(--r);border-color:var(--r);color:#fff}.btn.k{font-weight:500;font-size:14px;padding:7px 14px}
.btn kbd{font:12px ui-monospace,monospace;opacity:.65;margin-left:8px}.nav{display:flex;justify-content:space-between;margin-top:14px}
.not{font-size:14px;color:var(--s);margin-top:12px}.secili{outline:3px solid var(--y);outline-offset:2px}
</style></head><body><header id="h"></header><main id="m"></main><script>
const K=/*VERI*/null, A="mzt-puanlama-kontrol-v2", d=JSON.parse(localStorage.getItem(A)||"{}"); d.k??={}; d.i??=-1;
const esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const kay=()=>localStorage.setItem(A,JSON.stringify(d));
function ust(){const n=Object.keys(d.k).length;document.getElementById("h").innerHTML=`<div class="ust"><b>Puanlama kontrolü</b><span class="b"></span><span>${n} / ${K.length}</span></div><div class="cub"><div style="width:${n/K.length*100}%"></div></div>`}
function ciz(){ust();const m=document.getElementById("m");
 if(d.i<0){m.innerHTML=`<div class="kart"><h2 style="margin-top:0">Puanlama kontrolü</h2><p>Burada soruları değil, <b>model cevaplarını</b> kontrol ediyorsun. ${K.length} kısa cevap var (~5 dk); hangi modelin yazdığı ve kodun ne puan verdiği gizli.</p>
 <p>Her kartta soru, doğru cevap ve modelin cevabı var. Tek soru: <b>Model, sorulan tarih için doğru cevabı vermiş mi?</b></p>
 <ul><li>Kelimesi kelimesine aynı olması gerekmez: "7 yıl" ile "yedi yıl", "Cumhurbaşkanı" ile "Cumhurbaşkanınca" aynı.</li>
 <li>Doğru cevabı söyleyip yanına <b>yanlış sayılan</b> ifadeyi de doğruymuş gibi ekliyorsa: Hayır.</li>
 <li>Cevabı olmayan sorularda model "yok / bilmiyorum / kanunda düzenlenmemiş" diyorsa: Evet.</li>
 <li>Karar veremiyorsan "Emin değilim" de; sorun değil.</li></ul>
 <button class="btn e" onclick="git(0)">Başla<kbd>↵</kbd></button></div>`;return}
 if(d.i>=K.length){const n=Object.keys(d.k).length;m.innerHTML=`<div class="kart" style="text-align:center"><h2 style="margin-top:0">${n===K.length?"Bitti":"Neredeyse bitti"}</h2>
 <p>${n} / ${K.length} cevap kontrol edildi.</p><button class="btn e" onclick="indir()">Kararları indir</button>
 <p class="not">İndirilenler'e <code>puanlama_kontrol.json</code> iner. Sonra bana "puanlama kontrolü bitti" yaz.</p>
 <button class="btn k" onclick="git(0)">Başa dön</button></div>`;return}
 const k=K[d.i],v=d.k[k.anahtar];
 m.innerHTML=`<div class="kart"><div class="soru">${esc(k.soru)}</div>
 <div class="sat">Doğru cevap: <span class="roz dg">${esc(k.dogru)}</span></div>
 ${k.yanlis?`<div class="sat">Yanlış sayılan (öbür tarihin cevabı): <span class="roz yn">${esc(k.yanlis)}</span></div>`:""}
 <div class="cev"><b>Modelin cevabı</b>${esc(k.cevap)}</div>
 <div class="sor">Model, sorulan tarih için doğru cevabı vermiş mi?</div>
 <div class="bt"><button class="btn e ${v==="evet"?"secili":""}" onclick="sec('evet')">Evet<kbd>E</kbd></button>
 <button class="btn h ${v==="hayir"?"secili":""}" onclick="sec('hayir')">Hayır<kbd>H</kbd></button>
 <button class="btn ${v==="emin_degil"?"secili":""}" onclick="sec('emin_degil')">Emin değilim<kbd>D</kbd></button></div></div>
 <div class="nav"><button class="btn k" onclick="git(d.i-1)">← Önceki</button><button class="btn k" onclick="git(d.i+1)">Sonraki →</button></div>`}
function git(i){d.i=Math.max(0,Math.min(K.length,i));kay();ciz();scrollTo({top:0})}
function sec(x){d.k[K[d.i].anahtar]=x;kay();ciz();setTimeout(()=>git(d.i+1),180)}
function indir(){const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify({surum:1,kararlar:d.k},null,2)],{type:"application/json"}));a.download="puanlama_kontrol.json";a.click()}
document.addEventListener("keydown",e=>{if(e.metaKey||e.ctrlKey)return;const t=e.key.toLocaleLowerCase("tr");
 if(e.key==="Enter"&&d.i<0)return git(0);if(d.i<0||d.i>=K.length)return;
 if(t==="e")sec("evet");else if(t==="h")sec("hayir");else if(t==="d")sec("emin_degil");else if(e.key==="ArrowRight")git(d.i+1);else if(e.key==="ArrowLeft")git(d.i-1)});
ciz();</script></body></html>"""


def hazirla():
    kartlar = ornekle()
    cikti = SORULAR / "puanlama_kontrol.html"
    cikti.write_text(SAYFA.replace("/*VERI*/null", json.dumps(kartlar, ensure_ascii=False).replace("</", "<\\/")),
                     encoding="utf-8")
    print(f"{len(kartlar)} cevap → {cikti}")


def uygula(yol: str):
    karar = json.loads(Path(yol).expanduser().read_text(encoding="utf-8"))["kararlar"]
    P = {f'{p["model"]}|{p["kosul"]}|{p["id"]}': p for p in jsonl_oku(KOK / "sonuclar" / ETIKET / "puanlar.jsonl")}
    satir, uyum, say = [], Counter(), Counter()
    for anahtar, k in karar.items():
        p = P[anahtar]
        oto = "evet" if p["tur"] == "dogru" else "hayir"
        if k == "emin_degil":
            say["emin_degil"] += 1
            continue
        tabaka = "dogru" if p["tur"] == "dogru" else "hata"
        uyum[(tabaka, k == oto)] += 1
        if k != oto:
            satir.append(f'| {p["model"]} | {p["kosul"]} | {p["id"]} | {p["tur"]} | {k} | {html.escape((p.get("cevap") or "")[:120])} |\n')
    d_n = uyum[("dogru", True)] + uyum[("dogru", False)]
    h_n = uyum[("hata", True)] + uyum[("hata", False)]
    r = ["# Puanlama kontrolü: kural tabanlı puanlayıcı ile insan kararı\n\n",
         f"Tabakalı kör örneklem (tohum {TOHUM}): puanlayıcının doğru dediği {d_n}, hata dediği {h_n} cevap "
         f"(hatalar bilerek fazla örneklendi); {say['emin_degil']} cevapta insan karar veremedi.\n\n",
         f"- Puanlayıcı **doğru** dediğinde insan da doğru dedi: {uyum[('dogru', True)]}/{d_n}\n",
         f"- Puanlayıcı **hata** dediğinde insan da hata dedi: {uyum[('hata', True)]}/{h_n}\n\n"]
    if satir:
        r.append("## Uyuşmayanlar\n\n| Model | Koşul | Soru | Otomatik | İnsan | Cevap |\n|---|---|---|---|---|---|\n" + "".join(satir))
    (KOK / "sonuclar" / ETIKET / "puanlama_kontrol.md").write_text("".join(r), encoding="utf-8")
    print("".join(r[:4]))


if __name__ == "__main__":
    {"hazirla": lambda: hazirla(), "uygula": lambda: uygula(sys.argv[2])}[sys.argv[1]]()
