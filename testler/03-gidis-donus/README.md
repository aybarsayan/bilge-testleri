# 03 · Kanun maddesi gidiş-dönüş (TR → EN → TR)

## Amaç

Bir kanun maddesi İngilizceye, sonra aynı modelle yeniden Türkçeye çevrildiğinde sayılar, süreler, madde
numaraları ve hukuki anlam korunuyor mu?

## Yöntem

- 50 madde: 657 sayılı Kanun'dan 30, 5237 sayılı TCK'dan 20; yürürlükteki, 200–900 karakterlik, mülga olmayan
  maddeler arasından `random.seed(42)` ile seçildi (`kod/gidisdonus.py sec`).
- Her model önce maddeyi İngilizceye, sonra kendi İngilizce çevirisini Türkçeye çevirir. Sıcaklık 0, en fazla 1.500 token.
- BİLGE, Gemma 3, TranslateGemma yerelde Q4_K_M; Qwen modelleri API, fp8.

## Veri

`veri/maddeler.json` — seçilen 50 maddenin metni (mevzuat.gov.tr; FSEK md. 31 gereği eser koruması dışında).
Seçim `testler/01-mevzuat-zaman/veri/` altındaki sürüm verisinden yapılır.

## İstem

```
You are translating Turkish legislation into English. Translate the following article into English. Preserve every number, time period, amount, article reference and legal condition exactly. Output only the translation.

{madde}
```
```
You are translating legislation from English into Turkish. Translate the following article into formal Turkish legal language. Preserve every number, time period, amount, article reference and legal condition exactly. Output only the translation.

{İngilizce çeviri}
```

## Puanlama

- **Sayı koruma (kural):** özgün metindeki ve geri çevirideki rakam dizileri (`\d+`) sıralanıp karşılaştırılır;
  birebir aynıysa 1. Hem İngilizce ara çeviri hem geri çeviri için ayrı hesaplanır.
- **chrF:** geri çeviri ile özgün metin arasında karakter n-gram benzerliği.
- **Anlam (LLM hakem, 1–5):** aynı maddenin bütün geri çevirileri A, B, C… diye harflenip karışık sırayla, model
  adı olmadan birlikte gösterildi; hakem özgün metne göre puanladı (`sonuclar/hakem_llm.jsonl`, her kayıtta `harf`).

## Sonuçlar

| Model | Ayar | Sayılar korundu (geri çeviri) | İngilizce ara çeviride | chrF | Anlam, hakem (1–5) |
|---|---|---|---|---|---|
| **BİLGE Çeviri 27B** | Q4_K_M | **0,98** (49/50) | 0,98 | 64,8 | 3,50 |
| Gemma 3 27B | Q4_K_M | 0,96 | 0,98 | 63,5 | 3,20 |
| Qwen3.5 27B | API, fp8 | 0,96 | 0,96 | 63,5 | 3,50 |
| Qwen3.8 27B | API, fp8 | 0,92 | 0,92 | 65,3 | **3,70** |
| TranslateGemma 27B | Q4_K_M | 0,86 | 0,88 | 48,8 | 2,38 |

Sayıları en iyi koruyan BİLGE; anlamı en iyi koruyan (hakeme göre) Qwen3.8.

## Örnek

TCK 149 (nitelikli yağma), BİLGE'nin geri çevirisinden: özgün "Kişinin kendisini **tanınmayacak bir hale koyması**
suretiyle" → geri çeviri "Kişinin kendisini **gizlemesi** suretiyle". Sayılar ve değişiklik notu ("Değişik:
18/6/2014-6545/64 md.") aynen korundu. Hakem: 3/5 — "Birinci fıkra doğru, ancak ikinci fıkrada 'işlenmesi
sırasında' ve 'neticesi sebebiyle ağırlaşmış' unsurları 'yağma suçu sonucunda' şeklinde kaydırılmış."
Aynı maddede diğer modeller: Qwen3.8 4/5; Gemma 3 2/5 (suçun adı "yağma" yerine "hırsızlık" olmuş); TranslateGemma
1/5 (çeviri talimatı metne karışmış, "kasten" yaralama "taksirli" olmuş).

## Nasıl çalıştırılır

```bash
cd testler/03-gidis-donus/kod
python gidisdonus.py sec                                            # veri/maddeler.json (zaten var)
python gidisdonus.py uret bilge-ceviri-27b-q4 http://localhost:8082/v1 bilge
python gidisdonus.py uret qwen3.8-27b-fp8 https://openrouter.ai/api/v1 qwen/qwen3.8-27b api
python gidisdonus.py puan                                           # sonuclar/ozet.json
HAKEM_MODEL=saglayici/model-adi python hakem.py                     # sonuclar/hakem_llm.jsonl
```

## Bilinen sınırlar

- 50 madde; hakem ortalamaları arasındaki 0,2'lik farklar küçük.
- Sayı ölçüsü yalnız rakamlara bakar; yazıyla yazılmış süreler ("on beş gün") bu ölçüye girmez.
- **Hakem betiği:** videodaki koşunun hakem çıktısı (`hakem_llm.jsonl`) kayıtlı, ama onu üreten betik saklanmamış.
  `kod/hakem.py` aynı kayıt biçimini üreten, yeniden yazılmış bir sürümdür; istemi birebir aynı olmadığı için
  yeniden koşulduğunda puanlar biraz farklı çıkabilir.
- Hakem bulut tabanlı büyük bir modeldi; Qwen ve Gemma ailelerinden değil.
