# 07 · Osmanlıca kelimeler

## Amaç

Osmanlıca bir kelimenin bugünkü Türkçe karşılığını biliyor mu? ("hükm" → "hüküm", "مسابقه" → "yarışma".)

## Yöntem

- Bir Osmanlıca sözlük listesinden iki yön için 300'er kelime (`random.seed(42)`):
  - `tur` — Osmanlıca kelime (kaynaktaki yazımıyla; 300 kelimenin 174'ü Arap, 126'sı Latin harfli) → bugünkü Türkçe.
    **Ana ölçü.**
  - `eng` — Arap harfli Osmanlıca kelime → İngilizce.
- Her kelime tek başına, bağlamsız sorulur. Sıcaklık 0, en fazla 60 token (bulut modellerde 4.000). BİLGE, Gemma 3,
  TranslateGemma yerelde Q4_K_M; Qwen modelleri API, fp8; bulut modeller üst sınır için.

## Veri

Kelime listesi üçüncü taraftır ve depoda **yok**; bkz. [veri/INDIR.md](veri/INDIR.md). `sonuclar/puanli.csv` her
kelime için her modelin doğru/yanlış sonucunu içerir.

## İstem

```
Translate the following Ottoman Turkish word into modern Turkish. Give only the modern Turkish equivalent, without additional explanation.

{kelime}
```
```
Translate the following Ottoman Turkish word (written in Arabic script) into English. Give only the English meaning, without additional explanation.

{kelime}
```

## Puanlama

Sözlükteki karşılıklardan biri (Türkçe küçük harfe çevrilip baştaki "a/an/the/to" atılarak) çıktıda **tam kelime**
olarak geçiyorsa doğru. Hakem yok.

## Sonuçlar

Doğru % (n=300 her yön; `sonuclar/ozet.json`):

| Model | Ayar | Osmanlıca → Türkçe | Osmanlıca → İngilizce |
|---|---|---|---|
| *Opus 5.5* | bulut | *64,3* | *71,3* |
| *Gemini 3.8 Flash* | bulut | *63,3* | *73,3* |
| *GPT-6.2 Sol* | bulut | *56,0* | *62,0* |
| **BİLGE Çeviri 27B** | Q4_K_M | **34,7** | **34,0** |
| Gemma 3 27B | Q4_K_M | 31,0 | 33,7 |
| Qwen3.8 27B | API, fp8 | 29,3 | 28,7 |
| TranslateGemma 27B | Q4_K_M | 29,3 | 32,3 |
| Qwen3.5 27B | API, fp8 | 26,0 | 31,7 |

## Örnekler (`sonuclar/*.jsonl`)

| Kelime | Sözlük | BİLGE | Gemma 3 | Qwen3.8 |
|---|---|---|---|---|
| hükm | emir, hüküm, kesin karar | hüküm ✓ | hüküm ✓ | hüküm ✓ |
| مسابقه | karşılaşma, müsabaka, yarışma | yarışma ✓ | yarışma ✓ | yarışma ✓ |
| bittab’ | doğal olarak | yavaş ✗ | yorgun ✗ | bittabi ✗ |
| hodrey | başınabuyruk | hodrey ✗ | haydut ✗ | hırsız ✗ |

## Nasıl çalıştırılır

```bash
cd testler/07-osmanlica/kod
python osmanlica.py sec                                   # veri/sorular.json (INDIR.md'deki dosyalarla)
python osmanlica.py uret bilge-ceviri-27b-q4 http://localhost:8082/v1 bilge
python osmanlica.py uret qwen3.8-27b-fp8 https://openrouter.ai/api/v1 qwen/qwen3.8-27b api
python osmanlica.py puan                                  # sonuclar/ozet.json, puanli.csv
```

## Bilinen sınırlar

- Bağlamsız tek kelime zor bir görev; sözlükteki karşılık listesi sınırlı olduğu için doğru ama listede olmayan
  karşılıklar yanlış sayılır (ör. bir bulut modelin "Başına buyruk" cevabı, sözlükte bitişik yazıldığı için "başınabuyruk" ile eşleşmez).
- Kelime listesinin kaynağı ve lisansı doğrulanmadı (bkz. `veri/INDIR.md`).
- Açık modeller arasındaki farklar küçük (26–35); 300 kelimede bir kelime 0,33 puan.
