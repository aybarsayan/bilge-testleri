# 11 · Embedding: İngilizce ↔ Türkçe eşleştirme

## Amaç

BİLGE'nin 1 milyar parametreli embedding modeli, bir İngilizce cümleyi Türkçe karşılığıyla (ve tersini) ne kadar
iyi eşleştiriyor? Arama ve RAG sistemlerinde embedding modeli doğru belgeyi bulmanın ilk adımıdır.

## Yöntem

- Modeller (hepsi sentence-transformers, **BF16**): BİLGE Embedding 1B, `intfloat/multilingual-e5-large-instruct`
  (0,56B), `Qwen/Qwen3-Embedding-4B`. Her modele kendi belgelediği yönerge öneki verildi (`kod/emb_test.py`, `onek`).
- **T1 (ana ölçü):** EA-MT test setindeki 4.471 İngilizce cümle ve insan çevirisi. Her İngilizce cümle için 4.471
  Türkçe cümle arasında en benzeri doğru çeviri mi (ilk sıradaki doğru, EN→TR); ayrıca ters yön (TR→EN).
- **T3:** 8 konuda 48 kurgusal Türkçe taraftar yorumu; İngilizce sorgu ile ilk 5'teki doğru konu oranı.
- **T4 ve cümle bağlamı:** küçük kelime/cümle setleri; doğru Türkçe karşılık mı, kelimesi kelimesine çeviri mi
  İngilizceye daha yakın?

## Veri

T1 için EA-MT `sapienza_test_tr.jsonl` (depoda yok, bkz. [veri/INDIR.md](veri/INDIR.md)). T3, T4 ve cümle bağlamı
verileri kurgusaldır ve betiklerin içindedir.

## İstem (yönerge önekleri)

```
BİLGE:  Yönerge: Anlamsal olarak benzer metni getirin\nSorgu: 
e5:     Instruct: Retrieve semantically similar text\nQuery: 
Qwen:   Instruct: Retrieve semantically similar text\nQuery:
```

## Puanlama

Kosinüs benzerliği (normalize vektörlerin iç çarpımı); T1'de ilk sıradaki doğru oranı (accuracy@1), T3'te precision@5.

## Sonuçlar

| Model | Boyut | T1 EN→TR % (n=4.471) | T1 TR→EN % | T3 precision@5 % |
|---|---|---|---|---|
| **BİLGE Embedding 1B** | 1B | **93,63** | **93,56** | 58,8 |
| multilingual-e5-large-instruct | 0,56B | 91,43 | 86,54 | **71,2** |
| Qwen3-Embedding-4B | 4B | 87,63 | 88,37 | 52,5 |

Cümle çevirisi eşleştirmede (T1) BİLGE önde.

Küçük ek ölçümler farklı bir tablo gösteriyor. Altı cümle çiftinde (`sonuclar/cumle_baglam.json`; ör. "I drink rose
hip tea every winter." için "…kuşburnu çayı…" ile "…gül kalçası çayı…") doğru Türkçe karşılığı kelimesi kelimesine
çeviriden daha yakın bulan çift sayısı: BİLGE 1/6, e5 3/6, Qwen 3/6. Tek kelime düzeyinde de (T4) BİLGE'de
"rose hips", "gül kalçası"na (0,736) "kuşburnu"ndan (0,533) daha yakın. Yani BİLGE Çeviri modelinin bildiği yerleşik
karşılıklar (02 testi) bu ölçümlerde embedding modeline yansımıyor; setler çok küçük olduğu için yalnız örnek olarak
verildi.

## Nasıl çalıştırılır

```bash
export MODEL_KLASORU=~/modeller                    # bilge-embedding-1b/, e5-large-instruct/, qwen3-embedding-4b/
bash testler/11-embedding/kod/emb_indir.sh         # karşılaştırma modellerini indirir
python testler/11-embedding/kod/emb_test.py bilge-embedding-1b multilingual-e5-large-instruct qwen3-embedding-4b
python testler/11-embedding/kod/emb_cumle.py       # sonuclar/cumle_baglam.json
```

CUDA'lı bir GPU, `torch` ve `sentence-transformers` gerekir.

## Bilinen sınırlar

- T1 cümle düzeyinde çeviri eşleştirmedir; belge araması ya da Türkçe-Türkçe arama değildir.
- T3, T4 ve cümle bağlamı çok küçük, kurgusal setler; genelleme için kullanılmamalı.
- Modellerin boyutları farklı (0,56B – 4B); tablo aynı boy sınıfı karşılaştırması değildir.
