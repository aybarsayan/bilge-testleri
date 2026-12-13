# 04 · Genel çeviri kalitesi (60 metin)

## Amaç

Gündelik ve iş metinlerinde (e-posta, ürün açıklaması, sözleşme, YouTube video girişi, müşteri desteği, deyimler,
kültürel kalıplar) BİLGE'nin çevirisi aynı boydaki modellere göre nasıl?

## Yöntem

- 60 kısa metin: 30 İngilizce → Türkçe, 30 Türkçe → İngilizce. Kategoriler: içerik üreticisi metinleri 13, deyim 8,
  e-posta 6, müşteri desteği 6, kültürel kalıp 6, ürün 5, iş yazışması 3, sözleşme 3, özel ada gelen ek 3, turizm 3,
  dil bilgisi belirsizliği 3, resmî yazı 1.
- 8 bit: BİLGE Çeviri 27B, Gemma 3 27B ve TranslateGemma 27B yerelde Q8_0; Qwen modelleri API, fp8, düşünme kapalı.
- Sıcaklık 0, en fazla 600 token. Sistem mesajı yok; tek kullanıcı mesajı.

## Veri

`veri/ceviri.jsonl` — sentetik; bütün metinler bu test için yazıldı (kişi, marka, adres uydurma; alan adları
`.example`). Alanlar: `kaynak`, `referans` (yol gösterici çeviri), `korunacak`, `sayilar`, `desen`, `yasak`
(deyimin kelimesi kelimesine çevrildiğini gösteren kalıplar), `hakem_notu`. Üretici: `kod/veri_uretim/gen_ceviri.py`.

## İstem

Bütün modellere birebir aynı (TranslateGemma model kartındaki çevirmen istemi kalıbı, `kod/ceviri_ortak.py`):

```
You are a professional {English} ({en}) to {Turkish} ({tr}) translator. Your goal is to accurately convey the meaning and nuances of the original {English} text while adhering to {Turkish} grammar, vocabulary, and cultural sensitivities.
Produce only the {Turkish} translation, without any additional explanations or commentary. Please translate the following {English} text into {Turkish}:


{metin}
```

## Puanlama

1. **Kural kontrolleri** (`kod/ceviri_ortak.py`): çıktı hedef dilde mi, sayılar ve aynen kalması gerekenler duruyor mu,
   zorunlu Türkçe ekler var mı, deyim harfiyen çevrilmiş mi, "İşte çeviri:" gibi ek metin var mı, kaynak aynen mi
   döndürüldü. Hepsi temizse `basari = 1`. Ayrıca chrF.
2. **Karşılaştırmalı LLM hakem (ana ölçü)** — `kod/llm_hakem.py`: bir metnin bütün çevirileri A, B, C… diye
   harflenip öğe kimliğine bağlı sabit tohumla karıştırılarak birlikte gösterilir; hakem her birine 1–5 puan ve tek
   cümle gerekçe verir. Model adları gizlidir. Videodaki koşuda büyük, ticari bir bulut model kullanıldı
   (`sonuclar/ceviri/hakem_llm/`).
3. **İkinci hakem** — Qwen3.8 27B (Q4, yerel), her çeviriyi tek başına, model adı olmadan 1–5 puanlar
   (`ortak/cerceve.py hakem`, `sonuclar/ceviri/hakem/`).

## Sonuçlar

| Model | Ayar | Karşılaştırmalı hakem (1–5) | Tek cevaplı hakem Qwen3.8 (1–5) | Kural kontrolleri % |
|---|---|---|---|---|
| TranslateGemma 27B | Q8_0 | **4,20** | 4,53 | 98,3 |
| Qwen3.5 27B | API, fp8 | 4,17 | 4,58 | 100,0 |
| Qwen3.8 27B | API, fp8 | 4,15 | 4,60 | 98,3 |
| Qwen3.5 35B-A3B | API, fp8 | 4,08 | 4,50 | 98,3 |
| Gemma 3 27B | Q8_0 | 4,03 | 4,47 | 96,7 |
| **BİLGE Çeviri 27B** | Q8_0 | 3,95 | 4,35 | 96,7 |

İki hakem de BİLGE'yi bu sette son sıraya koyuyor; farklar küçük (en iyi ile en kötü arası 0,25 puan).

## Örnekler (`sonuclar/ceviri/uretim/`, puan: karşılaştırmalı hakem)

| Kaynak | BİLGE | TranslateGemma |
|---|---|---|
| Let's not beat around the bush: the project is over budget and behind schedule. | "Konuyu uzatmayalım: proje bütçeyi aşmış ve programdan geri kalmış durumda." **5** | "Konuyu dolandırmayalım: projenin bütçesi aşılmış ve planlanan takvimden geride kalınmış durumda." 4 |
| Setting up the new printer isn't rocket science; just follow the steps on the screen. | "Yeni yazıcıyı kurmak roket bilimi değil; sadece ekrandaki adımları izleyin." 3 | "Yeni yazıcının kurulumu karmaşık bir işlem değil; ekrandaki adımları takip etmeniz yeterli." **5** |
| …don't forget to subscribe and hit the bell so you never miss a video. | "…abone olmayı ve çanı çalmayı unutmayın…" 2 | "…abone olmayı ve bildirim zilini tıklamayı…" 4 |
| Müdür toplantıda sonunda ağzındaki baklayı çıkardı: şirket iki şubeyi kapatıyor. | "Finally, the manager let the cat out of the bag at the meeting: the company is closing two branches." 4 | "Finally, during the meeting, the manager revealed the truth: the company is closing two branches." 4 |

## Nasıl çalıştırılır

```bash
# üretim + kural puanı (model sunucusu açık ya da API anahtarı .env'de)
python ortak/cerceve.py uret --kok testler/04-ceviri-kalitesi --testler ceviri --modeller bilge-ceviri-27b-q8
# tek cevaplı hakem (Qwen3.8 27B Q4 sunucusu açıkken)
python ortak/cerceve.py hakem --kok testler/04-ceviri-kalitesi --testler ceviri --hakem qwen3.8-27b-q4
# karşılaştırmalı hakem (bütün modellerin çevirileri hazır olduktan sonra)
HAKEM_MODEL=saglayici/model-adi python testler/04-ceviri-kalitesi/kod/llm_hakem.py
# kayıtlı cevapları yeniden kural puanla
python ortak/cerceve.py puanla --kok testler/04-ceviri-kalitesi --testler ceviri
```

## Bilinen sınırlar

- 60 metin; modeller arasındaki farklar küçük, sıralama farklı bir hakemle değişebilir.
- Karşılaştırmalı hakem kendi başına bir LLM'dir; referans çeviriyi "yol gösterici" olarak görür. Tek cevaplı hakem
  Qwen3.8, aynı tabloda yarışan Qwen3.8'in kendisiyle aynı model; bu yüzden ana ölçü olarak karşılaştırmalı hakem
  kullanıldı.
- Bu testte bütün modeller TranslateGemma'nın istem kalıbını alıyor; diğer modeller için en uygun istem bu olmayabilir.
