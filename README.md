# BİLGE testleri

> 🎥 **Video:** [TÜBİTAK BİLGE'yi Kendi Bilgisayarımda Test Ettim: Türkçe Yapay Zekâ Gerçekten Daha mı İyi?](https://www.youtube.com/watch?v=Eq4Uchj-iC4)

TÜBİTAK'ın yayımladığı BİLGE modellerini ele aldığım videoda anlattığım testlerin hepsi burada: sorular,
modellerin verdiği cevaplar, puanlama kuralları ve kod. Her sayıyı kendiniz kontrol edebilirsiniz: depodaki
`dogrula.py` dosyası, model çalıştırmadan, yalnız sonuç dosyalarını okuyarak tablolardaki sayıları yeniden
hesaplar (çıktısı: [DOGRULAMA.md](DOGRULAMA.md)). Bu sayfadaki bütün sayılar sonuç dosyalarından alındı;
videoda yuvarlanarak söylenen yerler varsa aşağıdaki "Videodaki küçük farklar" bölümünde yazılı.

BİLGE'yi yalnızca kendi boyundaki modellerle karşılaştırdım: 27 milyar parametreli BİLGE Çeviri modeli için
Gemma 3 27B (BİLGE'nin üzerine kurulduğu model), TranslateGemma 27B ve Qwen 27B modelleri; 9B base model için
Qwen3.5 9B base. Küçük model Kumru 2B yalnız kendi boyundaki Qwen3.5 2B ile karşılaştırıldı. Büyük bulut modelleri
(GPT, Gemini, Opus) yalnız "üst sınır nerede?" sorusu için bazı çeviri testlerinde var.

## Sonuçların özeti

Kısaltmalar: **BİLGE** = BİLGE Çeviri 27B · **Gemma** = Gemma 3 27B-it · **TGemma** = TranslateGemma 27B ·
**Q3.5 / Q3.8** = Qwen3.5 27B / Qwen3.8 27B. Nicemleme her testte ayrı yazılı (Q4 = 4 bit, Q8 = 8 bit, fp8 = API).

| # | Test | Ölçü | BİLGE | Aynı boydaki modeller | Klasör |
|---|---|---|---|---|---|
| 1 | Kanun sorusu, üç koşul (n=204) | Doğru cevap %: doğrudan / kanun metniyle / metin + tarih | 25,5 / 79,4 / 97,1 | Gemma 22,5 / 77,0 / 96,1 · Q3.5 29,4 / 81,9 / 98,0 · Q3.8 29,9 / 88,2 / 98,0 (hepsi Q4) | [01](testler/01-mevzuat-zaman) |
| 2 | Özel ad çevirisi, EA-MT (n=1.375) | Hedef özel ad doğru % | **43,56** | Gemma 32,95 · Q3.8 32,22 · Q3.5 31,93 · TGemma 28,80 | [02](testler/02-ea-mt-ozel-ad) |
| 3 | Kanun maddesi gidiş-dönüş TR→EN→TR (n=50) | Sayılar aynen korundu · anlam (hakem, 1–5) | **0,98** · 3,50 | Gemma 0,96 · 3,20 — Q3.5 0,96 · 3,50 — Q3.8 0,92 · **3,70** — TGemma 0,86 · 2,38 | [03](testler/03-gidis-donus) |
| 4 | Genel çeviri, 60 metin | Karşılaştırmalı hakem puanı (1–5) | 3,95 | **TGemma 4,20** · Q3.5 4,17 · Q3.8 4,15 · Gemma 4,03 | [04](testler/04-ceviri-kalitesi) |
| 5 | Kültür çevirisi (n=63) | Puan % | 88,1 | **TGemma 94,4** · Q3.8 88,1 · Gemma 87,3 · Q3.5 80,2 | [05](testler/05-kultur) |
| 6 | Sosyal medya / argo (48 paylaşım, 45 puanlı) | Hakem ortalaması (1–5) | **3,67** | TGemma 3,60 · Q3.8 3,49 · Gemma 3,40 · Q3.5 2,82 | [06](testler/06-sosyal-medya) |
| 7 | Osmanlıca kelime → bugünkü Türkçe (n=300) | Doğru % | **34,7** | Gemma 31,0 · Q3.8 29,3 · TGemma 29,3 · Q3.5 26,0 | [07](testler/07-osmanlica) |
| 8 | Gündelik ofis işleri (14 test) | Kural puanı %, örnekler aşağıda | | | [08](testler/08-gundelik-isler) |
| | — e-posta yönlendirme (n=120) | | 96,7 | Gemma 96,7 · Q3.5 95,8 · Q3.8 97,5 | |
| | — Türkçe karakter düzeltme (n=40) | | **92,5** | Gemma 82,5 · Q3.5 85,0 · Q3.8 77,5 | |
| | — Türkçe Excel formülü (n=30) | | **53,3** | Gemma 36,7 · Q3.5 30,0 · Q3.8 13,3 | |
| | — Kişisel veri karartma (n=40) | | 60,0 | Gemma 85,0 · Q3.5 100 · Q3.8 100 | |
| | — Vatandaşa sade dil (n=30) | | 26,7 | Gemma 83,3 · Q3.5 83,3 · Q3.8 86,7 | |
| | — "Bilmiyorum" diyebilme (n=40) | | 47,5 | Gemma 47,5 · Q3.5 55,0 · Q3.8 62,5 | |
| 9 | Araç kullanma (n=50) · talimata uyma (n=30) | Aracı kullandı % · talimata tam uyum % | 0 · 87 | Gemma 0 · 93 — Q3.5 100 · 97 — Q3.8 96 · 97 (hepsi Q4) | [09](testler/09-yetenek) |
| 10 | Base model 9B (BF16) | TurkishMMLU % (n=900) · Belebele % · atasözü % | 45,67 · 75,03 · 70,1 | Qwen3.5 9B base 69,00 · 86,73 · 87,6 | [10](testler/10-base-9b) |
| 11 | Embedding, EN↔TR eşleştirme (4.471 aday) | İlk sıradaki doğru % (EN→TR) | **93,63** (1B) | e5-large-instruct 91,43 · Qwen3-Embedding-4B 87,63 | [11](testler/11-embedding) |
| 12 | Tokenizer | ğ/ı/ş/İ içeren Latin sözlük parçası % · "Çekoslovakyalılaştıramadıklarımızdan" parça sayısı | BİLGE 9B: 18,25 · 7 | ChatGPT o200k 0,52 · 15 — Qwen 0,55 · 13 — Gemma 3 0,56 (BİLGE Çeviri 27B bu sözlüğü kullanır: 13 parça) — Kumru 2B 30,09 · 10 | [12](testler/12-tokenizer) |

Küçük modeller (2B, gündelik işler): Kumru 2B ile Qwen3.5 2B'de e-posta yönlendirme %10,8 / %48,3, faturadan tabloya
%0 / %62,5, talimata tam uyum %20 / %77. Bulut modeller (üst sınır): EA-MT'de Gemini 3.8 Flash %56,95, GPT-6.2 Sol
%53,16, Opus 5.5 %47,85. Bütün modellerin tam tabloları ilgili klasörde ve [DOGRULAMA.md](DOGRULAMA.md)'de.

## Nasıl test ettim

- **Yerel koşu.** Açık modellerin hepsi kendi bilgisayarımda koştu: NVIDIA GeForce RTX 5090 Laptop GPU (24 GB ekran
  belleği), 32 GB RAM, Windows 11 + WSL2 Ubuntu 22.04, Docker. Sunucu: llama.cpp (`ghcr.io/ggml-org/llama.cpp:server-cuda`),
  OpenAI uyumlu uç nokta. Ayarlar [sunucu/](sunucu) klasöründe.
- **Nicemleme.** BİLGE Çeviri 27B'nin 4 bitlik (Q4_K_M, 16,6 GB) ve 8 bitlik (Q8_0, 28,7 GB) dosyalarını Hugging Face
  ağırlıklarından llama.cpp ile kendim ürettim. Hangi testte hangi nicemlemenin kullanıldığı:

  | Test | BİLGE | Gemma 3 | TranslateGemma | Qwen 27B |
  |---|---|---|---|---|
  | 01 mevzuat, 08 gündelik işler, 09 yetenek | Q4_K_M | Q4_K_M | — | Q4_K_M (Qwen3.8: unsloth UD-Q4_K_M) |
  | 02 EA-MT, 03 gidiş-dönüş, 05 kültür, 06 sosyal, 07 Osmanlıca | Q4_K_M (EA-MT'de ayrıca Q8_0) | Q4_K_M | Q4_K_M | API, fp8 |
  | 04 genel çeviri | Q8_0 | Q8_0 | Q8_0 | API, fp8 |

  8 bitlik 27B modeller 24 GB'a sığmadığı için bir kısmı işlemcide koştu (yavaş ama sonuç aynı yöntemle). API'deki
  Qwen modelleri OpenRouter üzerinden yalnız fp8 sağlayıcılarla ve "düşünme" kapalı çağrıldı. Kumru 2B llama.cpp'ye
  çevrilemediği için transformers + bitsandbytes NF4 (4 bit) ile koştu. 9B base modeller ve embedding modelleri BF16.
- **Sıcaklık 0.** Bütün cevaplar `temperature=0` ile alındı; aynı istem aynı cevabı verir.
- **Aynı istem.** Bir testte bütün modellere birebir aynı metin gider. İstisna: TranslateGemma'ya kendi sohbet
  şablonundaki çevirmen istemi verildi (ilgili README'lerde yazılı).
- **Puanlama.** Mümkün olan her yerde kural ile (doğru cevap veriden gelir, kod açıktır). Kuralla ölçülemeyen
  kalite için LLM hakem kullanıldı ve hakem hiçbir zaman cevabın hangi modelden geldiğini görmedi:
  - *Tek cevaplı yerel hakem:* Qwen3.8 27B (Q4), her cevabı ayrı, model adı olmadan 1–5 puanlar (gündelik işlerde
    sadeleştirme ve resmî yazı; çeviri testinde ikinci hakem).
  - *Karşılaştırmalı bulut hakem:* aynı sorunun bütün cevapları A, B, C… diye harflenip sabit tohumla karıştırılarak
    birlikte gösterilir (çeviri, gidiş-dönüş, kültür, sosyal medya). Videodaki koşuda büyük, ticari bir bulut model
    kullanıldı; bu modelin ailesinden bir model kültür ve sosyal medya testlerinde yarışanlar arasında da var, bu
    yüzden o testlerde hakemin kendi ailesini kayırma riski ayrıca not edilmeli. Betiklerde hakem modeli
    `HAKEM_MODEL` ile seçilir.

## Kendin dene

```bash
# 1) Sayıları yeniden hesapla (yalnız Python 3.10+, kurulum gerekmez)
python dogrula.py

# 2) Testleri yeniden koşmak için
pip install -r requirements.txt
cp .env.example .env        # API ile koşulacak modeller ve LLM hakem için anahtar
# Model sunucusunu aç (GGUF dosyası ~/modeller altında)
MODEL=bilge-ceviri-Q4_K_M.gguf PORT=8082 docker compose -f sunucu/docker-compose.yml up -d llama
# Örnek: gündelik işlerden e-posta yönlendirme testi
python ortak/cerceve.py uret --kok testler/08-gundelik-isler --testler eposta_yonlendirme --modeller bilge-ceviri-27b
python ortak/cerceve.py ozet --kok testler/08-gundelik-isler --testler eposta_yonlendirme
```

Her testin kendi README'sinde ayrıntılı "Nasıl çalıştırılır" bölümü var. Model cevapları `.onbellek/` klasöründe
saklanır; aynı istek ikinci kez sorulmaz.

## Klasörler

```
bilge-testleri/
├── README.md              bu sayfa
├── DOGRULAMA.md           dogrula.py çıktısı: başlık sayılarının sonuç dosyalarından yeniden hesabı
├── dogrula.py             yeniden hesap betiği (yalnız standart kütüphane)
├── modeller.yaml          model kayıtları (yerel sunucu adresi, API modelleri)
├── ortak/                 ortak kod: llm.py (istemci), ortak.py (yardımcılar), cerceve.py (gündelik iş çerçevesi)
├── sunucu/                llama.cpp ve transformers sunucu ayarları, GGUF çevirme betiği
└── testler/
    ├── 01-mevzuat-zaman/      kanun sorusu: doğrudan / kanun metniyle / metin + tarih
    ├── 02-ea-mt-ozel-ad/      özel ad çevirisi (EA-MT, TÜBİTAK'ın 1.375 soruluk alt kümesi)
    ├── 03-gidis-donus/        kanun maddesi TR → EN → TR
    ├── 04-ceviri-kalitesi/    60 metinlik genel çeviri
    ├── 05-kultur/             kültürel karşılıklar (63 cümle)
    ├── 06-sosyal-medya/       sosyal medya dili ve argo (48 paylaşım)
    ├── 07-osmanlica/          Osmanlıca kelimeler
    ├── 08-gundelik-isler/     14 ofis işi (sentetik veri)
    ├── 09-yetenek/            araç kullanma ve talimata uyma
    ├── 10-base-9b/            9B base modeller: TurkishMMLU, Belebele, atasözü
    ├── 11-embedding/          embedding: İngilizce ↔ Türkçe eşleştirme
    └── 12-tokenizer/          Türkçe harf payı ve parça sayısı
```

Her test klasöründe: `README.md` (amaç, yöntem, veri, istem, puanlama, sonuçlar, örnekler, nasıl çalıştırılır,
bilinen sınırlar), `kod/`, `veri/` (lisansı uygun olan veri; olmayanlar için `veri/INDIR.md`), `sonuclar/`.

## Videodaki küçük farklar

Videoda bazı sayılar yuvarlanarak ya da kısaltılarak anlatıldı. Kayıtlarla karşılaştırınca şu farklar var; bu
depodaki tablolar kayıtlardaki değerleri gösterir.

- **Kültür testinde TranslateGemma:** videoda "%98" geçiyor; kayıtta **%94,4** (bulut modeller %96,8–99,2).
- **"1984" örneği:** videoda Gemma'nın kitabın adını "1984" diye bıraktığı söyleniyor; kayıtta Gemma'nın çevirisi
  "**On Dokuz Sekiz Dört**" (BİLGE: "Bin Dokuz Yüz Seksen Dört").
- **"36'da 1":** Türkçe harf payı BİLGE 9B'de %18,25, ChatGPT tokenizer'ında %0,52, Qwen'de %0,55; oran
  yuvarlanmış değerlerden (18 / 0,5) hesaplandı. Gerçek oran yaklaşık **33–35 kat**.
- **"100 maddelik kanunu verip":** "kanun metniyle" koşulunda modele kanunun tamamı verilmedi; soruyla en ilgili
  **3 madde** BM25 aramasıyla getirildi (madde başına en fazla 2.200 karakter + 1.500 karakter değişiklik notu).
- **Bellek:** videodaki grafikte 64 GB RAM yazıyor; koşu notlarında makine **32 GB RAM** (ekran kartı 24 GB).
- **Sütlaç örneği:** "rice pudding → Sütlaç" örneği TÜBİTAK'ın 1.375 soruluk alt kümesinin **dışındaki** bir
  sorudan. Alt kümedeki sütlaç sorusunu Gemma da "Sütlaç" diye doğru çeviriyor. Genel tablo için iki modelin
  soru soru karşılaştırması (yalnız BİLGE doğru 199, yalnız Gemma doğru 53) [02](testler/02-ea-mt-ozel-ad) klasöründe.
- **Sadeleştirme:** anlatımda geçen "%33" kayıtta yok; rakip modellerin puanları %83,3 / %83,3 / %86,7.
- **"Her 100 kelimenin 43,9'u":** EA-MT ölçüsünün birimi kelime değil, cümledir (her cümlede hedef özel ad doğru
  çevrildi mi).

## Kayıtta olmayanlar

Videoda gösterilen ama tekrar edilebilir bir kaydı (betik + çıktı) saklanmamış birkaç şey var. Bunları bu depoya
koymadım; uydurma bir kayıt üretmek yerine burada açıkça listeliyorum:

- llama.cpp'nin BİLGE 9B tokenizer'ı için "1.735 metinde 0 fark" karşılaştırması (betik ve çıktı saklanmamış).
- İnternet bağlantısı kapalı Docker gösterimi (çeviri süreleri) — terminal kaydı yok.
- Base modelle "Merhaba, benim adım …" gösterimi — elle yapılmış, kayıt yok.
- 9B modelin "saniyede ~100 token" hız ölçümü — sonuç dosyası var ama onu üreten betik yok; depoya konmadı.
- "Yaklaşık 12 saat" süresi — tek bir ölçülmüş toplam yok.

Dış kaynaklı bilgiler (TÜBİTAK'ın model kartındaki %43,9, önerilen donanım, eğitim verisi büyüklüğü, web'deki
Türkçe payı) test değildir; videoda kaynak olarak anıldı.

## Lisans

- **Kod:** MIT ([LICENSE](LICENSE)).
- **Veri ve sonuçlar:** kendi ürettiğim veri (sentetik gündelik iş verisi, kurgusal cümleler, mevzuat soruları),
  model çıktıları ve puan dosyaları CC BY 4.0 ([LICENSE-DATA](LICENSE-DATA)).
- **Kanun metinleri:** mevzuat.gov.tr; FSEK md. 31 gereği eser koruması dışında.
- **Üçüncü taraf veri setleri** (EA-MT, BILGEM 1.375 alt kümesi, TurkishMMLU, Belebele, atasözü seti, Osmanlıca
  kelime listesi) depoda yok; kendi lisanslarına tabidir. İndirme yönergeleri ilgili `veri/INDIR.md` dosyalarında.
