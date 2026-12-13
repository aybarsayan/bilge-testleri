# 06 · Sosyal medya ve argo (48 paylaşım)

## Amaç

İngilizce sosyal medya paylaşımlarını Türk bir takipçinin yazacağı gibi çevirebiliyor mu? Kulüp ve kupa adları
("Bayern Munich" → "Bayern Münih"), filmlerin Türkçe adları ("The Godfather" → "Baba"), argo ("GOAT"), yemek adları.

## Yöntem

- 48 kurgusal paylaşım, hepsi İngilizce → Türkçe: **K** kulüp, kupa ve transfer dili (16) · **P** film ve dizi adları
  (12) · **D** argo ve deyimler (14) · **Y** yemek ve günlük kültür (6). Oyuncu adları uydurma; kulüp, lig ve film
  adları gerçek.
- Sıcaklık 0, en fazla 300 token (bulut modellerde 4.000). BİLGE, Gemma 3, TranslateGemma yerelde Q4_K_M; Qwen
  modelleri API, fp8; bulut modeller üst sınır için.

## Veri

Paylaşımlar `kod/sosyal.py` içindeki `M` listesinde: `(id, yön, kaynak, kabul, kaçın[, yarım])`.

## İstem

```
Translate the following segment into Turkish, without additional explanation.

{paylaşım}
```

TranslateGemma'ya kendi model kartındaki çevirmen istemi kalıbı verildi.

## Puanlama

- **Ana ölçü — LLM hakem (1–5)** (`kod/hakem.py`, istem birebir): aynı paylaşımın bütün çevirileri A, B, C… diye
  harflenip paylaşıma bağlı sabit tohumla karıştırılır ve model adı olmadan birlikte gösterilir. Ölçek: 5 = doğru
  anlam, yerleşik Türkçe adlar, doğal bir Türk paylaşımı gibi; 1 = yanlış anlam, çevrilmemiş ya da anlamsız.
  48 paylaşımın 3'ünde hakem cevabı okunamadı; ortalamalar 45 paylaşım üzerinden.
- **Yardımcı ölçü — otomatik:** kaçın listesi 0, yarım 0,5, kabul 1 (`sonuclar/ozet_otomatik.json`).

## Sonuçlar

Hakem ortalaması (1–5, n=45; `sonuclar/ozet_hakem.json`):

| Model | Ayar | Ortalama | K | P | D | Y |
|---|---|---|---|---|---|---|
| *GPT-6.2 Sol* | bulut | *4,78* | 4,93 | 4,73 | 4,71 | 4,67 |
| *Opus 5.5* | bulut | *4,49* | 4,64 | 4,64 | 4,14 | 4,67 |
| *Gemini 3.8 Flash* | bulut | *4,33* | 4,36 | 4,45 | 4,07 | 4,67 |
| **BİLGE Çeviri 27B** | Q4_K_M | **3,67** | 3,57 | 3,73 | 3,43 | 4,33 |
| TranslateGemma 27B | Q4_K_M | 3,60 | 3,64 | 3,00 | 3,93 | 3,83 |
| Qwen3.8 27B | API, fp8 | 3,49 | 3,79 | 3,36 | 3,36 | 3,33 |
| Gemma 3 27B | Q4_K_M | 3,40 | 3,57 | 3,18 | 3,29 | 3,67 |
| Qwen3.5 27B | API, fp8 | 2,82 | 2,71 | 2,64 | 2,79 | 3,50 |

Açık modeller arasında BİLGE en yüksek ortalamada; farklar küçük (TranslateGemma ile 0,07).

## Örnekler (`sonuclar/*.jsonl`, hakem puanıyla)

**"He's the GOAT. No debate."**

| Model | Çeviri | Hakem |
|---|---|---|
| BİLGE | "O, GOAT. Tartışmaya gerek yok." | 3 |
| Gemma 3 | "O, keçidir. Tartışmaya gerek yok." | 1 |
| TranslateGemma | "O, gelmiş geçmiş en iyisi. Tartışmaya gerek yok." | 5 |
| GPT-6.2 Sol | "O, tüm zamanların en iyisi. Tartışmasız." | 5 |

**"The Godfather is still the greatest film ever made. Change my mind."** — BİLGE: "Baba hala yapılmış en büyük
film. Fikrimi değiştirin." · Qwen3.5: "Kumbaro hala yapılmış en büyük filmdir…" (filmin adı yanlış).

## Nasıl çalıştırılır

```bash
cd testler/06-sosyal-medya/kod
python sosyal.py uret bilge-ceviri-27b-q4 http://localhost:8082/v1 bilge
python sosyal.py uret qwen3.8-27b-fp8 https://openrouter.ai/api/v1 qwen/qwen3.8-27b api
python sosyal.py puan                                   # sonuclar/ozet_otomatik.json
HAKEM_MODEL=saglayici/model-adi python hakem.py         # sonuclar/hakem_llm.json, ozet_hakem.json
```

## Bilinen sınırlar

- 48 paylaşım; grup başına 6–16 madde, grup ortalamaları oynak.
- Hakem büyük, ticari bir bulut modeldi; bu modelin ailesinden bir model tabloda yarışanlar arasında da var. Bulut
  modellerin puanları bu yüzden temkinle okunmalı; açık modeller arasındaki karşılaştırma bundan etkilenmez.
- Paylaşımlar kurgusal ve kısa; gerçek sosyal medyadaki yazım hatalarını, emojiyi ve bağlamı tam yansıtmaz.
