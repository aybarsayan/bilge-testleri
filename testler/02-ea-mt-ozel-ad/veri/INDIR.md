# Veri: indirme ve hazırlama

Bu test iki üçüncü taraf dosyası kullanır. Lisans koşulları nedeniyle depoya konmadı; aşağıdaki kaynaklardan
indirip bu klasöre (ya da `EAMT_VERI` ile göstereceğiniz klasöre) koyun.

| Dosya | Kaynak (Hugging Face) | Lisans |
|---|---|---|
| `sapienza_test_tr.jsonl` | `sapienzanlp/ea-mt-benchmark` — İngilizce→Türkçe (tr_TR) **test** bölümü, 4.473 satır | CC BY-SA 4.0 (veri setinin README'sinde yazılı) |
| `bilgem_1375.jsonl` | `BILGEM-AI/EA-MT-Benchmark-1375` — `tr_TR.jsonl` | Bu depoda doğrulanmadı; kaynağın koşullarına bakın |

Beklenen biçim (her satır bir JSON nesnesi):

- `sapienza_test_tr.jsonl`: `id`, `source` (İngilizce cümle), `targets` (liste; her biri `mention` = hedef özel adın
  Türkçe yazımı ve `translation` = insan çevirisi), `entity_types`.
- `bilgem_1375.jsonl`: en az `id` alanı (EA-MT kimlikleriyle aynı); yalnız alt küme üyeliği için kullanılır.

Örnek (Python, `huggingface_hub` ile; depo içindeki dosya adları sürüme göre değişebilir, indirdikten sonra yukarıdaki
adlarla kaydedin):

```python
from huggingface_hub import snapshot_download
snapshot_download("sapienzanlp/ea-mt-benchmark", repo_type="dataset", local_dir="ea-mt")
snapshot_download("BILGEM-AI/EA-MT-Benchmark-1375", repo_type="dataset", local_dir="bilgem-1375")
```

Atıf: EA-MT, SemEval 2025 Task 2 (Entity-Aware Machine Translation), Sapienza NLP. CC BY-SA 4.0 lisanslı içerikten
alıntılanan örnek cümleler (README'deki tablolar) aynı lisansla paylaşılır.

Embedding testi (11) de `sapienza_test_tr.jsonl` dosyasını kullanır.
