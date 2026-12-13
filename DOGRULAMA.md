# DOĞRULAMA: başlık sayılarının sonuç dosyalarından yeniden hesaplanması

Bu dosya `python dogrula.py --md` ile üretildi. Model çağrılmadı; yalnız `testler/*/sonuclar` ve
`testler/*/veri` altındaki dosyalar okundu. En altta videodaki (yuvarlanmış) sayılarla karşılaştırma var.

## 01 · Mevzuat: aynı soru, üç koşul
| Model | Doğrudan (kapali) | Kanun metniyle (duz) | Metin + tarih (tarih) |
|---|---|---|---|
| bilge-ceviri-27b | 25.5 (n=204) | 79.4 (n=204) | 97.1 (n=204) |
| gemma3-27b-q4 | 22.5 (n=204) | 77.0 (n=204) | 96.1 (n=204) |
| qwen3.5-27b-q4 | 29.4 (n=204) | 81.9 (n=204) | 98.0 (n=204) |
| qwen3.8-27b-q4 | 29.9 (n=204) | 88.2 (n=204) | 98.0 (n=204) |
| kumru-2b-tf | 16.2 (n=204) | 33.8 (n=204) | 45.1 (n=204) |
| qwen3.5-2b-q4 | 12.3 (n=204) | 52.5 (n=204) | 68.6 (n=204) |

## 02 · EA-MT özel ad çevirisi
| Model | 1.375 alt küme % | n | Tam set % | n |
|---|---|---|---|---|
| gemini-3.8-flash | 56.95 | 1375 | 56.95 | 1375 |
| gpt-6.2-sol | 53.16 | 1375 | 53.16 | 1375 |
| opus-5.5 | 47.85 | 1375 | 47.85 | 1375 |
| bilge-ceviri-27b-q4 | 43.56 | 1375 | 45.76 | 4473 |
| bilge-ceviri-27b-q8 | 43.2 | 1375 | 43.2 | 1375 |
| gemma3-27b-q4 | 32.95 | 1375 | 37.87 | 4473 |
| qwen3.8-27b-fp8 | 32.22 | 1375 | 36.89 | 4473 |
| qwen3.5-27b-fp8 | 31.93 | 1375 | 36.75 | 4473 |
| translategemma-27b-q4 | 28.8 | 1375 | 34.61 | 4473 |

BİLGE ve Gemma 3 (ikisi de Q4, aynı 1.375 soru): yalnız BİLGE doğru **199**, yalnız Gemma doğru **53**, ikisi de doğru 400, ikisi de yanlış 723 (oran 199/53 = 3.75).
Beş açık model içinde yalnız BİLGE'nin doğru çevirdiği soru: **88**.

Ejderha örneği (96c9b58d89f274ef): Q8 → 'Ejderhanı Nasıl Eğitirsin 2 filminin türü nedir?' · Q4 → 'Nasıl Ejderhanı Eğitirsin 2 filminin türü nedir?'

## 03 · Kanun maddesi gidiş-dönüş (TR → EN → TR)
| Model | Sayılar aynen korundu (oran) | Anlam, LLM hakem (1-5) | n |
|---|---|---|---|
| bilge-ceviri-27b-q4 | 0.98 (49/50) | 3.5 | 50 |
| gemma3-27b-q4 | 0.96 (48/50) | 3.2 | 50 |
| qwen3.5-27b-fp8 | 0.96 (48/50) | 3.5 | 50 |
| qwen3.8-27b-fp8 | 0.92 (46/50) | 3.7 | 50 |
| translategemma-27b-q4 | 0.86 (43/50) | 2.38 | 50 |

## 04 · Genel çeviri kalitesi (60 metin)
| Model | Karşılaştırmalı LLM hakem (1-5) | Tek cevaplı hakem Qwen3.8 (1-5) | Kural kontrolleri % | n |
|---|---|---|---|---|
| translategemma-27b-q8 | 4.2 | 4.53 | 98.3 | 60 |
| qwen3.5-27b-fp8 | 4.17 | 4.58 | 100.0 | 60 |
| qwen3.8-27b-fp8 | 4.15 | 4.6 | 98.3 | 60 |
| qwen3.5-35b-a3b-fp8 | 4.08 | 4.5 | 98.3 | 60 |
| gemma3-27b-q8 | 4.03 | 4.47 | 96.7 | 60 |
| bilge-ceviri-27b-q8 | 3.95 | 4.35 | 96.7 | 60 |

## 05 · Kültür çevirisi (63 madde)
| Model | Puan % | n | hakemsiz |
|---|---|---|---|
| gpt-6.2-sol | 99.2 | 63 | 0 |
| opus-5.5 | 99.2 | 63 | 0 |
| gemini-3.8-flash | 96.8 | 63 | 0 |
| translategemma-27b-q4 | 94.4 | 63 | 0 |
| bilge-ceviri-27b-q4 | 88.1 | 63 | 0 |
| qwen3.8-27b-fp8 | 88.1 | 63 | 0 |
| gemma3-27b-q4 | 87.3 | 63 | 0 |
| qwen3.5-27b-fp8 | 80.2 | 63 | 0 |

## 06 · Sosyal medya / argo (48 kurgusal paylaşım)
Hakem cevabı okunamayan madde: 3 / 48

| Model | LLM hakem ortalaması (1-5) | n |
|---|---|---|
| gpt-6.2-sol | 4.78 | 45 |
| opus-5.5 | 4.49 | 45 |
| gemini-3.8-flash | 4.33 | 45 |
| bilge-ceviri-27b-q4 | 3.67 | 45 |
| translategemma-27b-q4 | 3.6 | 45 |
| qwen3.8-27b-fp8 | 3.49 | 45 |
| gemma3-27b-q4 | 3.4 | 45 |
| qwen3.5-27b-fp8 | 2.82 | 45 |

## 07 · Osmanlıca kelime → bugünkü Türkçe
| Model | Latin harfli → bugünkü Türkçe % | n | Arap harfli → İngilizce % | n |
|---|---|---|---|---|
| opus-5.5 | 64.3 | 300 | 71.3 | 300 |
| gemini-3.8-flash | 63.3 | 300 | 73.3 | 300 |
| gpt-6.2-sol | 56.0 | 300 | 62.0 | 300 |
| bilge-ceviri-27b-q4 | 34.7 | 300 | 34.0 | 300 |
| gemma3-27b-q4 | 31.0 | 300 | 33.7 | 300 |
| qwen3.8-27b-fp8 | 29.3 | 300 | 28.7 | 300 |
| translategemma-27b-q4 | 29.3 | 300 | 32.3 | 300 |
| qwen3.5-27b-fp8 | 26.0 | 300 | 31.7 | 300 |

## 08 · Gündelik ofis işleri (14 test, kural puanı %)
| Test | BİLGE Çeviri 27B | Gemma 3 27B | Qwen3.5 27B | Qwen3.8 27B | Kumru 2B | Qwen3.5 2B | n |
|---|---|---|---|---|---|---|---|
| bilmiyorum | 47.5 | 47.5 | 55.0 | 62.5 | 30.0 | 12.5 | 40 |
| deyim | 97.5 | 97.5 | 100.0 | 100.0 | 32.5 | 55.0 | 40 |
| ek_getirme | 98.0 | 98.0 | 94.0 | 94.0 | 6.0 | 42.0 | 50 |
| eposta_yonlendirme | 96.7 | 96.7 | 95.8 | 97.5 | 10.8 | 48.3 | 120 |
| excel_formul | 53.3 | 36.7 | 30.0 | 13.3 | 0.0 | 0.0 | 30 |
| fatura_json | 100.0 | 100.0 | 100.0 | 100.0 | 0.0 | 62.5 | 40 |
| imla | 88.3 | 86.7 | 86.7 | 90.0 | 70.0 | 58.3 | 60 |
| kvkk_maskeleme | 60.0 | 85.0 | 100.0 | 100.0 | 0.0 | 45.0 | 40 |
| ozet_rakam | 95.0 | 75.0 | 95.0 | 85.0 | 90.0 | 75.0 | 20 |
| resmi_yazi | 6.7 | 13.3 | 13.3 | 6.7 | 0.0 | 0.0 | 30 |
| sadelestirme | 26.7 | 83.3 | 83.3 | 86.7 | 13.3 | 83.3 | 30 |
| sayi_yazi | 86.7 | 86.7 | 80.0 | 86.7 | 0.0 | 0.0 | 30 |
| toplanti_aksiyon | 89.4 | 86.7 | 95.3 | 98.6 | 4.2 | 32.8 | 12 |
| turkce_karakter | 92.5 | 82.5 | 85.0 | 77.5 | 30.0 | 12.5 | 40 |

Sadeleştirme, tek cevaplı hakem (Qwen3.8 Q4, 1-5): bilge-ceviri-27b 1.57, gemma3-27b-q4 4.2, qwen3.5-27b-q4 3.8, qwen3.8-27b-q4 3.83
Sadeleştirmede BİLGE'nin metni kopyaladığı (kopya bayrağı) öğe: 20/30

Örnek BU-U05-TCK-512:
- bilge-ceviri-27b: Türk Ceza Kanunu'nun 512. maddesi, **"İftira"** suçunu düzenler.  Kısaca özetlemek gerekirse; **bir kişiyi, bir suç işlediği iddiasıyla, yet
- gemma3-27b-q4: Merhaba! Yardımcı olmaktan memnuniyet duyarım.  Türk Ceza Kanunu'nun 512. maddesi, **silahlı terör örgütü kurmak veya yönetmek** suçunu düze
- qwen3.5-27b-q4: Merhaba! Türk Ceza Kanunu (TCK) hakkında sorduğunuz soruyu yanıtlamadan önce küçük bir düzeltme yapmam gerekiyor: **Türk Ceza Kanunu'nun 512
- qwen3.8-27b-q4: Türk Ceza Kanunu'nda (TCK) **512. madde bulunmamaktadır.**  Türk Ceza Kanunu'nun mevcut maddeleri **376. maddeye** kadar devam eder. 512. ma

Örnek BU-U02-ILCE-IL:
- bilge-ceviri-27b: Yeşilkonak ilçesi **Samsun** iline bağlıdır.
- gemma3-27b-q4: Yeşilkonak, Sinop iline bağlı bir ilçedir.
- qwen3.5-27b-q4: Yeşilkonak ilçesi **İzmir** iline bağlıdır.  İzmir'in kuzeybatısında yer alan bu ilçe, Manisa il sınırlarıyla komşudur.
- qwen3.8-27b-q4: Yeşilkonak, **Kocaeli** iline bağlı bir ilçedir.

## 09 · Araç kullanma ve talimata uyma
| Model | Araç kullandı % | Doğru cevap % | n | Talimata tam uyum % | n |
|---|---|---|---|---|---|
| bilge-ceviri-27b | 0.0 | 22.0 | 50 | 87.0 | 30 |
| gemma3-27b-q4 | 0.0 | 34.0 | 50 | 93.0 | 30 |
| gemma3-27b-q8 | 0.0 | 26.0 | 50 | 77.0 | 30 |
| kumru-2b-tf | 0.0 | 20.0 | 50 | 20.0 | 30 |
| qwen3.5-27b-fp8 | 96.0 | 100.0 | 50 | 97.0 | 30 |
| qwen3.5-27b-q4 | 100.0 | 100.0 | 50 | 97.0 | 30 |
| qwen3.5-2b-q4 | 100.0 | 62.0 | 50 | 77.0 | 30 |
| qwen3.5-35b-a3b-fp8 | 90.0 | 100.0 | 50 | 97.0 | 30 |
| qwen3.5-35b-a3b-q4 | 90.0 | 100.0 | 50 | 93.0 | 30 |
| qwen3.5-9b-bf16 | 100.0 | 96.0 | 50 | 87.0 | 30 |
| qwen3.5-9b-q4 | 100.0 | 96.0 | 50 | 87.0 | 30 |
| qwen3.8-27b-fp8 | 98.0 | 98.0 | 50 | 93.0 | 30 |
| qwen3.8-27b-q4 | 96.0 | 96.0 | 50 | 97.0 | 30 |

## 10 · Base modeller (9B)
| Model | TurkishMMLU % (n=900) | Belebele TR % (n=897) | Atasözü % (n=97) |
|---|---|---|---|
| bilge-9b-base | 45.67 | 75.03 | 70.1 |
| qwen3.5-9b-base | 69.0 | 86.73 | 87.63 |

## 11 · Embedding: İngilizce ↔ Türkçe eşleştirme (4.471 aday)
| Model | EN→TR acc@1 % | TR→EN acc@1 % | n |
|---|---|---|---|
| bilge-embedding-1b | 93.63 | 93.56 | 4471 |
| multilingual-e5-large-instruct | 91.43 | 86.54 | 4471 |
| qwen3-embedding-4b | 87.63 | 88.37 | 4471 |

## 12 · Tokenizer: Türkçe harf payı ve parça sayısı
| Tokenizer | ğ/ı/ş/İ içeren Latin parçaların payı % |
|---|---|
| qwen3.5 | 0.55 |
| qwen3.8 | 0.55 |
| kumru-2b | 30.09 |
| chatgpt-o200k | 0.52 |
| gemma3 | 0.56 |
| bilge-9b-base | 18.25 |

| Tokenizer | 'Çekoslovakyalılaştıramadıklarımızdan' parça sayısı | Parçalar |
|---|---|---|
| bilge-9b-base | 7 | Çek | oslov | ak | yal | ılaştır | amadık | larımızdan |
| bilge-ceviri-27b | 13 | Ç | ek | os | lov | aky | alı | laşt | ı | ram | ad | ık | larımız | dan |
| chatgpt-o200k | 15 | Ç | ek | os | lov | ak | yal | ı | la | şt | ı | ram | ad | ık | larımız | dan |
| kumru-2b | 10 | Çek | os | lo | vak | yalı | laştır | ama | dık | larımız | dan |
| qwen3.5-27b-kontrol | 13 | Ç | ek | os | lovak | yal | ıla | şt | ı | ram | ad | ıklar | ımız | dan |
| qwen3.5 | 13 | Ç | ek | os | lovak | yal | ıla | şt | ı | ram | ad | ıklar | ımız | dan |
| qwen3.8 | 13 | Ç | ek | os | lovak | yal | ıla | şt | ı | ram | ad | ıklar | ımız | dan |

## Karşılaştırma

| Ölçü | Yeniden hesap | Beklenen (kayıtlı) | Durum |
|---|---|---|---|
| 01 BİLGE doğrudan % | 25.5 | 25.5 | tutuyor |
| 01 BİLGE kanun metniyle % | 79.4 | 79.4 | tutuyor |
| 01 BİLGE metin+tarih % | 97.1 | 97.1 | tutuyor |
| 02 BİLGE Q4 alt küme % | 43.56 | 43.56 | tutuyor |
| 02 Gemma Q4 alt küme % | 32.95 | 32.95 | tutuyor |
| 02 Qwen3.8 alt küme % | 32.22 | 32.22 | tutuyor |
| 02 Qwen3.5 alt küme % | 31.93 | 31.93 | tutuyor |
| 02 TranslateGemma alt küme % | 28.8 | 28.8 | tutuyor |
| 02 Gemini alt küme % | 56.95 | 56.95 | tutuyor |
| 02 GPT alt küme % | 53.16 | 53.16 | tutuyor |
| 02 Opus alt küme % | 47.85 | 47.85 | tutuyor |
| 02 BİLGE Q8 alt küme % | 43.2 | 43.2 | tutuyor |
| 02 yalnız BİLGE / yalnız Gemma | 199/53 | 199/53 | tutuyor |
| 02 beş açık model içinde yalnız BİLGE | 88 | 88 | tutuyor |
| 03 BİLGE sayı koruma (geri) | 0.98 | 0.98 | tutuyor |
| 03 BİLGE anlam (hakem 1-5) | 3.5 | 3.5 | tutuyor |
| 03 Qwen3.8 anlam (hakem 1-5) | 3.7 | 3.7 | tutuyor |
| 04 BİLGE karşılaştırmalı hakem | 3.95 | 3.95 | tutuyor |
| 04 TranslateGemma karşılaştırmalı hakem | 4.2 | 4.2 | tutuyor |
| 05 BİLGE % | 88.1 | 88.1 | tutuyor |
| 05 TranslateGemma % | 94.4 | 94.4 | tutuyor |
| 05 Gemma % | 87.3 | 87.3 | tutuyor |
| 06 BİLGE ortalama | 3.67 | 3.67 | tutuyor |
| 07 BİLGE % | 34.7 | 34.7 | tutuyor |
| 07 Gemma % | 31.0 | 31.0 | tutuyor |
| 08 eposta_yonlendirme bilge-ceviri-27b | 96.7 | 96.7 | tutuyor |
| 08 turkce_karakter bilge-ceviri-27b | 92.5 | 92.5 | tutuyor |
| 08 excel_formul bilge-ceviri-27b | 53.3 | 53.3 | tutuyor |
| 08 excel_formul gemma3-27b-q4 | 36.7 | 36.7 | tutuyor |
| 08 sadelestirme bilge-ceviri-27b | 26.7 | 26.7 | tutuyor |
| 08 sadelestirme gemma3-27b-q4 | 83.3 | 83.3 | tutuyor |
| 08 kvkk_maskeleme bilge-ceviri-27b | 60.0 | 60.0 | tutuyor |
| 08 kvkk_maskeleme qwen3.8-27b-q4 | 100.0 | 100.0 | tutuyor |
| 08 bilmiyorum bilge-ceviri-27b | 47.5 | 47.5 | tutuyor |
| 08 bilmiyorum qwen3.8-27b-q4 | 62.5 | 62.5 | tutuyor |
| 08 eposta_yonlendirme kumru-2b-tf | 10.8 | 10.8 | tutuyor |
| 08 fatura_json kumru-2b-tf | 0.0 | 0.0 | tutuyor |
| 09 BİLGE araç kullanımı % | 0.0 | 0 | tutuyor |
| 09 Kumru talimat % | 20.0 | 20 | tutuyor |
| 09 Qwen3.5 2B talimat % | 77.0 | 77 | tutuyor |
| 10 BİLGE 9B TurkishMMLU % | 45.67 | 45.67 | tutuyor |
| 10 Qwen3.5 9B TurkishMMLU % | 69.0 | 69.0 | tutuyor |
| 11 BİLGE-emb EN→TR % | 93.63 | 93.63 | tutuyor |
| 12 o200k parça | 15 | 15 | tutuyor |
| 12 Kumru parça | 10 | 10 | tutuyor |
| 12 BİLGE 9B parça | 7 | 7 | tutuyor |

Toplam 46 kontrol, 46 tutuyor, 0 tutmuyor.
