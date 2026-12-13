# 10 · Base modeller (9B): TurkishMMLU, Belebele, atasözü

## Amaç

BİLGE 9B base (talimatla eğitilmemiş ham model) Türkçe bilgi ve okuduğunu anlamada aynı boydaki açık bir base
modelle karşılaştırıldığında nerede?

## Yöntem

- Modeller: BİLGE 9B base ve Qwen3.5 9B base; ikisi de Hugging Face ağırlıklarıyla, **BF16**, transformers, aynı GPU.
- Çoktan seçmeli, birkaç örnekli (few-shot) istem; model cevabı yazmaz, her şık harfinin ("A", "B"…) bir sonraki
  token olma log-olasılığına bakılır, en yüksek olan seçilir (base modeller için yaygın yöntem).
  - **TurkishMMLU:** 9 konu × 100 soru = 900, 5 şık, her konuda 5 örnekli (`dev_` dosyasından).
  - **Belebele (Türkçe):** 900 sorunun ilk 3'ü örnek, kalan 897 soru; 4 şık.
  - **Atasözü anlamı:** 100 sorunun ilk 3'ü örnek, kalan 97 soru; 4 şık.

## Veri

Üç veri seti de üçüncü taraftır ve depoda yok; bkz. [veri/INDIR.md](veri/INDIR.md).

## İstem

Kalıplar `kod/base_test.py` içinde. TurkishMMLU örneği:

```
Soru: {soru}
A) {şık}
B) {şık}
C) {şık}
D) {şık}
E) {şık}
Cevap:
```

Belebele'de soru öncesi `Metin: {paragraf}` satırı var. Örnekler aynı kalıpla, cevap harfiyle birlikte başa eklenir.

## Puanlama

Seçilen harf doğru harfle aynıysa doğru. Hakem yok.

## Sonuçlar

| Ölçü | BİLGE 9B base | Qwen3.5 9B base |
|---|---|---|
| TurkishMMLU (n=900) | 45,67 | **69,00** |
| Belebele TR (n=897) | 75,03 | **86,73** |
| Atasözü (n=97) | 70,10 | **87,63** |

TurkishMMLU konu konu (%):

| Konu | BİLGE 9B | Qwen3.5 9B |
|---|---|---|
| Biyoloji | 48 | 71 |
| Kimya | 26 | 62 |
| Coğrafya | 54 | 81 |
| Tarih | 51 | 73 |
| Matematik | 32 | 36 |
| Felsefe | 70 | 92 |
| Fizik | 34 | 70 |
| Din kültürü ve ahlak | 58 | 82 |
| Türk dili ve edebiyatı | 38 | 54 |

Sonuç dosyalarında bayt başına bit (bpb) değerleri de var (`bpb_mevzuat`, `bpb_genel_tr`; düşük = metni daha iyi
tahmin ediyor). Bu iki ölçü videoda kullanılmadı ve depoda tekrar edilemez: kullanılan metinler depoda yok ve
"genel Türkçe" metni gerçekte bu depodaki sentetik gündelik iş verisinden derlenmişti, yani genel Türkçeyi temsil etmez.

## Nasıl çalıştırılır

```bash
export BASE_VERI=testler/10-base-9b/veri           # INDIR.md'deki dosyalar
export MODEL_KLASORU=~/modeller                    # bilge-9b-base/ ve qwen3.5-9b-base/ (HF ağırlıkları)
bash testler/10-base-9b/kod/calistir.sh            # ya da: python testler/10-base-9b/kod/base_test.py <ad> <hf_klasoru>
```

CUDA'lı bir GPU ve `torch`, `transformers` gerekir (bkz. `requirements.txt`).

## Bilinen sınırlar

- Log-olasılık yöntemi istem kalıbına ve örnek sayısına duyarlıdır; başka bir kalıpla mutlak sayılar değişir.
  İki model aynı kalıpla ölçüldü.
- TurkishMMLU'da konu başına 100 soru; konu sonuçları oynak.
- Atasözü setinin ilk maddesi argo bir atasözü içeriyor (veri setindeki hâliyle).
- Bu test base modelleri karşılaştırır; BİLGE Çeviri 27B ile ilgili değildir.
