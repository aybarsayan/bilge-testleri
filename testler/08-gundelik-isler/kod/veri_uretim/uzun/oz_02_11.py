import json, sys

OGELER = []

# ---------------------------------------------------------------- OZ-02
OGELER.append({
    "id": "OZ-02",
    "tur": "KOBİ aylık satış raporu",
    "rapor": """YEŞİLVADİ EV TEKSTİLİ SANAYİ VE TİCARET LİMİTED ŞİRKETİ
Kasım 2026 Aylık Satış Raporu
Hazırlayan: Satış ve Pazarlama Birimi

1. Genel Görünüm

Kasım ayı, yılbaşı öncesi sipariş dönemi ve yurt dışı müşterilerimizin kış sezonu alımları nedeniyle yılın en güçlü aylarından biri olmuştur. Şirketimizin kasım ayı toplam satış cirosu 8,74 milyon TL olarak gerçekleşmiştir. Ekim ayında bu tutar 7,92 milyon TL idi. Ay boyunca toplam 41.380 adet ürün satılmış, en çok satan ürün grubu yine nevresim takımları olmuştur. Bu raporda satışların kanal ve mağaza dağılımı, kârlılık, tahsilat durumu ve aralık ayı beklentileri ele alınmaktadır. Rakamlar muhasebe sisteminden 3 Aralık itibarıyla alınmıştır; ay sonu faturalarının bir kısmı henüz kesinleşmediği için küçük düzeltmeler olabilir.

2. Satış Kanalları

Cironun 6,15 milyon TL'si yurt içi satışlardan, 2,59 milyon TL'si ise ihracattan elde edilmiştir. İhracatta en büyük pay, geçen yıl çalışmaya başladığımız iki Balkan ülkesindeki toptancılara aittir. Yurt içinde satışlar üç kanal üzerinden yürütülmektedir: bayi ağı, kendi mağazalarımız ve internet satışları. Bayi ağına bu ay 12 yeni bayi katılmış, böylece aktif bayi sayısı 164'e ulaşmıştır. İnternet satışlarının toplam ciro içindeki payı yüzde 23 olmuştur. İnternet siparişlerinde ortalama sepet tutarı 1.865 TL'dir. Kasım sonundaki indirim haftasında internet sitesine gelen günlük ziyaretçi sayısı zaman zaman normalin üç katına çıkmış, sunucu tarafında kısa süreli yavaşlamalar yaşanmıştır. Bu yavaşlamaların sepet terk oranını artırdığı tahmin edilmektedir.

3. Mağaza Performansı

Kendi mağazalarımızdan Bursa mağazası kasım ayında 1,42 milyon TL, Eskişehir mağazası ise 0,96 milyon TL satış yapmıştır. Bursa mağazasında yeni sezon pike ve battaniye ürünlerinin vitrine erken çıkarılması olumlu sonuç vermiştir. Eskişehir mağazasında ise cadde üzerindeki altyapı çalışmaları nedeniyle ayın ilk yarısında müşteri trafiği belirgin biçimde düşmüştür. Çalışmaların aralık ortasında bitmesi beklendiğinden mağaza için ek bir önlem planlanmamıştır. Mağaza çalışanlarının müşteri memnuniyeti anketlerinden aldığı ortalama puan 5 üzerinden 4,6 olmuştur.

4. Kârlılık ve Maliyetler

Kasım ayında brüt kâr marjı yüzde 31,4 olarak hesaplanmıştır. Ekim ayında marj yüzde 29,8 idi. Marjdaki iyileşmenin başlıca nedeni, pamuklu kumaş alımlarının ağustos ayında sabit fiyatla yapılmış olmasıdır. Buna karşın kargo giderleri, internet siparişlerindeki artışla birlikte aylık 214 bin TL'ye yükselmiştir. İade oranı yüzde 3,2 ile kabul edilebilir düzeyde kalmış, iadelerin yarısından fazlası beden ve renk uyumsuzluğundan kaynaklanmıştır. Ürün sayfalarındaki ölçü tablolarının yenilenmesiyle iadelerin önümüzdeki aylarda azalması beklenmektedir.

5. Tahsilat ve Stok Durumu

Kasım ayında vadesi gelen bayi alacaklarının toplamı 5,3 milyon TL'dir. Bu tutarın 4,6 milyon TL'si tahsil edilmiş, kalan kısım için ilgili bayilerle yeni ödeme planları yapılmıştır. Vadesi 90 günü aşan alacak tutarı 380 bin TL olup bu alacakların tamamı iki bayiye aittir. Söz konusu bayilere yeni mal sevkiyatı, borçlarını kapatana kadar durdurulmuştur. Stok tarafında ortalama stok devir süresi 47 gün olarak ölçülmüştür. Depoda en çok bekleyen ürünler yaz sezonundan kalan ince pikelerdir; bu ürünler için aralık ayında bayilere özel bir indirim kampanyası düşünülmektedir.

6. Müşteri ve Ürün Değerlendirmesi

Bu ay bayilerden ve internet müşterilerinden gelen geri bildirimler, ürün geliştirme ekibiyle birlikte ayrıntılı olarak incelenmiştir. Bayiler, özellikle çift kişilik nevresim takımlarında desen çeşitliliğinin artırılmasını, düz renkli ürünlerde ise stokların daha uzun süre tutulmasını talep etmektedir. İnternet müşterilerinin yorumlarında kumaş kalitesi olumlu bulunmakla birlikte, ürün fotoğraflarındaki renklerin gerçek ürünle tam örtüşmediği yönünde eleştiriler dikkat çekmektedir. Bu nedenle fotoğraf çekimlerinin gün ışığına yakın ortamda yeniden yapılmasına karar verilmiştir.

Yeni ürün grubu olarak denenen bambu karışımlı havlular, sınırlı sayıda bayide satışa sunulmuş ve beklenenden daha fazla ilgi görmüştür. Ürünün yaygınlaştırılmasından önce yıkama sonrası çekme testlerinin tamamlanması gerekmektedir. Bunun yanında, otel ve pansiyon gibi kurumsal müşterilere yönelik toplu satış kataloğunun hazırlanması sürmektedir. Kurumsal satışların özellikle sezon öncesi aylarda ciroyu dengeleyeceği düşünülmektedir.

Satış ekibinin saha ziyaretlerinde, rakip firmaların bayilere daha uzun vade sunduğu bilgisi edinilmiştir. Vade sürelerinin uzatılması tahsilat riskini artıracağından, bunun yerine düzenli ödeme yapan bayilere ek iskonto verilmesi seçeneği değerlendirilmektedir. Konu, finans birimiyle birlikte hazırlanacak bir öneriyle yönetime sunulacaktır.

7. Sorunlar

Ay içinde iplik tedarikçisindeki bir arıza nedeniyle havlu üretim hattı 4 gün durmuş, bazı bayi siparişleri bir hafta gecikmeyle gönderilmiştir. Ayrıca internet satışlarında anlaşmalı kargo firmasının teslim sürelerinin uzaması müşteri şikâyetlerine yol açmıştır. Bu konuda ikinci bir kargo firmasıyla görüşmeler başlatılmış, fiyat teklifleri karşılaştırılmaktadır.

8. Aralık Hedefleri

Aralık ayı için satış hedefi 9,5 milyon TL olarak belirlenmiştir. Yılbaşı kampanyasının 15.12.2026 tarihinde başlaması, internet sitesindeki altyapı iyileştirmesinin ise kampanyadan önce tamamlanması planlanmaktadır. İhracatta, yeni görüşülen bir Orta Avrupa toptancısından ilk deneme siparişinin aralık ayında gelmesi beklenmektedir. Ayrıca yıl sonu stok sayımı için depo çalışmalarının ayın son haftasında iki gün durdurulması öngörülmektedir.

Genel olarak kasım ayı, hem ciro hem de kârlılık açısından şirketimiz için olumlu bir ay olmuştur. Bununla birlikte internet satışlarındaki hızlı büyümenin kargo giderleri ve müşteri şikâyetleri üzerinde yarattığı baskı yakından izlenmelidir. Satış ve Pazarlama Birimi, aralık ayı sonunda yılın tamamını kapsayan ayrıntılı bir değerlendirme raporu hazırlayarak yönetime sunacak, gelecek yılın bütçe ve satış hedeflerine ilişkin önerilerini de bu raporda paylaşacaktır. Bayi toplantısının ocak ayının ilk yarısında yapılması planlanmakta olup toplantı gündemine vade koşulları, yeni ürün grupları ve ortak reklam çalışmaları alınacaktır.
""",
    "ana_bulgular": [
        {"sayi": "8,74 milyon", "kelime": ["ciro", "satış"]},
        {"sayi": "41.380", "kelime": ["adet", "ürün"]},
        {"sayi": "31,4", "kelime": ["marj", "kâr", "kar"]},
        {"sayi": "2,59 milyon", "kelime": ["ihracat", "yurt dışı"]},
        {"sayi": "4,6 milyon", "kelime": ["tahsil"]},
    ],
    "altin_ozet": (
        "Yeşilvadi Ev Tekstili'nin kasım cirosu 8,74 milyon TL oldu; ekimde 7,92 milyon TL idi. "
        "Ay boyunca 41.380 adet ürün satıldı. Satışların 6,15 milyon TL'si yurt içinden, 2,59 milyon TL'si "
        "ihracattan geldi; internetin ciro payı %23. Brüt kâr marjı %29,8'den %31,4'e yükseldi, ancak kargo "
        "giderleri 214 bin TL'ye çıktı. Vadesi gelen 5,3 milyon TL bayi alacağının 4,6 milyon TL'si tahsil "
        "edildi; 90 günü aşan alacak 380 bin TL ve iki bayiye ait. Havlu hattı tedarikçi arızası yüzünden "
        "4 gün durdu. Aralık satış hedefi 9,5 milyon TL; yılbaşı kampanyası 15.12.2026'da başlıyor."),
})

# ---------------------------------------------------------------- OZ-03
OGELER.append({
    "id": "OZ-03",
    "tur": "ortaokul dönem sonu başarı raporu",
    "rapor": """ÇAMLITEPE ORTAOKULU MÜDÜRLÜĞÜ
2025–2026 Eğitim Öğretim Yılı İkinci Dönem Sonu Başarı Değerlendirme Raporu
Hazırlayan: Okul Rehberlik ve Ölçme Değerlendirme Komisyonu

1. Giriş

Bu rapor, okulumuzun ikinci dönem sonu akademik başarı durumunu, devamsızlık verilerini, destekleme ve yetiştirme kurslarının sonuçlarını ve gelecek eğitim öğretim yılı için alınması önerilen önlemleri öğretmenler kurulunun bilgisine sunmak amacıyla hazırlanmıştır. Veriler, e-Okul sisteminden dönem kapanışından sonra alınmış ve sınıf rehber öğretmenlerinin değerlendirmeleriyle birleştirilmiştir.

2. Öğrenci Mevcudu

Dönem sonu itibarıyla okulumuzda toplam 486 öğrenci öğrenim görmektedir. Öğrencilerin 128'i beşinci sınıf, 119'u altıncı sınıf düzeyindedir. Yedinci sınıflarda 124, sekizinci sınıflarda ise 115 öğrenci bulunmaktadır. Dönem içinde başka okullara 9 öğrenci nakil giderken okulumuza 7 öğrenci nakil gelmiştir. Sınıf mevcutlarının bazı şubelerde 32 öğrenciye ulaşması, özellikle uygulamalı derslerde öğretmenlerimizi zorlamaktadır.

3. Genel Akademik Başarı

Okulumuzun ikinci dönem genel not ortalaması 74,6 olarak hesaplanmıştır. Birinci dönem sonunda bu ortalama 72,9 idi. Dönem sonunda 97 öğrenci takdir belgesi, 112 öğrenci ise teşekkür belgesi almaya hak kazanmıştır. Belge alan öğrencilerin oranının en yüksek olduğu düzey altıncı sınıflardır. Buna karşın birden fazla dersten başarısız olan ve sınıf tekrarı riski taşıyan 9 öğrencinin velileriyle bireysel görüşmeler yapılmış, bu öğrencilere yaz dönemi için çalışma planı verilmiştir.

Ders bazında bakıldığında en yüksek ortalama 78,3 ile Türkçe dersinde görülmüştür. İngilizce dersinde ortalama 73,2, Fen Bilimleri dersinde 70,5 olmuştur. Matematik dersi ise 61,8 ortalamayla yine en düşük başarının görüldüğü ders olmuştur. Matematikte özellikle kesirler, oran orantı ve cebirsel ifadeler konularında eksiklikler dikkat çekmektedir. Matematik zümresi, bu konular için gelecek yıl dönem başında tekrar haftası yapılmasını önermiştir.

4. Sekizinci Sınıflar ve Merkezi Sınav Hazırlığı

Sekizinci sınıf öğrencilerimiz dönem boyunca ilçe milli eğitim müdürlüğünün düzenlediği ortak deneme sınavlarına katılmıştır. Son deneme sınavında okulumuzun ortalama neti 52,7 olurken ilçe ortalaması 48,1 olarak açıklanmıştır. Deneme sonuçları her öğrenci için ayrı ayrı incelenmiş, rehberlik servisi tarafından öğrencilere bireysel geri bildirim verilmiştir. Sınav kaygısı yaşayan öğrencilerle küçük grup çalışmaları yürütülmüş, velilere yönelik iki bilgilendirme semineri düzenlenmiştir.

5. Devamsızlık

Dönem boyunca öğrenci başına ortalama özürsüz devamsızlık 3,4 gün olmuştur. Özürsüz devamsızlığı 20 günü aşan 14 öğrenci tespit edilmiş, bu öğrencilerin aileleriyle rehberlik servisi aracılığıyla görüşülmüştür. Devamsızlığın yoğunlaştığı dönemler, mevsimsel grip salgınının görüldüğü şubat ayı ile dönem sonuna yakın haziran haftalarıdır. Devamsızlığı yüksek öğrencilerin önemli bir kısmının ailesinin mevsimlik tarım işlerinde çalıştığı bilinmektedir.

6. Destekleme Kursları ve Sosyal Etkinlikler

Dönem boyunca hafta sonu ve okul sonrası düzenlenen destekleme ve yetiştirme kurslarına 186 öğrenci katılmıştır. Kurslara düzenli katılan öğrencilerin matematik notlarında belirgin bir iyileşme gözlenmiştir. Okuma alışkanlığını geliştirmeye yönelik projede öğrencilerimiz dönem boyunca ortalama 11 kitap okumuştur. Dönem sonunda yapılan veli toplantılarına katılım oranı yüzde 64 olarak gerçekleşmiştir; katılımın en düşük olduğu düzey sekizinci sınıflardır.

7. Rehberlik Çalışmaları ve Okul İklimi

Rehberlik servisimiz dönem boyunca sınıf rehberlik etkinliklerini planlandığı şekilde yürütmüştür. Beşinci sınıflarda okula uyum, altıncı ve yedinci sınıflarda verimli ders çalışma ve zaman yönetimi, sekizinci sınıflarda ise meslek tanıtımı ve lise türleri konularında çalışmalar yapılmıştır. Bireysel görüşme talep eden öğrencilerin sayısında önceki döneme göre artış gözlenmiş; bu artışın, öğrencilerin servise duyduğu güvenin yükselmesinden kaynaklandığı değerlendirilmektedir.

Okul iklimine ilişkin olarak öğrencilere ve velilere uygulanan anketlerde, öğretmenlerle iletişim ve okulun güvenliği konularında olumlu görüşler ağırlıktadır. Buna karşın teneffüslerde bahçenin kalabalık olması, kantin fiyatları ve tuvaletlerin temizliği konularında şikâyetler bulunmaktadır. Okul aile birliğiyle yapılan görüşmede, teneffüs saatlerinin sınıf düzeylerine göre kademelendirilmesi ve temizlik personelinin çalışma saatlerinin yeniden düzenlenmesi kararlaştırılmıştır.

Akran zorbalığına yönelik farkındalık çalışmaları kapsamında tüm şubelerde sınıf içi etkinlikler yapılmış, öğrencilerin yaşadıkları sorunları çekinmeden bildirebilmeleri için rehberlik servisinin önüne bir öneri kutusu konmuştur. Bildirilen olaylar okul yönetimi ve rehberlik servisi tarafından gizlilik içinde ele alınmış, gerekli durumlarda velilerle görüşülmüştür. Sosyal kulüp çalışmaları kapsamında ise münazara, satranç ve çevre kulüpleri öğrencilerden yoğun ilgi görmüştür.

8. Sorunlar ve Öneriler

Okulumuzda fen laboratuvarının malzeme eksikliği sürmekte, bu durum deney temelli öğrenmeyi sınırlamaktadır. Kalabalık şubelerin bölünmesi için ek derslik ihtiyacı bulunmaktadır. Komisyonumuz, matematik dersinde gelecek yıl ek destek saatleri planlanmasını, devamsızlık takibinin haftalık olarak yapılmasını ve veli toplantılarının çalışan veliler için akşam saatlerinde de düzenlenmesini önermektedir.

Sonuç olarak okulumuz, genel not ortalaması ve merkezi sınav hazırlığı açısından olumlu bir dönem geçirmiştir. Ancak matematik dersindeki düşük başarı, devamsızlık sorunu ve kalabalık şubeler gelecek yılın öncelikli çalışma alanları olarak öne çıkmaktadır. Komisyonumuz, bu rapordaki önerilerin eylül ayındaki ilk öğretmenler kurulunda görüşülmesini ve her zümrenin kendi dersine ilişkin somut bir iyileştirme planı hazırlamasını talep etmektedir. Ayrıca yaz tatili süresince rehberlik servisinin risk altındaki öğrencilerle telefon aracılığıyla iletişimi sürdürmesi ve yeni öğretim yılı başında bu öğrencilerin durumunun yeniden değerlendirilmesi önerilmektedir.
""",
    "ana_bulgular": [
        {"sayi": "486", "kelime": ["öğrenci", "mevcu"]},
        {"sayi": "74,6", "kelime": ["ortalama", "not"]},
        {"sayi": "97", "kelime": ["takdir"]},
        {"sayi": "61,8", "kelime": ["matematik"]},
        {"sayi": "52,7", "kelime": ["net", "deneme"]},
    ],
    "altin_ozet": (
        "Çamlıtepe Ortaokulunda ikinci dönem sonunda 486 öğrenci bulunuyor. Okulun genel not ortalaması "
        "72,9'dan 74,6'ya yükseldi. 97 öğrenci takdir, 112 öğrenci teşekkür belgesi aldı; sınıf tekrarı "
        "riski taşıyan 9 öğrencinin velileriyle görüşüldü. En yüksek ortalama 78,3 ile Türkçede, en düşük "
        "61,8 ile matematikte; kesirler ve cebir konuları zayıf. Sekizinci sınıflar son denemede 52,7 net "
        "ortalamayla ilçe ortalaması olan 48,1'in üzerinde kaldı. Özürsüz devamsızlığı 20 günü aşan 14 öğrenci "
        "var. Destekleme kurslarına 186 öğrenci katıldı, veli toplantısı katılımı %64'te kaldı. Öneriler: "
        "matematiğe ek destek saati, haftalık devamsızlık takibi ve akşam veli toplantıları."),
})

# ---------------------------------------------------------------- OZ-04
OGELER.append({
    "id": "OZ-04",
    "tur": "devlet hastanesi hizmet istatistikleri",
    "rapor": """KARAÇAM DEVLET HASTANESİ
2026 Yılı Üçüncü Çeyrek Hizmet İstatistikleri Raporu (Temmuz–Eylül)
Hazırlayan: Kalite ve Hasta Hizmetleri Birimi

1. Genel Bilgiler

Hastanemiz 310 yatak kapasitesi ve 142 hekimle hizmet vermektedir. Bu rapor, üçüncü çeyrekte poliklinik, acil servis, yataklı servisler, ameliyathane, doğumhane ve tanı birimlerinde verilen hizmetlerin sayısal dökümünü sunmaktadır. Veriler hastane bilgi yönetim sisteminden alınmış, birim sorumluları tarafından kontrol edilmiştir. Karşılaştırmalar, aksi belirtilmedikçe geçen yılın aynı dönemiyle yapılmıştır.

2. Poliklinik Hizmetleri

Çeyrek boyunca polikliniklerde toplam 184.620 muayene yapılmıştır. Geçen yılın aynı döneminde muayene sayısı 171.300 idi. Muayene yükünün en fazla olduğu branşlar dahiliye, kadın hastalıkları ve doğum, çocuk sağlığı ve ortopedidir. Merkezi randevu sisteminde hastaların randevu için ortalama bekleme süresi 6,4 gün olmuştur. Bekleme süresinin en uzun olduğu branşlar göz hastalıkları ve fizik tedavidir. Akşam polikliniği uygulaması yaz döneminde de sürdürülmüş, özellikle çalışan hastalar tarafından yoğun ilgi görmüştür.

3. Acil Servis

Acil servise çeyrek boyunca 62.415 başvuru yapılmıştır. Başvuruların yüzde 78'i, aslında aile hekimliği veya poliklinikte karşılanabilecek nitelikteki yeşil alan başvurularıdır. Bu durum, gerçek acil hastalara ayrılan zamanı ve kaynakları olumsuz etkilemektedir. Yaz aylarında bölgeye gelen turistlerin de acil servis yükünü artırdığı gözlenmiştir. Acil serviste triyaj sonrası ortalama muayene bekleme süresinin kısaltılması için temmuz ayından itibaren yoğun saatlerde ek bir hekim görevlendirilmiştir.

4. Yataklı Servisler

Çeyrek boyunca servislere 9.842 hasta yatırılmıştır. Yatak doluluk oranı yüzde 83,5, ortalama yatış süresi ise 3,9 gün olarak gerçekleşmiştir. Doluluk oranının en yüksek olduğu servisler dahiliye ve genel cerrahi servisleridir. Yoğun bakım ünitelerinde dönem boyunca zaman zaman boş yatak bulunamamış, bazı hastalar il merkezindeki eğitim ve araştırma hastanesine sevk edilmiştir.

5. Ameliyathane ve Doğumhane

Ameliyathanede çeyrek boyunca toplam 4.317 ameliyat yapılmıştır. Bu ameliyatların 1.286'sı büyük ve özel grup ameliyatlardır. Ameliyat bekleme listesinin kısaltılması için hafta sonu ameliyat listeleri oluşturulmuştur. Doğumhanede çeyrek boyunca 1.148 doğum gerçekleşmiş, sezaryen oranı yüzde 41,2 olmuştur. Sezaryen oranını düşürmek amacıyla gebe okulu eğitimleri artırılmış ve normal doğum konusunda bilgilendirme çalışmaları yapılmıştır.

6. Tanı Hizmetleri ve Diyaliz

Laboratuvarda çeyrek boyunca 1,26 milyon tetkik çalışılmıştır. Görüntüleme biriminde 7.930 MR ve 11.480 bilgisayarlı tomografi çekimi yapılmıştır. MR randevularında bekleme süresi, cihazın ağustos ayında bir hafta arızalı kalması nedeniyle uzamıştır. Diyaliz ünitesinde ise toplam 5.664 seans uygulanmıştır.

7. Hasta Memnuniyeti

Çeyrek boyunca hastanede yatarak ve ayakta tedavi gören hastalarla yapılan memnuniyet anketlerinde genel memnuniyet oranı yüzde 87 olarak ölçülmüştür. En çok olumlu geri bildirim alan konular hemşirelik hizmetleri ve temizlik olurken, en sık şikâyet edilen konular otopark yetersizliği, randevu bekleme süreleri ve acil servisteki kalabalıktır.

8. Hasta Güvenliği ve Eğitim Faaliyetleri

Çeyrek boyunca hasta güvenliğine ilişkin bildirim sistemi aktif olarak kullanılmıştır. Bildirimlerin önemli bir kısmı düşme riski, ilaç uygulama hataları ve hasta kimlik doğrulama süreçleriyle ilgilidir. Her bildirim kalite birimi tarafından incelenmiş, gerekli görülen durumlarda ilgili servislerle düzeltici faaliyet planı hazırlanmıştır. Düşme riskinin yüksek olduğu servislerde yatak kenarlıklarının kontrolü sıklaştırılmış ve hasta yakınlarına yönelik bilgilendirme broşürleri dağıtılmıştır.

Enfeksiyon kontrol komitesi, yoğun bakım ünitelerinde el hijyeni uyumunu düzenli olarak gözlemlemiş ve sonuçları birim sorumlularıyla paylaşmıştır. El hijyeni uyumunun gece vardiyalarında düştüğü tespit edildiğinden, gece çalışan personele yönelik kısa hatırlatma eğitimleri düzenlenmiştir. Ameliyathane ve sterilizasyon ünitesinde ise cihaz izlenebilirliğini sağlayan barkod sisteminin kullanımı yaygınlaştırılmıştır.

Personel eğitimleri kapsamında temel yaşam desteği, iletişim becerileri, şiddetle başa çıkma ve afet ve acil durum yönetimi konularında eğitimler verilmiştir. Sağlık çalışanlarına yönelik şiddet bildirimlerinin acil serviste yoğunlaştığı görülmüş, bu nedenle acil servis girişinde güvenlik görevlisi sayısı artırılmıştır. Ayrıca hasta ve yakınlarının bekleme sürelerine ilişkin bilgilendirilmesi için acil servis bekleme salonuna bilgi ekranı yerleştirilmiştir.

9. Sorunlar ve Öneriler

Acil servisteki yeşil alan yükünün azaltılması için aile hekimleriyle iş birliği yapılması ve halkı bilgilendirme çalışmalarının artırılması önerilmektedir. Yoğun bakım yatak sayısının artırılması ve ikinci bir MR cihazının temin edilmesi için İl Sağlık Müdürlüğüne talep yazısı gönderilmiştir. Ayrıca otopark sorununun çözümü için hastane bahçesinde ek park alanı düzenlenmesi planlanmaktadır.

Genel olarak üçüncü çeyrekte hastanemizin hizmet hacmi geçen yılın aynı dönemine göre artmış, buna karşın fiziki kapasite ve personel sayısında aynı oranda bir artış sağlanamamıştır. Bu durum, özellikle acil servis ve yoğun bakım ünitelerinde çalışanların iş yükünü belirgin biçimde artırmaktadır. Kalite ve Hasta Hizmetleri Birimi, dördüncü çeyrekte kış aylarıyla birlikte solunum yolu enfeksiyonlarına bağlı başvuruların artacağını öngörmekte ve bu dönem için acil servis ile çocuk polikliniklerinde ek planlama yapılmasını önermektedir.
""",
    "ana_bulgular": [
        {"sayi": "184.620", "kelime": ["muayene", "poliklinik"]},
        {"sayi": "62.415", "kelime": ["acil"]},
        {"sayi": "83,5", "kelime": ["doluluk", "dolu"]},
        {"sayi": "4.317", "kelime": ["ameliyat"]},
        {"sayi": "87", "kelime": ["memnun"]},
    ],
    "altin_ozet": (
        "Karaçam Devlet Hastanesinde üçüncü çeyrekte 184.620 poliklinik muayenesi yapıldı; geçen yılın aynı "
        "döneminde bu sayı 171.300'dü. Acil servise 62.415 başvuru geldi ve bunların %78'i yeşil alan "
        "başvurusuydu. Servislere 9.842 hasta yatırıldı; yatak doluluk oranı %83,5, ortalama yatış süresi "
        "3,9 gün oldu. Toplam 4.317 ameliyatın 1.286'sı büyük ve özel grup ameliyattı. 1.148 doğumda sezaryen "
        "oranı %41,2. Randevu bekleme süresi ortalama 6,4 gün. Hasta memnuniyeti %87; başlıca şikâyetler "
        "otopark, randevu süreleri ve acil kalabalığı. Yoğun bakım yatakları ve ikinci bir MR cihazı için "
        "İl Sağlık Müdürlüğüne talep iletildi."),
})

# ---------------------------------------------------------------- OZ-05
OGELER.append({
    "id": "OZ-05",
    "tur": "belediye su ve kanalizasyon idaresi çeyrek raporu",
    "rapor": """KIZILYAMAÇ BELEDİYESİ SU VE KANALİZASYON İDARESİ GENEL MÜDÜRLÜĞÜ
2026 Yılı Üçüncü Çeyrek Faaliyet Raporu (1 Temmuz – 30 Eylül 2026)

1. Genel Değerlendirme

Üçüncü çeyrek, yüksek sıcaklıklar ve azalan yağışlar nedeniyle su talebinin en yüksek olduğu dönem olmuştur. İdaremiz bu dönemde bir yandan artan talebi karşılamaya, bir yandan da kayıp kaçak oranını düşürmeye yönelik çalışmalarını sürdürmüştür. Bu raporda su temini, şebeke ve arıza hizmetleri, atık su arıtma, abone ve tahsilat işlemleri ile içme suyu kalitesine ilişkin veriler sunulmaktadır.

2. Su Temini ve Kayıp Kaçak

Çeyrek boyunca şebekeye toplam 14,8 milyon metreküp su verilmiştir. Bu miktarın 9,9 milyon metreküpü abonelere faturalandırılmıştır. Böylece çeyrek için hesaplanan kayıp kaçak oranı yüzde 33,1 olmuştur. Geçen yılın aynı döneminde bu oran yüzde 36,4 idi. Kayıp oranındaki düşüşte, eski döküm boruların değiştirilmesi ve basınç yönetimi bölgelerinin yaygınlaştırılması etkili olmuştur. Kaçak su kullanımına yönelik denetimler de sürdürülmüş, tespit edilen kaçak bağlantılar için yasal işlem başlatılmıştır.

Kentin ana içme suyu kaynağı olan barajda doluluk oranı 30 Eylül itibarıyla yüzde 41'e gerilemiştir. Geçen yıl aynı tarihte doluluk yüzde 52 düzeyindeydi. Kuraklık riskine karşı yedek kuyuların bakımı tamamlanmış, vatandaşlara yönelik su tasarrufu kampanyası başlatılmıştır.

3. Şebeke Yatırımları ve Arızalar

Çeyrek boyunca 38,5 kilometre içme suyu hattı ile 21,2 kilometre kanalizasyon hattı yenilenmiştir. Yenileme çalışmaları ağırlıklı olarak eski yerleşim alanlarında, arıza sıklığının en yüksek olduğu mahallelerde yoğunlaşmıştır. Dönem içinde 1.947 şebeke arızasına müdahale edilmiş, arızalara ortalama müdahale süresi 3,6 saat olmuştur. Çeyrek boyunca 46 planlı ve 129 plansız su kesintisi yaşanmıştır. Plansız kesintilerin önemli bir bölümü, yüksek basınç nedeniyle patlayan eski ana hatlardan kaynaklanmıştır.

4. Atık Su Arıtma

İdaremize bağlı iki atık su arıtma tesisinde çeyrek boyunca toplam 11,3 milyon metreküp atık su arıtılmıştır. Tesislerin çıkış suyu analizleri, deşarj standartlarına uygun bulunmuştur. Merkez tesisin kapasite artırım projesi için ihale hazırlıkları sürmektedir. Yaz aylarında sahil bölgesindeki pompa istasyonlarında görülen taşkınlar nedeniyle iki istasyona yedek pompa eklenmiştir.

5. Abone İşlemleri ve Tahsilat

Dönem sonu itibarıyla toplam abone sayısı 212.540'a ulaşmıştır. Çeyrek boyunca 3.215 yeni abonelik açılmıştır. Yeni aboneliklerin büyük bölümü, kentin kuzeyindeki yeni konut alanlarından gelmektedir. Çeyrek boyunca abonelere 412,6 milyon TL tahakkuk ettirilmiş, bunun 368,9 milyon TL'si tahsil edilmiştir. Tahsilat oranı yüzde 89,4 olarak gerçekleşmiştir. Uzun süredir borcunu ödemeyen abonelere yapılandırma imkânı sunulmuş, internet ve mobil uygulama üzerinden ödeme oranı artmaya devam etmiştir.

6. Su Kalitesi

İçme suyu kalitesini izlemek amacıyla şebekenin farklı noktalarından çeyrek boyunca 4.860 numune alınmış ve idare laboratuvarında analiz edilmiştir. Numunelerin yüzde 99,2'si mevzuattaki sınır değerlere uygun bulunmuştur. Uygunsuz çıkan numunelerin alındığı noktalarda hat yıkaması ve klor dozajı ayarlaması yapılmış, tekrar alınan numunelerde sorun görülmemiştir.

7. Vatandaş İlişkileri ve Dijital Hizmetler

İdaremizin çağrı merkezine dönem boyunca en çok su kesintileri, yüksek fatura itirazları ve kanalizasyon tıkanıklıklarıyla ilgili başvurular ulaşmıştır. Yaz aylarında plansız kesintilerin artması, çağrı merkezindeki bekleme sürelerini uzatmış; bu nedenle yoğun saatlerde ek temsilci görevlendirilmiştir. Kesinti bilgilerinin önceden duyurulması amacıyla abonelere kısa mesaj gönderimi yaygınlaştırılmış, kesinti haritası idare internet sitesinde güncel olarak yayımlanmaya başlanmıştır.

Mobil uygulama üzerinden arıza bildirimi, fatura görüntüleme ve sayaç okuma değeri gönderme işlemleri yapılabilmektedir. Uygulamanın kullanımı özellikle genç abonelerde hızla artmaktadır. Yaşlı abonelerin dijital hizmetlerden yararlanabilmesi için mahalle muhtarlıklarıyla iş birliği yapılarak tanıtım toplantıları düzenlenmiştir. Fatura itirazlarının bir bölümünün sayaç arızalarından kaynaklandığı görülmüş, eski mekanik sayaçların değiştirilmesi programı hızlandırılmıştır.

Okullarda su tasarrufu bilincini artırmaya yönelik eğitim programı yaz tatili nedeniyle ara verdikten sonra eylül ayında yeniden başlatılmıştır. Programda öğrencilere suyun kaynağından musluğa ulaşana kadar geçtiği aşamalar anlatılmakta, arıtma tesisine teknik gezi düzenlenmektedir. Bunun yanında büyük tüketicilerle yapılan görüşmelerde, sanayi tesislerinin proseste kullandıkları suyu geri kazanmalarına yönelik teşvikler konusunda bilgilendirme yapılmıştır.

8. Sorunlar ve Öneriler

Baraj doluluk oranındaki düşüş, önümüzdeki aylarda kesinti riskini artırmaktadır. Bu nedenle yedek kaynakların devreye alınması için hazırlık yapılması, büyük tüketicilerle tasarruf protokolleri imzalanması önerilmektedir. Kayıp kaçak oranının daha da düşürülmesi için akıllı sayaç uygulamasının yaygınlaştırılması ve eski hatların yenilenmesine ayrılan bütçenin artırılması gerekmektedir.

Sonuç olarak üçüncü çeyrekte kayıp kaçak oranında ve tahsilatta olumlu gelişmeler sağlanmış, şebeke yenileme çalışmaları planlandığı şekilde sürdürülmüştür. Buna karşın kuraklık, idaremizin önümüzdeki dönemde karşılaşacağı en önemli risk olarak öne çıkmaktadır. Genel Müdürlük, dördüncü çeyrekte baraj seviyelerini haftalık olarak izleyecek ve gerekli görülmesi hâlinde belediye meclisine kademeli tasarruf tedbirleri içeren bir eylem planı sunacaktır.
""",
    "ana_bulgular": [
        {"sayi": "14,8 milyon", "kelime": ["şebeke", "verilen", "verildi"]},
        {"sayi": "33,1", "kelime": ["kayıp", "kaçak"]},
        {"sayi": "38,5", "kelime": ["içme suyu hat", "hat", "boru"]},
        {"sayi": "368,9 milyon", "kelime": ["tahsil"]},
        {"sayi": "41", "kelime": ["baraj", "doluluk"]},
    ],
    "altin_ozet": (
        "Kızılyamaç Su ve Kanalizasyon İdaresi üçüncü çeyrekte şebekeye 14,8 milyon metreküp su verdi, "
        "9,9 milyon metreküpü faturalandı. Kayıp kaçak oranı geçen yılki %36,4'ten %33,1'e indi. "
        "Baraj doluluğu 30 Eylül itibarıyla %41'e geriledi; geçen yıl %52'ydi, bu yüzden kesinti riski artıyor. "
        "Çeyrekte 38,5 kilometre içme suyu hattı ve 21,2 kilometre kanalizasyon hattı yenilendi; 1.947 arızaya "
        "ortalama 3,6 saatte müdahale edildi. Abone sayısı 212.540'a ulaştı. Tahakkuk eden 412,6 milyon TL'nin "
        "368,9 milyon TL'si tahsil edildi, tahsilat oranı %89,4. Numunelerin %99,2'si standartlara uygun. "
        "Öneri: yedek kaynak hazırlığı, akıllı sayaç ve hat yenileme bütçesinin artırılması."),
})

# ---------------------------------------------------------------- OZ-06
OGELER.append({
    "id": "OZ-06",
    "tur": "il halk kütüphanesi yıllık faaliyet raporu",
    "rapor": """YAZIKENT İL HALK KÜTÜPHANESİ MÜDÜRLÜĞÜ
2025 Yılı Faaliyet Raporu

1. Sunuş

Kütüphanemiz 2025 yılında merkez binası, gençlik şubesi ve gezici kütüphane hizmetiyle il genelinde okurlara ulaşmayı sürdürmüştür. Yıl içinde çalışma salonlarının yenilenmesi, dijital hizmetlerin genişletilmesi ve çocuklara yönelik etkinliklerin artırılması öncelikli hedeflerimiz olmuştur. Bu raporda üyelik, ziyaret, ödünç verme, koleksiyon, etkinlik ve bütçe verileri ile önümüzdeki yıl için planlanan çalışmalar sunulmaktadır.

2. Üyelik ve Ziyaretçi Sayıları

Yıl sonu itibarıyla kütüphanemizin kayıtlı üye sayısı 38.760'a ulaşmıştır. Yıl içinde 6.214 yeni üye kaydı yapılmıştır. Yeni üyelerin önemli bir bölümünü üniversite öğrencileri ve ilkokul çağındaki çocuklar oluşturmaktadır. Kütüphanemizi yıl boyunca 412.300 kişi ziyaret etmiştir. 2024 yılında ziyaretçi sayısı 365.800 idi. Ziyaretçilerin yüzde 28'i çocuk bölümünü kullanmıştır. Kütüphanemiz hafta içi ve hafta sonu dahil olmak üzere haftada 84 saat açık kalmaktadır.

Çalışma salonları, özellikle merkezi sınav dönemlerinde yoğun talep görmüştür. Bu dönemlerde salonların doluluk oranı yüzde 96'ya kadar çıkmış, sabah saatlerinde kapıda sıra oluşmuştur. Talebi karşılamak amacıyla sınav dönemlerinde salonların açık kalma süresi uzatılmıştır.

3. Ödünç Verme Hizmetleri

Yıl boyunca merkez kütüphanede 118.620 materyal ödünç verilmiştir. Gençlik şubesinde ise ödünç verilen materyal sayısı 39.320 olmuştur. En çok ödünç alınan türler roman, çocuk kitapları ve kişisel gelişim kitaplarıdır. Dijital kütüphane platformu üzerinden ise 21.450 e-kitap ödünç işlemi gerçekleştirilmiştir. E-kitap kullanımının özellikle kış aylarında belirgin biçimde arttığı görülmüştür. Ödünç süresi dolduğu hâlde iade edilmeyen materyaller için üyelere kısa mesajla hatırlatma yapılmaya başlanmıştır.

4. Koleksiyon Geliştirme

Yıl sonu itibarıyla koleksiyonumuzda 214.500 kitap bulunmaktadır. Yıl içinde koleksiyona 9.870 yeni kitap eklenmiştir. Eklenen kitapların 3.140'ı bağış yoluyla sağlanmış, geri kalanı satın alınmıştır. Bağışlanan kitaplar, koleksiyon politikası çerçevesinde incelenmiş; yıpranmış ve güncelliğini yitirmiş olanlar köy okullarına gönderilmiştir. Yerel tarih ve kültür koleksiyonunun dijitalleştirilmesi çalışmaları ise yıl boyunca sürmüştür.

5. Etkinlikler ve Gezici Kütüphane

Yıl boyunca kütüphanemizde 386 etkinlik düzenlenmiş, bu etkinliklere toplam 17.920 kişi katılmıştır. Etkinlikler arasında yazar söyleşileri, çocuklar için masal saatleri, yaz okuma şenliği, satranç turnuvaları ve yetişkinlere yönelik dijital okuryazarlık kursları yer almaktadır. Gezici kütüphane aracımız yıl boyunca 64 köye düzenli olarak gitmiş, okulu bulunmayan köylerde çocuklara okuma etkinlikleri yapılmıştır.

6. Bütçe

Kütüphanemizin 2025 yılı toplam bütçesi 4,85 milyon TL'dir. Bu tutarın 1,72 milyon TL'si kitap ve süreli yayın alımına ayrılmıştır. Bütçenin geri kalanı bina bakımı, enerji giderleri, etkinlik giderleri ve gezici kütüphane aracının işletme masraflarında kullanılmıştır. Çalışma salonlarının yenilenmesi ise il özel bütçesinden ayrıca karşılanmıştır.

7. İş Birlikleri ve Okur Memnuniyeti

Kütüphanemiz yıl boyunca il milli eğitim müdürlüğü, üniversite, belediyeler ve sivil toplum kuruluşlarıyla çeşitli iş birlikleri yürütmüştür. Okullarla yapılan protokol çerçevesinde sınıflar öğretmenleri eşliğinde kütüphaneye getirilmiş, öğrencilere kütüphane kullanımı ve katalog tarama konularında uygulamalı eğitim verilmiştir. Üniversitenin edebiyat ve tarih bölümleriyle birlikte yerel yazarların eserlerinin tanıtıldığı söyleşi dizisi düzenlenmiştir.

Engelli okurlara yönelik hizmetler kapsamında görme engelli vatandaşlar için sesli kitap ve kabartma yazılı kitap bölümü genişletilmiş, bu bölüme sesli okuma cihazı yerleştirilmiştir. Gönüllü okurların seslendirdiği kitaplar dijital ortamda erişime açılmıştır. Ayrıca kütüphane girişine tekerlekli sandalye rampası yapılmış ve asansörün bakım sorunları giderilmiştir.

Yıl sonunda yapılan okur memnuniyeti anketinde, personelin ilgisi, çocuk bölümünün düzeni ve etkinliklerin çeşitliliği en çok beğenilen konular olmuştur. Okurlar ise çalışma salonlarında yer bulmakta zorlanmalarını, bazı popüler kitaplar için bekleme sürelerinin uzunluğunu ve kablosuz internetin yavaşlığını en sık dile getirilen sorunlar olarak belirtmiştir. Kablosuz internet altyapısının yenilenmesi için il özel idaresine başvuru yapılmış, popüler kitaplardan ek nüsha alınması planlanmıştır.

8. Sorunlar ve 2026 Yılı Hedefleri

Merkez binada fiziki alanın yetersizliği, hem koleksiyonun büyümesini hem de çalışma salonu kapasitesinin artırılmasını sınırlamaktadır. Personel sayısının yetersizliği nedeniyle hafta sonu hizmetlerinde zorluk yaşanmaktadır. 2026 yılında gençlik şubesinin çalışma salonunun genişletilmesi, gezici kütüphanenin ulaştığı köy sayısının artırılması ve dijital koleksiyonun büyütülmesi hedeflenmektedir.

Genel olarak 2025 yılı, kütüphanemiz için ziyaretçi ve etkinlik sayıları bakımından son yılların en verimli yılı olmuştur. Kütüphanenin yalnızca kitap ödünç alınan bir yer olmaktan çıkarak kentin önemli bir buluşma, öğrenme ve kültür merkezine dönüştüğü görülmektedir. Bu dönüşümün sürdürülebilmesi için fiziki alanın genişletilmesi, personel ihtiyacının karşılanması ve dijital hizmetlere yapılan yatırımların artırılması büyük önem taşımaktadır. Müdürlüğümüz, bu konulardaki ayrıntılı ihtiyaç analizini yeni yılın ilk aylarında ilgili makamlara sunmayı planlamaktadır.
""",
    "ana_bulgular": [
        {"sayi": "412.300", "kelime": ["ziyaret"]},
        {"sayi": "38.760", "kelime": ["üye"]},
        {"sayi": "386", "kelime": ["etkinli"]},
        {"sayi": "9.870", "kelime": ["eklen", "yeni kitap", "koleksiyon"]},
        {"sayi": "4,85 milyon", "kelime": ["bütçe"]},
    ],
    "altin_ozet": (
        "Yazıkent İl Halk Kütüphanesini 2025'te 412.300 kişi ziyaret etti; 2024'te bu sayı 365.800'dü. "
        "Kayıtlı üye sayısı 38.760'a ulaştı, yıl içinde 6.214 yeni üye kaydı yapıldı. Merkez kütüphanede "
        "118.620, gençlik şubesinde 39.320 materyal ödünç verildi; 21.450 e-kitap ödünç işlemi yapıldı. "
        "Koleksiyona 9.870 yeni kitap eklendi ve toplam 214.500 kitaba çıkıldı. 386 etkinliğe 17.920 kişi "
        "katıldı, gezici kütüphane 64 köye ulaştı. Yıllık bütçe 4,85 milyon TL; bunun 1,72 milyon TL'si "
        "kitap alımına ayrıldı. Sınav dönemlerinde çalışma salonu doluluğu %96'ya çıktı. Temel sorunlar alan "
        "ve personel yetersizliği."),
})

# ---------------------------------------------------------------- OZ-07
OGELER.append({
    "id": "OZ-07",
    "tur": "bölgesel kargo şirketi operasyon raporu",
    "rapor": """KUZEYHAT KARGO VE DAĞITIM ANONİM ŞİRKETİ
Ekim 2026 Aylık Operasyon Raporu
Hazırlayan: Operasyon Direktörlüğü

1. Genel Değerlendirme

Ekim ayı, çevrim içi alışveriş kampanyalarının başlaması ve okul dönemine ilişkin gönderilerin sürmesi nedeniyle yoğun geçmiştir. Şirketimiz ay boyunca 58 şube ve iki transfer merkeziyle hizmet vermiştir. Bu raporda gönderi hacmi, teslim performansı, hasar ve kayıp durumu, filo ve personel verileri ile müşteri şikâyetleri ve mali sonuçlar özetlenmektedir. Veriler operasyon takip sisteminden ay kapanışında alınmıştır.

2. Gönderi Hacmi

Ekim ayında toplam 1,84 milyon adet gönderi taşınmıştır. Eylül ayında taşınan gönderi sayısı 1,67 milyon idi. Gönderilerin büyük bölümü e-ticaret firmalarının bireysel müşterilere gönderdiği küçük paketlerden oluşmaktadır. Kayseri transfer merkezinde ay boyunca 412.000 gönderi, Sivas transfer merkezinde ise 298.000 gönderi tasnif edilmiştir. Kayseri transfer merkezinde ayın son haftasında kapasite sınırına yaklaşılmış, bazı vardiyalarda tasnif işlemleri gecikmiştir.

3. Teslim Performansı

Ekim ayında zamanında teslim oranı yüzde 94,2 olarak gerçekleşmiştir. Şirket hedefi yüzde 96'dır. Hedefin altında kalınmasının başlıca nedenleri, kampanya haftasındaki hacim artışı ve kırsal dağıtım hatlarında yaşanan araç arızalarıdır. Gönderilerin alımından teslimine kadar geçen ortalama süre 1,6 gün olmuştur. Kapıda teslim edilemeyen gönderiler için müşterilere kısa mesajla bildirim yapılmış, ikinci teslim denemesi çoğunlukla ertesi gün gerçekleştirilmiştir.

4. Hasar ve Kayıp

Ay boyunca 1.215 hasar bildirimi alınmıştır. Hasar bildirimlerinin çoğu, kırılabilir ürünlerin yetersiz ambalajlanmasından ve transfer merkezlerindeki yoğunluk sırasında yapılan hatalı istiflemeden kaynaklanmaktadır. Ay içinde kayıp olarak kapatılan gönderi sayısı ise 87'dir. Kayıp gönderilerle ilgili tazminat başvuruları hukuk birimi tarafından değerlendirilmektedir. Transfer merkezlerine yeni kamera sistemi kurulması, hem hasar hem de kayıp vakalarının incelenmesini kolaylaştıracaktır.

5. Filo ve Personel

Şirketimizin araç filosunda ekim ayı sonu itibarıyla 236 araç bulunmaktadır. Gönderi başına ortalama yakıt maliyeti 9,8 TL olarak hesaplanmıştır. Dağıtım hizmetleri 640 kurye tarafından yürütülmüştür. Yoğun dönem nedeniyle ay boyunca toplam 18.300 saat fazla mesai yapılmıştır. Fazla mesainin en yoğun olduğu birimler Kayseri transfer merkezi ve il merkezlerindeki büyük şubelerdir. Kurye devir hızının yüksekliği, yeni işe başlayanların eğitimi için ayrılan süreyi artırmaktadır.

6. Müşteri Şikâyetleri

Çağrı merkezine ve internet sitesine ay boyunca 4.380 şikâyet ulaşmıştır. Şikâyetlerin ortalama çözüm süresi 2,1 gün olmuştur. En sık şikâyet konuları gecikmeli teslimat, teslim edilmeden teslim edildi olarak görünen gönderiler ve hasarlı paketlerdir. Kurumsal müşterilerden gelen şikâyetler için ayrı bir müşteri temsilcisi ekibi oluşturulmuştur.

7. Mali Sonuçlar

Ekim ayı toplam geliri 112,8 milyon TL olarak gerçekleşmiştir. Ay boyunca kapıda ödemeli gönderilerden 73,5 milyon TL tahsil edilmiş ve ilgili satıcılara aktarılmıştır. Akaryakıt fiyatlarındaki artış, ay boyunca işletme maliyetleri üzerinde baskı oluşturmuştur.

8. Dijital Dönüşüm ve İş Güvenliği

Ekim ayında kurye el terminallerinin yazılımı güncellenmiş, teslim anında alıcının imzası yerine tek kullanımlık doğrulama kodu uygulamasına geçilmiştir. Bu uygulama, teslim edilmediği hâlde teslim edildi olarak görünen gönderilerle ilgili şikâyetlerin azaltılmasını amaçlamaktadır. Müşterilerin gönderilerini anlık olarak takip edebileceği harita özelliği mobil uygulamaya eklenmiş, bu özellik ilk haftalarda olumlu karşılanmıştır.

Rota planlama yazılımının kırsal dağıtım hatlarında kullanımı yaygınlaştırılmıştır. Yazılım, trafik ve yol durumunu dikkate alarak günlük teslim sırasını otomatik olarak oluşturmaktadır. İlk sonuçlar, kırsal hatlarda araç başına günlük kat edilen mesafenin azaldığını göstermektedir. Bununla birlikte bazı köy adreslerinin dijital haritalarda eksik ya da hatalı olması, kuryelerin adres bulmakta zorlanmasına yol açmaktadır.

İş güvenliği alanında transfer merkezlerinde forklift kullanımına ilişkin tazeleme eğitimleri verilmiş, yükleme rampalarına kaymayı önleyici zemin kaplaması yapılmıştır. Ay içinde kuryelerin karıştığı birkaç trafik kazası yaşanmış, kazaların hiçbirinde ağır yaralanma olmamıştır. Kazaların ardından motosikletli kuryelere yönelik güvenli sürüş eğitimi zorunlu hâle getirilmiş, koruyucu ekipman kullanımı şube yöneticileri tarafından denetlenmeye başlanmıştır.

9. Kasım Ayı Planları

Kasım ayındaki büyük indirim kampanyaları nedeniyle gönderi hacminin daha da artması beklenmektedir. Kayseri transfer merkezinin yükünü azaltmak amacıyla Konya'da kurulan yeni transfer merkezinin 16 Kasım 2026 tarihinde hizmete açılması planlanmaktadır. Ayrıca kampanya döneminde geçici kurye ve tasnif personeli istihdam edilecektir.

Genel olarak ekim ayı, gönderi hacmindeki büyüme ve gelir artışı bakımından olumlu, teslim performansı ve şikâyetler bakımından ise iyileştirme gerektiren bir ay olmuştur. Kasım ve aralık aylarında beklenen yoğunluk, mevcut kapasitenin sınırlarını zorlayacaktır. Bu nedenle Operasyon Direktörlüğü, yeni transfer merkezinin zamanında açılmasını, geçici personelin eğitimlerinin kampanya öncesinde tamamlanmasını ve şube yöneticilerinin günlük performans verilerini yakından izlemesini öncelikli konular olarak belirlemiştir. Yoğun dönem sonunda ayrıntılı bir değerlendirme toplantısı yapılması planlanmaktadır.
""",
    "ana_bulgular": [
        {"sayi": "1,84 milyon", "kelime": ["gönderi"]},
        {"sayi": "94,2", "kelime": ["zamanında", "teslim"]},
        {"sayi": "1.215", "kelime": ["hasar"]},
        {"sayi": "4.380", "kelime": ["şikâyet", "şikayet"]},
        {"sayi": "112,8 milyon", "kelime": ["gelir"]},
    ],
    "altin_ozet": (
        "Kuzeyhat Kargo ekimde 1,84 milyon gönderi taşıdı; eylülde bu sayı 1,67 milyondu. Kayseri transfer "
        "merkezinde 412.000, Sivas'ta 298.000 gönderi tasnif edildi; Kayseri kapasite sınırına yaklaştı. "
        "Zamanında teslim oranı %94,2 ile %96 hedefinin altında kaldı, ortalama teslim süresi 1,6 gün. "
        "Ay boyunca 1.215 hasar bildirimi alındı, 87 gönderi kayıp olarak kapatıldı. Çağrı merkezine 4.380 "
        "şikâyet geldi, ortalama çözüm süresi 2,1 gün. 640 kurye 18.300 saat fazla mesai yaptı. Aylık gelir "
        "112,8 milyon TL; kapıda ödemeden 73,5 milyon TL tahsil edildi. Konya transfer merkezinin 16 Kasım "
        "2026'da açılması planlanıyor."),
})

# ---------------------------------------------------------------- OZ-08
OGELER.append({
    "id": "OZ-08",
    "tur": "süt üreticileri kooperatifi üretim raporu",
    "rapor": """YAYLAÇAYIR SÜT ÜRETİCİLERİ KOOPERATİFİ
2026 Yılı Üçüncü Çeyrek Üretim Raporu (Temmuz–Eylül)
Yönetim Kuruluna Sunulmuştur

1. Genel Durum

Üçüncü çeyrek, yaz sıcakları ve meraların kurumaya başlaması nedeniyle süt veriminin mevsimsel olarak düştüğü bir dönem olmuştur. Kooperatifimizin 1.274 ortak üreticisinden 1.108'i bu çeyrekte kooperatife düzenli süt vermiştir. Süt vermeyen ortakların bir kısmı hayvanlarını satmış, bir kısmı ise yem maliyetleri nedeniyle üretime ara vermiştir. Bu raporda toplanan süt miktarı, süt kalitesi, üreticilere yapılan ödemeler, peynir tesisi faaliyetleri ve yem satışları değerlendirilmektedir.

2. Süt Toplama

Çeyrek boyunca kooperatifimiz toplam 18.640 ton çiğ süt toplamıştır. İkinci çeyrekte toplanan süt miktarı 21.300 ton idi. Günlük ortalama süt toplama miktarı 202,6 ton olmuştur. Toplanan sütün 10.910 tonu Kocaköy toplama merkezinden, 7.730 tonu ise Yeniyurt toplama merkezinden gelmiştir. Köylerdeki soğutma tanklarının sayısı bu çeyrekte 12 yeni tankın eklenmesiyle 46'ya çıkmıştır. Yeni tanklar, süt toplama aracının uğrak noktalarına uzak olan küçük üreticilerin bulunduğu köylere yerleştirilmiştir.

3. Süt Kalitesi

Çeyrek boyunca toplanan sütte ortalama yağ oranı yüzde 3,7, protein oranı ise yüzde 3,2 olarak ölçülmüştür. Mililitredeki ortalama somatik hücre sayısı 286.000 olmuştur. Yaz aylarında meme sağlığı sorunlarının arttığı bilinmekte olup bu değer, sanayi alıcılarının prim ödediği sınırın biraz üzerindedir. Antibiyotik kalıntısı tespit edilen 37 ton süt kabul edilmemiş ve imha edilmiştir. Kalıntı tespit edilen üreticilere uyarı yazısı gönderilmiş, tekrarlaması hâlinde süt alımının durdurulacağı bildirilmiştir.

Süt kalitesinin artırılması amacıyla kooperatifin anlaşmalı veteriner hekimleri çeyrek boyunca üreticilere 2.140 çiftlik ziyareti yapmıştır. Bu ziyaretlerde özellikle sağım hijyeni, meme sağlığı ve ilaç kullanımından sonra bekleme süreleri konusunda bilgilendirme yapılmıştır.

4. Fiyat ve Ödemeler

Üreticiye ödenen çiğ süt fiyatı eylül ayında litre başına 17,45 TL olmuştur. Temmuz ayında bu fiyat 16,80 TL idi. Fiyat artışı, sanayi alıcılarıyla yapılan yeni sözleşme ve yem fiyatlarındaki artış göz önünde bulundurularak yönetim kurulu kararıyla uygulanmıştır. Çeyrek boyunca üreticilere toplam 314,6 milyon TL süt bedeli ödenmiştir. Ödemeler, her ayın on beşinde üreticilerin banka hesaplarına yatırılmıştır.

5. Peynir Tesisi ve Yem Satışları

Kooperatifimize ait peynir tesisinde çeyrek boyunca 1.920 ton süt işlenmiş ve 236 ton beyaz peynir üretilmiştir. Üretilen peynirin büyük bölümü bölgedeki zincir marketlere ve kooperatifin kendi satış noktasına verilmiştir. Kalan süt, sözleşmeli sanayi alıcılarına satılmıştır. Kooperatifimiz ortaklarına çeyrek boyunca 4.850 ton süt yemi satmıştır. Yem satışlarında ortaklara peşin ödeme indirimi ve hasat sonrasına vadeli ödeme seçenekleri sunulmuştur.

6. Ortaklara Yönelik Hizmetler ve Eğitimler

Kooperatifimiz, ortaklarının üretim verimliliğini artırmak amacıyla çeyrek boyunca çeşitli eğitim ve danışmanlık hizmetleri sunmuştur. Köy kahvelerinde ve kooperatif toplantı salonunda düzenlenen toplantılarda kaba yem üretimi, silaj yapımı, rasyon hazırlama ve buzağı bakımı konuları ele alınmıştır. Özellikle silaj yapımına ilişkin uygulamalı gösteriler, genç üreticilerden yoğun ilgi görmüştür.

Suni tohumlama hizmeti, kooperatifin anlaşmalı veteriner hekimleri aracılığıyla ortaklara uygun fiyatla sunulmaya devam etmiştir. Damızlık kalitesinin yükseltilmesi için yüksek verimli ırklara ait sperma kullanımı teşvik edilmektedir. Bunun yanında hayvan sağlığı sigortası konusunda üreticilere bilgilendirme yapılmış, sigorta yaptıran ortak sayısında artış görülmüştür.

Kooperatif yönetimi, ortaklarla iletişimi güçlendirmek amacıyla süt teslim makbuzlarının ve ödeme bilgilerinin cep telefonuna kısa mesajla gönderilmesine başlamıştır. Böylece üreticiler teslim ettikleri süt miktarını, kalite sonuçlarını ve hak ettikleri ödemeyi günlük olarak takip edebilmektedir. Kalite sonuçlarının üreticilere düzenli bildirilmesinin, hijyen kurallarına uyumu artırdığı gözlenmektedir. Ayrıca kadın üreticilerin kooperatif faaliyetlerine katılımını artırmak amacıyla peynir yapımı ve gıda güvenliği konularında ayrı bir eğitim programı başlatılmıştır.

7. Sorunlar ve Öneriler

Yem fiyatlarındaki artış, özellikle küçük üreticilerin üretimden çekilmesine yol açmaktadır. Somatik hücre sayısının düşürülmesi için meme sağlığı eğitimlerinin kış döneminde de sürdürülmesi önerilmektedir. Peynir tesisinin kapasitesinin artırılması hâlinde, sanayi alıcılarına satılan sütün bir kısmının daha yüksek katma değerle işlenebileceği değerlendirilmektedir. Bu amaçla kırsal kalkınma hibe programına başvuru yapılması planlanmaktadır.

Genel olarak üçüncü çeyrekte süt miktarı mevsimsel nedenlerle azalmış, buna karşın süt fiyatındaki artış sayesinde üreticilerin gelirleri korunabilmiştir. Kooperatifimiz, önümüzdeki dönemde süt kalitesinin artırılmasına, küçük üreticilerin üretimde kalmasının desteklenmesine ve peynir tesisinin kapasitesinin büyütülmesine öncelik verecektir. Yönetim kurulu, bu raporda yer alan önerileri bir sonraki toplantısında görüşerek ortaklar genel kuruluna sunulacak çalışma planını hazırlayacaktır. Ortakların görüş ve önerilerini kooperatif bürosuna iletmeleri de ayrıca rica edilmektedir.
""",
    "ana_bulgular": [
        {"sayi": "18.640", "kelime": ["süt", "topla"]},
        {"sayi": "17,45", "kelime": ["fiyat", "litre"]},
        {"sayi": "314,6 milyon", "kelime": ["öde", "bedel"]},
        {"sayi": "1.274", "kelime": ["ortak", "üretici"]},
        {"sayi": "286.000", "kelime": ["somatik", "hücre"]},
    ],
    "altin_ozet": (
        "Yaylaçayır Süt Üreticileri Kooperatifi üçüncü çeyrekte 18.640 ton çiğ süt topladı; ikinci çeyrekte "
        "21.300 tondu. Toplanan sütün 10.910 tonu Kocaköy'den, 7.730 tonu Yeniyurt'tan geldi. Kooperatifin "
        "1.274 ortak üreticisinden 1.108'i düzenli süt verdi. Yağ oranı %3,7, protein %3,2; somatik hücre "
        "sayısı 286.000 ile prim sınırının biraz üzerinde. Antibiyotik kalıntılı 37 ton süt reddedildi. "
        "Litre fiyatı temmuzdaki 16,80 TL'den eylülde 17,45 TL'ye çıktı. Üreticilere toplam 314,6 milyon TL "
        "süt bedeli ödendi. Peynir tesisinde 1.920 ton süt işlenip 236 ton beyaz peynir üretildi. Yem "
        "fiyatları küçük üreticileri zorluyor; peynir kapasitesi için hibe başvurusu planlanıyor."),
})

# ---------------------------------------------------------------- OZ-09
OGELER.append({
    "id": "OZ-09",
    "tur": "otel işletmesi sezon doluluk raporu",
    "rapor": """MAVİKOY RESORT OTEL İŞLETMESİ
2026 Yaz Sezonu Doluluk ve Gelir Raporu (1 Mayıs – 31 Ekim 2026)
Hazırlayan: Önbüro ve Gelir Yönetimi Departmanı

1. Sezonun Genel Görünümü

Otelimiz 2026 yaz sezonunu 248 odalık kapasitesiyle tamamlamıştır. Sezon boyunca satışa açık toplam oda-gece sayısı 45.632 olmuştur. Bu raporda sezonun doluluk ve gelir sonuçları, misafir profili, personel durumu, misafir memnuniyeti ve gelecek sezon için öneriler değerlendirilmektedir. Veriler otel yönetim sisteminden ve muhasebe kayıtlarından derlenmiştir.

2. Doluluk

Sezon boyunca toplam 36.870 oda-gece satılmıştır. Buna göre sezonluk oda doluluk oranı yüzde 80,8 olarak gerçekleşmiştir. 2025 yaz sezonunda doluluk oranı yüzde 76,4 idi. Doluluk, beklendiği gibi temmuz ve ağustos aylarında zirveye ulaşmıştır. Ağustos ayında doluluk oranı yüzde 97'ye çıkarken sezonun ilk ayı olan mayısta yüzde 58 düzeyinde kalmıştır. Ekim ayında ise sonbahar tatilcileri ve yabancı emekli gruplar sayesinde doluluk beklenenin üzerinde seyretmiştir.

Sezon boyunca otelimizde 15.920 misafir konaklamıştır. Misafirlerin ortalama konaklama süresi 5,1 gece olmuştur. Rezervasyonların yüzde 46'sı erken rezervasyon döneminde yapılmıştır. Erken rezervasyon oranının yüksekliği, sezon başında nakit akışını olumlu etkilemiştir.

3. Pazar Dağılımı

Misafirlerin yüzde 34'ü Almanya'dan, yüzde 29'u yurt içinden, yüzde 18'i ise İngiltere'den gelmiştir. Kalan misafirler ağırlıklı olarak Hollanda, Polonya ve İskandinav ülkelerinden gelmiştir. Yurt içi misafir payı, bayram tatillerinin sezon içine denk gelmesi nedeniyle geçen sezona göre artmıştır. Tur operatörleri kanalıyla gelen misafir payı azalırken otelin kendi internet sitesi üzerinden yapılan doğrudan rezervasyonlar artmıştır.

4. Gelir

Sezon boyunca ortalama oda fiyatı 7.450 TL olarak gerçekleşmiştir. Oda gelirleri 274,7 milyon TL olmuştur. Yiyecek ve içecek, spa ve diğer hizmetlerden elde edilen gelirlerle birlikte sezonun toplam geliri 341,2 milyon TL'ye ulaşmıştır. Gıda ve enerji maliyetlerindeki artış, kârlılığı sınırlayan başlıca etkenler olmuştur. Sezon boyunca otelin elektrik tüketimi 2,38 milyon kilovatsaat olarak ölçülmüştür. Çatıya kurulan güneş panelleri, gündüz saatlerindeki tüketimin bir bölümünü karşılamıştır.

5. Personel

Sezon boyunca otelimizde toplam 312 personel çalışmıştır. Bunların 226'sı sezonluk personeldir. Özellikle mutfak ve kat hizmetleri bölümlerinde nitelikli personel bulmakta zorluk yaşanmış, sezon ortasında bazı pozisyonlar uzun süre boş kalmıştır. Sezonluk personelin konaklaması için otele yakın bir binada lojman kiralanmıştır.

6. Misafir Memnuniyeti

Çıkış anketlerinde misafirlerin otele verdiği ortalama puan 10 üzerinden 8,9 olmuştur. En çok beğenilen konular plaj, temizlik ve personelin güler yüzlülüğüdür. Sezon boyunca önbüroya ve konuk ilişkileri birimine 214 şikâyet iletilmiştir. Şikâyetlerin önemli bir bölümü, ağustos ayındaki yoğunlukta ana restoranda yaşanan beklemeler ve bazı odalardaki klima arızalarıyla ilgilidir.

7. Satış Kanalları ve Sürdürülebilirlik

Sezon boyunca satış ekibi, tur operatörleriyle yapılan sözleşmelerin yanında doğrudan satış kanallarını güçlendirmeye odaklanmıştır. Otelin internet sitesindeki rezervasyon motoru yenilenmiş, mobil cihazlardan yapılan rezervasyonların tamamlanma süresi kısaltılmıştır. Sosyal medya hesaplarında misafirlerin paylaştığı içeriklerin öne çıkarıldığı kampanyalar, özellikle yurt içi pazarda farkındalığı artırmıştır. Tur operatörlerine bağımlılığın azalması, fiyatlandırmada otelin elini güçlendirmektedir.

Sürdürülebilirlik alanında otel, sezon boyunca atıkların kaynağında ayrıştırılması uygulamasını tüm departmanlarda sürdürmüştür. Mutfakta oluşan organik atıkların bir bölümü, anlaşmalı bir tesiste kompost hâline getirilmiştir. Odalarda tek kullanımlık plastik ürünlerin yerine doldurulabilir şişeler ve dispenserler kullanılmaya başlanmıştır. Misafirlerin talep etmedikçe havlu ve çarşaflarının her gün değiştirilmemesi uygulaması, çamaşırhanenin su ve enerji tüketimini azaltmıştır.

Yerel üreticilerden yapılan alımlar artırılmış, kahvaltı büfesinde bölgeye özgü peynir, zeytin ve reçellere yer verilmiştir. Bu uygulama misafirler tarafından olumlu karşılanmış ve anket yorumlarında sıkça anılmıştır. Ayrıca çevredeki köylerle iş birliği yapılarak misafirlere yönelik doğa yürüyüşü ve köy kahvaltısı gibi deneyim programları düzenlenmiştir.

8. Değerlendirme ve Öneriler

Sezon, doluluk ve gelir açısından otelimizin son yıllardaki en iyi sezonu olmuştur. Bununla birlikte mayıs ayındaki düşük doluluğun artırılması için sezon başına yönelik kongre ve spor kampı gruplarına odaklanılması önerilmektedir. Kış döneminde tüm odalardaki klima sistemlerinin bakımının yapılması, ana restoranın oturma kapasitesinin artırılması ve sezonluk personelin daha erken dönemde işe alınması planlanmaktadır.

Sonuç olarak 2026 yaz sezonu, doluluk ve gelir hedeflerinin aşıldığı başarılı bir sezon olmuştur. Bununla birlikte artan işletme maliyetleri, nitelikli personel bulmadaki güçlükler ve yoğun dönemlerde hizmet kalitesinde yaşanan aksamalar, gelecek sezon için dikkat edilmesi gereken başlıca konulardır. Yönetim, kış döneminde yapılacak bakım ve yenileme çalışmalarının bütçesini ocak ayında netleştirecek, gelecek sezonun fiyat politikasını ise tur operatörleriyle yapılacak görüşmelerin ardından belirleyecektir. Departman müdürlerinin kendi alanlarına ilişkin değerlendirme notlarını da ay sonuna kadar iletmeleri beklenmektedir.
""",
    "ana_bulgular": [
        {"sayi": "36.870", "kelime": ["oda-gece", "oda gece", "satıl"]},
        {"sayi": "80,8", "kelime": ["doluluk"]},
        {"sayi": "341,2 milyon", "kelime": ["gelir"]},
        {"sayi": "7.450", "kelime": ["oda fiyat", "fiyat"]},
        {"sayi": "15.920", "kelime": ["misafir"]},
    ],
    "altin_ozet": (
        "Mavikoy Resort Otel 2026 yaz sezonunda 45.632 oda-gecelik kapasitenin 36.870 oda-gecesini sattı. "
        "Sezonluk doluluk %80,8 oldu; 2025'te %76,4'tü. Ağustosta doluluk %97'ye çıkarken mayısta %58'de kaldı. "
        "Sezon boyunca 15.920 misafir ortalama 5,1 gece konakladı; misafirlerin %34'ü Almanya'dan, %29'u yurt "
        "içinden geldi. Ortalama oda fiyatı 7.450 TL, oda geliri 274,7 milyon TL oldu ve toplam gelir 341,2 "
        "milyon TL'ye ulaştı. Memnuniyet puanı 8,9; 214 şikâyetin çoğu restoran beklemeleri ve klima "
        "arızalarıyla ilgili. 312 personelin 226'sı sezonluktu. Öneriler: mayıs için kongre ve spor kampı "
        "grupları, klima bakımı ve erken personel alımı."),
})

# ---------------------------------------------------------------- OZ-10
OGELER.append({
    "id": "OZ-10",
    "tur": "belediye sosyal yardım müdürlüğü altı aylık raporu",
    "rapor": """GÜNDOĞDU BELEDİYESİ SOSYAL YARDIM İŞLERİ MÜDÜRLÜĞÜ
2026 Yılı Ocak–Haziran Dönemi Faaliyet Raporu

1. Giriş

Müdürlüğümüz, ilçemizde ihtiyaç sahibi hanelere gıda, giyim, yakacak, eğitim ve nakdi yardımlar sağlamakta, yaşlı ve engelli vatandaşlara evde destek hizmeti sunmaktadır. Bu rapor, yılın ilk altı ayında yürütülen çalışmaları ve harcamaları belediye meclisinin bilgisine sunmak amacıyla hazırlanmıştır. Yardımların tamamı, sosyal inceleme sonucunda ihtiyaç sahibi olduğu belirlenen hanelere verilmektedir.

2. Başvurular ve Sosyal İnceleme

Ocak–haziran döneminde müdürlüğümüze 8.426 yardım başvurusu yapılmıştır. Bu başvuruların 8.010'u dönem sonu itibarıyla değerlendirilmiş, kalanların incelemesi sürmektedir. Değerlendirilen başvurulardan 5.932'si onaylanmıştır. Böylece onay oranı yüzde 74,1 olmuştur. Sosyal inceleme ekiplerimiz başvuruların değerlendirilmesi kapsamında dönem boyunca 6.940 hane ziyareti gerçekleştirmiştir. Onaylanan hanelerin 3.610'u merkez mahallelerde, 2.322'si ise kırsal mahallelerde yaşamaktadır. Kırsal mahallelerdeki başvuruların değerlendirilmesi, ulaşım güçlükleri nedeniyle daha uzun sürmektedir.

3. Ayni Yardımlar

Dönem boyunca ihtiyaç sahibi hanelere 21.650 gıda kolisi dağıtılmıştır. Ramazan ayında koli dağıtımı yoğunlaşmış, dağıtım için ek araç kiralanmıştır. Giyim yardımı kapsamında 3.480 kişiye mevsimlik giysi ve ayakkabı verilmiştir. Kış aylarında 2.480 haneye toplam 1.240 ton kömür dağıtılmıştır. Kömür dağıtımında yaşlı ve engelli bireylerin bulunduğu hanelere öncelik verilmiştir.

Sosyal market uygulamasında ihtiyaç sahibi hanelere yüklenen kartlarla yapılan alışverişler sürdürülmüştür. Dönem boyunca 1.860 hane sosyal market kartı kullanmış, kartlarla toplam 12,4 milyon TL'lik alışveriş yapılmıştır. Kart uygulaması, hanelerin kendi ihtiyaçlarına göre ürün seçmesine imkân tanıdığı için koli dağıtımına göre daha fazla memnuniyet sağlamaktadır.

4. Nakdi ve Eğitim Yardımları

Dönem boyunca ihtiyaç sahibi hanelere toplam 46,8 milyon TL nakdi yardım yapılmıştır. Nakdi yardım alan hanelere ortalama 7.890 TL ödeme yapılmıştır. Eğitim yardımı kapsamında ikinci dönem başında 2.715 öğrenciye kırtasiye seti ve okul çantası verilmiştir. Üniversitede okuyan dar gelirli öğrencilere yönelik burs programı için başvurular eylül ayında alınacaktır.

5. Aşevi ve Evde Destek Hizmetleri

Belediye aşevinde dönem boyunca günde ortalama 1.150 kişiye sıcak yemek verilmiştir. Yemeklerin bir kısmı, evden çıkamayan yaşlı ve engelli vatandaşlara gönüllüler aracılığıyla adreslerinde teslim edilmiştir. Evde destek hizmeti kapsamında 418 haneye düzenli temizlik, kişisel bakım ve refakat hizmeti sunulmuştur.

6. Bütçe

Müdürlüğümüzün 2026 yılı ödeneği 128 milyon TL'dir. Ocak–haziran döneminde bu ödenekten 71,3 milyon TL harcanmıştır. Böylece altı aylık bütçe gerçekleşme oranı yüzde 55,7 olmuştur. Harcamaların ilk altı ayda yoğunlaşmasının nedeni, kış aylarındaki yakacak yardımı ve ramazan ayındaki gıda yardımlarıdır.

7. Koordinasyon ve Gönüllü Çalışmalar

Müdürlüğümüz, yardımların mükerrer verilmesini önlemek ve ihtiyaç sahiplerine daha etkin ulaşmak amacıyla kaymakamlık bünyesindeki sosyal yardımlaşma vakfı, il sosyal hizmetler müdürlüğü ve mahalle muhtarlıklarıyla düzenli koordinasyon toplantıları yapmıştır. Bu toplantılarda hane bilgileri, gizlilik kurallarına uyularak karşılaştırılmış ve birden fazla kurumdan aynı türde yardım alan haneler belirlenmiştir. Böylece kaynakların daha adil dağıtılması sağlanmıştır.

Gönüllü çalışmaları kapsamında üniversite öğrencileri, emekli öğretmenler ve mahalle kadın kollarından oluşan gönüllü ekipler, gıda kolisi hazırlığı ve dağıtımında, yaşlı vatandaşların ziyaretinde ve çocuklara ödev desteği verilmesinde görev almıştır. Gönüllülere ilk yardım, iletişim ve kişisel verilerin korunması konularında kısa eğitimler verilmiştir. Gönüllü katılımının en yoğun olduğu dönem ramazan ayı olmuştur.

Yardım başvurularında bürokrasinin azaltılması amacıyla belediyenin internet sitesi üzerinden çevrim içi başvuru imkânı sunulmuştur. Ancak başvuru sahiplerinin önemli bir bölümünün internet erişimi bulunmadığından, hizmet binasındaki başvuru masası da hizmet vermeye devam etmektedir. Başvuru sahiplerinden istenen belgelerin sayısı azaltılmış, kurumlar arası veri paylaşımıyla temin edilebilen belgeler artık vatandaşlardan istenmemektedir.

8. Sorunlar ve Öneriler

Gıda fiyatlarındaki artış, koli başına maliyeti yükseltmektedir. Sosyal inceleme personelinin sayısı başvuru yoğunluğunu karşılamakta yetersiz kalmakta, bu da başvuruların sonuçlanma süresini uzatmaktadır. Müdürlüğümüz, sosyal market kartı uygulamasının yaygınlaştırılmasını, kırsal mahalleler için gezici başvuru noktası kurulmasını ve inceleme ekiplerine en az iki sosyal çalışmacı eklenmesini önermektedir.

Genel olarak yılın ilk altı ayında müdürlüğümüze yapılan başvurularda belirgin bir yoğunluk yaşanmış, artan hayat pahalılığı ihtiyaç sahibi hane sayısını yükseltmiştir. Müdürlüğümüz, sınırlı kaynakların en çok ihtiyaç duyan hanelere ulaştırılması için sosyal inceleme süreçlerini titizlikle yürütmeye devam edecektir. Yılın ikinci yarısında okul dönemi başında eğitim yardımlarının, kış aylarının başında ise yakacak yardımlarının yeniden yoğunlaşması beklenmektedir. Bu nedenle kalan ödeneğin dikkatli biçimde planlanması ve gerekirse ek ödenek talep edilmesi gerekmektedir.
""",
    "ana_bulgular": [
        {"sayi": "8.426", "kelime": ["başvur"]},
        {"sayi": "5.932", "kelime": ["onay"]},
        {"sayi": "46,8 milyon", "kelime": ["nakdi", "nakit"]},
        {"sayi": "21.650", "kelime": ["gıda", "koli"]},
        {"sayi": "55,7", "kelime": ["gerçekleş", "ödene", "bütçe"]},
    ],
    "altin_ozet": (
        "Gündoğdu Belediyesi Sosyal Yardım İşleri Müdürlüğüne ocak–haziran döneminde 8.426 başvuru yapıldı; "
        "8.010'u değerlendirildi ve 5.932'si onaylandı, onay oranı %74,1. Onaylanan hanelerin 3.610'u merkez, "
        "2.322'si kırsal mahallelerde. 21.650 gıda kolisi dağıtıldı, 2.480 haneye 1.240 ton kömür verildi. "
        "Hanelere toplam 46,8 milyon TL nakdi yardım yapıldı. Sosyal market kartıyla 1.860 hane 12,4 milyon TL "
        "alışveriş yaptı. Aşevi günde ortalama 1.150 kişiye yemek verdi. 128 milyon TL'lik yıllık ödenekten "
        "71,3 milyon TL harcandı, bütçe gerçekleşmesi %55,7. Öneriler: sosyal market kartının yaygınlaştırılması, "
        "kırsala gezici başvuru noktası ve ek sosyal çalışmacı."),
})

# ---------------------------------------------------------------- OZ-11
OGELER.append({
    "id": "OZ-11",
    "tur": "il tarım müdürlüğü destek ödemeleri raporu",
    "rapor": """ILGINOVA İL TARIM VE ORMAN MÜDÜRLÜĞÜ
2026 Yılı Ocak–Kasım Dönemi Tarımsal Destek Ödemeleri Raporu
Hazırlayan: Tarımsal Destekler Şube Müdürlüğü

1. Genel Değerlendirme

Bu rapor, ilimizde 2026 yılının ilk on bir ayında çiftçilerimize yapılan tarımsal destek ödemelerini, destek türlerine ve ilçelere göre dağılımını, itiraz işlemlerini ve yıl sonuna kadar yapılması planlanan ödemeleri özetlemektedir. Veriler, çiftçi kayıt sistemi ve hayvan kayıt sistemi üzerinden hazırlanan icmallerden derlenmiştir.

2. Toplam Ödemeler

Ocak–kasım döneminde ilimizdeki çiftçilere toplam 1,46 milyar TL destek ödemesi yapılmıştır. Geçen yılın aynı döneminde bu tutar 1,18 milyar TL idi. Ödemelerden toplam 41.870 çiftçi yararlanmıştır. Çiftçi kayıt sisteminde kayıtlı tarım arazisi 2,84 milyon dekardır. Başvuruların yüzde 92'si e-Devlet üzerinden yapılmış, müdürlüğe gelen çiftçi sayısında belirgin bir azalma görülmüştür.

3. Destek Türlerine Göre Dağılım

Mazot ve gübre desteğini kapsayan alan bazlı destekler için 612,4 milyon TL ödenmiştir. Hayvancılık destekleri kapsamında ise 538,7 milyon TL ödeme yapılmıştır. Kırsal kalkınma yatırımlarına verilen hibelerin tutarı 147,3 milyon TL olmuştur. Sertifikalı tohum, organik tarım ve diğer destekler için ödenen tutar ise 161,6 milyon TL'dir.

Hayvancılık destekleri içinde en büyük kalemleri buzağı desteği ile anaç koyun ve keçi desteği oluşturmaktadır. Dönem içinde 18.420 buzağı için destek ödemesi yapılmış, 312.000 baş anaç koyun ve keçi desteklemeden yararlanmıştır. Kırsal kalkınma hibe programı kapsamında 86 proje tamamlanmış ve hibe ödemeleri yapılmıştır. Tamamlanan projelerin çoğu soğuk hava deposu, süt işleme ve tarımsal ürün paketleme tesislerinden oluşmaktadır. Organik tarım desteği alan arazi miktarı 14.350 dekara ulaşmıştır.

4. İlçelere Göre Dağılım

İlçeler arasında en yüksek ödeme, geniş sulu tarım arazilerinin bulunduğu merkez ilçedeki çiftçilere yapılmıştır. Merkez ilçe çiftçilerine 286,5 milyon TL, hayvancılığın yoğun olduğu Ovacık ilçesindeki çiftçilere ise 214,9 milyon TL destek ödemesi yapılmıştır. Diğer ilçelere yapılan ödemeler, ekim alanı ve hayvan varlığıyla orantılı olarak dağılmıştır.

5. Kuraklık Desteği

İlimizin güney ilçelerinde bahar aylarında yaşanan kuraklık nedeniyle verim kaybı yaşayan çiftçilere yönelik zarar tespit çalışmaları yapılmıştır. Tespit çalışmaları sonucunda 9.640 çiftçi kuraklık desteği kapsamına alınmıştır. Bu çiftçilerin ödemeleri, ilgili bakanlık kararının yayımlanmasının ardından yapılacaktır.

6. İtirazlar ve Hatalı Ödemeler

Dönem boyunca destek ödemelerine ilişkin 1.326 itiraz başvurusu alınmıştır. Bu itirazların 1.104'ü sonuçlandırılmış, kalanların incelenmesi sürmektedir. İtirazların büyük bölümü arazi kayıtlarındaki tapu ve kira sözleşmesi uyuşmazlıklarından kaynaklanmaktadır. Yapılan kontrollerde hatalı ya da yersiz ödendiği tespit edilen 3,7 milyon TL faiziyle birlikte geri alınmıştır.

7. Denetim, Yayım ve Bilgilendirme Çalışmaları

Destek ödemelerinin doğru kişilere ve doğru miktarda yapılmasını sağlamak amacıyla dönem boyunca arazi ve ahır kontrolleri yürütülmüştür. Kontroller, risk analizine göre seçilen işletmelerde ve ihbar üzerine yapılmıştır. Uydu görüntüleriyle yapılan ekili alan kontrolleri, beyan edilen ürünle tarladaki ürünün uyuşmadığı durumların tespit edilmesinde etkili olmuştur. Uyuşmazlık tespit edilen çiftçilere beyanlarını düzeltmeleri için süre verilmiştir.

İlçe müdürlüklerimizin teknik personeli, çiftçilere destek başvuruları, belge hazırlığı ve başvuru takvimleri konusunda köy toplantıları düzenlemiştir. Özellikle yaşlı çiftçilerin e-Devlet üzerinden başvuru yapmakta zorlandığı görülmüş, bu çiftçilere ilçe müdürlüklerinde yardım masası kurulmuştur. Ziraat odalarıyla yapılan iş birliğiyle destek takvimi ve başvuru koşulları kısa mesaj ve yerel radyo aracılığıyla duyurulmuştur.

Kırsal kalkınma hibe programında projelerin zamanında tamamlanmasını sağlamak için yatırım yerlerinde ara kontroller yapılmıştır. Bazı yatırımcıların inşaat maliyetlerindeki artış nedeniyle projelerini tamamlamakta zorlandığı görülmüş, bu yatırımcılarla ödeme takvimi yeniden değerlendirilmiştir. Hibe alan işletmelerin faaliyetlerini taahhüt süresi boyunca sürdürüp sürdürmediği de izlenmektedir.

8. Yıl Sonu Planı ve Öneriler

Kalan destek ödemelerinin 28.12.2026 tarihine kadar çiftçilerin hesaplarına aktarılması planlanmaktadır. Arazi kayıtlarındaki uyuşmazlıkların azaltılması için tapu müdürlükleriyle veri paylaşımının hızlandırılması önerilmektedir. Ayrıca kuraklık riskine karşı çiftçilerin tarım sigortası yaptırmaya teşvik edilmesi ve damla sulama hibelerinin artırılması gerekmektedir.

Genel olarak 2026 yılında ilimizdeki tarımsal destek ödemeleri hem tutar hem de yararlanan çiftçi sayısı bakımından geçen yılın üzerinde gerçekleşmiştir. Bununla birlikte kuraklık, artan girdi maliyetleri ve arazi kayıtlarındaki sorunlar, çiftçilerimizin karşılaştığı başlıca güçlükler olmaya devam etmektedir. Müdürlüğümüz, yeni yılda destek başvurularının daha kolay ve hızlı yapılabilmesi için ilçe müdürlüklerinin teknik kapasitesini güçlendirmeyi ve çiftçilere yönelik bilgilendirme çalışmalarını artırmayı hedeflemektedir.
""",
    "ana_bulgular": [
        {"sayi": "1,46 milyar", "kelime": ["toplam", "destek", "ödeme"]},
        {"sayi": "41.870", "kelime": ["çiftçi", "yararlan"]},
        {"sayi": "612,4 milyon", "kelime": ["alan bazlı", "mazot", "gübre"]},
        {"sayi": "538,7 milyon", "kelime": ["hayvancılı"]},
        {"sayi": "1.326", "kelime": ["itiraz"]},
    ],
    "altin_ozet": (
        "Ilgınova İl Tarım ve Orman Müdürlüğü ocak–kasım döneminde çiftçilere toplam 1,46 milyar TL destek "
        "ödemesi yaptı; geçen yılın aynı döneminde bu tutar 1,18 milyar TL idi. Ödemelerden 41.870 çiftçi "
        "yararlandı. Mazot ve gübre desteğini kapsayan alan bazlı destekler 612,4 milyon TL, hayvancılık "
        "destekleri 538,7 milyon TL oldu; kırsal kalkınma hibeleri 147,3 milyon TL'ye ulaştı ve 86 proje "
        "tamamlandı. Merkez ilçeye 286,5 milyon TL, Ovacık'a 214,9 milyon TL ödendi. Kuraklıktan etkilenen "
        "9.640 çiftçinin ödemesi bakanlık kararını bekliyor. Alınan 1.326 itirazın 1.104'ü sonuçlandı; "
        "3,7 milyon TL hatalı ödeme geri alındı. Kalan ödemeler 28.12.2026'ya kadar yapılacak."),
})

with open(sys.argv[1], "a", encoding="utf-8") as f:
    for o in OGELER:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")
