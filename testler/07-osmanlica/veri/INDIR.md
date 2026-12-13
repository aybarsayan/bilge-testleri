# Veri: indirme ve hazırlama

Bu test üçüncü taraf bir Osmanlıca kelime listesi kullanır. Kaynağı ve lisansı bu depoda kesin olarak
doğrulanamadığı için dosyalar depoya konmadı.

## Kaynak (kayıtlarda geçtiği biçimiyle)

- Özgün betikteki not: kelime listesi **anadil.org** kaynaklı, lisans **CC BY 4.0** olarak yazılmış.
- Hazırlık sırasında aday olarak geçen Hugging Face depoları: `anadilorg/anadil-ottoman-wordlist` ve
  `TurkOpenDataOrg/Ottoman2Turkish_dictionary`. Hangisinin kullanıldığı **doğrulanmadı**; kullanmadan önce
  kaynağın ve lisansın kendi sayfasından kontrol edilmesi gerekir.

## Beklenen dosyalar (bu klasöre ya da `OSMANLICA_VERI` ile göstereceğiniz klasöre)

| Dosya | Sütunlar | İçerik |
|---|---|---|
| `ota_tur.csv` | `ota`, `tur` | Osmanlıca kelime → bugünkü Türkçe karşılık (bir kelimenin birden çok satırı olabilir) |
| `ota_eng.csv` | `ota`, `eng` | Osmanlıca kelime → İngilizce karşılık |

## Hazırlama

```bash
cd testler/07-osmanlica/kod
python osmanlica.py sec      # veri/sorular.json: her yönden 300 kelime, random.seed(42)
```

`sec`, aynı kelimenin bütün karşılıklarını birleştirir; `ota_tur`'da kelimenin kendisiyle aynı olan karşılıkları atar,
`ota_eng`'de yalnız Arap harfli kelimeleri tutar. Kaynak dosyaların aynı sürümü kullanılırsa seçim aynı 600 kelimeyi
verir (sonuç dosyalarındaki `id`'ler `tur:<kelime>` / `eng:<kelime>` biçiminde, karşılaştırma için).
