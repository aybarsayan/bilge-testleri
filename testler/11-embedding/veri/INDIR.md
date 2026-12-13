# Veri: indirme ve hazırlama

Bu test yalnız EA-MT test setinin İngilizce→Türkçe dosyasını kullanır: `sapienza_test_tr.jsonl`
(Hugging Face: `sapienzanlp/ea-mt-benchmark`, CC BY-SA 4.0). Dosya depoda yok.

İndirme ve biçim için [../../02-ea-mt-ozel-ad/veri/INDIR.md](../../02-ea-mt-ozel-ad/veri/INDIR.md). Betik dosyayı
varsayılan olarak `testler/02-ea-mt-ozel-ad/veri/` altında arar; başka bir yerdeyse `EAMT_VERI` ile gösterin.

Kullanılan alanlar: `source` (İngilizce cümle) ve `targets[0].translation` (insan çevirisi). Aynı kaynak cümle bir
kez alınır; 4.471 çift kalır.

Taraftar yorumları, sorgular, kelime listesi ve cümle çiftleri kurgusaldır ve betiklerin içindedir.
