"""Rapor: tablolar, grafikler, hata örnekleri, kamu kurumu için model seçim kartı.

Kullanım: python kod/rapor.py --etiket on
Girdi: sonuclar/{etiket}/ozet.json, puanlar.jsonl
Çıktı: sonuclar/{etiket}/rapor.md, hata_ornekleri.md, secim_karti.md, grafikler/*.png
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from llm import modelleri_yukle
from ortak import KOK, jsonl_oku, SORULAR

KOSUL_AD = {"kapali": "Kapalı kitap", "duz": "Düz RAG (güncel metin + değişiklik notları)", "tarih": "Tarih ayarlı RAG"}
KOSUL_KISA = {"kapali": "Kapalı kitap", "duz": "Düz RAG", "tarih": "Tarih ayarlı RAG"}
KOSUL_RENK = {"kapali": "#257de0", "duz": "#f47230", "tarih": "#00b894"}  # doğrulanmış kategorik sıra 1–3
SINIF_AD = {"kucuk": "Küçük (≤3B)", "orta": "Orta (~9B)", "buyuk": "Büyük (27–35B)", "tavan": "Tavan (bulut)"}
SINIF_SIRA = ["kucuk", "orta", "buyuk", "tavan"]
AILE_AD = {"A": "Zaman çifti", "B": "Değişiklik künyesi", "C": "Güncel metin", "D": "Yürürlük durumu",
           "E": "Cevapsız soru"}
# Q4_K_M yaklaşık bellek (ağırlık + 8K bağlam); bulut modelleri için yok
VRAM_TAHMINI = {"kumru-2b": "~2 GB", "qwen3.5-2b": "~2,5 GB", "bilge-kucuk": "~1–2 GB", "qwen3.5-9b": "~7 GB",
                "qwen3.5-27b": "~18 GB", "qwen3.8-27b": "~18 GB", "qwen4-35b-a3b": "~37 GB, 24 GB'a sığmaz", "qwen3.5-35b-a3b": "~22 GB", "bilge-27b": "~18 GB"}
METIN = "#191919"
IKINCIL = "#666666"
IZGARA = "#e6e6e6"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": IKINCIL, "axes.labelcolor": METIN,
    "xtick.color": IKINCIL, "ytick.color": IKINCIL, "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.dpi": 200,
})


def yuzde(x) -> str:
    return "–" if x is None else f"%{x * 100:.0f}"


def ga(d) -> str:
    return f'{yuzde(d["dogruluk"])} ({d["ga_alt"] * 100:.0f}–{d["ga_ust"] * 100:.0f})'


def model_sirasi(modeller: list[str]) -> list[str]:
    M = modelleri_yukle()
    return sorted(modeller, key=lambda m: (SINIF_SIRA.index(M.get(m, {}).get("sinif", "tavan")), m))


def gruplu_cubuk(ozet, metrik, baslik, dosya, ga_var=False, alt_yazi=""):
    modeller = model_sirasi(sorted({d["model"] for d in ozet}))
    kosullar = [k for k in ("kapali", "duz", "tarih") if any(d["kosul"] == k for d in ozet)]
    tablo = {(d["model"], d["kosul"]): d for d in ozet}
    fig, ax = plt.subplots(figsize=(max(8, 1.25 * len(modeller) + 2), 5.2))
    gen = 0.8 / len(kosullar)
    for i, k in enumerate(kosullar):
        xs, ys, hata = [], [], [[], []]
        for j, m in enumerate(modeller):
            d = tablo.get((m, k))
            if not d or d.get(metrik) is None:
                continue
            x = j + (i - (len(kosullar) - 1) / 2) * gen
            y = d[metrik]
            xs.append(x)
            ys.append(y)
            if ga_var:
                hata[0].append(max(0, y - d["ga_alt"]))
                hata[1].append(max(0, d["ga_ust"] - y))
        ax.bar(xs, ys, width=gen - 0.03, color=KOSUL_RENK[k], label=KOSUL_KISA[k], edgecolor="white", linewidth=1)
        if ga_var:
            ax.errorbar(xs, ys, yerr=hata, fmt="none", ecolor=IKINCIL, elinewidth=1, capsize=2)
        for n, (x, y) in enumerate(zip(xs, ys)):
            ust = y + (hata[1][n] if ga_var else 0)
            ax.text(x, ust + 0.012, f"{y * 100:.0f}", ha="center", va="bottom", fontsize=8, color=METIN)
    M = modelleri_yukle()
    etiketler = [m + ("\n(Türkçe)" if M.get(m, {}).get("turkce") else "") for m in modeller]
    ax.set_xticks(range(len(modeller)), etiketler, fontsize=9)
    ax.set_ylim(0, 1.12)
    ax.set_yticks([0, .25, .5, .75, 1], ["0", "25", "50", "75", "100"])
    ax.set_ylabel("%")
    ax.yaxis.grid(True, color=IZGARA, linewidth=0.8)
    ax.set_axisbelow(True)
    # sınıf ayraçları
    onceki = None
    for j, m in enumerate(modeller):
        s = M.get(m, {}).get("sinif")
        if onceki is not None and s != onceki:
            ax.axvline(j - 0.5, color=IZGARA, linewidth=1)
        onceki = s
    ax.set_title(baslik, loc="left", fontsize=13, color=METIN, pad=26)
    ax.legend(ncol=len(kosullar), loc="upper left", bbox_to_anchor=(0, 1.08), frameon=False, fontsize=9)
    if alt_yazi:
        fig.text(0.01, 0.005, alt_yazi, fontsize=8, color=IKINCIL)
    fig.tight_layout()
    fig.savefig(dosya)
    plt.close(fig)


def tekli_cubuk(veriler, baslik, dosya, alt_yazi=""):
    modeller = model_sirasi(list(veriler))
    fig, ax = plt.subplots(figsize=(8, 0.5 * len(modeller) + 1.8))
    ys = [veriler[m] for m in modeller]
    ax.barh(range(len(modeller)), ys, color="#257de0", height=0.55)
    for i, y in enumerate(ys):
        ax.text(y + 0.01, i, f"%{y * 100:.0f}", va="center", fontsize=9, color=METIN)
    ax.set_yticks(range(len(modeller)), modeller, fontsize=9)
    ax.invert_yaxis()
    ust = max(1e-9, max(ys)) * 1.25 + 0.02
    ax.set_xlim(0, ust)
    adim = 0.1 if ust <= 0.6 else 0.25
    tik = [i * adim for i in range(int(ust / adim) + 1)]
    ax.set_xticks(tik, [f"%{x * 100:.0f}" for x in tik])
    ax.xaxis.grid(True, color=IZGARA, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.set_title(baslik, loc="left", fontsize=12, color=METIN)
    if alt_yazi:
        fig.text(0.01, 0.005, alt_yazi, fontsize=8, color=IKINCIL)
    fig.tight_layout()
    fig.savefig(dosya)
    plt.close(fig)


def hata_ornekleri(puanlar, sorular, n=3) -> str:
    rnd = random.Random(1)
    satir = ["# Hata örnekleri\n", "Her hata türünden rastgele örnekler (tohum sabit). Altın cevap veriden gelir.\n"]
    for tur, aciklama in (("eski_surum", "Sorulan tarihte değil, diğer sürümde geçerli olan hükmü söyledi"),
                          ("uydurma", "Cevabı olmayan soruya (var olmayan madde / yürürlük öncesi / kapsam dışı) cevap uydurdu"),
                          ("yanlis", "Yanlış cevap"), ("ret", "Cevabı olan soruda 'bilmiyorum' dedi"),
                          ("kararsiz", "İki sürümün hükmünü birden söyledi")):
        havuz = [p for p in puanlar if p["tur"] == tur]
        if not havuz:
            continue
        satir.append(f"\n## {tur} — {aciklama} ({len(havuz)} yanıt)\n")
        for p in rnd.sample(havuz, min(n, len(havuz))):
            s = sorular[p["id"]]
            satir.append(f"- **{p['model']} / {KOSUL_KISA[p['kosul']]}** — {s['soru']}\n"
                         f"  - Altın: `{s.get('cevap')}`" + (f" · diğer sürüm: `{s['yasak'][0]}`" if s.get('yasak') else "")
                         + f"\n  - Model: `{(p.get('cevap') or 'null')[:300]}`\n")
    return "".join(satir)


def ondalik(x, basamak: int) -> str:
    """Türkçe ondalık virgül: "3.469" binlik ayraçlı sayı sanılmasın."""
    if x is None:
        return "—"
    return f"{x:.{basamak}f}".replace(".", ",")


def ortam(kayit: dict) -> str:
    """Modelin nerede koşulduğu: yayın tablosunda API ve yerel satırlar karışabilir."""
    url = kayit.get("base_url", "")
    if ":11434" in url:
        return "Mac · Ollama (yerel)"
    if "localhost" in url:
        return "RTX 5090 · 4-bit (yerel)"
    return "API (OpenRouter)"


def olculen_vram(klasor: Path | None) -> dict[str, str]:
    """sonuclar/<etiket>/vram.tsv (kod/vram_kaydet.sh) → {model: "x,x GB (ölçülen)"}; aynı model birden çok kez ölçüldüyse en büyüğü."""
    if klasor is None or not (klasor / "vram.tsv").exists():
        return {}
    en: dict[str, int] = {}
    for satir in (klasor / "vram.tsv").read_text(encoding="utf-8").splitlines():
        p = satir.strip().split("\t")
        if len(p) == 2 and p[1].isdigit():
            en[p[0]] = max(en.get(p[0], 0), int(p[1]))
    return {m: f"{ondalik(mib / 1024, 1)} GB (ölçülen)" for m, mib in en.items()}


def secim_karti(ozet, klasor: Path | None = None) -> str:
    M = modelleri_yukle()
    tablo = {(d["model"], d["kosul"]): d for d in ozet}
    modeller = model_sirasi(sorted({d["model"] for d in ozet}))
    olculen = olculen_vram(klasor)
    s = ["# Kamu kurumu için model seçim kartı\n",
         "Kurumun gerçek kullanımına en yakın koşul: **tarih ayarlı RAG** (model, sorulan tarihte yürürlükte olan madde "
         "metniyle çalışır). Bellek: \"ölçülen\" = koşu sonunda `nvidia-smi` (GPU'daki toplam kullanım), \"tahmin\" = "
         "Q4 ağırlık + 8K bağlam; bulut modelleri kurum dışına veri çıkarır. Çıktı token/sn uçtan uca ölçülür "
         "(bağlamı okuma süresi dahil; saf üretim hızından düşüktür).\n\n",
         "| Model | Sınıf | Ortam | Tarih ayarlı RAG doğruluğu (%95 GA) | Uydurma | Gereksiz ret | Ort. yanıt (sn) | "
         "Çıktı token/sn | Kurum içi bellek |\n",
         "|---|---|---|---|---|---|---|---|---|\n"]
    for m in modeller:
        d = tablo.get((m, "tarih"))
        if not d:
            continue
        sinif = M.get(m, {}).get("sinif", "?")
        tahmin = VRAM_TAHMINI.get(m.removesuffix("-q4"))
        bellek = olculen.get(m) or (f"{tahmin} (tahmin)" if tahmin else "bulut (veri dışarı çıkar)")
        sure = ondalik(d["ort_sure_sn"], 1)
        hiz = ondalik(d.get("cikis_token_sn"), 1)
        s.append(f"| {m} | {SINIF_AD.get(sinif, sinif)} | {ortam(M.get(m, {}))} | {ga(d)} | {yuzde(d['uydurma_orani'])} | "
                 f"{yuzde(d['gereksiz_ret'])} | {sure} | {hiz} | {bellek} |\n")
    s.append("\nOkuma notu: İki modeli kıyaslamak için ayrı aralıkların çakışmasına değil, rapordaki eşleştirilmiş fark tablosuna (§4b) bakılır. Yanıt süresi ve token/sn "
             "API üzerinden ölçülmüşse ağ gecikmesini ve sağlayıcının donanımını yansıtır; yerel donanım ölçümü değildir. "
             "Yalnızca aynı Ortam'daki satırların hızları karşılaştırılabilir.\n")
    return "".join(s)


def yontem_notlari(sorular, gecersiz, M, modeller, klasor: Path | None = None) -> str:
    from getir import baglam
    from ortak import normallestir
    B = [s for s in sorular.values() if s["aile"] == "B"]
    tavan = {}
    for k in ("duz", "tarih"):
        tavan[k] = sum(normallestir((s.get("kaynak_kanit") or "")[:50]) in normallestir(baglam(s, k)[0]) for s in B)
    jsonsuz = [m for m in modeller if M.get(m, {}).get("json_destek") is False]
    s = ["\n## 5. Yöntem notları ve sınırlılıklar\n\n",
         f"- **Soru kalite denetimi:** A ve C soruları, kaynak sürüm metinleriyle birlikte ikinci bir model geçişinden "
         f"geçirildi (test edilen modellerden biri değil); ayrıca altın cevabı tarih ayarlı bağlamın karakter bütçesine "
         f"sığmayan sorular çıkarıldı. Toplam {len(gecersiz)} soru (A'da çiftin iki tarafı birlikte) puanlamadan "
         f"çıkarıldı. Gerekçeler: `sorular/denetim.jsonl`, `sorular/elle.jsonl`.\n",
         f"- **Değişiklik künyesi (B) cevaplanabilirlik tavanı:** Bağlamda doğru künyenin bulunduğu soru sayısı — "
         f"düz RAG {tavan['duz']}/{len(B)}, tarih ayarlı RAG {tavan['tarih']}/{len(B)}. Tarih ayarlı koşulda, "
         f"sonraki bir değişikliği de anan birleşik notlar o tarihte gösterilmez (geleceği sızdırmamak için).\n",
         "- **Bağlam:** Getirilen her maddeye, o tarihe (düz RAG'de bugüne) kadar yürürlüğe girmiş değişiklik notları "
         "(satır içi notlar + dipnotlar) eklenir; resmî metin de böyle yayımlanır. Top-k 3, madde başına 2.200 + 1.500 karakter.\n",
         "- **Puanlama:** Kurala dayalı. Zaman çiftlerinde (A) yalnızca iki sürümü birbirinden ayıran kelime kökleri ve "
         "sayılar karşılaştırılır; model, sorulan tarihin ibaresini taşıyıp diğerini taşımıyorsa doğru sayılır.\n",
         "- **Biçim:** JSON çıkmayan yanıtlar ham metin olarak puanlanır; küçük modeller biçim yüzünden cezalandırılmaz.\n"]
    if jsonsuz:
        s.append(f"- **JSON modu kapalı modeller:** {', '.join(jsonsuz)} — istem yine JSON ister; sağlayıcının JSON modu "
                 "bu modellerde bozuk çıktı ürettiği / desteklenmediği için kapatıldı.\n")
    if klasor is not None:
        yedek = defaultdict(int)
        for f in (klasor / "ham").glob("*.jsonl"):
            for h in jsonl_oku(f):
                if h.get("json_yedek"):
                    yedek[h["model"]] += 1
        if yedek:
            s.append("- **Bozuk çıktı kuralı:** Yanıt anlamsız bir rakam dizisiyse (sağlayıcı JSON modu arızası) aynı istek bir kez "
                     "JSON modu kapalı tekrarlanır; kural tüm modellere uygulanır. Tetiklendiği yanıtlar: "
                     + ", ".join(f"{m} {n}" for m, n in sorted(yedek.items())) + ".\n")
    from collections import Counter as _C
    aile_n = _C(q["aile"] for q in sorular.values())
    s.append("- **Alt grup büyüklükleri:** " + ", ".join(f"{AILE_AD[x]} n={aile_n[x]}" for x in "ABCDE")
             + ". Küçük ailelerde (D, E) bir soru yaklaşık 5 puan eder; aile kırılımı oranları geniş belirsizlikle okunmalı.\n")
    s.append("- **Qwen'lerde düşünme kapalı:** Bütün Qwen modellerinde `enable_thinking: false` (açıkken token sınırı içinde sık sık "
             "boş cevap). Bütün modellere aynı istem, ayar ve cevap bütçesi; akıl yürütme modunda sonuçlar farklı olabilir.\n")
    s.append("- **Tarih ayarlı koşul bir üst sınırdır:** Sorularda kanun, madde ve tarih yazılıdır; gerçek bir asistan bunları önce kendisi "
             "bulmak zorundadır. Bu koşul modelin doğru metin elindeyken ne yaptığını ölçer, uçtan uca başarıyı değil.\n")
    s.append("- **Ön sonuç uyarısı:** API üzerinden alınan sonuçlar sağlayıcının nicemleme/ayarlarına bağlıdır. "
             "Yayın tablosunda açık modeller mümkün olduğunca aynı makinede (RTX 5090), Q4 nicemlemeyle yeniden koşulur; "
             "her satırın nerede koşulduğu seçim kartındaki **Ortam** sütunundadır.\n")
    return "".join(s)


def karsilastirma(ozet, eski_yol: Path, modeller) -> str:
    if not eski_yol.exists():
        return ""
    eski = {(d["model"], d["kosul"]): d for d in json.loads(eski_yol.read_text())}
    yeni = {(d["model"], d["kosul"]): d for d in ozet}
    s = ["\n## 6. Değişiklik notlarının etkisi (aynı modeller, notsuz bağlam → notlu bağlam)\n\n",
         "| Model | Koşul | Genel (notsuz → notlu) | Künye/B (notsuz → notlu) | Zaman/A (notsuz → notlu) |\n|---|---|---|---|---|\n"]
    for m in modeller:
        for k in ("duz", "tarih"):
            e, y = eski.get((m, k)), yeni.get((m, k))
            if e and y:
                s.append(f"| {m} | {KOSUL_KISA[k]} | {yuzde(e['dogruluk'])} → {yuzde(y['dogruluk'])} | "
                         f"{yuzde(e['aile_B'])} → {yuzde(y['aile_B'])} | {yuzde(e['aile_A'])} → {yuzde(y['aile_A'])} |\n")
    return "".join(s)


def eslesik_farklar(puanlar, modeller, M, n: int = 2000, tohum: int = 11) -> str:
    """Aynı sınıftaki model çiftleri için doğruluk farkının eşleştirilmiş (aynı sorular) bootstrap %95 aralığı.
    Örnekleme birimi: A ailesinde zaman çifti (iki taraf birlikte), diğerlerinde soru. Aralık 0'ı kapsıyorsa
    fark bu soru setiyle ayırt edilemiyor demektir (eşdeğerlik kanıtı değildir)."""
    import random
    from itertools import combinations
    tablo = {}
    for p in puanlar:
        tablo[(p["model"], p["kosul"], p["id"])] = p
    s = ["\n## 4b. Eşleştirilmiş farklar (aynı sınıf, aynı sorular)\n\n"
         "Fark = soldaki model eksi sağdaki model, yüzde puan. Aralık 0'ı kapsıyorsa fark bu testle **ayırt edilemiyor** "
         "(bu, \"eşit\" demek değildir). Çok sayıda kıyas yapıldığından tek tek \"önde\" sonuçları keşif amaçlı okunmalı; sınırdaki aralıklar (0'a çok yakın) temkinle yorumlanır. Ayrı ayrı güven aralıklarının çakışması fark yokluğu anlamına gelmez; kıyas bu tablodan yapılır.\n\n"
         "| Koşul | Model | Model | Fark | %95 aralık | Okuma |\n|---|---|---|---|---|---|\n"]
    sinif = {}
    for m in modeller:
        sinif.setdefault(M.get(m, {}).get("sinif", "?"), []).append(m)
    ciftler = []
    for c, ms in sinif.items():
        if c in ("kucuk", "buyuk"):
            ciftler += list(combinations(ms, 2))
    bilgeler = [m for m in modeller if "bilge" in m]
    for b in bilgeler:
        for m in modeller:
            if m != b and (b, m) not in ciftler and (m, b) not in ciftler and M.get(m, {}).get("sinif") != "tavan":
                ciftler.append((b, m))
    for k in ("kapali", "duz", "tarih"):
        for a, b in ciftler:
            ortak = sorted({i for (m, kk, i) in tablo if m == a and kk == k} & {i for (m, kk, i) in tablo if m == b and kk == k})
            if not ortak:
                continue
            birim = {}
            for i in ortak:
                p = tablo[(a, k, i)]
                anahtar = p.get("cift_id") or i
                birim.setdefault(anahtar, []).append(tablo[(a, k, i)]["dogru"] - tablo[(b, k, i)]["dogru"])
            gruplar = list(birim.values())
            toplam_n = sum(len(g) for g in gruplar)
            fark = sum(sum(g) for g in gruplar) / toplam_n
            rnd = random.Random(tohum)
            orn = []
            for _ in range(n):
                sec = [gruplar[rnd.randrange(len(gruplar))] for _ in gruplar]
                orn.append(sum(sum(g) for g in sec) / sum(len(g) for g in sec))
            orn.sort()
            alt, ust = orn[int(0.025 * n)], orn[int(0.975 * n) - 1]
            okuma = "ayırt edilemiyor" if alt <= 0 <= ust else (f"{a} önde" if fark > 0 else f"{b} önde")
            s.append(f"| {KOSUL_KISA[k]} | {a} | {b} | {fark * 100:+.1f} | {alt * 100:+.1f} / {ust * 100:+.1f} | {okuma} |\n")
    return "".join(s)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--etiket", default="on")
    p.add_argument("--karsilastir", default=None, help="ör. on-v0-notsuz: değişiklik notları olmadan aynı koşu")
    a = p.parse_args()
    klasor = KOK / "sonuclar" / a.etiket
    ozet = json.loads((klasor / "ozet.json").read_text())
    puanlar = jsonl_oku(klasor / "puanlar.jsonl")
    tum_sorular = {s["id"]: s for s in jsonl_oku(SORULAR / "v1.jsonl")}
    from ortak import gecersiz_sorular
    gecersiz = gecersiz_sorular()
    sorular = {k: v for k, v in tum_sorular.items() if k not in gecersiz}
    graf = klasor / "grafikler"
    graf.mkdir(exist_ok=True)
    not_ = "Kaynak: Mevzuat Zaman Testi (657 DMK + 5237 TCK). Çubuk = doğruluk, çizgi = %95 bootstrap güven aralığı."

    gruplu_cubuk(ozet, "dogruluk", "Genel doğruluk: model × koşul", graf / "1-genel-dogruluk.png", ga_var=True,
                 alt_yazi=not_)
    # Yalnız A ailesi (zaman)
    a_ozet = [dict(d, a=d["aile_A"]) for d in ozet]
    gruplu_cubuk(a_ozet, "aile_A", "Zaman sorularında doğruluk (aynı soru, iki farklı tarih)",
                 graf / "2-zaman-dogruluk.png", alt_yazi="Kaynak: Mevzuat Zaman Testi, A ailesi.")
    gruplu_cubuk(ozet, "zc_iki_tarihte_ayni_cevap",
                 "Hüküm değiştiği hâlde iki tarihe AYNI cevabı verme oranı (düşük = iyi)",
                 graf / "3-iki-tarihte-ayni.png", alt_yazi="Kaynak: Mevzuat Zaman Testi, A ailesi çiftleri.")
    uyd = {d["model"]: d["uydurma_orani"] for d in ozet if d["kosul"] == "tarih"}
    if uyd:
        tekli_cubuk(uyd, "Tarih ayarlı RAG'de kendinden emin yanlış cevap oranı (düşük = iyi)",
                    graf / "4-uydurma.png", alt_yazi="Cevapsız sorulara uydurulan cevaplar + modelin JSON'da 'emin: true' dediği yanlışlar (JSON'suz yanıtlarda güven bilinmez, sayılmaz).")

    # rapor.md
    modeller = model_sirasi(sorted({d["model"] for d in ozet}))
    tablo = {(d["model"], d["kosul"]): d for d in ozet}
    M = modelleri_yukle()
    r = [f"# Mevzuat Zaman Testi — sonuçlar ({a.etiket})\n\n",
         f"Puanlanan soru: {len(sorular)} (üretilen {len(tum_sorular)}, kalite denetiminde çıkarılan {len(gecersiz)}) · Kanunlar: 657 DMK, 5237 TCK · Koşullar: {', '.join(KOSUL_AD.values())}\n\n",
         "## 1. Genel doğruluk (%95 güven aralığı)\n\n| Model | Sınıf | " + " | ".join(KOSUL_KISA.values()) + " |\n|---|---|---|---|---|\n"]
    for m in modeller:
        hucre = [ga(tablo[(m, k)]) if (m, k) in tablo else "–" for k in ("kapali", "duz", "tarih")]
        r.append(f"| {m}{' (TR)' if M.get(m, {}).get('turkce') else ''} | {SINIF_AD.get(M.get(m, {}).get('sinif'), '?')} | "
                 + " | ".join(hucre) + " |\n")
    for k in ("kapali", "duz", "tarih"):
        r.append(f"\n## 2{'abc'['kapali duz tarih'.split().index(k)]}. Aile kırılımı — {KOSUL_AD[k]}\n\n| Model | "
                 + " | ".join(AILE_AD.values()) + " |\n|---|---|---|---|---|---|\n")
        for m in modeller:
            d = tablo.get((m, k))
            if d:
                r.append(f"| {m} | " + " | ".join(yuzde(d[f'aile_{x}']) for x in "ABCDE") + " |\n")
    r.append("\n## 3. Zaman davranışı (A ailesi)\n\n| Model | Koşul | Çiftin ikisi de doğru | İki tarihte aynı cevap | "
             "Eski/diğer sürümü söyleme |\n|---|---|---|---|---|\n")
    for m in modeller:
        for k in ("kapali", "duz", "tarih"):
            d = tablo.get((m, k))
            if d:
                r.append(f"| {m} | {KOSUL_KISA[k]} | {yuzde(d['zc_ikisi_dogru'])} | {yuzde(d['zc_iki_tarihte_ayni_cevap'])} | "
                         f"{yuzde(d['eski_surum_orani_A'])} |\n")
    r.append("\n## 4. Güvenilirlik\n\n| Model | Koşul | Kendinden emin yanlış | Gereksiz ret | Biçim hatası | Ort. süre (sn) | Maliyet ($) |\n"
             "|---|---|---|---|---|---|---|\n")
    for m in modeller:
        for k in ("kapali", "duz", "tarih"):
            d = tablo.get((m, k))
            if d:
                r.append(f"| {m} | {KOSUL_KISA[k]} | {yuzde(d['uydurma_orani'])} | {yuzde(d['gereksiz_ret'])} | "
                         f"{yuzde(d['bicim_hatasi'])} | {ondalik(d['ort_sure_sn'], 1)} | {ondalik(d['usd'], 3)} |\n")
    r.append(eslesik_farklar(puanlar, modeller, M))
    r.append(yontem_notlari(sorular, gecersiz, M, modeller, klasor))
    if a.karsilastir:
        r.append(karsilastirma(ozet, KOK / "sonuclar" / a.karsilastir / "ozet.json", modeller))
    r.append("\n## Grafikler\n\n" + "".join(f"![{g.stem}](grafikler/{g.name})\n\n" for g in sorted(graf.glob("*.png"))))
    (klasor / "rapor.md").write_text("".join(r), encoding="utf-8")
    (klasor / "hata_ornekleri.md").write_text(hata_ornekleri(puanlar, sorular), encoding="utf-8")
    (klasor / "secim_karti.md").write_text(secim_karti(ozet, klasor), encoding="utf-8")
    print("yazıldı:", klasor / "rapor.md")


if __name__ == "__main__":
    main()
