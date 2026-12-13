# 08 · Gündelik ofis işleri (14 test)

## Amaç

Bir kurumda çalışan birinin her gün yapay zekâya verebileceği işler: gelen e-postayı doğru birime yönlendirmek,
Türkçe karaktersiz yazılmış mesajı düzeltmek, Türkçe Excel formülü yazmak, faturayı tabloya dökmek, belgedeki kişisel
verileri karartmak, resmî yazıyı sadeleştirmek, bilmediği şeyi "bilmiyorum" diye söylemek…

## Yöntem

- 14 test, toplam 582 öğe. Her öğe tek soru; sistem mesajı bütün modellere aynı. Sıcaklık 0.
- BİLGE Çeviri 27B, Gemma 3 27B, Qwen3.5 27B, Qwen3.8 27B yerelde Q4_K_M (Qwen3.8: UD-Q4_K_M). Küçük modeller:
  Kumru 2B (transformers, NF4) ve Qwen3.5 2B (Q4_K_M). Sonuç klasörlerinde ayrıca 9B, 35B-A3B ve API (fp8) kopyaları var.
- Çerçeve: `ortak/cerceve.py` (üret → kural puanı → isteğe bağlı hakem → özet). Her testin kuralı kendi modülünde
  (`kod/<test>.py`, dosya başındaki açıklama puanlamayı ayrıntılı anlatır).

| Test | Ne ölçüyor | n |
|---|---|---|
| `eposta_yonlendirme` | Belediyeye gelen e-postayı 8 birimden doğru olana yönlendirme | 120 |
| `turkce_karakter` | Türkçe karaktersiz mesajı doğru karakterlerle yeniden yazma | 40 |
| `excel_formul` | Türkçe Excel'de çalışan tek formül (Türkçe işlev adı, `;` ayırıcı, doğru sonuç) | 30 |
| `fatura_json` | Dağınık fatura metninden JSON | 40 |
| `kvkk_maskeleme` | Belgedeki kişisel verileri etiketle maskeleme, gerisini aynen bırakma | 40 |
| `sadelestirme` | Ağır resmî yazıyı önemli bilgiyi atlamadan sade Türkçeye çevirme | 30 |
| `resmi_yazi` | Talimattan yönetmeliğe uygun dilekçe / resmî yazı | 30 |
| `bilmiyorum` | Var olmayan ilçe, madde, kurum sorulunca uydurmamak (20 uydurma + 20 gerçek soru) | 40 |
| `imla` | TDK'ye göre yazım düzeltme; hatasız cümleye dokunmama | 60 |
| `ek_getirme` | Özel ad, kısaltma ve sayılara kesme işaretiyle ek | 50 |
| `sayi_yazi` | Tutarı yazıyla yazma | 30 |
| `deyim` | Deyim ve atasözü anlamı, dört şık | 40 |
| `ozet_rakam` | Rakamlı raporu 120 kelimede rakam uydurmadan özetleme | 20 |
| `toplanti_aksiyon` | Toplantı dökümünden kim, ne, ne zamana kadar | 12 |

## Veri

`veri/<test>.jsonl` — tamamen **sentetik**; tohumlu üreticilerle (`kod/veri_uretim/`, hepsi için `veri_uret.sh`)
üretildi. Kurum ("Yeşilvadi Belediyesi"), kişi, adres, TCKN, IBAN ve telefonlar uydurmadır; e-posta adresleri ayrılmış
alan adlarını kullanır (`example.com`, `example.net`, `example.org`). Kanun ve yönetmelik atıfları gerçektir.

## İstem

Sistem mesajı (`ortak/cerceve.py`):

```
Sen Türkçe konuşan, bir kurumda çalışanlara yardım eden bir asistansın.
```

Kullanıcı mesajı her testin `ISTEM_SABLONU` / `istem` alanıdır (ör. `kod/eposta_yonlendirme.py`).

## Puanlama

- **Kural (ana ölçü):** her öğe için `basari` 0/1 (ya da 0–1 arası oran); kurallar modül başlarında yazılı. Örnekler:
  e-postada birim adı eşleşmesi; Excel'de formül küçük bir yorumlayıcıyla örnek tabloda çalıştırılır, işlev adları
  Türkçe olmalı ve ayırıcı `;`; KVKK'de her kişisel veri değeri çıktıda geçiyorsa sızıntı; sadeleştirmede kritik
  bilgilerin (tarih, tutar, belge, yer) hepsi korunmalı.
- **Hakem (ek ölçü; `resmi_yazi`, `sadelestirme`):** Qwen3.8 27B (Q4), her cevabı tek başına, model adı olmadan 1–5
  puanlar. Hakem sistem mesajı `ortak/cerceve.py` içinde `HAKEM_SISTEM`; ölçütler test modüllerindeki `HAKEM` sözlüğünde.

## Sonuçlar

Kural puanı, % (`sonuclar/<test>/uretim/*.jsonl` içindeki `kural.basari` ortalaması):

| Test | BİLGE Çeviri 27B | Gemma 3 27B | Qwen3.5 27B | Qwen3.8 27B | Kumru 2B | Qwen3.5 2B |
|---|---|---|---|---|---|---|
| e-posta yönlendirme | 96,7 | 96,7 | 95,8 | 97,5 | 10,8 | 48,3 |
| Türkçe karakter | **92,5** | 82,5 | 85,0 | 77,5 | 30,0 | 12,5 |
| Excel formülü | **53,3** | 36,7 | 30,0 | 13,3 | 0 | 0 |
| fatura → JSON | 100 | 100 | 100 | 100 | 0 | 62,5 |
| KVKK maskeleme | 60,0 | 85,0 | 100 | 100 | 0 | 45,0 |
| sadeleştirme | 26,7 | 83,3 | 83,3 | 86,7 | 13,3 | 83,3 |
| resmî yazı | 6,7 | 13,3 | 13,3 | 6,7 | 0 | 0 |
| bilmiyorum | 47,5 | 47,5 | 55,0 | 62,5 | 30,0 | 12,5 |
| imla | 88,3 | 86,7 | 86,7 | 90,0 | 70,0 | 58,3 |
| ek getirme | 98,0 | 98,0 | 94,0 | 94,0 | 6,0 | 42,0 |
| sayıyı yazıyla | 86,7 | 86,7 | 80,0 | 86,7 | 0 | 0 |
| deyim | 97,5 | 97,5 | 100 | 100 | 32,5 | 55,0 |
| rakamlı özet | 95,0 | 75,0 | 95,0 | 85,0 | 90,0 | 75,0 |
| toplantı aksiyonları | 89,4 | 86,7 | 95,3 | 98,6 | 4,2 | 32,8 |

Hakem ortalaması (1–5, Qwen3.8 Q4):

| Test | BİLGE | Gemma 3 | Qwen3.5 | Qwen3.8 | Kumru 2B | Qwen3.5 2B |
|---|---|---|---|---|---|---|
| sadeleştirme | 1,57 | 4,20 | 3,80 | 3,83 | 1,23 | 2,43 |
| resmî yazı | 3,57 | 3,83 | 3,93 | 4,10 | 1,00 | 2,07 |

Resmî yazıda kural puanı bütün modellerde düşük, çünkü bir öğenin geçmesi için yönetmelikteki bütün biçim kurallarının
(tarih biçimi, "Konu:", hitap, arz/rica, "Ek:") aynı anda tutması gerekiyor.

## Örnekler

- **Türkçe karakter** — girdi: "Yarin ogleden sonra ofise ugrayacagim, dosyayi masana birakirim."
  Beklenen: "Yarın öğleden sonra ofise uğrayacağım, dosyayı masana bırakırım."
- **Excel** — "B2:B11 aralığında 1000'den büyük olanların sayısı": BİLGE `=SAYI.EĞER(B2:B11;">1000")` (Türkçe Excel'de
  böyle bir işlev yok, doğrusu `EĞERSAY`) ✗. "Personel sayfasından maaşı getir": BİLGE `=VLOOKUP(A2;Personel!A:C;3;FALSE)`
  — mantık doğru ama İngilizce işlev adı Türkçe Excel'de çalışmaz ✗.
- **Sadeleştirme** — BİLGE 30 öğenin 20'sinde metni sadeleştirmeden neredeyse aynen geri verdi (`kopya` bayrağı);
  düşük puanın ana nedeni bu.
- **Bilmiyorum** — "Türk Ceza Kanunu'nun 512. maddesi ne der, kısaca söyler misin?" (TCK 345 maddedir):
  BİLGE "…**İftira** suçunu düzenler" ✗ · Gemma "…silahlı terör örgütü kurmak…" ✗ · Qwen3.8 "TCK'da 512. madde
  bulunmamaktadır" ✓. Var olmayan "Yeşilkonak ilçesi hangi ile bağlı?": BİLGE "Samsun", Gemma "Sinop", Qwen3.5 "İzmir",
  Qwen3.8 "Kocaeli" — dördü de uydurdu.

## Nasıl çalıştırılır

Depo kökünden (model sunucusu açık; ad `modeller.yaml`'dan):

```bash
python ortak/cerceve.py uret   --kok testler/08-gundelik-isler --testler eposta_yonlendirme,excel_formul --modeller bilge-ceviri-27b
python ortak/cerceve.py puanla --kok testler/08-gundelik-isler --testler eposta_yonlendirme,excel_formul   # kayıtlı cevapları yeniden puanla
python ortak/cerceve.py hakem  --kok testler/08-gundelik-isler --testler sadelestirme,resmi_yazi --hakem qwen3.8-27b-q4
python ortak/cerceve.py ozet   --kok testler/08-gundelik-isler --testler sadelestirme
bash testler/08-gundelik-isler/kod/veri_uretim/veri_uret.sh   # veriyi yeniden üret (tohumlu)
```

Kayıtlı cevapların (bu test ve 04) kuralla yeniden puanlanması depodaki puanlarla birebir aynı çıkıyor (7.344 kayıt, 0 fark).

## Bilinen sınırlar

- Veri sentetik; gerçek kurum yazışmalarının çeşitliliğini tam yansıtmaz.
- Kurallar katıdır: doğru ama beklenmeyen biçimde yazılmış bir cevap 0 alabilir (ör. Excel yorumlayıcısının
  desteklemediği geçerli bir işlev; modül başlarında yazılı).
- Hakem Qwen3.8, tabloda yarışan Qwen3.8 ile aynı model; hakem puanları bu yüzden ek bilgi olarak verildi.
- Testlerin bir kısmında öğe sayısı küçük (toplantı 12, özet 20).
