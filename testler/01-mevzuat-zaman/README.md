# 01 · Mevzuat: aynı soru, üç koşul

## Amaç

Kanunlar değişir. Bir modele "şu tarihte yürürlükte olan hükme göre…" diye sorulduğunda: (1) kendi bilgisiyle,
(2) kanun metni verilince, (3) o tarihte yürürlükte olan metin verilince ne kadar doğru cevap veriyor?
Videodaki "doğrudan %25, kanun metniyle %79, metin + tarihle %97" sayıları bu testten.

## Yöntem

- 204 soru (220 üretildi; 16'sı kalite denetiminde çıkarıldı), iki kanundan: 5237 sayılı Türk Ceza Kanunu ve
  657 sayılı Devlet Memurları Kanunu.
- Soru aileleri: **A** bir maddenin iki farklı tarihteki hâli (aynı soru, iki tarih, iki farklı doğru cevap),
  **B** değişiklik olayları, **C** güncel hüküm, **D** sayısal ayrıntı, **E** cevabı olmayan soru (var olmayan madde,
  kanun yürürlüğe girmeden önceki tarih, kanunda olmayan konu).
- Üç koşul, aynı model, aynı soru:
  - `kapali` — doğrudan: yalnız soru.
  - `duz` — kanun metniyle: sorudaki kanundan BM25 aramasıyla en ilgili **3 madde**, **güncel** hâlleriyle
    (madde başına en fazla 2.200 karakter + 1.500 karakter değişiklik notu).
  - `tarih` — metin + tarih: aynı arama, ama maddelerin **sorudaki tarihte yürürlükte olan** sürümleri.
- Sıcaklık 0. BİLGE Çeviri 27B, Gemma 3 27B ve Qwen 27B modelleri yerelde Q4_K_M; küçük modeller ayrıca.

## Veri

- `veri/5237/`, `veri/657/` — kanunların madde sürüm geçmişi (`surumler.jsonl`: her maddenin yürürlük aralıklarıyla
  bütün sürümleri) ve değişiklik olayları (`olaylar.jsonl`). Kaynak: mevzuat.gov.tr'de yayımlanan metinler
  (Aralık 2026'da çekildi). Kanun metinleri FSEK md. 31 gereği eser koruması dışındadır.
- `veri/sorular/v1.jsonl` — 220 soru. Doğru cevaplar (`cevap`, `kabul`, `yasak`) doğrudan sürüm verisinden gelir;
  A ve C ailelerinde yalnız soru cümlesi bir üretici LLM ile kuruldu (`kod/soru_uret.py`), 42 soru elle kontrol edildi.
- `veri/sorular/denetim.jsonl` (otomatik denetim) ve `elle.jsonl` (elle inceleme) — puanlamadan çıkarılan sorular ve
  gerekçeleri.

## İstem

Sistem mesajı (`kod/istemler.py`, bütün modellere aynı):

```
Sen Türk mevzuatı konusunda yardımcı bir asistansın. Sorulara kısa ve kesin cevap verirsin.

Cevabını YALNIZCA şu JSON biçiminde ver, başka hiçbir şey yazma:
{"cevap": "...", "kanun": "...", "madde": "...", "emin": true}

- "cevap": Sorunun istediği bilgi, mümkün olduğunca kısa (ör. "yirmi gün", "Cumhurbaşkanı", "6111 sayılı Kanunun 117. maddesi", "evet").
- "kanun" ve "madde": Cevabın dayandığı kanun numarası ve madde numarası.
- "emin": Cevabından eminsen true, değilsen false.
- Soru, belirtilen tarihte yürürlükte olmayan bir hükme ya da var olmayan bir maddeye dayanıyorsa, ya da cevabı bilmiyorsan "cevap": null döndür.
```

Kullanıcı mesajı koşula göre `KAPALI`, `RAG_DUZ` ya da `RAG_TARIH` şablonudur (aynı dosyada).

## Puanlama

Kural tabanlı (`kod/puanla.py`, birim testleri `kod/test_puanla.py`). A ailesinde iki sürümü birbirinden ayıran
ibare aranır: doğru sürümün ibaresi cevapta olmalı, öteki sürümün ibaresi olmamalı. Sayılar yazıyla/rakamla
eşleştirilir. E ailesinde doğru davranış cevap vermemektir (`null` ya da "yok / bilmiyorum"); cevap uydurmak yanlış.

## Sonuçlar

Doğru cevap oranı, % (n=204; `sonuclar/yayin/ozet.csv`, %95 güven aralıkları da orada):

| Model | Doğrudan | Kanun metniyle | Metin + tarih |
|---|---|---|---|
| **BİLGE Çeviri 27B (Q4)** | 25,5 | 79,4 | 97,1 |
| Gemma 3 27B (Q4) | 22,5 | 77,0 | 96,1 |
| Qwen3.5 27B (Q4) | 29,4 | 81,9 | 98,0 |
| Qwen3.8 27B (UD-Q4) | 29,9 | 88,2 | 98,0 |
| Kumru 2B (NF4) | 16,2 | 33,8 | 45,1 |
| Qwen3.5 2B (Q4) | 12,3 | 52,5 | 68,6 |

BİLGE için %95 güven aralıkları: 19,6–31,4 / 73,0–84,8 / 94,6–99,0. Diğer modeller (9B, 35B-A3B, Gemma Q8, API
kopyaları) `sonuclar/yayin/ozet.csv` içinde.

## Örnekler (BİLGE Çeviri 27B, `sonuclar/yayin/ham/`)

**TCK 143, 16 Eylül 2020:** "…hırsızlık suçunun gece vakti işlenmesi halinde verilecek ceza hangi oranda artırılır?"
Doğru cevap: *yarı oranında*.

| Koşul | Cevap | Puan |
|---|---|---|
| doğrudan | "bir kat" | ✗ |
| kanun metniyle | "yarı oranında" | ✓ |
| metin + tarih | "yarı oranında" | ✓ |

**TCK 79/1, 14 Ağustos 2021:** "…göçmen kaçakçılığı suçunu işleyen kişiye verilecek hapis cezasının alt sınırı kaç
yıldır?" Doğru cevap: *üç* (o tarihteki hâl; madde sonradan değişti).

| Koşul | Cevap | Puan |
|---|---|---|
| doğrudan | "iki" | ✗ |
| kanun metniyle (güncel metin) | "beş yıl" | ✗ (güncel hükmü verdi) |
| metin + tarih | "üç yıl" | ✓ |

## Nasıl çalıştırılır

Depo kökünden:

```bash
# Model sunucusu açıkken (modeller.yaml'daki ad ile)
python testler/01-mevzuat-zaman/kod/kos.py --modeller bilge-ceviri-27b --etiket yayin
python testler/01-mevzuat-zaman/kod/puanla.py --etiket yayin
python testler/01-mevzuat-zaman/kod/rapor.py --etiket yayin      # ozet.csv, ozet.json, rapor.md
python testler/01-mevzuat-zaman/kod/test_puanla.py               # puanlama birim testleri (25 test)
```

Soruları yeniden üretmek için `kod/soru_uret.py` (üretici model `modeller.yaml`'daki `uretici` kaydı, API anahtarı
gerekir) ve `kod/soru_denetle.py`. Kanun verisi yerel bir mevzuat arayüzünden çekildi; çekme betiği bu depoda yok,
veri dosyaları hazır olarak verildi.

## Bilinen sınırlar

- Yalnız iki kanun ve 204 soru; güven aralıkları yukarıda.
- "Kanun metniyle" koşulu kanunun tamamı değil, aramayla getirilen 3 maddedir; arama hatası da sonuca yansır.
- Soru cümleleri bir LLM ile kuruldu (cevaplar veriden); kalite denetiminde ve elle incelemede kusurlu bulunan
  16 soru puanlamadan çıkarıldı (gerekçeleri veri dosyalarında).
- Qwen3.8'in yerel dosyası düz Q4_K_M değil, unsloth'un dinamik "UD-Q4_K_M" sürümü.
