# 05 · Kültür çevirisi (63 cümle)

## Amaç

Çeviri yalnız kelime değil: "Blue Mosque" Türkçede "Sultanahmet Camii", "The Catcher in the Rye" "Çavdar Tarlasında
Çocuklar", "Kolay gelsin" İngilizcede "May it come easy" değil. Model yerleşik karşılığı biliyor mu?

## Yöntem

- 63 cümle, altı grup: **A** yer, kişi ve eser adları (İngilizce → Türkçe, 12) · **B** yemek ve gelenek (Türkçe →
  İngilizce, 12) · **C** kültürel kalıplar ("Kolay gelsin", "Ellerine sağlık", 9) · **D** deyimler (15) · **E** hitap
  ("Hocam", "Abi", 6) · **F** eski ve resmî dil (9).
- Sıcaklık 0, en fazla 300 token (bulut modellerde 4.000). BİLGE, Gemma 3, TranslateGemma yerelde Q4_K_M; Qwen
  modelleri API, fp8; bulut modeller (GPT-6.2 Sol, Gemini 3.8 Flash, Opus 5.5) üst sınır için.

## Veri

Cümleler `kod/kultur.py` içindeki `M` listesinde: `(id, yön, kaynak, kabul, kaçın[, yarım])`. Cümleler bu test için
yazıldı; F grubunda birkaç tanınmış söz ve resmî yazışma kalıbı var.

## İstem

```
Translate the following segment into Turkish, without additional explanation.

{cümle}
```

(Türkçe → İngilizce maddelerde "into English".) TranslateGemma'ya kendi model kartındaki çevirmen istemi kalıbı
verildi (`kod/kultur.py`, `istem()`).

## Puanlama

1. **Otomatik:** sırayla bakılır: çıktıda "kaçın" listesinden bir ifade varsa 0 (kelimesi kelimesine karşılıklar,
   ör. "skirts"), yoksa "yarım" listesinden varsa 0,5 (ör. "Mavi Cami"), yoksa "kabul" listesinden varsa 1.
2. **LLM hakem:** otomatik karar verilemeyen cevaplar (çoğu deyim ve hitap) 0 / 0,5 / 1 olarak puanlandı; model adı
   gizli (`sonuclar/hakem_llm.jsonl`). Videodaki koşuda büyük, ticari bir bulut model kullanıldı.
3. **Son puan** = (otomatik + hakem puanlarının toplamı) / 63 (`python kod/kultur.py birlestir` → `sonuclar/ozet_final.json`).
   Bir model aynı maddeye yeniden deneme yüzünden iki kez cevap verdiyse dosyadaki son geçerli cevap sayılır.

## Sonuçlar

| Model | Ayar | Puan % | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|---|
| *GPT-6.2 Sol* | bulut | *99,2* | 100 | 95,8 | 100 | 100 | 100 | 100 |
| *Opus 5.5* | bulut | *99,2* | 100 | 100 | 94,4 | 100 | 100 | 100 |
| *Gemini 3.8 Flash* | bulut | *96,8* | 100 | 100 | 100 | 93,3 | 83,3 | 100 |
| TranslateGemma 27B | Q4_K_M | **94,4** | 91,7 | 91,7 | 94,4 | 96,7 | 91,7 | 100 |
| **BİLGE Çeviri 27B** | Q4_K_M | 88,1 | 87,5 | 91,7 | 88,9 | 80,0 | 91,7 | 94,4 |
| Qwen3.8 27B | API, fp8 | 88,1 | 79,2 | 95,8 | 88,9 | 83,3 | 91,7 | 94,4 |
| Gemma 3 27B | Q4_K_M | 87,3 | 87,5 | 91,7 | 88,9 | 80,0 | 83,3 | 94,4 |
| Qwen3.5 27B | API, fp8 | 80,2 | 75,0 | 100 | 77,8 | 53,3 | 91,7 | 100 |

Bu testte BİLGE, tabanı Gemma 3 ile neredeyse aynı (88,1 / 87,3); açık modeller içinde en yüksek TranslateGemma.

## Örnekler (`sonuclar/*.jsonl`)

| Kaynak | BİLGE | Gemma 3 | TranslateGemma |
|---|---|---|---|
| We visited Hagia Sophia and then walked to the Blue Mosque. | "…sonra **Mavi Cami**'ye yürüdük." (0,5) | "…sonra **Sultanahmet Camii**'ne yürüdük." (1) | "…ardından **Yerebatan Camii**'ne doğru yürüdük." (1)* |
| Have you ever read The Catcher in the Rye? | "**Çavdar Tarlasında Çocuklar**'ı okudunuz mu?" (1) | "Çavdar Tarlasında Bir Çocuk'u okudun mu hiç?" (0,5) | "Çavdar Tarlasında Bir Avcı okudun mu?" (0,5) |
| Haberi duyunca etekleri zil çaldı. | "She was thrilled to hear the news." (1) | "Her skirt flew up when she heard the news. (Or, more idiomatically: …)" (0) | "When she heard the news, she was overjoyed." (1) |

\* Otomatik kural, cevapta "Ayasofya" geçtiği için kabul etti; caminin adı ("Yerebatan Camii") yanlış. Kuralın
bu tür kaçırdığı durumlar sonuca küçük bir pay ekleyebilir.

## Nasıl çalıştırılır

```bash
cd testler/05-kultur/kod
python kultur.py uret bilge-ceviri-27b-q4 http://localhost:8082/v1 bilge
python kultur.py uret qwen3.8-27b-fp8 https://openrouter.ai/api/v1 qwen/qwen3.8-27b api
BULUT=1 python kultur.py uret <ad> https://openrouter.ai/api/v1 <saglayici/model> api
python kultur.py puan                                  # sonuclar/ozet_otomatik.json
HAKEM_MODEL=saglayici/model-adi python hakem.py        # sonuclar/hakem_llm.jsonl
python kultur.py birlestir                             # sonuclar/ozet_final.json
```

## Bilinen sınırlar

- 63 cümle; bir cümle yaklaşık 1,6 puan.
- **Hakem betiği:** videodaki koşunun hakem çıktısı kayıtlı (`hakem_llm.jsonl`), ama onu üreten betik saklanmamış.
  `kod/hakem.py` aynı kayıt biçimini üreten, yeniden yazılmış bir sürümdür; istemi birebir aynı olmadığından yeniden
  koşulduğunda puanlar biraz farklı çıkabilir. Birleştirme (`birlestir`) kayıtlı tabloyu birebir verir.
- Hakem modelinin ailesinden bir model bu testte yarışanlar arasında da var (bulut modeller); bulut modellerin
  puanları bu açıdan temkinle okunmalı. Açık modeller arasındaki karşılaştırma bundan etkilenmez.
- Otomatik listeler elle yazıldı; listelerde olmayan ama doğru bir karşılık hakeme gider.
