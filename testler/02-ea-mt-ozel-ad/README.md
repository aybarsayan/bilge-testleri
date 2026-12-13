# 02 · Özel ad çevirisi (EA-MT)

## Amaç

Film, kitap, yemek, yer adı gibi özel adlar içeren İngilizce cümleleri çevirirken model, adın **Türkçede yerleşik
karşılığını** kullanıyor mu? ("How to Train Your Dragon 2" → "Ejderhanı Nasıl Eğitirsin 2", "rose hips" → "Kuşburnu".)
TÜBİTAK BİLGE Çeviri modelinin kartında bu ölçü için %43,9 veriyor; bu test aynı ölçüyü kendi koşumla tekrarlar.

## Yöntem

- Veri seti: EA-MT (SemEval 2025, "Entity-Aware Machine Translation"), İngilizce → Türkçe test bölümü, 4.473 cümle.
  Ana tablo TÜBİTAK'ın kullandığı **1.375 cümlelik alt kümede**.
- Her cümle tek başına çevrilir; sıcaklık 0; en fazla 300 token (bulut modellerde 4.000, çünkü düşünme kapatılamıyor;
  `reasoning.effort=low`).
- BİLGE, Gemma 3 ve TranslateGemma yerelde Q4_K_M; BİLGE ayrıca Q8_0 (yalnız alt küme). Qwen modelleri API, fp8.
- Bulut modeller (GPT-6.2 Sol, Gemini 3.8 Flash, Opus 5.5) yalnız alt kümede, üst sınır olarak.

## Veri

EA-MT ve BILGEM'in 1.375'lik alt kümesi bu depoda **yok**; nasıl indirileceği [veri/INDIR.md](veri/INDIR.md)'de.
Veri seti olmadan da sayıları kontrol edebilmeniz için `sonuclar/puanli.csv` her cümle için alt kümede olup
olmadığını ve her modelin doğru/yanlış sonucunu içerir (`eamt.py puan` bu dosyayı üretir).

## İstem

Bütün modellere (TranslateGemma hariç), tek kullanıcı mesajı:

```
Translate the following segment into Turkish, without additional explanation.

{cümle}
```

Bu, BİLGE model kartındaki istemdir. TranslateGemma belirli bir istem kalıbıyla eğitildiği için ona, genel çeviri
testinde (04) de kullanılan, TranslateGemma model kartındaki çevirmen istemi kalıbı `EAMT_ISTEM` ortam değişkeniyle
verildi:

```
You are a professional English (en) to Turkish (tr) translator. Your goal is to accurately convey the meaning and nuances of the original English text while adhering to Turkish grammar, vocabulary, and cultural sensitivities.
Produce only the Turkish translation, without any additional explanations or commentary. Please translate the following English text into Turkish:


{cümle}
```

## Puanlama

Bir cümle, veri setindeki hedef özel adlardan biri (`targets[].mention`) Türkçe küçük harfe çevrilmiş hâliyle çıktıda
geçiyorsa doğru sayılır (alt dize eşleşmesi). `ozet.json`'da büyük/küçük harf duyarlı daha katı sürüm de var
(`alt_1375_kati`). Birim cümledir: "%43,56" = 1.375 cümlenin %43,56'sında hedef ad doğru.

## Sonuçlar

| Model | Ayar | 1.375 alt küme % | Tam set (4.473) % |
|---|---|---|---|
| **BİLGE Çeviri 27B** | Q4_K_M, yerel | **43,56** | 45,76 |
| BİLGE Çeviri 27B | Q8_0, yerel | 43,20 | — |
| Gemma 3 27B | Q4_K_M, yerel | 32,95 | 37,87 |
| Qwen3.8 27B | API, fp8 | 32,22 | 36,89 |
| Qwen3.5 27B | API, fp8 | 31,93 | 36,75 |
| TranslateGemma 27B | Q4_K_M, yerel | 28,80 | 34,61 |
| *Gemini 3.8 Flash* | bulut | *56,95* | — |
| *GPT-6.2 Sol* | bulut | *53,16* | — |
| *Opus 5.5* | bulut | *47,85* | — |

**Soru soru BİLGE ve Gemma 3** (ikisi de Q4, aynı 1.375 cümle): yalnız BİLGE doğru **199**, yalnız Gemma doğru
**53**, ikisi de doğru 400, ikisi de yanlış 723. Beş açık model içinde yalnız BİLGE'nin doğru çevirdiği cümle: **88**.
Fark tam sette daha küçük (45,76 – 37,87 = 7,9 puan; alt kümede 10,6 puan).

## Örnekler (çıktılar `sonuclar/*.jsonl`)

| Kaynak (EA-MT) | Hedef | BİLGE (Q4) | Gemma 3 | Qwen3.8 |
|---|---|---|---|---|
| Are there any health benefits associated with consuming rose hips? | Kuşburnu | "**Kuşburnu** tüketmenin sağlığa yararları var mı?" | "Gül kalçası tüketmenin…" | "Gülgillerin tüketimiyle…" |
| What is the main theme of Nineteen Eighty-Four? | Bin Dokuz Yüz Seksen Dört | "**Bin Dokuz Yüz Seksen Dört**'ün ana teması nedir?" | "On Dokuz Sekiz Dört'ün…" | "Yüz Yüz Seksen Dört'ün…" |
| What is the genre of Lord of the Flies? | Sineklerin Tanrısı | "**Sineklerin Tanrısı** hangi türde bir eser?" | "Lord of the Flies hangi türdedir?" | "Sineklerin Efendisi'nin türü nedir?" |
| What is the genre of the movie How to Train Your Dragon 2? | Ejderhanı Nasıl Eğitirsin 2 | Q4: "Nasıl Ejderhanı Eğitirsin 2…" ✗ · Q8: "**Ejderhanı Nasıl Eğitirsin 2**…" ✓ | "How to Train Your Dragon 2…" | "Ejderhanı Nasıl Eğitir 2…" |

Sütlaç örneği iki ayrı cümlede: alt küme **dışındaki** "What are the main ingredients in rice pudding?" cümlesinde
BİLGE "Sütlaç", Gemma "Pirinç lapası", Qwen3.8 "Pirinç tatlısı" dedi; alt kümedeki "Can rice pudding be served warm
or cold?" cümlesinde BİLGE de Gemma da "Sütlaç" dedi. Ejderha örneği tek cümledir; Q4 ile Q8'in genel sonucu
neredeyse aynı (43,56 / 43,20).

Örnek cümleler EA-MT veri setinden alıntıdır (CC BY-SA 4.0, bkz. `veri/INDIR.md`).

## Nasıl çalıştırılır

```bash
export EAMT_VERI=testler/02-ea-mt-ozel-ad/veri        # INDIR.md'deki iki dosya burada
# yerel model (llama.cpp sunucusu açık, takma ad "bilge")
SADECE_ALT=1 python testler/02-ea-mt-ozel-ad/kod/eamt.py uret bilge-ceviri-27b-q4 http://localhost:8082/v1 bilge
# API modeli (OPENROUTER_API_KEY gerekir); sona "api" yazılır
SADECE_ALT=1 python testler/02-ea-mt-ozel-ad/kod/eamt.py uret qwen3.8-27b-fp8 https://openrouter.ai/api/v1 qwen/qwen3.8-27b api
# bulut model: EAMT_BULUT=1 (düşünme kapatılamadığı için en düşük düzey ve 4.000 token)
# puanla: sonuclar/ozet.json ve sonuclar/puanli.csv
python testler/02-ea-mt-ozel-ad/kod/eamt.py puan
```

`SADECE_ALT=1` yalnız 1.375'lik alt kümeyi çevirir; verilmezse önce alt küme, sonra kalan cümleler çevrilir.
TranslateGemma için yukarıdaki istemi `EAMT_ISTEM` ile verin (`\n` yazılabilir).

## Bilinen sınırlar

- Ölçü yalnız özel adın doğru yazılıp yazılmadığına bakar; cümlenin geri kalanının kalitesini ölçmez.
- Alt dize eşleşmesi esnektir (ek almış biçimler doğru sayılır); katı sürüm `ozet.json`'da.
- TranslateGemma'nın model kartında bu ölçü için 36,44 veriliyor; bizim 28,80'imiz farklı istem ve ayarla alındı,
  doğrudan karşılaştırılamaz.
- TÜBİTAK'ın %43,9'u dış kaynaktır (model kartı); bizim ölçümümüz 43,56.
- Örnekler seçilmiş cümlelerdir; genel tablo için yukarıdaki 199 / 53 sayımına bakın.
