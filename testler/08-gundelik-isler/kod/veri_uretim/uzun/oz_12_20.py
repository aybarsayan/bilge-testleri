import json, sys

OGELER = []

# ------------------------------------------------------------------ OZ-12
RAPOR = """ÇINARALTI DİJİTAL TİCARET A.Ş.
Satış ve Operasyon Direktörlüğü
Kasım 2026 Aylık Satış Raporu (1–30 Kasım 2026)

1. Genel Değerlendirme

Kasım ayı, yıl sonu alışveriş sezonunun başlaması ve ayın son haftasında düzenlenen Kasım Fırsat Haftası kampanyası nedeniyle şirketimiz için yılın en hareketli aylarından biri olmuştur. Bu raporda ayın satış sonuçları, kategori dağılımı, iade ve teslimat performansı, müşteri hizmetleri verileri ile aralık ayı hedefleri özetlenmektedir. Veriler sipariş yönetim sisteminden, depo yönetim yazılımından ve müşteri hizmetleri kayıtlarından derlenmiştir. Karşılaştırmalar, aksi belirtilmedikçe ekim ayıyla yapılmıştır.

2. Sipariş ve Ciro

Kasım ayında web sitesi ve mobil uygulama üzerinden toplam 48.630 sipariş alınmıştır. Ekim ayında bu sayı 41.920 idi. Ayın net satış tutarı, iadeler düşüldükten sonra 37,8 milyon TL olarak gerçekleşmiş ve ekim ayındaki 31,2 milyon TL'lik cironun belirgin biçimde üzerine çıkılmıştır. Ortalama sepet tutarı 777 TL olmuştur. Siparişlerin yüzde 68'i mobil uygulama ve mobil tarayıcı üzerinden verilmiştir; mobil kanalın payı, uygulamada yapılan ödeme ekranı yenilemesinin ardından ilk kez üçte iki düzeyini aşmıştır.

Site trafiği tarafında ay boyunca yaklaşık 1,8 milyon ziyaret kaydedilmiş, ziyaretlerin siparişe dönüşme oranı %2,7 olmuştur. Bu oran ekim ayında %2,4 idi. Dönüşümdeki iyileşmede, ürün sayfalarına eklenen tahmini teslim tarihi bilgisinin ve sepet adımlarının sadeleştirilmesinin etkili olduğu değerlendirilmektedir.

3. Kategori Dağılımı

Net satışların kategorilere göre dağılımında elektronik ilk sırada yer almıştır. Elektronik kategorisinin cirosu 14,6 milyon TL, ev ve yaşam kategorisinin cirosu 9,3 milyon TL, giyim ve ayakkabı kategorisinin cirosu 8,1 milyon TL olmuştur. Kozmetik, kırtasiye ve oyuncak gibi diğer kategoriler toplam 5,8 milyon TL ciro üretmiştir. Elektronikte küçük ev aletleri ve kulaklıklar, giyimde ise mont ve bot satışları öne çıkmıştır. Ev ve yaşam kategorisinde, soğuk havaların erken başlamasıyla ısıtıcı ve battaniye satışlarında beklenenin üzerinde bir talep görülmüştür.

4. Kasım Fırsat Haftası

24–30 Kasım tarihleri arasında düzenlenen Kasım Fırsat Haftası boyunca 16.270 sipariş alınmıştır. Kampanya döneminde sunucu altyapısı önceden ölçeklendirildiği için kesinti yaşanmamış, ancak ilk gün ödeme sayfasında yarım saati aşan bir yavaşlama gözlenmiştir. Kampanyanın duyurulması için ay boyunca dijital reklamlara toplam 2,9 milyon TL harcanmıştır.

5. İade ve Teslimat

Ay içinde 3.599 iade talebi alınmış, iade oranı yüzde 7,4 olarak gerçekleşmiştir. İadelerin en sık nedeni, giyim ve ayakkabı kategorisinde beden uyumsuzluğudur. Bu nedenle ürün sayfalarındaki beden tablolarının yenilenmesi için çalışma başlatılmıştır.

Siparişlerin müşteriye ortalama teslim süresi 1,9 gün olmuştur; ekim ayında bu süre 2,3 gündü. İyileşmede, ekim sonunda devreye alınan ikinci depo vardiyasının ve anlaşmalı kargo firmalarından biriyle başlatılan aynı gün teslim pilot uygulamasının payı büyüktür. Bununla birlikte kampanya haftasında kargo firmalarının dağıtım kapasitesi zorlanmış ve bazı illerde teslimatlar birkaç gün gecikmiştir.

6. Müşteri ve Müşteri Hizmetleri

Kasım ayında 9.415 yeni müşteri ilk alışverişini yapmıştır. Ay içinde alışveriş yapan müşterilerin yüzde 41'i daha önce de sitemizden alışveriş yapmış müşterilerdir. Müşteri hizmetlerine telefon, e-posta ve canlı destek kanallarından toplam 6.284 talep ulaşmıştır. Taleplerin büyük bölümü kargo takibi ve iade süreciyle ilgilidir. Canlı destek kanalında bekleme süreleri kampanya haftasında uzamış, bu dönemde geçici olarak ek temsilci görevlendirilmiştir.

Müşteri yorumları incelendiğinde, hızlı teslimat ve ürün açıklamalarının ayrıntılı olması en çok övülen konular arasında yer almaktadır. Olumsuz yorumların ise büyük ölçüde kampanya haftasındaki kargo gecikmelerinden ve iade bedellerinin hesaba geç yansımasından kaynaklandığı görülmektedir. İade bedellerinin müşteri hesabına aktarılma süresinin kısaltılması için ödeme kuruluşuyla görüşmeler sürmektedir. Ayrıca müşterilerin sipariş durumunu canlı destek temsilcisine bağlanmadan öğrenebilmesi için mobil uygulamaya ayrıntılı kargo takip ekranı eklenmesi planlanmaktadır.

7. Sorunlar ve Öneriler

Kampanya haftasında kargo kapasitesinin yetersiz kalması, müşteri memnuniyetini olumsuz etkileyen başlıca sorundur. Önümüzdeki kampanyalar için en az bir kargo firmasıyla daha anlaşma yapılması önerilmektedir. Ayrıca giyim kategorisindeki yüksek iade oranının düşürülmesi için beden öneri aracının devreye alınması ve iade edilen ürünlerin yeniden satışa hazırlanma süresinin kısaltılması gerekmektedir.

8. Aralık Ayı Hedefleri

Aralık ayında yılbaşı alışverişlerinin etkisiyle net satışların 42 milyon TL'ye ulaşması hedeflenmektedir. Bu hedef doğrultusunda hediye paketleme hizmetinin tüm kategorilere yaygınlaştırılması, yılbaşından önce teslim edilecek siparişler için son sipariş tarihinin 27.12.2026 olarak ilan edilmesi ve depo personelinin geçici olarak artırılması planlanmaktadır.
"""

ALTIN = ("Çınaraltı Dijital Ticaret kasımda 48.630 sipariş aldı (ekimde 41.920); net satış 37,8 milyon TL ile ekimdeki "
         "31,2 milyon TL'nin üzerine çıktı. Siparişlerin %68'i mobil kanallardan geldi, dönüşüm oranı %2,4'ten %2,7'ye "
         "yükseldi. Elektronik 14,6 milyon TL ile en büyük kategori oldu. 24–30 Kasım'daki Fırsat Haftası'nda 16.270 "
         "sipariş alındı, ancak kargo kapasitesi zorlandı. İade oranı %7,4 oldu; başlıca neden giyimde beden uyumsuzluğu. "
         "Ortalama teslim süresi 2,3 günden 1,9 güne indi. Aralık hedefi 42 milyon TL net satış. Öneriler: ek bir kargo "
         "firmasıyla anlaşma ve beden öneri aracı.")

OGELER.append({
    "id": "OZ-12",
    "tur": "e-ticaret firması aylık satış raporu",
    "rapor": RAPOR,
    "ana_bulgular": [
        {"sayi": "48.630", "kelime": ["sipariş"]},
        {"sayi": "37,8 milyon", "kelime": ["satış", "ciro", "gelir"]},
        {"sayi": "68", "kelime": ["mobil"]},
        {"sayi": "16.270", "kelime": ["fırsat", "kampanya", "indirim"]},
        {"sayi": "7,4", "kelime": ["iade"]},
    ],
    "altin_ozet": ALTIN,
})

# ------------------------------------------------------------------ OZ-13
RAPOR = """YEŞİLVADİ DÖKÜM VE MAKİNE SANAYİ A.Ş.
Üretim Müdürlüğü ve Kalite Güvence Birimi
2026 Yılı Üçüncü Çeyrek Üretim ve Kalite Raporu (Temmuz–Eylül 2026)

1. Genel Değerlendirme

Üçüncü çeyrekte fabrikamız, otomotiv yan sanayi müşterilerinden gelen siparişlerin artmasıyla yüksek bir tempoda çalışmıştır. Bu raporda çeyrek boyunca gerçekleştirilen üretim, kapasite kullanımı, kalite göstergeleri, iş sağlığı ve güvenliği verileri ile dördüncü çeyrek için planlanan iyileştirmeler özetlenmektedir. Veriler üretim takip sisteminden, kalite kontrol kayıtlarından ve bakım biriminin arıza formlarından derlenmiştir. Karşılaştırmalar, aksi belirtilmedikçe ikinci çeyrekle yapılmıştır.

2. Üretim Hacmi ve Kapasite

Çeyrek boyunca toplam 284.500 adet parça üretilmiştir. İkinci çeyrekte üretilen parça sayısı 261.300 idi. Üretimin 162.800 adedi döküm hattında, 121.700 adedi talaşlı işleme hattında gerçekleştirilmiştir. Döküm hattında fren diski ve pompa gövdesi, talaşlı işleme hattında ise mil ve flanş grubu parçalar ağırlıktadır. Üretimde 1.960 ton pik ve çelik hammadde kullanılmıştır. Sevkiyatların yüzde 46'sı ihracat siparişlerinden oluşmuş, ihracatın büyük bölümü Avrupa'daki iki ana müşteriye yapılmıştır.

Kapasite kullanım oranı %83 olarak gerçekleşmiştir. Yıllık üretim planında bu çeyrek için öngörülen oran %88 idi. Plandan sapmanın başlıca nedeni, aşağıda ayrıntıları verilen plansız duruşlardır. Kullanılabilirlik, performans ve kaliteyi birlikte gösteren genel ekipman etkinliği (OEE) ise yüzde 71,5 olarak ölçülmüştür.

3. Duruşlar ve Bakım

Çeyrek boyunca hatlarda toplam 186 saat plansız duruş yaşanmıştır. Bu sürenin 74 saati, talaşlı işleme hattındaki en eski CNC tezgâhının ağustos ayında yaşadığı iş mili arızasından kaynaklanmıştır. Yedek parçanın yurt dışından tedarik edilmesi gerektiği için tezgâh yaklaşık on gün devre dışı kalmıştır. Kalan duruşlar, kalıp değişimlerindeki gecikmelerden ve elektrik kesintilerinden kaynaklanmıştır. Önleyici bakım planına genel olarak uyulmuş, planlı bakım faaliyetleri hafta sonlarına kaydırılarak üretime etkisi azaltılmıştır.

4. Kalite Göstergeleri

Çeyrek boyunca 7.397 adet parça hurdaya ayrılmış, hurda oranı yüzde 2,6 olmuştur. İkinci çeyrekte bu oran yüzde 3,4 idi. Hurdadaki düşüşte, döküm hattında kum hazırlama parametrelerinin yeniden ayarlanması ve gaz boşluğu hatalarının azaltılması belirleyici olmuştur. Müşterilere sevk edilen parçalarda milyon parça başına hatalı parça sayısı 412 olarak hesaplanmıştır.

Çeyrek içinde müşterilerden 14 kalite şikâyeti alınmıştır. Bir önceki çeyrekte alınan şikâyet sayısı 23'tü. Şikâyetlerin çoğu, talaşlı işleme hattında ölçü toleransı dışında kalan parçalarla ilgilidir. Tüm şikâyetler için kök neden analizi yapılmış ve düzeltici faaliyetler başlatılmıştır. Kalite yönetim sisteminin gözetim denetimi 18 Eylül 2026 tarihinde tamamlanmış, denetimde iki küçük uygunsuzluk tespit edilmiş ve bunlar için düzeltici faaliyet planı hazırlanmıştır.

5. Maliyet ve Enerji

Çeyrekte parça başına ortalama üretim maliyeti 38,6 TL olarak hesaplanmıştır. Fabrikanın elektrik tüketimi 1,42 milyon kWh olmuştur. Enerji maliyetlerindeki artış, döküm hattındaki ergitme ocaklarının gece tarifesinde daha yoğun çalıştırılmasıyla kısmen dengelenmiştir.

6. İş Sağlığı ve Güvenliği

Çeyrek boyunca üç iş kazası yaşanmış, bu kazalar nedeniyle toplam 19 iş günü kaybı olmuştur. Kazaların ikisi malzeme taşıma sırasında, biri ise taşlama işleminde meydana gelmiştir. Kazaların ardından ilgili bölümlerde ek iş güvenliği eğitimleri verilmiş, taşlama tezgâhlarının koruyucuları yenilenmiştir. Ramak kala olay bildirimlerinin artırılması amacıyla vardiya başlangıçlarında kısa güvenlik toplantıları yapılmaya başlanmış, çalışanların bildirim yaparken çekinmemesi için bildirim formu sadeleştirilmiştir. Döküm hattında sıcak metalle çalışan personelin koruyucu donanımları gözden geçirilmiş, yıpranan ekipmanlar yenileriyle değiştirilmiştir.

Yaz aylarında döküm hattındaki yüksek sıcaklık, çalışanların verimini ve sağlığını olumsuz etkileyen önemli bir etken olmuştur. Bu nedenle hatta ek havalandırma fanları kurulmuş, sıcak saatlerde mola sıklığı artırılmış ve çalışma alanlarına soğuk su istasyonları yerleştirilmiştir. Çalışanlarla yapılan görüşmelerde bu önlemlerin olumlu karşılandığı, ancak ergitme ocaklarının çevresinde sıcaklığın hâlâ yüksek kaldığı belirtilmiştir.

7. Sorunlar ve Öneriler

Eski CNC tezgâhlarının arıza sıklığı, kapasite kullanım hedeflerinin tutturulmasını zorlaştırmaktadır. Kritik yedek parçaların yurt içinde stokta tutulması ve en eski iki tezgâhın yenilenmesi için bir yatırım planı hazırlanması önerilmektedir. Ayrıca ölçü toleransı kaynaklı şikâyetlerin azaltılması amacıyla talaşlı işleme hattında son kontrol adımına otomatik ölçüm cihazı eklenmesi gerekmektedir.

8. Dördüncü Çeyrek Planı

Dördüncü çeyrekte döküm hattına alınacak yeni indüksiyon ocağı için 12,4 milyon TL yatırım yapılması planlanmaktadır. Ocağın 15.01.2027 tarihinde devreye alınması öngörülmektedir. Bu dönemde hurda oranının yüzde 2,2'nin altına indirilmesi ve plansız duruşların yarı yarıya azaltılması hedeflenmektedir.
"""

ALTIN = ("Yeşilvadi Döküm, 2026'nın üçüncü çeyreğinde 284.500 parça üretti (ikinci çeyrekte 261.300). Kapasite kullanımı "
         "%88'lik planın altında, %83'te kaldı; genel ekipman etkinliği (OEE) %71,5 ölçüldü. Bunun başlıca nedeni 186 "
         "saatlik plansız duruş; bunun 74 saati eski bir CNC tezgâhının arızasından kaynaklandı. Hurda oranı %3,4'ten "
         "%2,6'ya indi. Müşteri şikâyeti 23'ten 14'e geriledi. Üç iş kazasında 19 iş günü kaybedildi. Dördüncü çeyrekte "
         "yeni indüksiyon ocağına 12,4 milyon TL yatırım planlanıyor. Öneriler: kritik yedek parçaların stokta tutulması, "
         "en eski iki tezgâhın yenilenmesi ve son kontrole otomatik ölçüm eklenmesi.")

OGELER.append({
    "id": "OZ-13",
    "tur": "fabrika üretim ve kalite raporu",
    "rapor": RAPOR,
    "ana_bulgular": [
        {"sayi": "284.500", "kelime": ["üret", "parça"]},
        {"sayi": "71,5", "kelime": ["etkinli", "oee"]},
        {"sayi": "186", "kelime": ["duruş", "arıza"]},
        {"sayi": "2,6", "kelime": ["hurda", "fire"]},
        {"sayi": "14", "kelime": ["şikâyet", "şikayet"]},
    ],
    "altin_ozet": ALTIN,
})

# ------------------------------------------------------------------ OZ-14
RAPOR = """KARAÇAM ÜNİVERSİTESİ
Öğrenci İşleri Daire Başkanlığı
2026–2027 Eğitim-Öğretim Yılı Güz Dönemi Raporu

1. Genel Değerlendirme

Bu rapor, 2026–2027 eğitim-öğretim yılı güz döneminin ilk aylarına ilişkin kayıt, ders seçimi, öğrenci hareketleri ve belge işlemlerini özetlemek amacıyla hazırlanmıştır. Veriler öğrenci bilgi sisteminden 31 Ekim 2026 itibarıyla alınmıştır. Bu dönem, yeni öğrenci bilgi sisteminin bütün işlemlerde kullanıldığı ilk dönem olması bakımından ayrıca önem taşımaktadır. Karşılaştırmalar, aksi belirtilmedikçe geçen yılın güz dönemiyle yapılmıştır.

2. Öğrenci Sayıları

Güz dönemi itibarıyla üniversitemizde kaydı aktif olan öğrenci sayısı 21.840'tır. Geçen yılın güz döneminde bu sayı 20.915 idi. Aktif öğrencilerin 17.230'u lisans, 2.410'u önlisans, 2.200'ü lisansüstü programlarda öğrenim görmektedir. Lisansüstü programlarda en fazla öğrenci işletme, inşaat mühendisliği ve eğitim bilimleri alanlarındadır. Üniversitemizde kayıtlı uluslararası öğrenci sayısı 1.137'ye ulaşmıştır; bu öğrencilerin çoğunluğu komşu ülkelerden gelmektedir.

3. Yeni Kayıtlar

Merkezî yerleştirme sonuçlarına göre üniversitemize 4.620 aday yerleştirilmiş, bunlardan 4.388'i kesin kaydını yaptırmıştır. Kesin kayıt oranı yaklaşık yüzde 95 olmuştur. Kayıtlar 8–12 Eylül tarihleri arasında çevrim içi olarak ve fakültelerde kurulan kayıt masalarında yapılmıştır. Kayıt yaptırmayan adayların büyük bölümünün ek yerleştirmeyle başka bir üniversiteye yerleştiği tahmin edilmektedir. Ek yerleştirmenin ardından boş kalan kontenjanların neredeyse tamamı dolmuştur.

4. Öğrenci Hareketleri

Kurum içi ve kurumlar arası yatay geçiş için 312 başvuru alınmış, bunlardan 148'i kabul edilmiştir. Çift anadal programına bu dönem 96 öğrenci kabul edilmiştir. Sağlık, askerlik ve maddi gerekçelerle 205 öğrenci kayıt dondurmuştur; geçen güz döneminde kayıt donduran öğrenci sayısı 171 idi. Kayıt dondurma başvurularının en sık gerekçesi maddi güçlüklerdir. Yaz okulu ve eylül ayındaki tek ders sınavlarının ardından 618 öğrenci mezuniyet hakkı kazanmıştır.

5. Ders Kaydı ve Danışmanlık

Ders kayıtları yeni öğrenci bilgi sistemi üzerinden yapılmıştır. Ders kaydı yapan öğrencilerin yüzde 92,6'sının ders seçimi, danışman onayı süresi içinde tamamlanmıştır. Ders kaydı haftasının ilk gününde sistemde yaşanan yoğunluk nedeniyle kayıt süresi iki gün uzatılmıştır. Kontenjanı dolan seçmeli dersler için açılan ek şubelerle öğrencilerin mağduriyeti büyük ölçüde giderilmiştir.

Yeni bilgi sistemine geçiş sürecinde danışman öğretim üyelerine yönelik tanıtım toplantıları düzenlenmiş, sık sorulan sorular için kısa bir kullanım rehberi hazırlanarak üniversitenin internet sayfasında yayımlanmıştır. Buna karşın bazı danışmanların onay ekranını geç fark etmesi nedeniyle birkaç bölümde ders seçimleri son güne kalmıştır. Öğrencilerden gelen geri bildirimlerde, sistemin mobil cihazlarda yavaş çalıştığı ve ders programı çakışmalarının yeterince açık gösterilmediği belirtilmiştir. Bu geri bildirimler yazılım firmasına iletilmiş, gerekli düzeltmelerin bahar dönemi ders kaydından önce tamamlanması istenmiştir.

Danışmanlık hizmetlerinin niteliğini artırmak amacıyla birinci sınıf öğrencilerine yönelik uyum haftası etkinlikleri düzenlenmiştir. Bu etkinliklerde öğrencilere kütüphane, sağlık, kültür ve spor hizmetleri tanıtılmış, öğrenci topluluklarının tanıtım stantları kurulmuştur. Uyum haftasına katılım beklenenin üzerinde olmuş, özellikle başka şehirlerden gelen öğrencilerin barınma ve ulaşım konusundaki soruları yanıtlanmıştır.

6. Belge İşlemleri

Dönemin ilk iki ayında öğrenci belgesi, transkript ve benzeri belgeler için 9.740 talep karşılanmıştır. Taleplerin büyük bölümü çevrim içi olarak alınmış ve ortalama 1,4 günde sonuçlandırılmıştır. Islak imzalı belge taleplerinin ise ağırlıklı olarak yurt dışı başvurularında ve burs veren kurumlara sunulmak üzere istendiği görülmüştür.

7. Öğrenim Ücretleri ve Burslar

Güz dönemi için ikinci öğretim, uzaktan eğitim ve uluslararası öğrenci öğrenim ücretlerinden 46,3 milyon TL tahsil edilmiştir. Ücretini süresi içinde ödemeyen öğrencilere hatırlatma bildirimleri gönderilmiştir. Bu dönem 1.865 öğrenciye üniversitemiz kaynaklarından kısmi burs ya da yemek bursu sağlanmıştır. Burs başvuruları bu dönem ilk kez tamamen çevrim içi olarak alınmış, başvuru belgelerinin sisteme yüklenmesiyle evrak teslimi için fakültelere gelme zorunluluğu kaldırılmıştır. Başvuruların değerlendirilmesinde ailenin gelir durumu, kardeş sayısı ve öğrencinin barınma koşulları dikkate alınmıştır. Değerlendirme sonuçlarına itiraz eden öğrencilerin başvuruları burs komisyonunca yeniden incelenmiştir.

8. Sorunlar ve Öneriler

Ders kaydı haftasındaki sistem yoğunluğu, yeni öğrenci bilgi sisteminin kapasitesinin artırılması gerektiğini göstermiştir. Bahar dönemi ders kayıtlarının fakültelere göre farklı günlere yayılması önerilmektedir. Kayıt dondurma sayısındaki artış dikkate alınarak maddi güçlük yaşayan öğrencilere yönelik burs ve kısmi zamanlı çalışma imkânlarının genişletilmesi gerekmektedir. Ayrıca uluslararası öğrencilerin kayıt ve oturma izni işlemlerinde yaşadıkları gecikmelerin azaltılması için tek noktadan hizmet veren bir danışma masası kurulması planlanmaktadır.

9. Dönem Sonu Takvimi

Güz dönemi yarıyıl sonu sınavları 05.01.2027 – 16.01.2027 tarihleri arasında yapılacaktır. Not girişlerinin sınavların bitiminden itibaren en geç bir hafta içinde tamamlanması planlanmaktadır.
"""

ALTIN = ("Karaçam Üniversitesinde güz dönemi itibarıyla aktif öğrenci sayısı 21.840 (geçen güz 20.915); bunların 1.137'si "
         "uluslararası öğrenci. Yerleştirilen 4.620 adaydan 4.388'i kesin kayıt yaptırdı, kayıt oranı yaklaşık %95. Yatay "
         "geçiş için yapılan 312 başvurudan 148'i kabul edildi. Kayıt donduran öğrenci sayısı 171'den 205'e yükseldi; "
         "başlıca gerekçe maddi güçlük. Öğrenim ücretlerinden 46,3 milyon TL tahsil edildi, 1.865 öğrenciye burs verildi. "
         "Ders kaydı haftasında sistemde yoğunluk yaşandı. Öneriler: bahar kayıtlarının fakültelere göre farklı günlere "
         "yayılması ve burs imkânlarının genişletilmesi. Yarıyıl sonu sınavları 05.01.2027'de başlıyor.")

OGELER.append({
    "id": "OZ-14",
    "tur": "üniversite öğrenci işleri dönem raporu",
    "rapor": RAPOR,
    "ana_bulgular": [
        {"sayi": "21.840", "kelime": ["öğrenci", "aktif"]},
        {"sayi": "4.388", "kelime": ["kayıt", "kaydı", "yerleş"]},
        {"sayi": "1.137", "kelime": ["uluslararası", "yabancı"]},
        {"sayi": "205", "kelime": ["dondur"]},
        {"sayi": "46,3 milyon", "kelime": ["tahsil", "ücret", "harç"]},
    ],
    "altin_ozet": ALTIN,
})

# ------------------------------------------------------------------ OZ-15
RAPOR = """AKDERE BELEDİYESİ
Ulaşım Hizmetleri Müdürlüğü
Ekim 2026 Toplu Taşıma Yolcu İstatistikleri Raporu

1. Genel Değerlendirme

Ekim ayı, okulların ve üniversitelerin tam kapasiteyle eğitime başlaması nedeniyle toplu taşıma talebinin belirgin biçimde arttığı bir ay olmuştur. Bu raporda belediyemize bağlı otobüs, tramvay ve deniz otobüsü hizmetlerinin yolcu sayıları, sefer performansı, gelirleri ve vatandaş geri bildirimleri özetlenmektedir. Yolcu verileri elektronik kart doğrulama cihazlarından, sefer verileri araç takip sisteminden alınmıştır. Karşılaştırmalar, aksi belirtilmedikçe eylül ayıyla yapılmıştır.

2. Yolcu Sayıları

Ekim ayında tüm toplu taşıma türlerinde toplam 6,84 milyon biniş gerçekleşmiştir. Eylül ayında biniş sayısı 6,12 milyon, geçen yılın ekim ayında ise 6,35 milyon idi. Binişlerin 4,26 milyonu belediye otobüslerinde, 1,95 milyonu tramvay hattında, 630 bini ise deniz otobüslerinde gerçekleşmiştir. Tramvay hattındaki yolcu artışı, üniversite kampüsüne uzanan yeni durakların açılmasıyla ilişkilidir.

Hafta içi günlerde ortalama günlük yolcu sayısı 241.300, hafta sonu günlerinde ise 158.600 olmuştur. Sabah 07:00–09:00 ve akşam 17:00–19:00 saatleri arasındaki yoğunluk, özellikle şehir merkezi ile kampüs arasında çalışan hatlarda kapasite sorununu gündeme getirmiştir. En çok yolcu taşıyan hat, ay boyunca 412.700 yolcuyla Gar–Kampüs otobüs hattı olmuştur.

3. Yolcu Profili

Elektronik kart verilerine göre binişlerin %34'ü indirimli öğrenci kartıyla yapılmıştır. 65 yaş ve üzeri vatandaşların ücretsiz kartlarıyla yapılan binişlerin payı ise %11 olmuştur. Ay içinde 12.450 yeni kişiye özel kart düzenlenmiş, bunların büyük bölümü yeni kayıt yaptıran üniversite öğrencilerine verilmiştir.

4. Filo ve Sefer Performansı

Belediyemizin otobüs filosunda 286 araç bulunmaktadır. Ay boyunca araçların hizmete hazır olma oranı günlük ortalama yüzde 93 olmuştur. Sefere çıkamayan araçların çoğu, yedek parça bekleyen eski model körüklü otobüslerdir. Planlanan seferlerin %87,2'si tarifedeki saatinde başlamıştır. Zamanında kalkış oranındaki kayıpların başlıca nedeni, şehir merkezindeki altyapı kazıları sırasında yaşanan trafik sıkışıklığıdır.

Gece çalışan vardiyalı işçilerin ve hastane personelinin talepleri doğrultusunda 06.10.2026 tarihinde hizmete giren gece otobüsü hattında, ayın kalan günlerinde 37.900 yolcu taşınmıştır.

5. Gelirler

Ekim ayında toplu taşıma bilet ve kart dolum gelirleri 58,7 milyon TL olarak gerçekleşmiştir. Gelirin büyük bölümü elektronik kart dolumlarından elde edilmiş, temassız banka kartıyla ödeme seçeneğinin payı ise her ay artmaya devam etmiştir. Ücretsiz ve indirimli binişlerin oluşturduğu gelir kaybı, belediye bütçesinden ayrılan sosyal destek ödeneğiyle karşılanmaktadır.

6. Vatandaş Geri Bildirimleri

Ay içinde Beyaz Masa ve çağrı hattı üzerinden toplu taşıma hizmetleriyle ilgili 1.318 şikâyet ve öneri alınmıştır. Başvuruların en sık konusu sefer sıklığının yetersizliği ve araçlardaki kalabalıktır; bunu şoför davranışları ve durak yerleriyle ilgili başvurular izlemektedir. Başvuruların büyük bölümü ilgili birimlere iletilerek yanıtlanmıştır.

Şoför davranışlarıyla ilgili başvurular tek tek incelenmiş, gerekli görülen durumlarda ilgili sürücülerle görüşülmüştür. Sürücülerin yolculara karşı tutumu, güvenli sürüş ve engelli yolculara yardım konularında hizmet içi eğitim programı başlatılmıştır. Durak yerleriyle ilgili başvurularda ise özellikle yeni yerleşim alanlarında yürüme mesafesinin uzunluğu ve bazı durakların sundurmasız olması dile getirilmiştir. Bu durakların yeniden düzenlenmesi için Fen İşleri Müdürlüğüyle ortak bir çalışma başlatılmıştır.

Yolcuların hat ve sefer bilgilerine daha kolay ulaşabilmesi için mobil uygulamaya otobüslerin anlık konumunu gösteren bir özellik eklenmiştir. Uygulamanın kullanımı ay boyunca artış göstermiş, ancak yaşlı yolcuların önemli bir bölümünün bu bilgilere erişemediği görülmüştür. Bu nedenle durak ekranları ve sesli anons sistemleri yaşlı yolcular için hâlâ büyük önem taşımaktadır.

Engelli yolcuların toplu taşımaya erişimi konusunda da çalışmalar sürdürülmüştür. Filodaki alçak tabanlı otobüslerin rampaları düzenli olarak kontrol edilmiş, arızalı rampalar onarılmıştır. Tramvay duraklarında görme engelli yolcular için hissedilebilir yüzeylerin eksik olduğu noktalar belirlenmiş ve bu eksiklerin giderilmesi için iş programı hazırlanmıştır. Engelli dernekleriyle yapılan toplantıda, sürücülerin rampa kullanımı konusundaki duyarlılığının artırılması talep edilmiştir.

7. Sorunlar ve Öneriler

Şehir merkezi ile kampüs arasındaki hatlarda zirve saatlerdeki kapasite yetersizliği, en önemli sorun olarak öne çıkmaktadır. Bu hatlarda zirve saatlerde sefer sıklığının artırılması ve körüklü otobüslerin bu hatlara kaydırılması önerilmektedir. Eski otobüslerin yedek parça sorunu nedeniyle filonun yenilenmesine yönelik bir plan hazırlanması gerekmektedir. Ayrıca altyapı kazılarının ulaşım birimiyle eş güdüm içinde planlanması, zamanında kalkış oranını iyileştirecektir.

8. Kasım Ayı Planı

Kasım ayında Gar–Kampüs hattına zirve saatlerde altı ek sefer eklenmesi ve yolcu bilgilendirme ekranlarının 40 durağa daha yaygınlaştırılması planlanmaktadır. Ayrıca kış koşullarına hazırlık kapsamında tüm otobüslerin ısıtma sistemleri ve lastikleri kontrol edilecektir.
"""

ALTIN = ("Akdere Belediyesi toplu taşımasında ekimde 6,84 milyon biniş gerçekleşti (eylülde 6,12 milyon, geçen yıl ekimde "
         "6,35 milyon). Binişlerin 4,26 milyonu otobüslerde, 1,95 milyonu tramvayda yapıldı. Hafta içi günlük ortalama "
         "241.300 yolcu taşındı; binişlerin %34'ü öğrenci kartıyla. Seferlerin %87,2'si zamanında kalktı; gecikmelerin "
         "başlıca nedeni altyapı kazılarının yol açtığı trafik. Bilet ve kart dolum gelirleri 58,7 milyon TL oldu. "
         "Toplu taşımayla ilgili 1.318 şikâyet ve öneri alındı; en sık konular sefer yetersizliği ve kalabalık. "
         "Öneriler: merkez–kampüs hatlarında zirve saatlerde sefer sıklığının artırılması ve filo yenileme planı.")

OGELER.append({
    "id": "OZ-15",
    "tur": "belediye toplu taşıma yolcu istatistikleri",
    "rapor": RAPOR,
    "ana_bulgular": [
        {"sayi": "6,84 milyon", "kelime": ["biniş", "yolcu"]},
        {"sayi": "4,26 milyon", "kelime": ["otobüs"]},
        {"sayi": "87,2", "kelime": ["zaman", "tarife", "dakik"]},
        {"sayi": "58,7 milyon", "kelime": ["gelir", "bilet"]},
        {"sayi": "1.318", "kelime": ["şikâyet", "şikayet", "başvuru"]},
    ],
    "altin_ozet": ALTIN,
})

# ------------------------------------------------------------------ OZ-16
RAPOR = """ÇAMLITEPE 3 NO'LU AİLE SAĞLIĞI MERKEZİ
2026 Yılı Üçüncü Çeyrek Aşılama, Muayene ve İzlem Raporu (Temmuz–Eylül 2026)

1. Genel Değerlendirme

Bu rapor, merkezimizde görev yapan dört aile hekimliği biriminin üçüncü çeyrekte yürüttüğü muayene, aşılama, izlem ve tarama hizmetlerini özetlemek amacıyla İlçe Sağlık Müdürlüğüne sunulmak üzere hazırlanmıştır. Veriler aile hekimliği bilgi sisteminden ve merkezimizin aşı kayıt defterlerinden derlenmiştir. Merkezimize kayıtlı nüfus, çeyrek sonu itibarıyla 9.860 kişidir. Karşılaştırmalar, aksi belirtilmedikçe ikinci çeyrekle yapılmıştır.

2. Poliklinik Hizmetleri

Çeyrek boyunca merkezimizde toplam 14.275 poliklinik muayenesi yapılmıştır. İkinci çeyrekte muayene sayısı 12.940 idi. Hekim başına günlük ortalama muayene sayısı yaklaşık 55 olmuştur. Yaz aylarında ishal ve sıcak çarpması kaynaklı başvurular, eylül ayında ise okulların açılmasıyla birlikte üst solunum yolu enfeksiyonları öne çıkmıştır. Muayene edilen hastaların yüzde 4,8'i ileri tetkik veya tedavi için hastanelere sevk edilmiştir. Merkezimizde alınan 2.364 kan ve idrar numunesi ilçe laboratuvarına gönderilmiştir.

Yatağa bağımlı ve evden çıkamayan hastalarımıza yönelik olarak 57 ev ziyareti yapılmıştır. Bu ziyaretlerde ilaç düzenlemesi, yara bakımı ve kronik hastalık izlemi gerçekleştirilmiştir.

3. Bebek ve Çocuk Aşılamaları

Çeyrek boyunca 0–2 yaş grubundaki bebek ve çocuklara toplam 1.486 doz aşı uygulanmıştır. Aşı takvimine uyum oranı %97,3 olarak gerçekleşmiştir. Aşısı geciken çocukların aileleri telefonla aranmış, bu çocukların çoğunun aşıları iki hafta içinde tamamlanmıştır. Aşı reddi bildirilen 13 aileyle görüşmeler yapılmış, bu ailelerin bir kısmı görüşmelerin ardından aşıyı kabul etmiştir. Eylül ayında okulların açılmasıyla birlikte ilkokul birinci ve sekizinci sınıf öğrencilerine okullarda toplam 612 doz aşı uygulanmıştır.

4. Erişkin Aşılamaları

Gebelere ve erişkinlere yönelik tetanos-difteri aşılaması kapsamında 74 doz aşı yapılmıştır. Mevsimsel grip aşısı uygulaması 22.09.2026 tarihinde başlamış, eylül sonuna kadar öncelikli risk gruplarına 438 doz grip aşısı uygulanmıştır. Grip aşısında öncelik 65 yaş ve üzeri kişilere, kronik hastalığı olanlara, gebelere ve sağlık çalışanlarına verilmiştir. Aşı dolabının sıcaklık kayıtları her gün iki kez kontrol edilmiş, soğuk zincirde herhangi bir kırılma yaşanmamıştır.

5. İzlem ve Taramalar

Çeyrek boyunca 196 gebe izlemi ile 1.032 bebek ve çocuk izlemi yapılmıştır. Gebe izlemlerinde riskli olarak değerlendirilen gebeler kadın doğum polikliniklerine yönlendirilmiştir. Kanser taramaları kapsamında 143 kadına rahim ağzı kanseri taraması yapılmış, 88 kadın mamografi için kanser erken teşhis merkezine yönlendirilmiştir. Kalın bağırsak kanseri taraması için dağıtılan test kitlerinin geri dönüş oranının düşük kalması dikkat çekmektedir.

Kronik hastalık izlemleri kapsamında diyabet, hipertansiyon ve kalp hastalığı tanılı hastaların düzenli kontrolleri sürdürülmüştür. Kontrollerine gelmeyen hastalar telefonla aranarak randevu verilmiş, ilaçlarını düzenli kullanmayan hastalara beslenme ve ilaç kullanımı konusunda danışmanlık yapılmıştır. Yaz aylarında sıcak havanın yaşlı ve kronik hastalar üzerindeki etkilerine karşı bilgilendirme yapılmış, sıvı tüketimi ve güneşten korunma konularında broşürler dağıtılmıştır.

6. Hizmet Koşulları

Merkezimizde görev yapan hekim ve aile sağlığı çalışanlarının yıllık izinleri yaz aylarına yayılmış, izin dönemlerinde birimler birbirinin hastalarına hizmet vermiştir. Bu düzenleme hizmetin aksamasını önlemiş, ancak izin dönemlerinde bekleme süreleri uzamıştır. Merkezimizin bekleme salonu yoğun günlerde yetersiz kalmakta, hastaların bir bölümü koridorda beklemek zorunda kalmaktadır. Binanın engelli erişimine uygun hâle getirilmesi için belediyeye yapılan başvuru sonucunda girişe rampa yapılmış, ancak asansör eksikliği sürmektedir.

Hasta memnuniyetini ölçmek amacıyla bekleme salonuna görüş ve öneri kutusu yerleştirilmiştir. Kutudan çıkan görüşlerde hekim ve hemşirelerin ilgisinden genel olarak memnun olunduğu, buna karşın telefonla randevu almanın zor olduğu ve bekleme sürelerinin uzun bulunduğu belirtilmiştir. Telefon hattının yoğun saatlerde meşgul kalması nedeniyle çevrim içi randevu kullanımının yaygınlaştırılması için hastalara bilgilendirme yapılmaktadır.

7. Sorunlar ve Öneriler

Eylül ayında artan hasta yoğunluğu, randevu sisteminde bekleme sürelerinin uzamasına yol açmıştır. Sabah saatlerindeki yoğunluğun azaltılması için kronik hastalık kontrollerinin öğleden sonra randevulu olarak yapılması önerilmektedir. Merkezimizdeki tek aşı dolabının kapasitesi grip aşısı döneminde yetersiz kalmaktadır; ikinci bir aşı dolabının temin edilmesi gerekmektedir. Ayrıca tarama testlerinin geri dönüş oranını artırmak için kısa mesajla hatırlatma yapılması planlanmaktadır.

8. Dördüncü Çeyrek Hedefleri

Dördüncü çeyrekte grip aşısı uygulamalarının sürdürülerek toplam 1.200 dozun üzerine çıkılması, aşı takvimine uyum oranının yüzde 98'in üzerine taşınması ve aşı reddi bildirilen ailelerle görüşmelerin tamamlanması hedeflenmektedir. Kış aylarında artması beklenen solunum yolu enfeksiyonları için hasta bilgilendirme broşürlerinin bekleme salonunda dağıtılması da planlanmaktadır.
"""

ALTIN = ("Çamlıtepe 3 No'lu Aile Sağlığı Merkezinde üçüncü çeyrekte 14.275 muayene yapıldı (ikinci çeyrekte 12.940); "
         "hastaların %4,8'i hastanelere sevk edildi. 0–2 yaş grubuna 1.486 doz bebek aşısı uygulandı ve aşı takvimine "
         "uyum %97,3 oldu. Okullarda 612 doz aşı yapıldı. 22.09.2026'da başlayan grip aşısı uygulamasında eylül sonuna "
         "kadar 438 doz uygulandı. Kayıtlı nüfus 9.860 kişi. Aşı reddi bildirilen 13 aileyle görüşüldü. Sorunlar: eylülde "
         "artan hasta yoğunluğu ve grip döneminde yetersiz kalan tek aşı dolabı. Öneriler: ikinci bir aşı dolabı alınması "
         "ve kronik hasta kontrollerinin öğleden sonraya kaydırılması.")

OGELER.append({
    "id": "OZ-16",
    "tur": "aile sağlığı merkezi aşılama ve muayene raporu",
    "rapor": RAPOR,
    "ana_bulgular": [
        {"sayi": "14.275", "kelime": ["muayene"]},
        {"sayi": "1.486", "kelime": ["bebek", "doz"]},
        {"sayi": "97,3", "kelime": ["takvim", "uyum"]},
        {"sayi": "438", "kelime": ["grip"]},
        {"sayi": "4,8", "kelime": ["sevk"]},
    ],
    "altin_ozet": ALTIN,
})

# ------------------------------------------------------------------ OZ-17
RAPOR = """ILICAKÖY BELEDİYESİ
İtfaiye Müdürlüğü
2025 Yılı Faaliyet Raporu

1. Genel Değerlendirme

2025 yılı, uzun süren yaz kuraklığı ve sonbaharda yaşanan şiddetli yağışlar nedeniyle itfaiye ekiplerimiz için yoğun bir yıl olmuştur. Bu raporda müdürlüğümüzün yıl boyunca müdahale ettiği olaylar, müdahale süreleri, eğitim ve denetim faaliyetleri, personel ve araç durumu ile bütçe gerçekleşmeleri özetlenmektedir. Veriler olay kayıt sisteminden ve müdürlük arşivinden derlenmiştir. Karşılaştırmalar, aksi belirtilmedikçe 2024 yılıyla yapılmıştır.

2. Olaylar ve Müdahaleler

Yıl boyunca ekiplerimiz toplam 3.946 olaya müdahale etmiştir. 2024 yılında müdahale edilen olay sayısı 3.512 idi. Olayların 1.738'i yangın, 1.596'sı kurtarma, 241'i su baskını olaylarıdır; kalan 371 olay ise yanlış ihbar, gaz kaçağı ve benzeri diğer olaylardan oluşmaktadır.

Yangınların 486'sı konutlarda, 702'si orman, otluk ve tarım arazilerinde çıkmıştır. Otluk alan yangınlarının büyük bölümü temmuz ve ağustos aylarında, anız yakma ve dikkatsizlik sonucunda meydana gelmiştir. Kurtarma olaylarının önemli bir kısmını trafik kazaları, asansörde mahsur kalma ve hayvan kurtarma olayları oluşturmaktadır. Ekim ayındaki sağanak yağışlarda tek bir gün içinde 63 su baskını ihbarına müdahale edilmiştir.

Yıl boyunca ekiplerimiz tarafından 214 kişi yangın, kaza ve diğer tehlikeli durumlardan sağ olarak kurtarılmıştır. Olaylarda 9 kişi hayatını kaybetmiştir; bu kayıpların çoğu gece saatlerinde konutlarda çıkan yangınlarda yaşanmıştır.

3. Müdahale Süreleri

İhbarın alınmasından ilk aracın olay yerine varışına kadar geçen ortalama süre 6,4 dakika olmuştur. Bu süre 2024 yılında 7,1 dakikaydı. İyileşmede, kuzey bölgesinde 15 Mart 2025 tarihinde hizmete açılan Yeniköprü İtfaiye İstasyonunun katkısı büyüktür. Bununla birlikte kırsal mahallelerde varış süreleri, yol koşulları ve mesafe nedeniyle ortalamanın belirgin biçimde üzerindedir. Şehir merkezinde ise dar sokaklara ve yanlış park eden araçlara bağlı olarak ekiplerin olay yerine yaklaşmakta güçlük çektiği durumlar yaşanmıştır. Bu sorunun çözümü için Zabıta Müdürlüğüyle birlikte itfaiye geçiş yollarında denetimler yapılmış, sürekli engel oluşturan noktalar trafik birimlerine bildirilmiştir. Ayrıca ihbar alma ve ekip yönlendirme sürecinde kullanılan harita yazılımı güncellenmiş, yeni açılan sokaklar sisteme eklenmiştir.

4. Eğitim, Tatbikat ve Denetimler

Okullar, işyerleri, hastaneler ve site yönetimlerinde düzenlenen yangın güvenliği eğitimlerine yıl boyunca 18.600 kişi katılmıştır. Kamu kurumları ve işyerleriyle birlikte 327 yangın tatbikatı yapılmıştır. İşyeri açma ruhsatı başvuruları ve periyodik kontroller kapsamında 2.145 işyerinde yangın güvenliği denetimi gerçekleştirilmiştir. Denetimlerde en sık tespit edilen eksiklikler, süresi dolmuş yangın söndürme cihazları ve kilitli acil çıkış kapılarıdır.

5. Personel, Araç ve Altyapı

Müdürlüğümüzde yıl sonu itibarıyla 186 personel görev yapmaktadır. Araç filosu, yıl içinde alınan iki yeni arazözle birlikte 42 araca ulaşmıştır. Su ikmalinin kolaylaştırılması amacıyla şehir genelinde su idaresiyle birlikte 64 yeni yangın hidrantı kurulmuştur. Personelin büyük bölümü yıl içinde arama kurtarma ve tehlikeli madde müdahalesi konularında hizmet içi eğitim almıştır.

Araç filosunun önemli bir bölümü eskimiş durumdadır. Özellikle merdivenli araçlardan birinin hidrolik sistemi yıl içinde birkaç kez arızalanmış, bu dönemlerde yüksek binalardaki olaylar için komşu belediyelerden destek istenmiştir. Araçların bakım ve onarımları müdürlüğümüz bünyesindeki atölyede yapılmakta, ancak bazı yedek parçaların temininde uzun gecikmeler yaşanmaktadır. Kişisel koruyucu donanımların yenilenmesi kapsamında yangın elbiseleri, kasklar ve solunum cihazları için alım süreci başlatılmıştır.

İstasyonlarımızın fiziki koşulları da iyileştirme gerektirmektedir. Merkez istasyonun dinlenme ve yatakhane bölümleri yetersiz kalmakta, eğitim kulesi ise uzun süredir kullanılamamaktadır. Personelin fiziksel yeterliliğinin korunması amacıyla istasyonlara spor aletleri yerleştirilmiş ve düzenli sağlık kontrolleri yapılmıştır.

6. Bütçe

Müdürlüğümüzün 2025 yılı harcamaları 132,5 milyon TL olarak gerçekleşmiştir. Harcamaların büyük bölümünü personel giderleri oluşturmakta, bunu araç ve ekipman alımları ile yakıt giderleri izlemektedir. Yeni arazözlerin alımı, yıl içinde yapılan en büyük yatırım kalemi olmuştur.

7. Sorunlar ve Öneriler

Kırsal mahallelerde varış sürelerinin uzunluğu en önemli sorun olarak öne çıkmaktadır. Bu mahallelere hizmet verecek gönüllü itfaiye birimlerinin kurulması ve bu birimlerin küçük müdahale araçlarıyla donatılması önerilmektedir. Orman ve otluk alan yangınlarının azaltılması için anız yakmanın önlenmesine yönelik olarak muhtarlıklarla ortak bilgilendirme çalışmaları yapılması gerekmektedir. Ayrıca konut yangınlarındaki can kayıplarını azaltmak amacıyla yaşlı ve yalnız yaşayan vatandaşların evlerine duman dedektörü takılması planlanmaktadır.

8. 2026 Yılı Hedefleri

2026 yılında ortalama varış süresinin altı dakikanın altına indirilmesi, yangın güvenliği eğitimlerine katılan kişi sayısının 25.000'e çıkarılması ve güney bölgesinde yeni bir itfaiye istasyonunun inşaatına başlanması hedeflenmektedir.
"""

ALTIN = ("Ilıcaköy İtfaiye Müdürlüğü 2025'te 3.946 olaya müdahale etti (2024'te 3.512). Olayların 1.738'i yangın, "
         "1.596'sı kurtarma, 241'i su baskınıydı; yangınların 702'si orman, otluk ve tarım alanlarında çıktı. Ekipler "
         "214 kişiyi sağ olarak kurtardı, olaylarda dokuz kişi hayatını kaybetti. Ortalama varış süresi 7,1 dakikadan "
         "6,4 dakikaya indi; kırsal mahallelerde süreler hâlâ uzun. Yangın güvenliği eğitimlerine 18.600 kişi katıldı, "
         "2.145 işyeri denetlendi. Yıllık harcama 132,5 milyon TL. Öneriler: kırsal mahallelerde gönüllü itfaiye "
         "birimleri, anız yakmaya karşı muhtarlıklarla ortak bilgilendirme ve yalnız yaşayan yaşlıların evlerine duman "
         "dedektörü.")

OGELER.append({
    "id": "OZ-17",
    "tur": "itfaiye müdürlüğü yıllık faaliyet raporu",
    "rapor": RAPOR,
    "ana_bulgular": [
        {"sayi": "3.946", "kelime": ["olay", "müdahale"]},
        {"sayi": "1.738", "kelime": ["yangın"]},
        {"sayi": "214", "kelime": ["kurtar"]},
        {"sayi": "6,4", "kelime": ["varış", "süre"]},
        {"sayi": "18.600", "kelime": ["eğitim"]},
    ],
    "altin_ozet": ALTIN,
})

# ------------------------------------------------------------------ OZ-18
RAPOR = """DEREBOYU BELEDİYESİ
Spor Hizmetleri Müdürlüğü
2026 Yaz Dönemi Spor Tesisleri Kullanım Raporu (1 Haziran – 31 Ağustos 2026)

1. Genel Değerlendirme

Yaz dönemi, okulların tatile girmesi ve açık yüzme havuzunun hizmete açılmasıyla belediyemiz spor tesislerinin en yoğun kullanıldığı dönemdir. Bu raporda kapalı ve açık yüzme havuzları, spor salonu ve halı sahaların kullanım verileri, yaz spor okulları, üyelikler, gelirler ve kullanıcı memnuniyeti özetlenmektedir. Veriler turnike giriş sisteminden, rezervasyon kayıtlarından ve Mali Hizmetler Müdürlüğünün tahsilat kayıtlarından alınmıştır. Karşılaştırmalar, aksi belirtilmedikçe geçen yılın yaz dönemiyle yapılmıştır.

2. Tesis Kullanımı

Yaz dönemi boyunca tesislerimize toplam 186.450 giriş yapılmıştır. Geçen yaz giriş sayısı 164.200 idi. Girişlerin 61.300'ü kapalı yüzme havuzuna, 48.750'si açık yüzme havuzuna, 52.900'ü spor salonuna, 23.500'ü ise halı sahalara aittir.

Kapalı havuzda kulvar doluluk oranı yüzde 82 olarak gerçekleşmiştir. Özellikle hafta içi akşam saatlerinde ve hafta sonu sabahlarında kulvarlar tamamen dolmuş, bazı kullanıcılar seans bulamamıştır. Halı sahalarda ise rezervasyon doluluk oranı %64 olmuştur; gündüz saatlerinde sahaların önemli bir bölümü boş kalırken akşam seansları haftalar öncesinden dolmuştur.

Açık yüzme havuzu, ağustos ayının ortasında yaşanan filtre sistemi arızası nedeniyle 12 gün kapalı kalmıştır. Arıza süresince açık havuz kullanıcılarına kapalı havuzda ek seanslar açılmış, ancak bu dönemde kapalı havuzdaki yoğunluk daha da artmıştır.

Spor salonunda kullanım, yaz aylarında öğrencilerin ve gençlerin ilgisiyle artmış, öğle saatleri dışında salon gün boyunca dolu çalışmıştır. Salondaki bazı kondisyon aletlerinin eskimesi ve sık arızalanması kullanıcı şikâyetlerine yol açmış, arızalı aletlerin bir kısmı yenilenmiştir. Halı sahalarda ise zeminin yıpranan bölümleri onarılmış, aydınlatma sistemi daha az enerji tüketen lambalarla değiştirilmiştir. Tesislerin genelinde temizlik ve hijyen denetimleri artırılmış, havuz suyunun kalitesi her gün ölçülerek kayıt altına alınmıştır.

Yaz döneminde tesislerimizde amatör spor kulüplerinin antrenmanlarına da yer verilmiştir. Kulüplere ayrılan saatler, genel kullanıcıların yoğun olduğu akşam saatleriyle çakışmayacak biçimde planlanmış, ancak bazı günlerde kulüp antrenmanlarının uzaması nedeniyle seans kaymaları yaşanmıştır. Önümüzdeki dönemde kulüplerle yapılacak kullanım protokollerine süre ve sorumluluk hükümleri eklenecektir. Kulüplerin tesis kullanımına ilişkin taleplerinin değerlendirilmesinde, altyapı takımlarında çocuk ve genç sporcu yetiştiren kulüplere öncelik verilmesi uygun görülmüştür.

3. Yaz Spor Okulları

Bu yıl düzenlenen yaz spor okullarına 7–14 yaş arasındaki 3.240 çocuk katılmıştır. Yüzme, basketbol, voleybol, jimnastik, masa tenisi ve satranç dâhil 14 branşta eğitim verilmiştir. En fazla talep, her yıl olduğu gibi yüzme branşına gelmiş, kontenjan yetersizliği nedeniyle başvuruların bir kısmı karşılanamamıştır. Spor okullarının kapanış şenliği 29 Ağustos 2026 tarihinde ailelerin katılımıyla yapılmıştır.

4. Üyelikler ve Ücretsiz Kullanım

Dönem sonu itibarıyla tesislerimizin aktif abone sayısı 4.815'tir. Bunlardan 1.260'ı yaz döneminde yeni üye olmuştur. Engelli vatandaşlar, 65 yaş ve üzeri vatandaşlar ile şehit ve gazi yakınları için sağlanan ücretsiz kullanım hakkı kapsamında 9.870 giriş yapılmıştır.

5. Gelirler

Yaz döneminde giriş ücretleri, abonelikler, spor okulu kayıtları ve halı saha kiralamalarından toplam 7,85 milyon TL gelir elde edilmiştir. Gelirin en büyük kalemlerini abonelikler ve havuz giriş ücretleri oluşturmaktadır. Tesislerin işletme giderlerinin önemli bir bölümünü ise havuzların ısıtılması ve suyun arıtılması için kullanılan enerji oluşturmaktadır.

6. Güvenlik ve Kullanıcı Memnuniyeti

Dönem boyunca tesislerde 37 ilk yardım müdahalesi yapılmış, bunların büyük bölümü havuz kenarında kayma ve küçük yaralanmalarla ilgilidir. Hastaneye sevk gerektiren ciddi bir olay yaşanmamıştır. Ağustos ayında yapılan kullanıcı memnuniyeti anketine 1.150 kişi katılmış, katılımcıların yüzde 86'sı tesislerden genel olarak memnun olduğunu belirtmiştir. Anket yanıtlarında en sık dile getirilen şikâyetler, havuz seanslarının yetersizliği, soyunma odalarının kalabalığı ve otopark sorunudur.

7. Sorunlar ve Öneriler

Kapalı havuzdaki yüksek doluluk, mevcut kapasitenin talebi karşılamadığını göstermektedir. Kapalı havuzda sabah erken saatlerde ek seans açılması ve seans rezervasyonlarının çevrim içi yapılması önerilmektedir. Açık havuzun filtre sisteminin sezon öncesinde kapsamlı bakımdan geçirilmesi, benzer bir arızanın tekrarlanmaması için zorunludur. Ayrıca halı sahalarda gündüz saatleri için indirimli tarife uygulanarak doluluk oranının artırılması gerekmektedir.

8. Sonbahar Dönemi Planı

Sonbahar döneminde okul takımlarına yönelik ücretsiz antrenman saatleri ayrılması ve kapalı havuzda yetişkinlere yönelik yüzme kurslarının artırılması planlanmaktadır. Soyunma odalarındaki kalabalığı azaltmak için dolap sayısının artırılması da değerlendirilmektedir.
"""

ALTIN = ("Dereboyu Belediyesi spor tesislerine yaz döneminde 186.450 giriş yapıldı (geçen yaz 164.200). En yoğun tesis "
         "61.300 girişle kapalı havuz oldu; kulvar doluluk oranı %82'ye ulaştı ve akşamları seans bulunamadı. Açık havuz "
         "filtre arızası nedeniyle 12 gün kapalı kaldı. Yaz spor okullarına 3.240 çocuk katıldı. Aktif abone sayısı "
         "4.815. Dönem geliri 7,85 milyon TL oldu. Memnuniyet anketine katılanların %86'sı tesislerden memnun; başlıca "
         "şikâyetler havuz seansları, soyunma odaları ve otopark. Öneriler: kapalı havuzda sabah erken ek seans ve çevrim "
         "içi rezervasyon, açık havuz filtresinin sezon öncesi bakımı, halı sahalarda gündüz indirimi.")

OGELER.append({
    "id": "OZ-18",
    "tur": "belediye spor tesisleri kullanım raporu",
    "rapor": RAPOR,
    "ana_bulgular": [
        {"sayi": "186.450", "kelime": ["giriş", "ziyaret"]},
        {"sayi": "82", "kelime": ["kulvar", "doluluk"]},
        {"sayi": "3.240", "kelime": ["spor okul", "çocuk"]},
        {"sayi": "7,85 milyon", "kelime": ["gelir"]},
        {"sayi": "86", "kelime": ["memnun", "anket"]},
    ],
    "altin_ozet": ALTIN,
})

# ------------------------------------------------------------------ OZ-19
RAPOR = """SARIYAPRAK BELEDİYESİ
Destek Hizmetleri Müdürlüğü – Enerji Yönetimi Birimi
2026 Yılı Ocak–Eylül Dönemi Kamu Binaları Enerji Tüketimi Raporu

1. Genel Değerlendirme

Bu rapor, belediyemize ait hizmet binaları, kültür merkezleri, spor tesisleri ve sosyal tesislerden oluşan 30 kamu binasının 2026 yılının ilk dokuz ayındaki elektrik ve doğal gaz tüketimlerini, enerji maliyetlerini ve yürütülen verimlilik çalışmalarını özetlemektedir. Veriler, dağıtım şirketlerinin faturalarından ve binalardaki sayaçların aylık okumalarından derlenmiştir. Karşılaştırmalar, aksi belirtilmedikçe 2025 yılının aynı dönemiyle yapılmıştır.

2. Elektrik Tüketimi

Ocak–eylül döneminde binalarımızın toplam elektrik tüketimi 4,86 milyon kWh olmuştur. Geçen yılın aynı döneminde bu tüketim 5,31 milyon kWh idi. En fazla elektrik tüketen bina, 1,92 milyon kWh ile ana hizmet binasıdır. Bunu 1,05 milyon kWh ile kapalı spor salonu izlemektedir; kalan 28 binanın her birinin tüketimi bu iki binanın oldukça altında kalmıştır.

Elektrik tüketimindeki düşüşte en büyük pay, yıl başında tamamlanan aydınlatma dönüşümüne aittir. Bu kapsamda binalarda 3.450 eski tip armatür LED armatürlerle değiştirilmiştir. Ayrıca ana hizmet binasının çatısına kurulan 186 kWp gücündeki güneş enerjisi santrali, dönem boyunca 412.600 kWh elektrik üretmiştir. Üretilen elektriğin tamamı bina içinde tüketilmiş, şebekeye satış yapılmamıştır.

3. Doğal Gaz Tüketimi

Binalarımızın ısıtma ve sıcak su ihtiyacı için dönem boyunca 612.400 metreküp doğal gaz tüketilmiştir. Geçen yılın aynı döneminde doğal gaz tüketimi 688.900 metreküp idi. Düşüşün bir bölümü ocak ve şubat aylarının geçen yıla göre daha ılık geçmesinden, bir bölümü ise üç binada eski kazanların yüksek verimli yoğuşmalı kazanlarla değiştirilmesinden kaynaklanmaktadır. Bununla birlikte kapalı spor salonundaki yüzme havuzunun ısıtılması, doğal gaz tüketimindeki en büyük kalem olmayı sürdürmektedir.

4. Enerji Maliyetleri

Dönem boyunca enerji için toplam 38,2 milyon TL ödenmiştir. Bu tutarın 24,7 milyon TL'si elektrik, 13,5 milyon TL'si doğal gaz faturalarına aittir. Tüketimdeki düşüşe karşın enerji birim fiyatlarındaki artışlar nedeniyle toplam enerji maliyeti geçen yılın üzerinde gerçekleşmiştir. Ana hizmet binasında metrekare başına yıllık elektrik tüketimi 96,8 kWh olarak hesaplanmış olup bu değer, benzer büyüklükteki kamu binaları için önerilen düzeyin üzerindedir.

5. Karbon Salımı

Elektrik ve doğal gaz tüketimlerinden kaynaklanan karbondioksit salımı dönem boyunca yaklaşık 2.140 ton olarak hesaplanmıştır. Güneş enerjisi santralinin üretimi sayesinde salımın bir bölümü önlenmiştir. Belediyemiz, iklim eylem planı kapsamında kamu binalarından kaynaklanan salımları her yıl düzenli olarak raporlamayı ve azaltım hedeflerini bu raporlara göre güncellemeyi taahhüt etmiştir.

Binalarda yapılan yerinde incelemelerde, enerji tüketimini artıran çeşitli kullanım alışkanlıkları tespit edilmiştir. Bazı ofislerde kış aylarında pencereler açıkken kaloriferlerin tam kapasiteyle çalıştığı, yaz aylarında ise klimaların gereğinden düşük sıcaklıklara ayarlandığı görülmüştür. Mesai bitiminden sonra koridor aydınlatmalarının ve bilgisayarların açık bırakılması da sık rastlanan bir durumdur. Kültür merkezinde etkinlik olmayan günlerde salonların ısıtılmaya devam edilmesi, gereksiz tüketime yol açmaktadır.

Bu tespitlerin ardından bina sorumlularına yönelik bilgilendirme toplantıları düzenlenmiş, kalorifer kazanlarının çalışma saatleri etkinlik takvimine göre yeniden ayarlanmıştır. Ayrıca ana hizmet binasında kullanılmayan odalarda ışıkları otomatik olarak kapatan hareket sensörleri denenmeye başlanmıştır. Deneme sonuçlarının olumlu olması durumunda sensörlerin diğer binalara da yaygınlaştırılması düşünülmektedir. Bina sorumlularından, enerji tüketimini artıran arıza ve kaçakları fark ettiklerinde Enerji Yönetimi Birimine vakit kaybetmeden bildirmeleri istenmiştir. Bu kapsamda bildirilen su kaçakları, bozuk termostatlar ve kapanmayan otomatik kapılar kısa sürede onarılmıştır.

6. Sorunlar ve Öneriler

Binaların önemli bir bölümünde yalnızca ana sayaç bulunduğundan, tüketimin hangi birim ve cihazlardan kaynaklandığı ayrıntılı olarak izlenememektedir. Bu nedenle 31.03.2027 tarihine kadar en çok tüketim yapan on binaya akıllı sayaç takılması planlanmaktadır. Eski binalarda dış cephe yalıtımının yetersizliği, ısıtma giderlerini artıran başlıca etkendir. Kültür merkezi ve eski hizmet binası için hazırlanan ve maliyeti 6,8 milyon TL olarak öngörülen ısı yalıtımı projesinin 2027 yatırım programına alınması önerilmektedir. Ayrıca çalışma saatleri dışında bilgisayar, klima ve aydınlatmaların kapatılmasına yönelik personel bilgilendirme kampanyasının sürdürülmesi gerekmektedir.

7. Hedefler

2027 yılında kamu binalarının toplam enerji tüketiminin 2025 yılına göre en az yüzde 15 azaltılması ve güneş enerjisi santrali kurulacak ikinci binanın belirlenmesi hedeflenmektedir. Bu hedeflerin izlenmesi için enerji tüketim verileri bundan sonra her ay müdürlükler arasında paylaşılacaktır.
"""

ALTIN = ("Sarıyaprak Belediyesinin 30 kamu binası 2026'nın ilk dokuz ayında 612.400 metreküp doğal gaz tüketti (geçen yıl "
         "aynı dönemde 688.900). Elektrik tüketimi 5,31 milyon kWh'ten 4,86 milyon kWh'e indi. Bu düşüşte 3.450 eski "
         "armatürün LED'le değiştirilmesi ve 412.600 kWh üreten çatı güneş santrali etkili oldu. Buna karşın fiyat "
         "artışları nedeniyle enerji maliyeti 38,2 milyon TL'ye ulaştı ve geçen yılın üzerinde kaldı. En çok tüketen bina "
         "1,92 milyon kWh ile ana hizmet binası. Öneriler: 31.03.2027'ye kadar akıllı sayaç takılması ve 6,8 milyon "
         "TL'lik ısı yalıtımı projesinin 2027 programına alınması. Hedef: tüketimde en az %15 azalma.")

OGELER.append({
    "id": "OZ-19",
    "tur": "kamu binaları enerji tüketimi raporu",
    "rapor": RAPOR,
    "ana_bulgular": [
        {"sayi": "612.400", "kelime": ["doğal gaz", "doğalgaz"]},
        {"sayi": "4,86 milyon", "kelime": ["elektrik"]},
        {"sayi": "38,2 milyon", "kelime": ["maliyet", "fatura", "gider"]},
        {"sayi": "412.600", "kelime": ["güneş", "santral"]},
        {"sayi": "3.450", "kelime": ["armatür", "led", "aydınlatma"]},
    ],
    "altin_ozet": ALTIN,
})

# ------------------------------------------------------------------ OZ-20
RAPOR = """LACİVERT SİGORTA A.Ş.
Müşteri İletişim Merkezi
Ekim 2026 Çağrı Merkezi Performans Raporu

1. Genel Değerlendirme

Ekim ayı, ayın ortasında etkili olan fırtına ve dolu nedeniyle konut ve kasko hasar ihbarlarının yoğunlaştığı zorlu bir ay olmuştur. Bu raporda müşteri iletişim merkezimizin çağrı karşılama performansı, hizmet seviyesi, çözüm kalitesi, yazılı kanallar, personel durumu ve müşteri memnuniyeti sonuçları özetlenmektedir. Veriler çağrı yönetim sisteminden ve müşteri ilişkileri yazılımından alınmıştır. Karşılaştırmalar, aksi belirtilmedikçe eylül ayıyla yapılmıştır.

2. Çağrı Hacmi

Ekim ayında merkezimize toplam 128.460 çağrı gelmiştir. Eylül ayında gelen çağrı sayısı 117.350 idi. Gelen çağrıların 31.280'i hasar ihbarı ve hasar dosyası takibiyle ilgilidir. Ayın en yoğun günü, fırtınanın etkili olduğu 14 Ekim olmuş; yalnızca bu günde merkezimize 9.860 çağrı gelmiştir. Sesli yanıt sistemi üzerinden poliçe sorgulama ve prim ödeme gibi işlemlerini temsilciye bağlanmadan tamamlayan arayanların oranı %18 olmuştur.

3. Karşılama Performansı ve Hizmet Seviyesi

Gelen çağrıların 119.930'u temsilciler tarafından yanıtlanmış, yanıtlanma oranı yüzde 93,4 olarak gerçekleşmiştir. Çağrıların 20 saniye içinde yanıtlanma oranını gösteren hizmet seviyesi %78 olmuştur. Merkezimizin hizmet seviyesi hedefi %80'dir. Hedefin gerisinde kalınmasının başlıca nedeni, fırtınayı izleyen üç gün boyunca çağrı hacminin planlanan kapasitenin çok üzerine çıkmasıdır. Ortalama bekleme süresi 34 saniye, ortalama görüşme süresi ise 4,9 dakika olmuştur. Hasar ihbarı görüşmelerinin, ayrıntılı bilgi alınması gerektiği için diğer görüşmelerden belirgin biçimde uzun sürdüğü görülmektedir.

4. Çözüm Kalitesi

Müşteri taleplerinin yüzde 72,5'i ilk görüşmede çözülmüştür. İlk görüşmede çözülemeyen talepler, ilgili hasar ve poliçe birimlerine iletilmiştir. Ay içinde 1.874 talep, müşterinin memnun kalmaması veya talebin karmaşıklığı nedeniyle üst kademedeki uzman ekibe yönlendirilmiştir.

5. Yazılı Kanallar

Canlı destek ve mesajlaşma kanallarından 21.740, e-posta kanalından ise 6.315 yazılı talep alınmıştır. Yazılı kanallardaki talepler büyük ölçüde mesai saatleri içinde yanıtlanmış, fırtına döneminde ise mesajlaşma kanalında yanıt süreleri birkaç saate kadar uzamıştır. Müşterilerin hasar fotoğraflarını mesajlaşma kanalı üzerinden iletebilmesi, eksper atama sürecini hızlandırmıştır.

Yazılı kanallarda gelen taleplerin önemli bir kısmının poliçe yenileme, prim borcu ve teminat kapsamıyla ilgili standart sorulardan oluştuğu görülmüştür. Bu sorulara hızlı yanıt verilebilmesi için temsilcilerin kullandığı hazır yanıt şablonları güncellenmiş, mesajlaşma kanalında sık sorulan sorular için otomatik yanıt menüsü devreye alınmıştır. Bununla birlikte otomatik menüde aradığı seçeneği bulamayan müşterilerin temsilciye aktarılmasında zaman zaman gecikmeler yaşanmıştır.

Kalite güvence ekibi ay boyunca rastgele seçilen görüşmeleri dinleyerek temsilcilerin bilgi doğruluğunu, nezaketini ve süreç uyumunu değerlendirmiştir. Değerlendirmelerde temsilcilerin genel olarak nazik ve çözüm odaklı davrandığı, ancak yoğun günlerde hasar ihbarı sırasında bazı zorunlu bilgilerin eksik alındığı tespit edilmiştir. Eksik bilgiyle açılan hasar dosyaları, eksperlerin müşteriyi yeniden aramasına neden olmuştur. Bu nedenle hasar ihbarı ekranına zorunlu alan kontrolleri eklenmesi ve ilgili konuda temsilcilere kısa bir tazeleme eğitimi verilmesi kararlaştırılmıştır.

Ayrıca yeni işe başlayan temsilcilerin uyum süreci gözden geçirilmiştir. Yeni temsilcilerin ilk haftalarında deneyimli bir temsilcinin yanında görüşmeleri dinlemesi ve zor müşteri görüşmelerine ilişkin canlandırma çalışmalarına katılması uygulamasına devam edilmiştir. Yoğun dönemde bu uyum programının kısaltılmak zorunda kalınması, bazı yeni temsilcilerin hasar süreçlerinde yeterli bilgiye sahip olmadan görüşme yapmasına neden olmuştur.

6. Personel

Ay sonu itibarıyla merkezimizde 146 müşteri temsilcisi görev yapmaktadır. Temsilcilerin ortalama doluluk oranı yüzde 86 olmuştur; bu oran, temsilcilerin mesai sürelerinin büyük bölümünü görüşmede geçirdiğini göstermektedir. Ay içinde 11 temsilci işten ayrılmıştır. Yoğun dönemde fazla mesai ve izin ertelemeleriyle kapasite artırılmaya çalışılmış, ancak bu durum çalışanlar üzerinde belirgin bir yorgunluk yaratmıştır.

7. Müşteri Memnuniyeti

Görüşme sonrasında yapılan kısa ankette müşteriler merkezimize beş üzerinden ortalama 4,3 puan vermiştir. Düşük puanların çoğu, uzun bekleme süreleri ve ilk görüşmede çözülemeyen hasar talepleriyle ilgilidir.

8. Sorunlar ve Öneriler

Doğal afetlerde ve olağanüstü hava olaylarında çağrı hacminin aniden artması, mevcut kadroyla hizmet seviyesi hedefinin tutturulmasını zorlaştırmaktadır. Bu tür dönemler için diğer birimlerden eğitimli personelin geçici olarak çağrı merkezine kaydırılabileceği bir acil durum planı hazırlanması önerilmektedir. Hasar ihbarlarının mobil uygulama üzerinden de yapılabilmesi, telefon kanalındaki yükü azaltacaktır. Ayrıca temsilci kayıplarını azaltmak amacıyla yoğun dönemlerde ek dinlenme araları verilmesi gerekmektedir.

9. Kasım Ayı Hedefleri

Kasım ayında hizmet seviyesinin yeniden %80 hedefine çıkarılması, ilk görüşmede çözüm oranının yüzde 75'e yükseltilmesi ve 12 yeni temsilcinin işe başlatılması planlanmaktadır.
"""

ALTIN = ("Lacivert Sigorta Müşteri İletişim Merkezine ekimde 128.460 çağrı geldi (eylülde 117.350); bunların 31.280'i "
         "hasar ihbarıyla ilgiliydi. En yoğun gün, fırtınanın etkili olduğu 14 Ekim oldu ve o gün 9.860 çağrı geldi. "
         "Çağrıların %93,4'ü yanıtlandı. Hizmet seviyesi %78 ile %80'lik hedefin gerisinde kaldı; ortalama bekleme "
         "süresi 34 saniye. Taleplerin %72,5'i ilk görüşmede çözüldü. Müşteri memnuniyeti beş üzerinden 4,3. Ay içinde "
         "11 temsilci işten ayrıldı. Öneriler: olağanüstü durumlarda diğer birimlerden personel kaydırmayı içeren bir acil "
         "durum planı ve hasar ihbarının mobil uygulamaya taşınması.")

OGELER.append({
    "id": "OZ-20",
    "tur": "çağrı merkezi performans raporu",
    "rapor": RAPOR,
    "ana_bulgular": [
        {"sayi": "128.460", "kelime": ["çağrı", "arama"]},
        {"sayi": "9.860", "kelime": ["fırtına", "yoğun"]},
        {"sayi": "93,4", "kelime": ["yanıt", "cevap"]},
        {"sayi": "78", "kelime": ["hizmet seviye"]},
        {"sayi": "72,5", "kelime": ["ilk görüşme", "çözül", "çözüm"]},
    ],
    "altin_ozet": ALTIN,
})

with open(sys.argv[1], "a", encoding="utf-8") as f:
    for oge in OGELER:
        f.write(json.dumps(oge, ensure_ascii=False) + "\n")
