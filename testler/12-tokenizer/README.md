# 12 · Tokenizer: Türkçeye ne kadar yer ayrılmış?

## Amaç

Bir modelin tokenizer'ı (sözlüğü), eğitildiği verideki dil karışımını dolaylı olarak yansıtır: sık görülen dizgiler
sözlüğe girer. İki soru: (1) sözlükte Türkçeye özgü parçaların payı ne? (2) Aynı Türkçe metin kaç parçaya bölünüyor?

## Yöntem

- **Türkçe harf payı** (`kod/turkce_payi.py`): sözlükteki Latin harfli, kelime benzeri parçaların yüzde kaçı yalnız
  Türkçede (ve Türk dillerinde) bulunan harflerden birini (ğ, ı, ş, İ) taşıyor. Ek ölçüler: sözlükte bütün hâlinde
  duran Türkçe kelime sayısı, BPE birleştirme sırasında " için", " the" gibi simgelerin yeri.
- **Parça sayısı** (`kod/token_verim.py`): `veri/token_metinler.json`'daki kısa Türkçe ve İngilizce metinler (gündelik,
  resmî, mevzuat, konuşma, Türkçe karaktersiz yazılmış) ve tek kelimeler her tokenizer'da kaç parçaya bölünüyor.
- Kaynaklar: GGUF dosyalarındaki sözlük (betikteki küçük okuyucu), Hugging Face `tokenizer.json`, llama.cpp sunucusunun
  `/tokenize` uç noktası, `tiktoken` o200k_base (ChatGPT'nin güncel modellerinin tokenizer'ı, referans).

## Veri

`veri/token_metinler.json` — bu test için yazılmış kısa metinler ve tek kelimeler. Sözlük payı için ayrıca veri
gerekmez (sözlük modelin kendisinden okunur); "Türkçe kelime" ölçüsü depodaki kanun metinlerini kullanır.

## İstem

Yok (model çalıştırılmaz).

## Puanlama

Sayım. Hakem yok.

## Sonuçlar

**Sözlükte Türkçeye özgü harf (ğ/ı/ş/İ) taşıyan Latin parçaların payı** (`sonuclar/turkce_payi.json`):

| Tokenizer | Sözlük boyu | Türkçe harf payı % | Sözlükte bütün duran Türkçe kelime | " için" birleştirme sırası |
|---|---|---|---|---|
| **BİLGE 9B** | 144.000 | **18,25** | 12.167 | 289 |
| Kumru 2B | 50.176 | 30,09 | 10.389 | 7.249 |
| Gemma 3 | 262.144 | 0,56 | 1.427 | 19.364 |
| Qwen3.5 / Qwen3.8 | 248.320 | 0,55 | 1.106 | 31.814 |
| ChatGPT o200k | 199.998 | 0,52 | 1.426 | 14.725 |

**"Çekoslovakyalılaştıramadıklarımızdan" kaç parça?** (`sonuclar/token_verim/`):

| Tokenizer | Parça | Bölünüş |
|---|---|---|
| **BİLGE 9B** | **7** | Çek · oslov · ak · yal · ılaştır · amadık · larımızdan |
| Kumru 2B | 10 | Çek · os · lo · vak · yalı · laştır · ama · dık · larımız · dan |
| BİLGE Çeviri 27B (Gemma 3 tabanlı) | 13 | Ç · ek · os · lov · aky · alı · laşt · ı · ram · ad · ık · larımız · dan |
| Qwen3.5 / Qwen3.8 | 13 | Ç · ek · os · lovak · yal · ıla · şt · ı · ram · ad · ıklar · ımız · dan |
| ChatGPT o200k | 15 | Ç · ek · os · lov · ak · yal · ı · la · şt · ı · ram · ad · ık · larımız · dan |

**Kelime başına token, Türkçe metinler ortalaması** (düşük = daha az parça): BİLGE 9B 1,33 · Kumru 2B 1,50 ·
BİLGE Çeviri 27B 2,02 · ChatGPT o200k 2,11 · Qwen 2,15. İngilizce metinlerde: BİLGE 9B 1,14 · o200k 1,12 · Qwen 1,17 ·
BİLGE Çeviri 27B 1,20 · Kumru 2B 1,73.

BİLGE 9B'nin sözlüğü Türkçeye ağırlık veriyor; BİLGE Çeviri 27B ise Gemma 3'ün sözlüğünü kullandığı için Türkçede
diğer büyük modellerle aynı düzeyde parçalıyor. `qwen3.5-27b-kontrol.json`, 9B ve 27B Qwen modellerinin aynı
tokenizer'ı kullandığının kontrolüdür.

## Nasıl çalıştırılır

```bash
export MODELLER=~/modeller
python testler/12-tokenizer/kod/turkce_payi.py --gguf qwen3.5=$MODELLER/Qwen3.5-9B-Q4_K_M.gguf \
    --hf kumru-2b=$MODELLER/kumru-2b-hf --hf bilge-9b-base=$MODELLER/bilge-9b-base
python testler/12-tokenizer/kod/token_verim.py --llama bilge-ceviri-27b=8082 --hf kumru-2b=$MODELLER/kumru-2b-hf
```

`token_verim.py --llama` için ilgili llama.cpp sunucusu açık olmalı. Sözlük dökümleri `sonuclar/sozlukler/` altına
yazılır ve depoya girmez (`.gitignore`).

## Bilinen sınırlar

- Sözlük payı, eğitim verisindeki Türkçe oranını **doğrudan** vermez; yalnız dolaylı bir işarettir.
- Az parça her zaman daha iyi model demek değildir; yalnız aynı metnin daha kısa okunması ve bağlam penceresine daha
  fazla metin sığması demektir.
- Metinler kısa; kelime başına token oranları yaklaşık değerlerdir.
