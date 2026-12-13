# Veri: indirme ve hazırlama

Bu testin üç veri seti de üçüncü taraftır ve depoya konmadı. Dosyaları bu klasöre (ya da `BASE_VERI` ile
göstereceğiniz klasöre) aşağıdaki adlarla koyun. Lisansları kullanmadan önce kaynağın kendi sayfasından kontrol edin.

| Dosya | Kaynak (Hugging Face) | Lisans |
|---|---|---|
| `belebele_tur.jsonl` | `facebook/belebele`, `tur_Latn` bölümü (900 soru) | CC BY-SA 4.0 (kamuya açık bilgi; doğrulanmalı) |
| `tmmlu/test_<Konu>.json`, `tmmlu/dev_<Konu>.json` | TurkishMMLU (`AYueksel/TurkishMMLU`) — 9 konu: Biology, Chemistry, Geography, History, Mathematics, Philosophy, Physics, Religion and Ethics, Turkish Language and Literature | Bu depoda doğrulanmadı |
| `atasozu_test.jsonl` | `YusufSimsek/turkce-atasozleri-coktan-secmeli-benchmark`, `extras/test.jsonl` (100 soru) | Bu depoda doğrulanmadı |

Beklenen alanlar (`kod/base_test.py`):

- Belebele: `flores_passage`, `question`, `mc_answer1`…`mc_answer4`, `correct_answer_num`.
- TurkishMMLU: her dosya bir JSON listesi; öğelerde `question`, `choices` (5 şık), `answer` (harf). Testte her konudan
  100 soru kullanıldı (toplam 900); `dev_` dosyasının ilk 5 sorusu örnek olarak istemin başına konur.
- Atasözü: `question`, `A`, `B`, `C`, `D`, `answer` (harf).

İsteğe bağlı: `mevzuat.txt` ve `genel_tr.txt` varsa bayt başına bit (bpb) de hesaplanır; yoksa atlanır. Bu iki metin
depoda yok (ayrıntı test README'sinde).
