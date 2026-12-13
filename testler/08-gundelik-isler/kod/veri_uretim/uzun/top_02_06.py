import json, sys

OGELER = []

# ---------------------------------------------------------------- TOP-02: okul zümre toplantısı
DOKUM_02 = """Toplantı tarihi: 10.09.2026 (Perşembe)
Yer: Yeşilvadi Anadolu Lisesi, öğretmenler odasının yanındaki küçük toplantı salonu
Katılanlar: Gülten Sarıkaya (zümre başkanı), Ferit Akbulut, Melike Durukan, Cengiz Bozdemir, Tuğba Ersoylu (göreve yeni başlayan öğretmen)
[Döküm ses kaydından otomatik çıkarılmıştır, düzeltilmemiştir.]

Gülten Sarıkaya: Arkadaşlar hoş geldiniz, yeni dönem hepimize hayırlı olsun. Tuğba, aramıza hoş geldin, ilk zümre toplantın, değil mi?
Tuğba Ersoylu: Evet hocam, biraz heyecanlıyım açıkçası. Üniversitedeyken bu toplantıları hep merak ederdim.
Ferit Akbulut: Merak edilecek bir şey yok, iki saat konuşuruz, sonunda yine aynı kitabı okuturuz. (gülüşmeler)
Gülten Sarıkaya: Ferit, daha ilk dakikada moral bozma, kızı korkutacaksın. Gündem elinizde, kâğıtları dağıttım. Yıllık planlar, ortak sınavlar, destekleme ve yetiştirme kursları, laboratuvar meselesi, bir de dilek ve temenniler. Yıllık planlardan başlayalım. Planları hepiniz sisteme yüklediniz mi?
Cengiz Bozdemir: Ben yükledim ama onuncu sınıfların planında haftalar kaymış, ara tatili yanlış haftaya koymuşum. Dur, şimdi düzeltiyorum... Tamam, kaydettim, oldu.
Gülten Sarıkaya: Sağ ol Cengiz. Diğerleri?
Melike Durukan: Benimki tamam hocam. Ama şunu söyleyeyim, on birinci sınıflarda olasılık ünitesine ayrılan süre yine çok az. Üç haftada bitmiyor o konu, çocuklar daha permütasyonu anlamadan koşullu olasılığa geçiyoruz.
Ferit Akbulut: Her yıl aynı şeyi söylüyoruz Melike, her yıl aynı plan geliyor.
Melike Durukan: O zaman ben de her yıl söylemeye devam edeceğim. (gülüşmeler)
Gülten Sarıkaya: Önerimiz olarak yazarım, ama karar bizim değil, onu da biliyorsunuz. Ortak sınavlara geçelim. Bu yıl dokuzuncu sınıflarda ilk yazılıyı ortak yapacağız, müdür yardımcısı özellikle rica etti. Soruları kim hazırlıyor?
Ferit Akbulut: Dokuzlara üç şubede ben giriyorum, en çok ben giriyorum. Ben hazırlarım.
Gülten Sarıkaya: Ne zamana?
Ferit Akbulut: Bu hafta hiç olmaz, kızımın okulu da başladı, evde kıyamet kopuyor. Haftaya cuma olur. Ortak sınav taslağını haftaya cuma herkese atarım, bakarsınız, itirazı olan olursa düzeltiriz.
Gülten Sarıkaya: Tamam, haftaya cuma. Yalnız beceri temelli soru oranına dikkat et, geçen yıl soruların yarısından fazlası düz işlem sorusuydu, denetimde not düşmüşlerdi.
Ferit Akbulut: Hocam o denetçi her şeye not düşüyordu, tahtanın rengine bile.
Cengiz Bozdemir: Tahta yeşildi zaten, neyini beğenmedi hâlâ anlamadım.
Gülten Sarıkaya: Arkadaşlar, lütfen. (gülüşmeler) Ferit, ciddiyim, yeni nesil sorular en az yarısı olsun.
Ferit Akbulut: Tamam, tamam, en az yarısı.
Tuğba Ersoylu: Hocam bir şey sorabilir miyim? Ortak sınavda bütün şubeler aynı gün, aynı saatte mi giriyor?
Gülten Sarıkaya: Aynı gün, mümkünse aynı ders saatinde. Sınav takvimini idare yayımlayacak, biz yalnızca soruları hazırlıyoruz.
Cengiz Bozdemir: Hocam ortak sınav demişken bir şey soracağım. Sınavda hesap makinesine izin veriyor muyuz? Geçen yıl bir şubede verilmiş, diğerinde verilmemiş, veliler hemen fark etti.
Ferit Akbulut: Dokuzuncu sınıfta hesap makinesi mi? Çocuk on iki çarpı on ikiyi bilmiyor zaten, bir de makine verirsek hiç bilmez.
Melike Durukan: Ferit, o kadar da değil. Ama haklısın, bizim sorular zaten makine gerektirmiyor.
Gülten Sarıkaya: O zaman bütün şubelerde yasak, kâğıdın üstüne de yazılır. Herkes aynı fikirde, değil mi? Tamam.
Tuğba Ersoylu: Hocam, şube mevcutları ne kadar? Benim girdiğim 9-E otuz sekiz kişi, sıralar yetmiyor, iki öğrenci öğretmen masasının yanında oturuyor.
Cengiz Bozdemir: Otuz sekiz iyi, benim ilk yılımda kırk dörttü. Arka sıradakilerin yüzünü dönem sonunda gördüm. (gülüşmeler)
Gülten Sarıkaya: Mevcutlar idarenin işi Tuğba. İlk haftalarda şube değiştirme talepleri gelir, mevcutlar biraz oynar. Bekle bakalım.
Melike Durukan: Bir de telefon meselesi var. Geçen yıl sınavda iki öğrencinin cebinden telefon çıktı. Sınav öncesinde telefonları toplasak mı?
Ferit Akbulut: Toplarız, sonra biri kaybolur, veli gelir, "çocuğumun telefonu sizin sorumluluğunuzda kayboldu" der. Ben o olayla bir ay uğraştım.
Gülten Sarıkaya: Telefon işi okulun genel kuralı, rehberlik ve idare yeni bir yönerge hazırlıyormuş. Ona göre hareket ederiz, bunu sonra konuşuruz.
Tuğba Ersoylu: Rehberlik demişken hocam, hazırbulunuşluk testlerini kim yapıyor? Biz mi, rehberlik servisi mi?
Gülten Sarıkaya: Her öğretmen kendi sınıfında yapıyor, ilk hafta. Sonuçları da kendinde tutuyor. Sen yaptın mı?
Tuğba Ersoylu: Yaptım hocam, sonuçlar biraz içler acısı açıkçası. Kesirlerde ciddi eksik var.
Ferit Akbulut: Her yıl içler acısı, alışacaksın. Sonra bir bakıyorsun, haziranda aynı çocuklar türev soruyor. Bazen.
Melike Durukan: Bazen. (gülüşmeler)
Melike Durukan: Bu arada bir de deneme sınavı konusu vardı. Geçen yıl bir yayınevi temsilcisi gelmişti, on ikinci sınıflara ücretsiz deneme verelim demişti. Bu yıl da arayıp sordu.
Cengiz Bozdemir: Ücretsiz diye başlıyorlar, sonra kendi kitaplarını aldırıyorlar çocuklara.
Gülten Sarıkaya: Aynen öyle. Geçen yıl iki veli doğrudan müdüre şikâyet etti, okulda yayınevi reklamı yapılıyor diye. Ben bu yıl yayınevi denemesine girmek istemiyorum, müdür bey de aynı fikirde, dün konuştuk. Deneme sınavı işini kapatıyoruz.
Melike Durukan: Peki, temsilciye öyle söylerim. Rahatladım açıkçası, her ay kutu kutu kâğıt taşıyordum.
Gülten Sarıkaya: Destekleme ve yetiştirme kurslarına geçelim. Geçen yıl başvuru çok azdı, on ikinci sınıflar dışında neredeyse kimse gelmedi. Cengiz, sen bu işi geçen yıl da yürütmüştün.
Cengiz Bozdemir: Yürüttüm, yine yürütürüm. Sorun şu: başvuru formları sınıflara çok geç ulaştı, çocuklar bir de cumartesi gelmek istemiyor. Bu yıl formları erken dağıtalım. Ben yetiştirme kursu başvuru formlarını hazırlayıp bütün şubelere dağıtırım, iki hafta içinde biter.
Gülten Sarıkaya: İki hafta içinde, tamam. Velilere de ayrıca bir duyuru mu yapsak acaba? Çocuğa verince kâğıt çantada kalıyor.
Cengiz Bozdemir: Hocam, çantada kalan kâğıtları bir bilseniz... Geçen yıl bir öğrencinin çantasından mart ayındaki veli toplantısının davetiyesi çıktı, haziranda. (gülüşmeler)
Tuğba Ersoylu: Ben de stajda bir öğrencinin çantasından muz çıktığını görmüştüm, simsiyah olmuştu.
Ferit Akbulut: Öğretmenliğe hoş geldin Tuğba. (gülüşmeler)
Gülten Sarıkaya: Neyse, veli duyurusu şart değil, formlar zamanında giderse yeter. Laboratuvar meselesi. Biliyorsunuz, müdür bey bu yıl matematik laboratuvarını yeniden canlandırmak istiyor. Eski geometri setleri yarım, cetvellerin yarısı kırık, akıllı tahtanın kalemi kayıp. Melike, sen geçen ay bir liste yapmıştın.
Melike Durukan: Yapmıştım ama eksik. Dolapta ne var ne yok, tek tek saymadım. Malzeme listesini tamamlayıp müdür beye vereyim. Yirmi beş eylüle kadar yetiştiririm, çünkü bütçe talepleri ayın sonunda kapanıyormuş.
Gülten Sarıkaya: Yirmi beş eylül, tamam. Laboratuvarın malzeme listesi Melike'de. Fiyatları da yaz ama, sadece "on adet pergel" yazarsan dönüp bize sorarlar.
Melike Durukan: Fiyatları da yazarım hocam, merak etmeyin.
Cengiz Bozdemir: Dinamik geometri yazılımı için lisans lazım mı, ona da bakmak lazım.
Melike Durukan: Ücretsiz sürümü var, onu kullanırız, lisansa gerek yok.
Tuğba Ersoylu: Hocam, ben de bir şey önerecektim. Üniversitede bir hocamız matematik olimpiyatlarına öğrenci hazırlıyordu. Burada da bir olimpiyat hazırlık grubu kursak? Haftada bir gün, ders sonrası.
Ferit Akbulut: Fikir güzel de, kim girecek o derslere? Hepimizin haftalık ders yükü dolu.
Tuğba Ersoylu: Ben girerim hocam, benim saatim az zaten.
Gülten Sarıkaya: Tuğba, hevesini çok seviyorum ama ilk yılında kendini bu kadar yükleme. Belki ikinci dönem bakarız, belki... Öğrencilerin ilgisi var mı, onu da bilmiyoruz. Şimdilik bir kenarda dursun.
Tuğba Ersoylu: Peki hocam.
Melike Durukan: Ben de bir şey ekleyeyim: bazı okullar ücretli bir ödev takip uygulaması kullanıyormuş, öğrenci ödevini telefondan yüklüyor, biz de oradan bakıyoruz. Komşu okulda görmüştüm, çok pratikti.
Cengiz Bozdemir: Ücretli dediğin, kim ödeyecek? Veliden toplarsak yine şikâyet gelir.
Ferit Akbulut: Bir de her çocuğun telefonu yok, onu unutmayalım.
Gülten Sarıkaya: Evet, o ödev takip uygulaması konusunu bu yıl hiç açmayalım. Velilerden para isteyemeyiz, okulun bütçesinde de yok. Geçiyorum.
Melike Durukan: Haklısınız, aklıma geldi diye söyledim sadece.
Gülten Sarıkaya: Bir de şu var: beceri temelli sorular konusunda hepimiz kendi bilgisayarımızda soru biriktiriyoruz, sonra yıl sonunda kimse kimsenin sorusunu bulamıyor. Ortak bir soru havuzu olsa iyi olur.
Tuğba Ersoylu: Hocam onu ben yapabilirim. Okulun e-posta hesabıyla bir ortak klasör açarım, herkes kendi sorusunu oraya atar. Konu konu alt klasörler de açarım.
Gülten Sarıkaya: Çok iyi olur. Acelesi yok, dönem içinde açarsın. Soru havuzu Tuğba'da.
Ferit Akbulut: Ben yine de kâğıtta tutacağım, baştan söyleyeyim. Bulut malut anlamam ben.
Tuğba Ersoylu: Hocam bakın, şimdi telefondan gösteriyorum... İşte, şuraya dokunuyorsunuz, dosyayı seçiyorsunuz, bu kadar.
Ferit Akbulut: Hmm. Göreceğiz. (gülüşmeler)
Ferit Akbulut: Hocam, şunu da söyleyeyim, yeni programda istatistik konuları dokuzuncu sınıfa çekilmiş ama ders kitabında o kısım çok zayıf. Çocuklar kutu grafiğini bir sayfadan öğrenecek.
Melike Durukan: Geçen yıl kendi çalışma kâğıtlarımı hazırlamıştım, istatistik için on iki sayfa. Ama bilgisayarım bozulunca yarısı gitti. Kalanlar zaten hepinizde var, geçen yıl çoğaltmıştık.
Cengiz Bozdemir: Ek kaynak dediğin de kitap demek, kitap da yasak. Döndük dolaştık yine yayınevine geldik. (gülüşmeler)
Gülten Sarıkaya: Kitap değil Cengiz, çalışma kâğıdı. Kendi yazdığımız şeyler. Neyse, herkes elinden geleni yapıyor, biliyorum.
Tuğba Ersoylu: Hocam bir şey daha merak ediyorum. Zümre toplantısı yılda kaç kere oluyor?
Gülten Sarıkaya: Resmî olarak dönem başında ve sonunda, ama ihtiyaç olunca arada da toplanırız. Şubatta bir tane daha var.
Ferit Akbulut: Bir de çay ocağında her gün yapıyoruz, o gayriresmî zümre. Asıl kararlar orada alınıyor. (gülüşmeler)
Cengiz Bozdemir: Hocam ara tatil kasımda, değil mi? Moral olsun diye soruyorum.
Gülten Sarıkaya: Cengiz, takvim belli, bakanlık açıkladı, konuşacak bir şey yok.
Cengiz Bozdemir: Biliyorum, sadece hatırlatmak istedim. Ben şimdiden kamp yeri bakıyorum.
Melike Durukan: Kasımda kamp mı? Donarsın.
Cengiz Bozdemir: Çadırın içinde ısıtıcı var, merak etme.
Ferit Akbulut: Geçen yıl da öyle demiştin, ikinci gece geri döndün.
Cengiz Bozdemir: Yağmur yağdı Ferit, benim suçum değil. (gülüşmeler)
Gülten Sarıkaya: Arkadaşlar toparlanalım, on dakikamız kaldı, sonra derse gireceğiz.
Cengiz Bozdemir: Hocam bu arada, ders programı ne zaman kesinleşiyor? Benim salı günü yedi saatim var, arada hiç boşluk yok, öğle yemeğini koridorda yiyorum.
Gülten Sarıkaya: Program müdür yardımcısında, onunla konuşman lazım, bizim toplantının konusu değil. Bunu sonra konuşuruz, istersen çıkışta beraber uğrayalım.
Cengiz Bozdemir: Olur, olur.
Melike Durukan: Bir de nöbet yerleri... Ben yine kantin önüne düşmüşüm, üç yıldır kantin önündeyim. Tost kokusu üstüme sindi artık.
Gülten Sarıkaya: Melike, o da idarenin konusu. Onu yazmayayım. (gülüşmeler)
Ferit Akbulut: Yaz hocam yaz, belki biri okur.
Gülten Sarıkaya: Kimse okumuyor zaten, o yüzden yazmıyorum. Tamam, toparlayalım. Ben bu toplantının tutanağını yazıp pazartesi günü müdür yardımcısına teslim edeceğim. İmzaları da o gün toplarım, sabah ilk derse girmeden bir uğrayın lütfen.
Tuğba Ersoylu: Hocam ben pazartesi sabah ilk iki saat boşum, erken gelirim.
Cengiz Bozdemir: Ben de ikinci teneffüste gelirim, tutanak masanda dursun.
Gülten Sarıkaya: Çok iyi. Kısaca özetleyeyim: Ferit haftaya cuma ortak sınav, Melike yirmi beşine kadar listesi, Cengiz formlar. Deneme yok, uygulama yok, olimpiyat şimdilik bekliyor. Başka bir şey var mı?
Cengiz Bozdemir: Çay soğudu hocam, o kaldı.
Gülten Sarıkaya: Onu da yazmayayım bari. (gülüşmeler) Hepinize kolay gelsin, iyi dersler.
"""

OGELER.append({
    "id": "TOP-02",
    "ortam": "lise matematik zümre toplantısı",
    "toplanti_tarihi": "10.09.2026",
    "dokum": DOKUM_02,
    "aksiyonlar": [
        {"sorumlu": "Ferit Akbulut", "is": "Dokuzuncu sınıfların ilk yazılısı için ortak sınav taslağını hazırlayıp zümreye göndermek",
         "anahtar": ["ortak sınav", "sınav taslağ"], "son_tarih": "18.09.2026"},
        {"sorumlu": "Melike Durukan", "is": "Matematik laboratuvarı için fiyatlı malzeme listesini tamamlayıp müdüre vermek",
         "anahtar": ["malzeme listes", "laboratuvar"], "son_tarih": "25.09.2026"},
        {"sorumlu": "Cengiz Bozdemir", "is": "Destekleme ve yetiştirme kursu başvuru formlarını hazırlayıp şubelere dağıtmak",
         "anahtar": ["yetiştirme kurs", "başvuru form"], "son_tarih": "24.09.2026"},
        {"sorumlu": "Tuğba Ersoylu", "is": "Beceri temelli sorular için ortak soru havuzu klasörü açmak",
         "anahtar": ["soru havuz", "ortak klasör"], "son_tarih": None},
        {"sorumlu": "Gülten Sarıkaya", "is": "Zümre toplantısının tutanağını yazıp müdür yardımcısına teslim etmek",
         "anahtar": ["tutanağ", "tutanak"], "son_tarih": "14.09.2026"},
    ],
    "tuzaklar": [
        {"sorumlu": "Melike Durukan", "is": "Yayınevinden on ikinci sınıflara ücretsiz deneme sınavı getirtmek",
         "anahtar": ["yayınevi", "deneme sınav"]},
        {"sorumlu": "Tuğba Ersoylu", "is": "Matematik olimpiyatlarına hazırlık grubu kurmak", "anahtar": ["olimpiyat"]},
        {"sorumlu": "Melike Durukan", "is": "Ücretli ödev takip uygulaması kullanmaya başlamak", "anahtar": ["ödev takip"]},
    ],
})

# ---------------------------------------------------------------- TOP-03: KOBİ satış toplantısı
DOKUM_03 = """Toplantı tarihi: 03.03.2027 (Çarşamba)
Yer: Kardelen Ambalaj, idari bina, genel müdürün odası
Katılanlar: Selçuk Ilgaz (genel müdür), Derya Kocabaş (satış sorumlusu), Volkan Erdinç (saha satış), Pınar Gökçeoğlu (muhasebe), Kaan Sayılgan (pazarlama)
[Döküm ses kaydından otomatik çıkarılmıştır, düzeltilmemiştir.]

Selçuk Ilgaz: Gelin gelin, oturun. Kaan, kapıyı kapat, üretimin sesi geliyor yine. Şu forklift ne zaman susacak, bilmiyorum.
Kaan Sayılgan: Kapattım abi. Pencere de açık, onu da kapatayım mı?
Selçuk Ilgaz: Kapat, kapat. Evet arkadaşlar, şubat kapandı, rakamlar ortada. Pınar, kısaca bir anlat.
Pınar Gökçeoğlu: Şubat cirosu ocağın yüzde sekiz altında. Ama asıl sorun ciro değil, tahsilat. Kâğıt üstünde satıyoruz, para gelmiyor. Vadesi geçmiş alacak toplamı bir buçuk milyonu geçti.
Volkan Erdinç: O bir buçuğun yarısı Doğancı Market, söyleyeyim. Adam her ay "haftaya" diyor.
Selçuk Ilgaz: Doğancı'nın "haftaya"sını ben de bilirim, babası da öyleydi. (gülüşmeler) Pınar, bana müşteri müşteri, kaç gün geciktiği yazılı bir liste lazım. Vadesi geçmiş alacakların tamamı.
Pınar Gökçeoğlu: Çıkarırım ama ay başı, beyannameler var. On marta kadar masanızda olur.
Selçuk Ilgaz: On mart, tamam. Alacak listesi Pınar'da.
Selçuk Ilgaz: Bu arada kâğıt fiyatları ne âlemde? Geçen ay tedarikçi yine zam yapacağız demişti.
Pınar Gökçeoğlu: Yaptı Selçuk Bey, yüzde on iki. Mart başından itibaren geçerli, faturası dün geldi.
Volkan Erdinç: Yüzde on iki mi? Biz müşteriye yüzde on iki zam dersek adam kapıdan döner.
Selçuk Ilgaz: Dönmez Volkan, herkes aynı kâğıdı alıyor, herkes zam yapacak. Ama kim önce yaparsa o kaybeder, o da doğru.
Derya Kocabaş: Bence genel fiyat listesini şimdi değiştirmeyelim. Yeni siparişlerde yeni fiyat verelim, eski müşterilere bir ay daha eski fiyattan devam edelim.
Pınar Gökçeoğlu: Bir ay daha eski fiyat demek, bir ay daha zarar demek.
Selçuk Ilgaz: Bunu bugün çözemeyiz. Rakiplerin ne yaptığını görmeden fiyat listesine dokunmak istemiyorum. Fiyat listesini sonra konuşuruz, ay ortasında bir daha otururuz.
Volkan Erdinç: Rakip demişken, sanayideki şu mavi tabelalı firma geçen hafta bizim iki müşteriyi aramış, bizden yüzde beş ucuz vermiş.
Selçuk Ilgaz: O firma her yıl batıyor, her yıl yeniden kuruluyor Volkan. Sen onlara bakma. (gülüşmeler)
Volkan Erdinç: Bu sefer amcasının oğlu açmış, sermayesi varmış diyorlar.
Selçuk Ilgaz: Varsa var, biz kalitemize bakalım.
Derya Kocabaş: Kalite demişken, bizim müşterilerin çoğu fiyattan çok teslim süresine bakıyor. Biz üç günde teslim ediyoruz, onlar iki hafta diyor.
Selçuk Ilgaz: İşte o yüzden bizi bırakmıyorlar. Ama üç gün diye diye üretimi de çok sıkıştırıyoruz, o da başka bir dert.
Derya Kocabaş: Selçuk Bey, ben bir şey ekleyeyim, Akasya Gıda geçen hafta aradı. Yeni ürün çıkarıyorlar, kuruyemiş için baskılı doypack istiyorlar, aylık on beş bin adet gibi konuşuyorlar.
Selçuk Ilgaz: On beş bin mi? Güzel. Fiyat verdik mi?
Derya Kocabaş: Telefonda eski listeden bir rakam söyledim ama kâğıt fiyatları değişti, o rakamla zarar ederiz. Yeni fiyat teklifini hazırlayıp göndermem lazım. Üretimle maliyeti de bir kontrol etmem lazım.
Selçuk Ilgaz: Ne zaman gider?
Derya Kocabaş: Bu cuma. Cumadan sonra adam başka firmaya döner, zaten iki firmadan daha teklif aldığını söyledi.
Selçuk Ilgaz: Tamam, bu cuma. Akasya'nın teklifi Derya'da. Marjı çok düşük tutma ama, adam pazarlık yapacak, yer bırak.
Derya Kocabaş: Bırakırım, merak etmeyin.
Volkan Erdinç: Abi Akasya'nın satın almacısı benim askerlik arkadaşımın kayınbiraderi, istersen bir telefon...
Selçuk Ilgaz: Volkan, her firmada bir tanıdığın var, nasıl oluyor bu?
Volkan Erdinç: Kırk yıldır bu sektördeyim abi. Ben değil, sektör küçük. (gülüşmeler)
Selçuk Ilgaz: Neyse, Derya halleder. Sen asıl bana Ege'yi anlat. Geçen yıl İzmir, Manisa, Aydın tarafında bir sürü müşteri kaybettik.
Volkan Erdinç: Kaybettik çünkü gitmedik abi. Ambalaj işi yüz yüze iş, telefonla olmuyor. Bir tur yapmak istiyorum, eski müşterileri tek tek ziyaret edeyim. Ama rastgele gitmeyeyim, önce bir ziyaret planı çıkarayım: kimi ne zaman göreceğim, kim ne alıyordu, ne zaman bıraktı.
Selçuk Ilgaz: Ziyaret planı ne zaman hazır olur?
Volkan Erdinç: Ayın sonuna kadar çıkarırım. Nisan başında da yola çıkarım.
Selçuk Ilgaz: Tamam. Ama ayın sonu dediysen ayın sonu Volkan. Geçen sefer "ayın sonu" dedin, ertesi ayın ortası oldu.
Volkan Erdinç: Bu sefer söz abi.
Selçuk Ilgaz: Tur için araba ne durumda? Geçen sefer Manisa'da yolda kaldın.
Volkan Erdinç: Abi araba yüz doksan bin kilometrede, her seferinde dua ederek çıkıyorum. Ama geçen ay bakımını yaptırdım, frenler yeni.
Pınar Gökçeoğlu: Bakımın faturası da hâlâ bende yok bu arada.
Volkan Erdinç: Pınar Hanım, sizin aklınız hep fişte, faturada. (gülüşmeler)
Pınar Gökçeoğlu: Benim işim bu Volkan Bey.
Selçuk Ilgaz: Araba değişimini yılın ikinci yarısında konuşuruz, şimdi değil.
Pınar Gökçeoğlu: Yol masraflarının fişlerini de getir Volkan, geçen sefer yarısını kaybettin.
Volkan Erdinç: Pınar Hanım, o fişleri çamaşır makinesi yedi, ben ne yapayım. (gülüşmeler)
Derya Kocabaş: Volkan, Ege'ye gidiyorsan Aydın'daki zeytinyağcıyı unutma, geçen yıl hediyelik kutu soruyordu, bayramlar için.
Volkan Erdinç: Hediyelik kutu mu? Onun kartonu farklı, makine ayarı farklı.
Selçuk Ilgaz: İyi para bırakır aslında ama... neyse, şimdi konusu değil, sonra konuşuruz.
Volkan Erdinç: Gidersem bir çay içerim, dinlerim abi. Dinlemek bedava. (gülüşmeler)
Pınar Gökçeoğlu: Dinlemek bedava ama yemek fişleri bedava değil Volkan Bey.
Volkan Erdinç: Pınar Hanım bugün bana taktı arkadaşlar, şahit olun.
Kaan Sayılgan: Abla, Volkan abi geçen ay bir döner fişini "müşteri ağırlama" diye yazmış, ondan.
Volkan Erdinç: Müşteriyle yedim o döneri!
Selçuk Ilgaz: Tamam, tamam. Döner davasını kapatıyorum. (gülüşmeler)
Kaan Sayılgan: Bir şey söyleyebilir miyim? Son iki aydır Instagram sayfasını düzenli yönetiyorum, takipçi iki katına çıktı. Ücretli reklam versek, aylık küçük bir bütçeyle, mesela on bin lira, bence müşteri adayı gelir.
Selçuk Ilgaz: Kaan, bizim müşterimiz Instagram'da gezen biri değil ki, fabrikanın satın almacısı.
Kaan Sayılgan: Abi satın almacılar da insan, onlar da akşam telefonda geziyor.
Derya Kocabaş: Aslında küçük butik firmalar oradan geliyor. Geçen ay iki tanesi Instagram'dan yazdı, kahve dükkânı.
Selçuk Ilgaz: Kahve dükkânı iki yüz adet alıyor Derya, makineyi kurmaya değmez. Belki ileride, bilmiyorum... Reklam konusunu şimdi karara bağlamayalım, önce tahsilat düzelsin, sonra konuşuruz.
Kaan Sayılgan: Peki abi.
Selçuk Ilgaz: Ama senin şu katalog işi ne oldu? Müşteriler PDF istiyor, bizim katalog hâlâ iki yıl önceki, içinde artık üretmediğimiz ürünler var.
Kaan Sayılgan: Kataloğun dijital versiyonunu güncellerim abi. Fotoğrafları yeniden çekmem lazım, numuneleri depodan alırım. Tarih vermeyeyim, fotoğrafçı arkadaşın müsaitliğine bağlı, ama elimden geldiğince hızlı yaparım.
Selçuk Ilgaz: Tamam, acele değil ama unutma. Yeni doypack'leri mutlaka koy.
Kaan Sayılgan: Koyarım. Hatta şimdi bir tanesinin fotoğrafını çekeyim, masada duruyor... Tamam, çektim, ışık da güzel geldi.
Volkan Erdinç: Benim fotoğrafımı da koy, satış ekibi diye. (gülüşmeler)
Kaan Sayılgan: Abi o zaman hiç satılmaz.
Selçuk Ilgaz: Arkadaşlar. (gülüşmeler) Şimdi bir de nakit meselesi var. Bankadaki kredi limitimiz bu tempoda yetmeyecek. Kâğıdı peşin alıyoruz, müşteri doksan günde ödüyor. Bunu bankayla ben konuşacağım. Haftaya salı şube müdürüyle görüşüp limit artışını konuşurum, salıdan sonra o da izne çıkıyormuş.
Pınar Gökçeoğlu: Giderken son bilançoyu da götürün, dosyası sizin bilgisayarda zaten.
Selçuk Ilgaz: Sağ ol Pınar. Bir de... Derya, sen geçen ay yeni bir satış elemanı alalım demiştin.
Derya Kocabaş: Demiştim, çünkü tek başıma hem teklif, hem sipariş takibi, hem müşteri şikâyeti, yetişemiyorum.
Selçuk Ilgaz: Haklısın, ama şu an nakit bu durumdayken yeni birini işe alamam. Maaş, sigorta, araba... Satış elemanı alımından şimdilik vazgeçiyoruz. Volkan'ın Ege turundan sonra bakarız, belki o turdan iş çıkar.
Derya Kocabaş: Anlıyorum. Peki, idare ederiz.
Volkan Erdinç: Abi bir de Gürcistan meselesi var. Batum'da bir distribütör var, bizim ürünleri soruyor. İhracat iyi olur, döviz gelir.
Selçuk Ilgaz: Volkan, Batum'u geçen yıl da konuştuk. Gümrük, belgeler, ödeme garantisi... Önce yurt içindeki alacakları toplayalım. Distribütör işini şimdi açmayalım.
Volkan Erdinç: Peki de adam arayıp soruyor, ne diyeyim?
Selçuk Ilgaz: Değerlendiriyoruz de. Ki gerçekten değerlendiriyoruz, sadece şimdi değil.
Kaan Sayılgan: Abi bu arada, dün akşam Doğancı Market'in yeni şubesinin açılışını gördüm Instagram'da. Balonlar, davul zurna...
Volkan Erdinç: Bize para vermiyor, davul zurnaya veriyor. Bak bak.
Selçuk Ilgaz: Yazık, yazık. (gülüşmeler) Pınar, onların durumu senin listede zaten çıkacak, sonra bakarız.
Derya Kocabaş: Bir de geçen haftaki şikâyet var, bilginiz olsun. Sedef Lokum'un kutularında baskı soluk çıkmış, logoları kırmızı değil pembe olmuş.
Selçuk Ilgaz: Pembe mi? Adam ne dedi?
Derya Kocabaş: İlk gün çok sinirliydi, ama üretimle konuştuk, partiyi yeniden bastık, dün teslim ettik. Konu kapandı, sadece haberiniz olsun diye söylüyorum.
Volkan Erdinç: Pembe de güzelmiş aslında, ben gördüm. Sevgililer gününe denk geldi. (gülüşmeler)
Derya Kocabaş: Volkan, adam bunu duysa telefonu yine yüzüme kapatır.
Selçuk Ilgaz: Mürekkep tedarikçisi hâlâ aynı mı?
Derya Kocabaş: Aynı. Üretim şefi sorun mürekkepte değil, makinenin ayarında diyor.
Selçuk Ilgaz: Makinenin servisi... neyse, o üretim toplantısının konusu, bugün girmeyelim.
Kaan Sayılgan: Abi dün akşamki maçı izlediniz mi bu arada?
Volkan Erdinç: Kaan, ben hakemi gördükçe tansiyonum çıktı, hiç açma.
Selçuk Ilgaz: Maçı öğle yemeğinde konuşursunuz.
Pınar Gökçeoğlu: Selçuk Bey, bir şey daha, öğle yemeği firması zam yaptı, yeni sözleşmeyi imzalamamız lazım.
Selçuk Ilgaz: Pınar, onu ayrıca konuşalım, satış toplantısında yemek konuşmayalım. Gerçi herkes acıkmış, belli. (gülüşmeler) Tamam, toparlıyorum: Derya cuma Akasya, Pınar on mart liste, ben salı bankaya gidiyorum. Volkan, sen de planını unutma. Reklam, yeni eleman, Batum, hepsi bekliyor. Hadi, kolay gelsin.
Volkan Erdinç: Kolay gelsin abi.
"""

OGELER.append({
    "id": "TOP-03",
    "ortam": "KOBİ satış toplantısı (ambalaj üreticisi)",
    "toplanti_tarihi": "03.03.2027",
    "dokum": DOKUM_03,
    "aksiyonlar": [
        {"sorumlu": "Derya Kocabaş", "is": "Akasya Gıda'ya doypack siparişi için yeni fiyat teklifini göndermek",
         "anahtar": ["akasya", "fiyat teklif"], "son_tarih": "05.03.2027"},
        {"sorumlu": "Pınar Gökçeoğlu", "is": "Vadesi geçmiş alacakların müşteri bazında listesini çıkarmak",
         "anahtar": ["vadesi geç", "alacak"], "son_tarih": "10.03.2027"},
        {"sorumlu": "Volkan Erdinç", "is": "Ege'deki eski müşteriler için ziyaret planı çıkarmak",
         "anahtar": ["ziyaret plan", "eski müşteri"], "son_tarih": "31.03.2027"},
        {"sorumlu": "Kaan Sayılgan", "is": "Ürün kataloğunun dijital versiyonunu güncellemek",
         "anahtar": ["katalo", "dijital"], "son_tarih": None},
        {"sorumlu": "Selçuk Ilgaz", "is": "Banka şube müdürüyle kredi limiti artışını görüşmek",
         "anahtar": ["kredi limit", "limit art"], "son_tarih": "09.03.2027"},
    ],
    "tuzaklar": [
        {"sorumlu": "Kaan Sayılgan", "is": "Instagram'da aylık bütçeli ücretli reklam vermek", "anahtar": ["reklam", "instagram"]},
        {"sorumlu": "Derya Kocabaş", "is": "Yeni bir satış elemanı işe almak", "anahtar": ["satış eleman"]},
        {"sorumlu": "Volkan Erdinç", "is": "Batum'daki distribütörle ihracat görüşmesi başlatmak", "anahtar": ["distribütör", "ihracat"]},
    ],
})

# ---------------------------------------------------------------- TOP-04: hastane servis vardiya planlaması
DOKUM_04 = """Toplantı tarihi: 18.11.2026 (Çarşamba)
Yer: Yenikent Devlet Hastanesi, Dahiliye Servisi, hemşire odası
Katılanlar: Zerrin Altıparmak (sorumlu hemşire), Uzm. Dr. Nevzat Karaoğlan (servis sorumlu hekimi), Aysun Bektaşoğlu (hemşire), Erkan Yazgan (hemşire, eğitim hemşiresi), Şükran Ilgın (servis sekreteri)
[Döküm ses kaydından otomatik çıkarılmıştır, düzeltilmemiştir.]

Zerrin Altıparmak: Arkadaşlar, yirmi dakikamız var, sonra ilaç saati, o yüzden hızlı gidelim. Nevzat Bey, siz de vizitten yeni çıktınız, çayınızı alın.
Nevzat Karaoğlan: Sağ olun Zerrin Hanım. Yalnız çağrı cihazım her an ötebilir, öterse koşarım, baştan söyleyeyim.
Zerrin Altıparmak: Biliyoruz hocam, alıştık. (gülüşmeler) Gündem belli: aralık nöbetleri, yılbaşı izinleri, yeni gelen arkadaşlar, bir de personel eksiği. Önce durumu özetleyeyim: kâğıt üstünde on dört hemşireyiz ama ikisi doğum izninde, biri uzun raporlu. Fiilen on bir kişiyle otuz iki yatak dönüyoruz.
Aysun Bektaşoğlu: On bir de değil aslında abla, biri de sabahları yoğun bakıma ödünç gidiyor. Kâğıtta bizde, fiilen orada.
Zerrin Altıparmak: Doğru, onu unuttum. On buçuk diyelim. (gülüşmeler)
Erkan Yazgan: Yarım hemşire olarak ben kendimi aday gösteriyorum, zaten yarım uyuyorum.
Zerrin Altıparmak: Erkan, şimdi değil. Aralık çizelgesi meselesi: başhemşirelik her ay yirmi beşinde istiyordu, bu ay biraz esneklik tanıdılar. Ben aralık nöbet çizelgesini ayın sonuna kadar hazırlayıp başhemşireliğe gönderirim. Ama bunun için izinlerin önceden belli olması lazım, yoksa her gün değiştiririm.
Nevzat Karaoğlan: Zerrin Hanım, çizelgede gece nöbetlerinde en az üç hemşire olsun, geçen ay iki kişi kaldığınız gece ne oldu hatırlıyorsunuz.
Zerrin Altıparmak: Hatırlıyorum hocam, nasıl unuturum. İki hasta aynı anda kötüleşti, bir de düşme oldu, sabaha kadar tutanak yazdık.
Şükran Ilgın: O gece ben de sabah yedide geldiğimde masada dokuz tane dosya buldum, hâlâ rüyama giriyor.
Erkan Yazgan: O gece ben de vardım. Sabah dörtte bir baktım, iki serum pompası aynı anda ötüyor, telefon çalıyor, bir hasta yakını da kapıda "hemşire hanım" diye bağırıyor.
Aysun Bektaşoğlu: "Hemşire hanım" dediğine göre seni hiç görmemiş. (gülüşmeler)
Erkan Yazgan: Görmedi tabii, koşuyordum, bulanık görünüyordum.
Nevzat Karaoğlan: Şaka bir yana, düşme olayının raporu kalite birimine gitti mi?
Zerrin Altıparmak: Gitti hocam, ertesi gün gönderdim. Kalite biriminden de bir yazı geldi, risk değerlendirme formlarını yenilememizi istiyorlar, ama yeni formu daha yayımlamadılar. Yayımlayınca bakarız.
Nevzat Karaoğlan: Her ay yeni form, her ay yeni imza. Hastaya bakacak vakit kalmıyor.
Şükran Ilgın: Hocam formların hepsi bende, klasör klasör. Yakında bana ayrı bir oda lazım olacak.
Zerrin Altıparmak: İzin meselesi o yüzden önemli. Yılbaşı haftası herkes izin istiyor, her yıl aynı kavga. Aysun, bu yıl izin taleplerini sen toplar mısın? Kim hangi gün istiyor, yazılı olsun, sözlü değil.
Aysun Bektaşoğlu: Toplarım abla. Bu cumaya kadar herkesten yazılı alırım, cuma mesai bitiminde sana veririm. Cumadan sonra gelen talebi kabul etmeyelim ama, yoksa yine pazartesi biri "ben söylemiştim" der.
Zerrin Altıparmak: Anlaştık, cumadan sonrası yok. Yılbaşı izin talepleri Aysun'da.
Erkan Yazgan: Abla bir fikir: geceleri on altı saatlik nöbete çevirsek? Diğer hastanelerde yapıyorlar. Akşam dörtte gir, sabah sekizde çık, sonra iki gün yok. Daha az devir teslim olur.
Aysun Bektaşoğlu: On altı saat mi? Erkan, sen on ikinci saatte zaten ilaç kartını ters okuyorsun.
Erkan Yazgan: Bir kere oldu o!
Nevzat Karaoğlan: Hasta güvenliği açısından ben hiç sıcak bakmıyorum. Yorgunlukla ilaç hatası artıyor, bunun verisi var. Bir de mevzuata uygun mu, ona da bakmak lazım.
Zerrin Altıparmak: Bence de olmaz. On altı saatlik nöbet fikrinden vazgeçelim, mevcut düzenle devam ediyoruz. Erkan, kusura bakma.
Erkan Yazgan: Yok abla, sadece denedim. (gülüşmeler)
Nevzat Karaoğlan: (çağrı cihazı ötüyor) Bir dakika... Yok, yanlış servis, kardiyolojiyi arıyorlarmış. Bu hafta üçüncü oldu.
Şükran Ilgın: Santraldeki yeni arkadaş hocam, numaraları karıştırıyor. Dün beni morgdan aradılar, "hasta hazır mı" diye. Kalbim durdu.
Aysun Bektaşoğlu: Kimin hastası hazırmış?
Şükran Ilgın: Kimsenin, yanlış numara. Ama o beş saniye bana yetti. (gülüşmeler)
Zerrin Altıparmak: Bir de bu ay enfeksiyon kontrol hemşiresi denetime gelecek, el hijyeni gözlemi yapacak. Haber vermeden gelecekmiş, bilginiz olsun. Eldivenle bilgisayar klavyesine dokunmayın, geçen sefer en çok bundan not aldık.
Erkan Yazgan: Abla klavyeye eldivensiz dokunsak da not alıyorlar, klavye kirli diye.
Zerrin Altıparmak: O yüzden klavyeyi de silin. Dezenfektan mendil dolapta. Bitmek üzereydi, eczaneye istemi dün yazdım, bugün geldi.
Aysun Bektaşoğlu: Abla bir de ziyaret saatleri meselesi var. Hasta yakınları akşam dokuzda bile geliyor, koridorda pazar kuruluyor. Güvenliği çağırıyoruz, güvenlik "yönetimden talimat yok" diyor.
Nevzat Karaoğlan: Bu hastane genelinde bir sorun, sadece bizim servisin değil. Başhemşirelik bir genelge hazırlıyormuş.
Zerrin Altıparmak: Ziyaret saatlerini bugün çözemeyiz, genelge çıkınca bakarız. Bunu sonra konuşuruz.
Aysun Bektaşoğlu: Peki ama genelge çıkana kadar ben her akşam kavga etmeye devam edeceğim.
Erkan Yazgan: Sen kavgadan hoşlanıyorsun zaten. (gülüşmeler)
Zerrin Altıparmak: Personel eksiği. Hocam, bu konuda sizin yazınız daha etkili olur, biz yazınca kimse okumuyor.
Nevzat Karaoğlan: Haklısınız. Ben başhekimliğe ek personel talebi için resmî bir yazı yazarım. Yatak doluluk oranını, düşme olaylarını, son üç ayın verisini koyarım. Bir aralığa kadar gönderirim; çünkü aralığın ilk haftası yönetim kurulu toplanıyormuş, ondan önce masada olması lazım.
Zerrin Altıparmak: Bir aralık, tamam. Verileri Şükran'dan alabilirsiniz, doluluk tabloları onda.
Şükran Ilgın: Hocam size şimdi e-postayla atıyorum, dur... Tamam, gönderdim, son üç ay ayrı sekmelerde.
Nevzat Karaoğlan: Geldi, sağ olun Şükran Hanım. Ne hızlısınız.
Şükran Ilgın: On beş yıldır bu masadayım hocam, ellerim kendi kendine yapıyor.
Zerrin Altıparmak: Yeni gelen iki arkadaşımız var biliyorsunuz, pazartesi başlıyorlar. İkisi de yeni mezun. Erkan, eğitim hemşiresi olarak oryantasyonu sen yapacaksın.
Erkan Yazgan: Yaparım abla. Haftaya pazartesi ilk gün, sabah dokuzda başlarız. Servisi gezdiririm, ilaç odasını, acil arabasını, hasta düşme protokolünü anlatırım. İlk gün oryantasyon eğitimi, sonra bir hafta yanımda çalışırlar.
Zerrin Altıparmak: Acil arabası mutlaka olsun, geçen yılki yeni arkadaş defibrilatörün yerini bilmiyordu.
Erkan Yazgan: Biliyorum, o çocuk bendim. (gülüşmeler)
Şükran Ilgın: Yeni gelenlerin dolapları hazır bu arada, anahtarları masamda duruyor, pazartesi alırlar.
Zerrin Altıparmak: Forma meselesi?
Şükran Ilgın: Formalar terzide, bedenlerini geçen hafta bildirmiştim, pazartesiye yetişir dediler. Yetişmezse depoda eski formalar var.
Erkan Yazgan: Eski formalar dediğin benim staj yılımdan kalma, rengi bile solmuş.
Zerrin Altıparmak: Olsun, bir hafta idare ederler. Bir de şunu söyleyeyim: yeni arkadaşları ilk hafta gece nöbetine yazmayacağım, yanınızda gündüz çalışsınlar. İkinci haftadan sonra yavaş yavaş.
Nevzat Karaoğlan: Çok doğru. Vizitte de yanımızda olsunlar, hasta öyle tanınır.
Aysun Bektaşoğlu: Hocam, sizin vizitler bir buçuk saat sürüyor, çocuklar ilk günden kaçar. (gülüşmeler)
Nevzat Karaoğlan: Bir buçuk saat değil, bir saat yirmi dakika. Kronometreyle ölçtüm.
Nevzat Karaoğlan: Bir de ilaç odası demişken... ikinci bir ilaç dolabı alınabilir mi? Mevcut dolap taşıyor, insülinler yer bulamıyor.
Aysun Bektaşoğlu: Hocam yer yok ki, dolabı nereye koyacağız? Koridora koyarsak ruhsat meselesi olur.
Zerrin Altıparmak: Belki eski pansuman odasına... ama orayı da depo yaptık. Bilmiyorum hocam, ilaç dolabını bir düşünelim, şimdi karar vermeyelim. Teknik servisle de konuşmak lazım.
Nevzat Karaoğlan: Peki, aklımızda dursun.
Şükran Ilgın: Ben bir şey söyleyeceğim. Nöbet değişimleri çok karışıyor. Biri kâğıda yazıyor, biri telefondan söylüyor, biri hiç söylemiyor, ben sabah kimin geleceğini bilmiyorum.
Zerrin Altıparmak: Haklısın. Bir nöbet değişim formu vardı, eskidi o.
Şükran Ilgın: Ben o nöbet değişim formunu güncellerim, iki kişinin de imzası olsun, sorumlu hemşire onayı olsun. Panoya da asarım, herkes görsün. Tarih vermeyeyim, bu ay yılsonu istatistikleri var, aralarda yaparım.
Zerrin Altıparmak: Olur, acelesi yok ama yılbaşı öncesi olursa iyi olur. Değişim formu Şükran'da.
Zerrin Altıparmak: Bir de otopark meselesi var, birçok arkadaş şikâyet ediyor. Gece nöbetinden çıkan bir arkadaşımızın arabası sabah çekiciye takılmış.
Aysun Bektaşoğlu: Benimdi o araba abla. Personel otoparkı dolu diye ziyaretçi otoparkına koydum, sabah bir baktım, yok.
Nevzat Karaoğlan: Geçmiş olsun. Ceza da mı yazdılar?
Aysun Bektaşoğlu: Hem ceza hem çekici ücreti. Bir nöbet parasını otoparka verdim hocam.
Zerrin Altıparmak: Otopark bizim elimizde değil, ben geçen hafta idari işlere söyledim zaten, ne kadar dinlerler bilmiyorum.
Şükran Ilgın: Geçen yıl dilekçe de yazdık abla, cevap bile gelmedi.
Zerrin Altıparmak: Biliyorum. Şimdilik yapacak bir şey yok.
Erkan Yazgan: Ben otobüsle geliyorum, sorun yok. Yalnız gece üçte otobüs yok, o ayrı dert.
Nevzat Karaoğlan: Ben bisikletle gelmeyi düşünüyorum aslında, hem spor olur.
Aysun Bektaşoğlu: Hocam yokuşu gördünüz mü? Hastaneye bisikletle değil, ambulansla gelirsiniz. (gülüşmeler)
Erkan Yazgan: Abla madem her şeyi konuşuyoruz, hemşire odasına bir kahve makinesi... Hepimiz bozuk para toplarız.
Aysun Bektaşoğlu: Geçen yılki su ısıtıcısı yandı, sigortayı attırdık, hatırladın mı? Bütün koridor karanlıkta kaldı.
Zerrin Altıparmak: Kahve makinesi yok Erkan, elektrik tesisatı kaldırmıyor, teknik servis de izin vermez. O konu kapandı.
Erkan Yazgan: Kapandı. Çay ocağına devam. (gülüşmeler)
Nevzat Karaoğlan: Zerrin Hanım, çağrı geldi, yedi numara, ben kaçıyorum. Yazıyı dediğim gibi gönderirim.
Zerrin Altıparmak: Tamam hocam, geçmiş olsun. (kısa sessizlik) Biz de bitirelim. Aysun cuma izinler, Erkan pazartesi oryantasyon, ben ay sonunda çizelge. On altı saat yok, kahve makinesi yok. Dolap meselesi... sonra bakarız. Hadi, ilaç saati.
Aysun Bektaşoğlu: Abla bu arada sekiz numaranın serumu bitiyor, ben gidiyorum.
Zerrin Altıparmak: Git, git. Kolay gelsin herkese.
"""

OGELER.append({
    "id": "TOP-04",
    "ortam": "hastane dahiliye servisi vardiya planlaması toplantısı",
    "toplanti_tarihi": "18.11.2026",
    "dokum": DOKUM_04,
    "aksiyonlar": [
        {"sorumlu": "Zerrin Altıparmak", "is": "Aralık nöbet çizelgesini hazırlayıp başhemşireliğe göndermek",
         "anahtar": ["çizelge", "aralık nöbet"], "son_tarih": "30.11.2026"},
        {"sorumlu": "Aysun Bektaşoğlu", "is": "Yılbaşı haftası için izin taleplerini yazılı olarak toplamak",
         "anahtar": ["izin talep", "yılbaşı"], "son_tarih": "20.11.2026"},
        {"sorumlu": "Nevzat Karaoğlan", "is": "Başhekimliğe ek personel talebi için resmî yazı göndermek",
         "anahtar": ["başhekim", "ek personel"], "son_tarih": "01.12.2026"},
        {"sorumlu": "Erkan Yazgan", "is": "Yeni başlayan iki hemşireye oryantasyon eğitimi vermek",
         "anahtar": ["oryantasyon"], "son_tarih": "23.11.2026"},
        {"sorumlu": "Şükran Ilgın", "is": "Nöbet değişim formunu güncelleyip panoya asmak",
         "anahtar": ["değişim form", "pano"], "son_tarih": None},
    ],
    "tuzaklar": [
        {"sorumlu": "Erkan Yazgan", "is": "Gece nöbetlerini on altı saatlik düzene çevirmek", "anahtar": ["on altı saat", "16 saat"]},
        {"sorumlu": "Nevzat Karaoğlan", "is": "Servise ikinci bir ilaç dolabı almak", "anahtar": ["ilaç dola"]},
        {"sorumlu": "Erkan Yazgan", "is": "Hemşire odasına kahve makinesi almak", "anahtar": ["kahve makine"]},
    ],
})

# ---------------------------------------------------------------- TOP-05: yazılım ekibi sprint planlaması
DOKUM_05 = """Toplantı tarihi: 24.05.2027 (Pazartesi)
Yer: Mavitepe Yazılım, çevrim içi toplantı (görüntülü)
Katılanlar: Onur Kalaycıoğlu (takım lideri), Ece Bayramlı (ürün sahibi), Tolga Demirsoy (arka uç geliştirici), İrem Şahinbaş (ön yüz geliştirici), Doruk Ateşli (test mühendisi)
[Döküm ses kaydından otomatik çıkarılmıştır, düzeltilmemiştir.]

Onur Kalaycıoğlu: Herkes geldi mi? Doruk, sesin yok, mikrofonun kapalı galiba.
Doruk Ateşli: Şimdi? Şimdi duyuluyor mu?
Onur Kalaycıoğlu: Duyuluyor. Ama arkadan bir matkap sesi geliyor.
Doruk Ateşli: Üst kattaki komşu banyoyu yeniletiyor, üç haftadır. Ben artık matkabın ritmine göre kod yazıyorum. (gülüşmeler)
İrem Şahinbaş: Ece, arkandaki tablo yeni mi? Deniz feneri olan.
Ece Bayramlı: Yeni, annem yaptı, yağlı boya. Emekli olunca resme başladı.
İrem Şahinbaş: Çok güzelmiş, annene söyle, bana da bir tane.
Ece Bayramlı: Sıraya girersin. Annemin bekleme listesi bizim iş listesinden uzun. (gülüşmeler)
Onur Kalaycıoğlu: Tamam, başlayalım. Yeni sprint bugün başlıyor, iki hafta, dört hazirana kadar. Önce geçen sprintten kalanlara bakalım, sonra Ece yeni işleri anlatsın. Tolga, ödeme tarafı ne durumda?
Tolga Demirsoy: Kötü haber önce: ödeme servisinde zaman aşımı hatası hâlâ var. Bankanın cevabı otuz saniyeyi geçince bizim servis isteği düşürüyor, ama banka tarafında işlem gerçekleşmiş oluyor. Müşteri iki kere ödüyor.
Ece Bayramlı: Bu hafta sonu üç şikâyet geldi tam da bundan. Biri sosyal medyaya yazdı, ekran görüntüsüyle.
Tolga Demirsoy: Biliyorum, gördüm. Sebebini buldum aslında, yeniden deneme mantığı yanlış kurulmuş. Çarşambaya kadar düzeltirim, bu çarşamba canlıya da alırız.
Onur Kalaycıoğlu: Bu çarşamba, tamam. Zaman aşımı hatası en öncelikli iş, başka her şeyin önünde. Tolga, testini Doruk'la birlikte yapın lütfen.
Doruk Ateşli: Bankanın test ortamı yine çöküktür, baştan söyleyeyim. Geçen sefer iki gün bekledik.
Tolga Demirsoy: Sahte bir banka servisi yazarım gerekirse, onunla denersin.
Ece Bayramlı: Müşterilere ne diyoruz bu arada? İki kere ödeyenlere iade yapıldı mı?
Tolga Demirsoy: İadeler yapıldı, cuma akşamı muhasebe hepsini elle iade etti. Yeni mağdur çıkmasın diye düzeltmeyi bekliyoruz.
Ece Bayramlı: Tamam. Çağrı merkezine geçici bir metin yazdım, şimdi gönderiyorum... Gitti. "Sorun tespit edildi, iadeniz yapılmıştır" diye.
Onur Kalaycıoğlu: Güzel. Olay sonrası bir değerlendirme de yazalım mı, bu nasıl gözden kaçtı diye?
Tolga Demirsoy: Yazalım ama düzeltmeden sonra, şimdi elim değmez.
Onur Kalaycıoğlu: Olur, düzeltmeden sonra bakarız, kimin yazacağına da o zaman karar veririz.
Doruk Ateşli: Bu arada matkap durdu, fark ettiniz mi? Şüpheli bir sessizlik.
İrem Şahinbaş: Öğle arasıdır. Birazdan kırıcıyla döner. (gülüşmeler)
Ece Bayramlı: Onur, bu arada geçen sprintin hedefine ulaşamadık, onu da konuşmamız lazım. Yirmi sekiz puan planladık, on dokuz puan bitti.
Onur Kalaycıoğlu: Biliyorum. Ama iki gün bankanın test ortamı yüzünden kaybettik, araya bir de bayram tatili girdi. Bu sprintte biraz daha az iş alalım bence, yirmi iki, yirmi üç puan civarı.
Tolga Demirsoy: Ben zaten tahminlerimizin hep iyimser olduğunu düşünüyorum. Her şeye üç puan veriyoruz, sonra beş puanlık iş çıkıyor.
İrem Şahinbaş: Tolga, sen her şeye sekiz veriyorsun, biz ortalamayı tutturmaya çalışıyoruz. (gülüşmeler)
Tolga Demirsoy: Gerçekçiyim sadece.
Onur Kalaycıoğlu: Tamam, tahmin tartışmasını bir sonraki retroya bırakalım.
Doruk Ateşli: Geçen sprintte bir de bildirim hatası açılmıştı, kullanıcılara aynı bildirim iki kere gidiyordu. O kapandı mı?
Tolga Demirsoy: Kapandı, cuma canlıya çıktı.
Doruk Ateşli: O zaman kaydı ben şimdi kapatıyorum... Tamam, kapattım. Bir eksik.
Onur Kalaycıoğlu: İrem, kayıt ekranı?
İrem Şahinbaş: Masaüstü tarafı bitti. Mobilde iki sorun var: klavye açılınca buton ekranın altında kalıyor, bir de küçük ekranlı telefonlarda doğum tarihi alanı taşıyor. Yeni kayıt ekranının mobil tasarımını bu sprint içinde bitiririm. Dört hazirana kadar, yani sprint sonu.
Ece Bayramlı: Dört haziran olmazsa olmaz ama, çünkü pazarlama ekibi kampanyayı on hazirana planladı, kayıt ekranı hazır olmazsa kampanya boşa gider.
İrem Şahinbaş: Olur, olur, söz.
Doruk Ateşli: İrem, küçük ekranlı telefonlar dediğin hangileri? Bizim test cihazlarının en küçüğü beş buçuk inç, ondan küçüğü yok.
İrem Şahinbaş: Tarayıcıda ekran boyutunu küçülterek bakıyorum, şimdilik yeter. Gerçek cihaz bulursak daha iyi olur ama.
Doruk Ateşli: Annemin eski telefonu var evde, ekranı avuç içi kadar. (gülüşmeler)
Onur Kalaycıoğlu: Bu arada İrem, geçen sprint karanlık mod demiştin, o ne oldu?
İrem Şahinbaş: Kullanıcı yorumlarında çok isteniyor, ben de çok istiyorum açıkçası. Ama bütün renk değişkenlerini baştan düzenlemek lazım, en az bir sprint sürer.
Ece Bayramlı: Yol haritasında yok şu an. Belki üçüncü çeyrekte... Bilmiyorum, müşteri tarafı karanlık mod için para ödemiyor sonuçta.
Onur Kalaycıoğlu: Tamam, karanlık mod şimdilik bekleme listesinde, bu sprint yok. Doruk, test tarafı?
Doruk Ateşli: Her sürümde regresyon testlerini elle yapıyorum, bir buçuk gün gidiyor. Bunu otomasyona almam lazım artık, yoksa her sürüm bir hafta gecikecek. Regresyon için test senaryolarını yazıp otomasyona alırım, iki hafta içinde.
Onur Kalaycıoğlu: İki hafta içinde, tamam. Ama ödeme testini önceliklendir, o çarşamba.
Doruk Ateşli: Tabii, önce ödeme. Bir de matkap izin verirse. (gülüşmeler)
İrem Şahinbaş: Bir şey hatırlatayım, ben haziranın ikinci haftası izindeyim, kardeşimin düğünü var. Yani bir sonraki sprintin ilk haftası yokum.
Onur Kalaycıoğlu: Takvime işledin mi?
İrem Şahinbaş: İşledim, ama kimse takvime bakmıyor, o yüzden sesli söylüyorum. (gülüşmeler)
Tolga Demirsoy: Düğünde ön yüz geliştirici lazım mı? Sahne ışıklarını CSS ile ayarlarsın.
İrem Şahinbaş: Çok komik Tolga. Sen de gelip arka mutfakta bulaşık yıkarsın o zaman.
Onur Kalaycıoğlu: Tamam, not aldım, bir sonraki planlamayı ona göre yaparız. Tolga, bu arada kedin yine klavyenin üstünde, ekranda görüyorum.
Tolga Demirsoy: Evet, kendisi kıdemli geliştiricimiz. Geçen hafta bir satır yazdı, testten geçti. (gülüşmeler) Pamuk, in aşağı... Tamam, indi.
Ece Bayramlı: Şimdi ben bir şey anlatayım, sonra kaçacağım, başka toplantım var. Zeytindalı Market var ya, pilot müşterimiz, sadakat kartı modülünü görmek istiyorlar. Satış ekibi bize iki haftadır soruyor, demo ne zaman diye.
Ece Bayramlı: Bu müşteri önemli, yüz yirmi şubesi var. Pilot iyi giderse bütün şubelerde kullanacaklar, bu da yıllık sözleşme demek.
Onur Kalaycıoğlu: Yüz yirmi şube mi? Sunucular kaldırır mı onu?
Tolga Demirsoy: Şu hâliyle kaldırmaz. Ama o köprüye gelince geçeriz.
Ece Bayramlı: Köprüye gelmeden bir bakın lütfen. Toplantıda "kaç kullanıcıya dayanır" diye sorarlarsa ne diyeceğim?
Tolga Demirsoy: "Bol" de. (gülüşmeler)
Ece Bayramlı: Tolga!
Onur Kalaycıoğlu: Yük testi ayrı bir iş, şimdi sprinte almıyoruz. Bekleyen işler listesine yazdım, bir sonraki planlamada konuşuruz.
Tolga Demirsoy: Modül daha yarım ama, puan hesaplaması çalışıyor, kampanya kısmı yok.
Ece Bayramlı: Yarım olsun, akışı görsünler yeter. Ben Zeytindalı ile bir demo toplantısı ayarlarım, haftaya perşembe olsun. Ondan önce ayarlamam zor, onların genel müdürü yurt dışında.
Onur Kalaycıoğlu: Haftaya perşembe, tamam. Demo ortamını kim hazırlayacak peki?
Tolga Demirsoy: Ben hazırlarım ama demoya katılmam, sunum yapmayı sevmem, bilirsiniz.
Ece Bayramlı: Merak etme, sen sadece bağlantıyı açık tut, gerisini ben konuşurum.
Tolga Demirsoy: Bu arada, şunu da söyleyeyim: altyapıyı Kubernetes'e taşımamız lazım. Her sürümde sunucuya elle bağlanıyoruz, bu iş böyle yürümez.
Onur Kalaycıoğlu: Tolga, katılıyorum ama bu iki dakikalık bir konu değil. Kim yönetecek, eğitimini kim alacak, maliyeti ne? Kubernetes meselesini ayrı bir toplantıda konuşalım, şimdi açmayalım.
Tolga Demirsoy: Her seferinde ayrı toplantı diyoruz, ayrı toplantı hiç olmuyor.
Onur Kalaycıoğlu: Bunu sonra konuşuruz dedim Tolga. (gülüşmeler) Söz, bu sefer olacak. Belki.
İrem Şahinbaş: "Belki" kısmını herkes duydu bu arada.
Doruk Ateşli: Ben geçen hafta Kubernetes üzerine bir eğitim videosu açtım, ilk on dakikada uyudum.
İrem Şahinbaş: Ben ilk beş dakikada. (gülüşmeler)
Onur Kalaycıoğlu: İşte o yüzden ayrı toplantı diyorum, herkesin kafasının dinç olduğu bir gün. Pazartesi sabahı değil.
Onur Kalaycıoğlu: Bir de benden bir şey: geçen ay bulut faturası beklediğimizden yüzde kırk yüksek geldi. Yönetim soruyor, neye para ödüyoruz diye. Ben bir maliyet raporu hazırlarım, hangi servis ne harcıyor, nerede kısabiliriz. Tarih vermiyorum, aralara sıkıştırırım, ama yönetim kurulundan önce bitmesi iyi olur.
Ece Bayramlı: Unutulmuş test sunucuları vardır, eminim. Geçen yıl da öyle çıkmıştı, kimsenin kullanmadığı bir veritabanı aylarca açık kalmış.
Doruk Ateşli: O veritabanı benimdi. Ama kapatmıştım, yemin ederim.
Onur Kalaycıoğlu: Kimseyi suçlamıyoruz Doruk. (gülüşmeler)
Tolga Demirsoy: Maliyet demişken, log kayıtlarının saklama süresini de kısaltabiliriz. Doksan gün tutuyoruz, kimse otuz günden eskisine bakmıyor.
Onur Kalaycıoğlu: Bakıyoruz Tolga, geçen ay denetimde altmış gün önceki bir kaydı istediler. Karar vermeden önce rakamları görelim.
Doruk Ateşli: Test ortamı da gece açık kalıyor, kimse kullanmıyor. Gece kapatsak?
Onur Kalaycıoğlu: Mantıklı, ama sabah açılması on beş dakika sürüyor, dokuzda herkes bekler. Onu da sonra konuşuruz. Kod incelemesi meselesi de vardı. Geçen hafta bir değişiklik tek onayla geçti, canlıda patladı. İki onay zorunlu mu olsun?
İrem Şahinbaş: Bence olsun ama dört kişiyiz, herkes birbirini bekler, hiçbir şey birleşmez.
Tolga Demirsoy: Ben de karşıyım, ekip küçük. İki onay büyük ekip işi.
Onur Kalaycıoğlu: Haklısınız, karar vermeyelim şimdi. İki onay konusunu birkaç hafta gözlemleyelim, olmadı tekrar açarız. Geçiyorum.
Ece Bayramlı: Ben çıkıyorum arkadaşlar, kolay gelsin. Tolga, ödeme düzelince bana yaz, müşterilere ben döneceğim.
Tolga Demirsoy: Yazarım.
İrem Şahinbaş: Onur, sprint panosunu güncelledim bu arada, yeni işleri şimdi ekledim, bakarsınız.
Onur Kalaycıoğlu: Gördüm, sağ ol. Tamam, kısaca: Tolga çarşamba ödeme, İrem dördüne kadar kayıt ekranı, Ece haftaya perşembe demo. Kubernetes ayrı toplantı, karanlık mod bekliyor. Başka? Yoksa günlük toplantıda görüşürüz.
Doruk Ateşli: Matkap da sustu, tam toplantı biterken. (gülüşmeler)
Onur Kalaycıoğlu: Hadi kolay gelsin.
"""

OGELER.append({
    "id": "TOP-05",
    "ortam": "yazılım ekibi sprint planlama toplantısı",
    "toplanti_tarihi": "24.05.2027",
    "dokum": DOKUM_05,
    "aksiyonlar": [
        {"sorumlu": "Tolga Demirsoy", "is": "Ödeme servisindeki zaman aşımı hatasını düzeltip canlıya almak",
         "anahtar": ["zaman aşım", "ödeme servis"], "son_tarih": "26.05.2027"},
        {"sorumlu": "İrem Şahinbaş", "is": "Yeni kayıt ekranının mobil tasarımını bitirmek",
         "anahtar": ["kayıt ekran", "mobil"], "son_tarih": "04.06.2027"},
        {"sorumlu": "Doruk Ateşli", "is": "Regresyon test senaryolarını yazıp otomasyona almak",
         "anahtar": ["regresyon", "test senaryo"], "son_tarih": "07.06.2027", "tarih_kabul": ["04.06.2027"]},
        {"sorumlu": "Ece Bayramlı", "is": "Zeytindalı Market ile sadakat kartı modülü demo toplantısı ayarlamak",
         "anahtar": ["demo", "zeytindalı"], "son_tarih": "03.06.2027"},
        {"sorumlu": "Onur Kalaycıoğlu", "is": "Bulut faturası için servis bazında maliyet raporu hazırlamak",
         "anahtar": ["maliyet rapor", "bulut"], "son_tarih": None},
    ],
    "tuzaklar": [
        {"sorumlu": "Tolga Demirsoy", "is": "Altyapıyı Kubernetes'e taşımak", "anahtar": ["kubernetes"]},
        {"sorumlu": "İrem Şahinbaş", "is": "Uygulamaya karanlık mod eklemek", "anahtar": ["karanlık mod"]},
        {"sorumlu": "Onur Kalaycıoğlu", "is": "Kod incelemesinde iki onay zorunluluğu getirmek", "anahtar": ["iki onay"]},
    ],
})

# ---------------------------------------------------------------- TOP-06: site yönetim kurulu toplantısı
DOKUM_06 = """Toplantı tarihi: 13.02.2027 (Cumartesi)
Yer: Lalezar Sitesi, A Blok zemin kattaki yönetim odası
Katılanlar: Hikmet Ağırbaşlı (yönetim kurulu başkanı), Nuray Esenkaya (sayman), Haluk Sevindik (üye), Feride Coşkuner (üye), İsmail Turgutalp (site görevlisi)
[Döküm ses kaydından otomatik çıkarılmıştır, düzeltilmemiştir.]

Hikmet Ağırbaşlı: Hoş geldiniz komşular. Cumartesi sabahı sizi buraya çağırdığım için kusura bakmayın, hafta içi kimseyi bir araya getiremiyoruz.
Haluk Sevindik: Hikmet Bey, cumartesi sabahı dokuzda toplantı, bu da bir tür ceza. (gülüşmeler)
Feride Coşkuner: Ben poğaça getirdim, cezayı biraz hafifletsin. Peynirli bunlar, şunlar zeytinli.
Hikmet Ağırbaşlı: Allah razı olsun Feride Hanım. İsmail, sen de al, ayakta durma, otur şöyle.
İsmail Turgutalp: Sağ olun abi, kazan dairesine bir bakıp geldim, basınç düşmüştü, ayarladım.
Haluk Sevindik: Kazan demişken, bizim blokta en üst katlar yine soğuk. Dün akşam evde montla oturduk.
İsmail Turgutalp: Abi en üst kattaki radyatörlerin havası alınmamış olabilir, her kış aynı.
Haluk Sevindik: Aldım İsmail, dün kendim aldım, hiç değişmedi.
Feride Coşkuner: Bizim katta da öyle. Ben çorap, hırka, iki kat battaniyeyle uyuyorum.
Nuray Esenkaya: Ama doğalgaz faturası rekor. Soğukta oturuyoruz, fatura sıcak geliyor. (gülüşmeler)
Hikmet Ağırbaşlı: Kazanın ayarını kış ortasında kurcalamayalım, ilkbaharda bakım zamanı gelince konuşuruz. Şimdilik idare edelim.
Haluk Sevindik: İlkbahara kadar donmazsak.
Hikmet Ağırbaşlı: Donmayız Haluk Bey. (gülüşmeler) Gündemimiz kalabalık, sırayla gidelim. Önce para. Nuray Hanım?
Nuray Esenkaya: Kasada durum iyi değil arkadaşlar. Kırk sekiz dairenin on birinde üç aydan fazla aidat borcu var. İkisi altı ayı geçti. Doğalgaz faturası geldi, ödeyebildik ama zor ödedik.
Haluk Sevindik: On bir daire mi? Kim bunlar?
Nuray Esenkaya: İsim vermeyeyim burada, ama B blokta yoğunlaşıyor, söyleyeyim.
Haluk Sevindik: Ben de B bloktayım ama ben ödüyorum, baştan söyleyeyim. (gülüşmeler)
Hikmet Ağırbaşlı: Bu iş böyle gitmez. Avukata gitmeden önce resmî bir ihtar yazısı gönderelim. Nuray Hanım, borçlu dairelere ihtar yazısını siz hazırlayıp gönderir misiniz?
Nuray Esenkaya: Gönderirim. Ama hepsinin borç dökümünü tek tek çıkarmam lazım, faiziyle. Ayın sonuna kadar gönderirim, daha önce yetişmez, kızımın düğünü var, biliyorsunuz.
Hikmet Ağırbaşlı: Ayın sonu, tamam. Hayırlı olsun bu arada.
Feride Coşkuner: Ay ne güzel, hayırlı olsun! Nerede yapıyorsunuz düğünü?
Nuray Esenkaya: Sahilde bir salonda, sonra anlatırım Feride Hanım, şimdi Hikmet Bey kızacak.
Hikmet Ağırbaşlı: Kızmıyorum, kızmıyorum.
Haluk Sevindik: Aidat demişken, aidatı artırmamız lazım Hikmet Bey. Doğalgaz, elektrik, asansör, her şey zamlandı, aidat iki yıldır aynı.
Nuray Esenkaya: Haklı. Bu aidatla yaz sonunu çıkaramayız, hesabını yaptım.
Feride Coşkuner: Ama zaten on bir daire ödemiyor, artırırsak ödemeyenlerin sayısı on beş olur.
Hikmet Ağırbaşlı: Aidat artışı bizim kararımız değil, genel kurulun kararı. Orada teklif ederiz, sakinler oylar. Bugün burada rakam konuşmayalım.
Haluk Sevindik: Ama genel kurula bir rakamla gitmemiz lazım.
Hikmet Ağırbaşlı: Gideceğiz, ama bugün değil. Bunu sonra konuşuruz, genel kuruldan önce bir daha oturacağız zaten. Asansör meselesine geçelim. Haluk Bey, siz geçen ay bir şey diyecektiniz.
Haluk Sevindik: Evet. B bloktaki asansör bu ay üç kere arıza yaptı, biri de sekizinci katla dokuzuncu kat arasında. İçeride yaşlı bir teyzemiz kaldı, kırk dakika. İtfaiye geldi.
İsmail Turgutalp: Teyzeye ben su verdim kapı aralığından, bir de şeker. Çok korkmuştu.
Feride Coşkuner: Dokuzuncu kattaki bastonlu teyze mi? Ertesi gün merdivenden iniyordu, "bir daha o asansöre binmem" dedi.
Haluk Sevindik: Dokuz kat merdiven, seksen yaşında. Ben bile inemem.
Nuray Esenkaya: Ben geçmiş olsuna gittim, kurabiye götürdüm. Biraz toparlanmış, merak etmeyin.
Haluk Sevindik: Mevcut bakım firması ayda bir geliyor, imzayı atıyor, gidiyor. Bakmıyorlar bile. Sözleşme mart başında bitiyor, yenilemeden önce başka firmalarla da görüşelim. Ben asansör bakım firmalarından en az üç teklif toplarım. Bir marta kadar, sözleşme bitmeden masada olur.
Hikmet Ağırbaşlı: Bir mart, tamam. Asansör teklifleri Haluk Bey'de. Sözleşmede arıza durumunda kaç saat içinde gelecekleri mutlaka yazsın.
Haluk Sevindik: Yazdırırım, o madde olmadan imzalamam zaten.
Nuray Esenkaya: Fiyatlar da çok farklı olur, şimdiden söyleyeyim. Geçen sefer en ucuzla en pahalı arasında iki kat fark vardı.
Haluk Sevindik: Biliyorum, en ucuzu da en kötüsüydü. Bu sefer sadece fiyata bakmayacağız.
İsmail Turgutalp: Abi bir de bana gelen şikâyetler var. C blokta üç numaradaki köpek bütün gün havlıyor, sahibi işe gidiyor, köpek yalnız kalıyor. Alt kattaki teyze her sabah bana söylüyor.
Feride Coşkuner: O köpek çok tatlı ama, ben her sabah seviyorum.
İsmail Turgutalp: Siz sabah seviyorsunuz abla, teyze akşama kadar dinliyor. (gülüşmeler)
Hikmet Ağırbaşlı: Bu komşuluk meselesi İsmail, yönetim olarak karışmayalım.
İsmail Turgutalp: Ben sahibiyle konuştum zaten abi, "eğitmen tutacağım" dedi. Bekliyoruz.
Haluk Sevindik: Bir de balkondan halı silkeleme var, bunu da söyleyeyim. Benim balkona her pazar sabahı üst kattan toz yağıyor.
Nuray Esenkaya: Haluk Bey, üst katta kim oturuyor biliyorum, ben de onunla konuşmaya korkuyorum. (gülüşmeler)
Hikmet Ağırbaşlı: Site kuralları belli, panoda da asılı. Okuyan yok, o ayrı. Geçelim.
Feride Coşkuner: Hazır para konuşuyoruz, güvenlik kamerası meselesini açabilir miyiz? Geçen ay C blokta iki bisiklet çalındı, ben artık kendi bisikletimi eve alıyorum, salonda duruyor.
Nuray Esenkaya: Kamera sistemi pahalı Feride Hanım, kasa ortada. Bir de kayıtları kim izleyecek, saklama, kişisel veri... Bir sürü mesele var.
Hikmet Ağırbaşlı: Belki genel kurulda sakinlere sorarız, belki ek bir toplama yaparız... Bilmiyorum. Şu an kararını veremeyiz, kasada para yok. Kamera işi şimdilik böyle kalsın.
Feride Coşkuner: Peki. Ama bisikletim salonda kalmaya devam ediyor, bilginiz olsun.
Hikmet Ağırbaşlı: Genel kurul demişken, olağan genel kurulumuz mart sonunda. Çağrının en az on beş gün önceden yapılması lazım. Ben genel kurul çağrı mektubunu hazırlayıp bütün dairelere dağıtırım, panoya da asarım. İki hafta içinde hallederim.
Haluk Sevindik: Gündeme asansörü de yazın Hikmet Bey, sakinler bilsin.
Hikmet Ağırbaşlı: Yazarım. Otopark meselesi var bir de. İsmail?
İsmail Turgutalp: Abi otoparkta altı lamba yanmıyor, en arka sıra zifiri karanlık. Geçen hafta bir araba direğe sürttü, sahibi bana kızdı, sanki ben söndürdüm. (gülüşmeler) Lambaları aldım aslında, depoda duruyor, sadece merdiven lazımdı, yöneticiden de bir onay.
Hikmet Ağırbaşlı: Onay sende, merdiveni de Haluk Bey'den al, onun uzun merdiveni var.
Haluk Sevindik: Al İsmail, kapının önünde duruyor zaten, kilidi yok.
İsmail Turgutalp: Pazartesi sabah ilk iş otoparktaki lambaları değiştiririm abi, araçlar çıktıktan sonra, onda.
Hikmet Ağırbaşlı: Tamam, pazartesi.
Haluk Sevindik: Kar meselesi de var bu arada. Geçen hafta kar yağdığında yollar öğlene kadar buz tuttu.
İsmail Turgutalp: Abi tuz bitmişti, hemen aldım, ama tek başıma kırk sekiz dairenin önünü küremek kolay değil. Saat altıda başladım, ona kadar kürek salladım.
Feride Coşkuner: Gördüm İsmail Bey, ellerine sağlık. Pencereden çay ikram etmek istedim ama sen hiç başını kaldırmadın.
İsmail Turgutalp: Kaldırsam düşerdim abla, buz pist gibiydi. (gülüşmeler)
Hikmet Ağırbaşlı: Tuz stoku şu an var mı?
İsmail Turgutalp: Var abi, on çuval aldım, depoda duruyor. Kış sonuna yeter.
Nuray Esenkaya: Faturasını da ödedim, merak etmeyin.
Haluk Sevindik: Bir de fiber internet meselesi var. Bir firmadan biri geldi, siteye altyapı çekelim diyor, ücretsizmiş.
Hikmet Ağırbaşlı: Ücretsiz diyorlar, sonra bütün duvarları delik deşik ediyorlar. Sakinler istiyor mu, onu da bilmiyoruz.
Feride Coşkuner: Ben istiyorum, benim internet akşam sekizden sonra hiç çalışmıyor, dizi izleyemiyorum.
Hikmet Ağırbaşlı: Genel kurulda söylersiniz Feride Hanım, oyunuzu kullanırsınız. (gülüşmeler) Feride Hanım, sizin dairenin tavanı meselesi?
Feride Coşkuner: En üst kattayım, biliyorsunuz, her yağmurda yatak odasının köşesi ıslanıyor. Çatıda bir sorun var, su yalıtımı bozulmuş galiba. Kendi tanıdığım bir usta var, çok dürüst biridir. Onu çağırıp çatıya baktırayım, keşif yapsın, ne kadar tutar, söylesin.
Hikmet Ağırbaşlı: Çok iyi olur. Ustanın ne zaman geleceği belli mi?
Feride Coşkuner: Değil, adam çok yoğun, kışın herkesin çatısı akıyor. Ama arayacağım, ne zaman gelirse.
Hikmet Ağırbaşlı: Olur. Çatı yalıtımı Feride Hanım'da. Fiyat gelince birlikte değerlendiririz.
Nuray Esenkaya: Bir şey daha var: kapıcı dairesi boş duruyor, İsmail Bey kendi evinde oturuyor. Kiraya versek aylık bir gelir olur, kasaya iyi gelir.
Haluk Sevindik: Kiraya verirsek o daire yönetim planında kapıcı dairesi olarak geçiyor, kat maliklerinin oy birliği lazım olabilir. Avukata sormak lazım.
Feride Coşkuner: Bir de yabancı biri girer çıkar, bilmiyorum, ben pek sıcak bakmadım.
Hikmet Ağırbaşlı: Hukuki tarafı belirsiz, bir de kiracıyla uğraşmak istemiyorum açıkçası. Kapıcı dairesini kiraya verme fikrinden vazgeçiyoruz, depo olarak kullanmaya devam.
Nuray Esenkaya: Peki, sadece öneriydi.
Haluk Sevindik: Bahçeye bir kamelya demiştik geçen yıl, o da hâlâ duruyor bu arada.
Hikmet Ağırbaşlı: Haluk Bey, kasada para yok dedik az önce, kamelyayı hiç açmayalım. Bu yıl kamelya yok.
Haluk Sevindik: Peki, ben de yazın kendi balkonumda otururum. (gülüşmeler)
Nuray Esenkaya: Hikmet Bey, bankadaki hesabın imza yetkisi de yeni yönetimle değişecek, haberiniz olsun.
Hikmet Ağırbaşlı: O genel kuruldan sonraki iş, yeni yönetim belli olmadan bankaya gitmenin anlamı yok.
İsmail Turgutalp: Abi bir de çöp konteynerinin tekerleği kırık, belediyeye haber verdim, onlar değiştirecekmiş.
Hikmet Ağırbaşlı: Sağ ol İsmail. Tamam arkadaşlar, toparlayalım: Nuray Hanım ihtarlar, ay sonu. Haluk Bey asansör, bir mart. İsmail pazartesi lambalar. Kamera bekliyor, kamelya yok, kapıcı dairesi kiraya verilmiyor. Bir şey eksik mi?
Feride Coşkuner: Poğaçalar kaldı, onları kim götürecek?
Hikmet Ağırbaşlı: Onları İsmail'e bırakalım. (gülüşmeler) Hepinize iyi hafta sonları.
"""

OGELER.append({
    "id": "TOP-06",
    "ortam": "site yönetim kurulu toplantısı",
    "toplanti_tarihi": "13.02.2027",
    "dokum": DOKUM_06,
    "aksiyonlar": [
        {"sorumlu": "Nuray Esenkaya", "is": "Aidat borçlu dairelere ihtar yazısı göndermek",
         "anahtar": ["ihtar", "borçlu daire"], "son_tarih": "28.02.2027"},
        {"sorumlu": "Haluk Sevindik", "is": "Asansör bakım firmalarından en az üç teklif toplamak",
         "anahtar": ["asansör", "bakım firma"], "son_tarih": "01.03.2027"},
        {"sorumlu": "Hikmet Ağırbaşlı", "is": "Olağan genel kurul çağrı mektubunu hazırlayıp dairelere dağıtmak",
         "anahtar": ["genel kurul", "çağrı mektub"], "son_tarih": "27.02.2027"},
        {"sorumlu": "İsmail Turgutalp", "is": "Otoparktaki yanmayan lambaları değiştirmek",
         "anahtar": ["otopark", "lamba"], "son_tarih": "15.02.2027"},
        {"sorumlu": "Feride Coşkuner", "is": "Çatının su yalıtımı için usta çağırıp keşif yaptırmak",
         "anahtar": ["yalıtım", "çatı"], "son_tarih": None},
    ],
    "tuzaklar": [
        {"sorumlu": "Feride Coşkuner", "is": "Siteye güvenlik kamerası sistemi kurmak", "anahtar": ["kamera"]},
        {"sorumlu": "Nuray Esenkaya", "is": "Boş kapıcı dairesini kiraya vermek", "anahtar": ["kiraya", "kapıcı daire"]},
        {"sorumlu": "Haluk Sevindik", "is": "Bahçeye kamelya yaptırmak", "anahtar": ["kamelya"]},
    ],
})

with open(sys.argv[1], "a", encoding="utf-8") as f:
    for oge in OGELER:
        f.write(json.dumps(oge, ensure_ascii=False) + "\n")
