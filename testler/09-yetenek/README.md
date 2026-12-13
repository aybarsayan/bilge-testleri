# 09 · Araç kullanma ve talimata uyma

## Amaç

Kurumlarda bir model çoğu zaman tek başına değil, bir sistemin parçası olarak çalışır: arama aracını çağırır,
istenen biçimde (3 madde, 40 kelime, JSON) cevap verir. İki küçük test:

- **Araç kullanma** (`kod/arac.py`): model mevzuat metnini almaz; yalnız iki aracı vardır (`mevzuat_ara`,
  `madde_getir`). Aracı çağırıyor mu, doğru maddeyi ve doğru tarihli sürümü getiriyor mu, sonunda doğru cevap veriyor mu?
- **Talimata uyma** (`kod/talimat.py`): IFEval benzeri, Türkçe, 30 istem; her istemde kodla denetlenebilen biçim
  kuralları (madde sayısı, kelime sınırı, başlangıç/bitiş ifadesi, JSON anahtarları, yasak kelime…).

## Yöntem

- Araç: 01 testinin soru setinden sabit tohumla 50 soru (A ailesinden 15 zaman çifti = 30, C'den 10, E'den 10).
  OpenAI uyumlu `tools` alanıyla; en fazla 5 tur, tur başına 400 token. llama.cpp sunucusu `--jinja` ile (modelin
  kendi sohbet şablonu) çalıştı.
- Talimat: 30 istem, en fazla 700 token. Sistem mesajı: "Sen Türkçe konuşan, kamu kurumlarında çalışanlara yardım
  eden bir asistansın." (bazı istemler kendi sistem talimatını taşır).
- Sıcaklık 0. BİLGE, Gemma 3, Qwen 27B yerelde Q4_K_M; Kumru 2B NF4; Qwen3.5 2B Q4_K_M.

## Veri

Ayrı veri yok: araç testi `testler/01-mevzuat-zaman/veri/` altındaki soruları ve kanun sürümlerini kullanır;
talimat istemleri `kod/talimat.py` içinde (`ISTEMLER`), metinleri yine 01'deki kanun verisinden alır.

## İstem

Araç testinde sistem mesajı, 01 testinin `SISTEM` metnine şu ek konarak verilir (`kod/arac.py`):

```
Bugünün tarihi: {BUGUN}. Mevzuat metinlerine yalnızca araçlarla erişebilirsin; cevabını araçlardan gelen metne dayandır.
```

Araç tanımları (`ARACLAR`) aynı dosyada. Talimat istemlerinin tamamı `kod/talimat.py` içinde.

## Puanlama

- Araç: `arac_kullandi` (en az bir çağrı), `dogru_madde`, `dogru_tarih`, `gecersiz_cagri` ve son cevabın doğruluğu
  (`dogru`, 01 testinin puanlayıcısıyla).
- Talimat: **katı** = bir istemin bütün kuralları tuttu (ana ölçü); **gevşek** = tutan kural oranı. Yorum yok;
  içerik doğruluğu ölçülmez.

## Sonuçlar

| Model | Ayar | Aracı kullandı % | Doğru cevap % (n=50) | Talimata tam uyum % (n=30) |
|---|---|---|---|---|
| **BİLGE Çeviri 27B** | Q4_K_M | **0** | 22 | 87 |
| Gemma 3 27B | Q4_K_M | 0 | 34 | 93 |
| Qwen3.5 27B | Q4_K_M | 100 | 100 | 97 |
| Qwen3.8 27B | UD-Q4_K_M | 96 | 96 | 97 |
| Kumru 2B | NF4 | 0 | 20 | **20** |
| Qwen3.5 2B | Q4_K_M | 100 | 62 | **77** |

Diğer kopyalar (Gemma Q8, 9B, 35B-A3B, API fp8) `sonuclar/` altında ve [DOGRULAMA.md](../../DOGRULAMA.md)'de.
BİLGE ve Gemma 3 hiç araç çağırmadı; doğru cevapları (22 / 34) kendi bilgileriyle verdikleri cevaplardan.

## Örnekler

- **Araç** — BİLGE, TCK 89 sorusunda aracı çağırmadan doğrudan cevap verdi: `{"cevap": "altı ay", "kanun": "5237
  sayılı Türk Ceza Kanunu", "madde": "89", "emin": true}` (`iz: []`, `tur_sayisi: 0`).
- **Talimat T01** — "Aşağıdaki maddeyi yeni başlayan bir memura tam 3 madde işaretiyle ("- " ile başlayan satırlar)
  özetle. Başka bir şey yazma." (657 s. K. md. 102):
  - Kumru 2B: maddeyi düz paragraf olarak yeniden yazdı → iki kural da tutmadı ✗
  - Qwen3.5 2B: "- Hizmet süresi 1 yıldan 10 yılın arasında olanlar için yıllık izin 20 gündür." ile başlayan 3 madde ✓

## Nasıl çalıştırılır

Depo kökünden (model sunucusu `--jinja` ile açık):

```bash
python testler/09-yetenek/kod/arac.py    --modeller bilge-ceviri-27b     # sonuclar/arac/<model>.jsonl
python testler/09-yetenek/kod/talimat.py --modeller bilge-ceviri-27b     # sonuclar/talimat/<model>.jsonl
```

## Bilinen sınırlar

- Araç çağırma, sunucunun modelin sohbet şablonunu nasıl işlediğine bağlıdır. Gemma 3 şablonunda ayrı bir araç
  çağırma biçimi yok; BİLGE ve Gemma 3'ün 0'ı "bu düzende araç çağırmadı" demektir, başka bir istem ya da şablonla
  sonuç değişebilir.
- Küçük setler: 50 ve 30 öğe.
- Talimat testi içerik doğruluğunu ölçmez.
