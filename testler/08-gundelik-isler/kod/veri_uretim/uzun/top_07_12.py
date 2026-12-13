import json, sys

# ---------------------------------------------------------------- TOP-07
DOKUM_07 = """Toplantı tarihi: 04.03.2026 (Çarşamba)
Yer: Akçayazı Tarımsal Kalkınma Kooperatifi, merkez binası toplantı salonu
Katılanlar: Halit Bozdoğan (yönetim kurulu başkanı), Fadime Sarıkaya (muhasebe), Cemal Yörükoğlu (ziraat mühendisi), Ayten Kocabey (yönetim kurulu üyesi, üye ilişkileri), Rıza Dumlupınar (depo ve makine sorumlusu)
[Döküm ses kaydından otomatik çıkarılmıştır, düzeltilmemiştir.]

Halit Bozdoğan: Evet arkadaşlar, başlayalım artık. Rıza nerede kaldı?
Ayten Kocabey: Depoya uğrayıp geleceğim dedi. Onun beş dakikası bilirsin başkanım, yarım saat sürer.
Halit Bozdoğan: Beklemeyelim o zaman. Fadime, kasadan başla, rakamları bir görelim.
Fadime Sarıkaya: Başkanım, rakamlar kimsenin moralini düzeltmez, baştan söyleyeyim. (gülüşmeler) Şubat sonu itibarıyla hesapta yüz kırk bin lira var. Altmış bini mazot borcuna gidiyor, o kesin. Kalanla baharı çıkarmamız lazım.
Cemal Yörükoğlu: Mazot borcu altmış mı? Ben kırk biliyordum.
Fadime Sarıkaya: Kırktı, ocakta traktörler için yine aldık, altmış oldu. Faturalar dosyada, isteyen bakabilir.
Cemal Yörükoğlu: Gübreyi de bu paradan mı alacağız?
Fadime Sarıkaya: Asıl mesele o işte. Gübre bu paraya sığmaz. Bankanın tarımsal kredisine başvurmamız gerekiyor, faizi düşük olanına. Ama dosya kalabalık: bilanço, ortak listesi, yönetim kurulu kararı, tapu fotokopileri, bir sürü evrak.
Halit Bozdoğan: Başvuruyu sen hazırlarsın değil mi? Başka kim yapacak.
Fadime Sarıkaya: Hazırlarım da şube müdürü yirmi mart dedi, ondan sonra bu dönemin kotası kapanıyormuş. Yirmi Mart'a kadar kredi başvuru dosyasını eksiksiz teslim ederim. Ama bana evrak getirmeniz lazım, ben tek başıma ortaklardan imza toplayamam.
Halit Bozdoğan: Tamam, yirmi mart. Kredi dosyası Fadime'de. İmzaları Ayten'le hallederiz.
Ayten Kocabey: Hallederiz de başkanım, ortakların yarısı köyde yok. Kışın şehre inmişler, çocuklarının yanındalar. Bayram gibi bir şey olmadan dönmezler.
Halit Bozdoğan: Telefonla ararız, gerekirse ben kendim giderim, ilçe yakın.
Fadime Sarıkaya: Bir de şunu söyleyeyim: bankanın istediği, geçen yılın onaylı bilançosu. Mali müşavir onu hâlâ göndermedi, üç kere aradım. "Bu hafta" diyor, her hafta "bu hafta" diyor.
Halit Bozdoğan: Ben de bir arayayım mı?
Fadime Sarıkaya: Arayın başkanım, sizden çekinir. Benim sesimi duyunca telefonu sessize alıyor bence.
Halit Bozdoğan: Şimdi arıyorum, dur... Açmadı. Mesaj bıraktım, "bilançoyu bekliyoruz" dedim. Hadi bakalım.
Ayten Kocabey: Bizim eski müşavir de böyleydi, sonra kızı evlendi, düğün masrafı çıkınca birden hızlandı. (gülüşmeler)
Halit Bozdoğan: Ayten, ne alakası var şimdi?
Ayten Kocabey: Hiçbir alakası yok başkanım, aklıma geldi.
(Rıza Dumlupınar içeri girdi.)
Rıza Dumlupınar: Selamünaleyküm. Kusura bakmayın, soğuk hava deposunun alarmı yine öttü, onunla uğraştım.
Halit Bozdoğan: Yine mi? Geçen ay bakım yaptırmadık mı biz?
Rıza Dumlupınar: Bakım dediğin, adam geldi, iki vida sıktı, parayı aldı gitti. Kompresörden garip bir ses geliyor, ısı da iki derece oynuyor. İçeride hâlâ yirmi ton elma var, bozulursa yandık.
Cemal Yörükoğlu: İki derece elma için çok. Nem de düşerse kabuk buruşmaya başlar, tüccar o zaman yarı fiyat verir.
Halit Bozdoğan: Ne yapalım, başka servis mi çağıralım?
Rıza Dumlupınar: Kasabadaki soğutmacı var ya, yaşlı olan, o işini biliyor. Bu cuma gelsin, kompresörü baştan bir baksın. Ben ararım, cumaya kadar adamı getiririm.
Halit Bozdoğan: Tamam, bu cuma. Soğuk hava deposunun kompresörü Rıza'da. Fadime, faturayı ödersin değil mi?
Fadime Sarıkaya: Öderim, ama fatura isteyin, geçen seferki gibi elden olmasın.
Rıza Dumlupınar: Faturasız iş mi olur Fadime abla?
Fadime Sarıkaya: Oluyormuş, geçen sefer oldu. (gülüşmeler)
Rıza Dumlupınar: O benim zamanımda değildi ama, onu da söyleyeyim.
Halit Bozdoğan: Tamam, kimse kimseyi suçlamıyor. Gübreye dönelim. Cemal, kim ne kadar istiyor, belli mi?
Cemal Yörükoğlu: Belli değil, asıl dert o. Geçen yıl herkese "ne kadar istiyorsun" diye sorduk, yarısı söyledi, yarısı tır gelince "bana da ver" dedi. Sonra kimi fazla aldı, kimi eksik kaldı, iki kişi de hâlâ birbirine küs. Bu yıl önce yazılı bir gübre ihtiyaç listesi çıkaralım. Her ortak kaç dönüm ektiğini, ne ekeceğini söylesin, ben de toprak analizlerine göre kime ne lazım, hesaplayayım.
Ayten Kocabey: Yazılı derken? Bizim ortakların yarısı mesaj bile atamıyor Cemal.
Cemal Yörükoğlu: Telefonla da olur, ben yazarım. Yeter ki elimizde bir liste olsun, kafadan sipariş vermeyelim.
Halit Bozdoğan: Ne zamana çıkar bu liste?
Cemal Yörükoğlu: Bu hafta köyleri gezemem, ilçede budama eğitimi var, iki gün oradayım. Haftaya cuma olur. Haftaya cuma ihtiyaç listesi masanızda.
Halit Bozdoğan: Haftaya cuma. Gübre ihtiyaç listesi Cemal'de. Liste gelince siparişi ona göre veririz.
Rıza Dumlupınar: Başkanım, hazır makine konuşuyoruz, biçerdöver meselesi vardı. Geçen yıl hasatta makine bulamadık, tüccarın makinesine iki hafta sıra bekledik, buğday tarlada döküldü. Kooperatif olarak bir tane alsak?
Fadime Sarıkaya: Rıza, kasayı az önce söyledim, sen yoktun. Yüz kırk bin. Biçerdöverin ancak lastiğini alırız.
Rıza Dumlupınar: İkinci el bakılır abla, hibe programı da var diyorlar.
Cemal Yörükoğlu: Hibe var ama yarı yarıya katkı istiyor, ona da para lazım. Bir de şoförü, bakımı, sigortası...
Halit Bozdoğan: Belki ileride, bilmiyorum. Şimdi bu konuyu açmayalım, önce kredi çıksın, bütçe belli olsun, sonra bakarız.
Rıza Dumlupınar: Peki. Ama haziranda yine sıra beklerken bunu size hatırlatırım.
Halit Bozdoğan: Hatırlatırsın, biliyorum. (gülüşmeler) Ayten, senin aidat konusu.
Ayten Kocabey: Evet. Kırk iki ortağımız var, on biri geçen yılın aidatını hâlâ ödemedi. Bazısı unutmuş, bazısı kızgın, "bana gübre geç geldi, ödemem" diyor. Ben bunları tek tek arayayım diyorum, aidatını ödemeyen ortaklara nazikçe hatırlatırım. Kızgın olanı da dinlerim, ne derdi varsa.
Halit Bozdoğan: Çok iyi olur. Ne zamana kadar?
Ayten Kocabey: Tarih vermeyeyim başkanım, ulaşabildikçe ararım. Bazısının numarası bile değişmiş, komşusundan bulacağım.
Halit Bozdoğan: Peki, tarih koymuyoruz ama unutma. Aidat aramaları Ayten'de.
Fadime Sarıkaya: Ayten, kimin ne kadar borcu olduğunu ben sana vereyim. Dur, şimdi telefona atıyorum... Gitti mi?
Ayten Kocabey: Geldi, geldi. Aa, bizim yan komşu da varmış listede, hiç beklemezdim.
Fadime Sarıkaya: İsim söyleme kayıtta Ayten.
Ayten Kocabey: Haklısın, pardon. Söylemedim zaten, komşu dedim.
Cemal Yörükoğlu: Bu arada dün akşamki dolu haberini gören oldu mu? Komşu ilçede kayısı çiçeklerinin çoğu gitmiş.
Rıza Dumlupınar: Gördüm, yazık. Bizim tarafa gelmese bari. Bizim kayısılar daha açmadı, şimdilik şanslıyız.
Halit Bozdoğan: Allah korusun. Cemal, aslında sigorta konusunu da konuşmamız lazım, kaç ortak tarım sigortası yaptırmış, kaçı yaptırmamış. Ama bugün yetişmez, onu sonra konuşuruz.
Cemal Yörükoğlu: Sonra konuşalım ama çok sonraya kalmasın başkanım, çiçek döneminde sigorta yapılmıyor bazı ürünlerde.
Halit Bozdoğan: Tamam, bir dahaki toplantının ilk maddesi.
Ayten Kocabey: Başkanım, bir de gençlerin önerisi vardı. Kooperatifin ürünlerini internetten satalım diyorlar. Bir web sitesi kuralım, kurutulmuş kayısı, pekmez, elma sirkesi, ne varsa. Şehirde böyle şeyler çok iyi satılıyormuş, etiketinde "kooperatif ürünü" yazınca insanlar daha çok güveniyormuş.
Fadime Sarıkaya: Kargo, fatura, iade, onları kim takip edecek? Ben şimdiki işe zor yetişiyorum.
Ayten Kocabey: Gençlerden biri "ben yaparım" diyor.
Rıza Dumlupınar: O genç ayda bir köye uğruyor Ayten, kargoyu kim götürecek, ben mi?
Halit Bozdoğan: Fikir güzel, karşı değilim. Ama kimin yapacağı, nasıl yapacağı belli değil. Bugün karar vermeyelim, gençler bir sonraki toplantıya gelsin, kendileri anlatsın.
Ayten Kocabey: Tamam, söylerim onlara.
Rıza Dumlupınar: Bir de depo çatısı akıtıyor, onu da söyleyeyim. Kuzey köşeden. Çuvalları kaydırdım ama kar erirse daha çok akacak.
Halit Bozdoğan: Rıza, onu bir kenara yaz, bahar gelince bakarız, şimdi buz varken kimse çatıya çıkamaz.
Rıza Dumlupınar: Yazdım zaten, defterde duruyor.
Cemal Yörükoğlu: Aklıma gelmişken: ilçe müdürlüğü bahar için damla sulama semineri düzenliyormuş. Katılmak isteyen ortak varsa isim istiyorlar.
Ayten Kocabey: Kimse gitmez başkanım, geçen yıl bir kişi gitti, o da öğle yemeği için. (gülüşmeler)
Halit Bozdoğan: Yemek iyiyse gelen olur, ben de giderim. Kapının yanındaki panoya bir kâğıt asalım, isteyen adını yazsın.
Rıza Dumlupınar: Dur, ben hemen yazayım... Al, astım bile. "Damla sulama semineri, isteyen adını yazsın."
Cemal Yörükoğlu: Rıza, "semineri" yanlış yazmışsın, bir n eksik.
Rıza Dumlupınar: Okuyan anlar Cemal. (gülüşmeler)
Halit Bozdoğan: Son konu genel kurul. Her yıl olduğu gibi nisanda yapacağız, ilçe müdürlüğüne de tarihi önceden bildirmek gerekiyor. Ben yirmi beş nisan cumartesiyi düşünüyorum, herkes tarladan erken döner, öğleden sonra yaparız.
Cemal Yörükoğlu: Yirmi beş nisanda ben fuarda olabilirim, ama siz yapın, ben bir şekilde yetişirim.
Halit Bozdoğan: Tamam. Ben ayın sonuna kadar genel kurul tarihini ilçe müdürlüğüne yazıyla bildiririm. Gündem maddelerini de ona göre hazırlarız.
Fadime Sarıkaya: Başkanım, yazıyı göndermeden bana bir gösterin. Geçen sefer tarihi yanlış yazmışız, bir gün sonrası çıkmıştı, herkes kapıda bekledi.
Halit Bozdoğan: Gösteririm, gösteririm. O hata benim değildi ama neyse. (gülüşmeler)
Ayten Kocabey: Genel kurulda çay ocağını da yine biz mi yapacağız? Geçen yıl iki yüz bardak çay taşıdım, kolum hâlâ ağrıyor.
Halit Bozdoğan: Ayten, onu da genel kurul yaklaşınca konuşuruz.
Cemal Yörükoğlu: Bir şey daha soracağım: tohum siparişleri ne oldu? Geçen hafta konuşmuştuk.
Fadime Sarıkaya: Verildi Cemal, pazartesi verildi, depoya geldi bile.
Rıza Dumlupınar: Geldi, geldi, arka tarafa koydum, ıslanmasın diye brandayla örttüm.
Cemal Yörükoğlu: Tamam, o zaman bir derdim eksik.
Halit Bozdoğan: Peki, toparlayalım. Rıza cuma soğutmacıyı getiriyor, Cemal haftaya cuma gübre listesi, Fadime yirmi mart kredi dosyası. Biçerdöver şimdilik yok, internet işini de gençlerle sonra konuşuruz. Başka?
Ayten Kocabey: Benim aramalar?
Halit Bozdoğan: Ha, evet, sen de arıyorsun. Unutmadım, unutmadım. (gülüşmeler) Hadi, kolay gelsin herkese, çaylar da soğudu zaten.
"""

OGE_07 = {
    "id": "TOP-07",
    "ortam": "tarım kooperatifi yönetim toplantısı",
    "toplanti_tarihi": "04.03.2026",
    "dokum": DOKUM_07,
    "aksiyonlar": [
        {"sorumlu": "Fadime Sarıkaya", "is": "Bankaya tarımsal kredi başvuru dosyasını hazırlayıp teslim etmek",
         "anahtar": ["kredi", "başvuru dosya"], "son_tarih": "20.03.2026"},
        {"sorumlu": "Rıza Dumlupınar", "is": "Soğuk hava deposunun kompresörüne bakması için soğutma servisini getirmek",
         "anahtar": ["kompresör", "soğuk hava"], "son_tarih": "06.03.2026"},
        {"sorumlu": "Cemal Yörükoğlu", "is": "Ortaklardan gübre ihtiyaç listesini çıkarmak",
         "anahtar": ["gübre", "ihtiyaç liste"], "son_tarih": "13.03.2026"},
        {"sorumlu": "Ayten Kocabey", "is": "Aidatını ödemeyen ortakları tek tek arayıp hatırlatmak",
         "anahtar": ["aidat", "ödemeyen"], "son_tarih": None},
        {"sorumlu": "Halit Bozdoğan", "is": "Genel kurul tarihini ilçe müdürlüğüne yazıyla bildirmek",
         "anahtar": ["genel kurul", "ilçe müdürlüğ"], "son_tarih": "31.03.2026"},
    ],
    "tuzaklar": [
        {"sorumlu": "Rıza Dumlupınar", "is": "Kooperatif adına biçerdöver satın almak", "anahtar": ["biçerdöver"]},
        {"sorumlu": "Ayten Kocabey", "is": "Kooperatif ürünlerini internetten satmak için web sitesi kurmak",
         "anahtar": ["web sitesi", "internetten sat"]},
        {"sorumlu": "Rıza Dumlupınar", "is": "Depo çatısındaki akıntıyı tamir ettirmek", "anahtar": ["çatı"]},
    ],
}

# ---------------------------------------------------------------- TOP-08
DOKUM_08 = """Toplantı tarihi: 15.06.2026 (Pazartesi)
Yer: Kuzey Aktarma Deposu, idari bina zemin kat toplantı odası
Katılanlar: Serdar Akyıldız (depo müdürü), Gülşen Tanrıverdi (envanter sorumlusu), Tolga Ezgin (sevkiyat şefi), Melek Durusoy (iş güvenliği uzmanı), Kenan Albayrak (bakım teknisyeni), Pınar Yeğin (müşteri hizmetleri)
[Döküm toplantı kaydından otomatik olarak yazıya geçirilmiştir.]

Serdar Akyıldız: Günaydın. Pazartesi sabahı, herkesin yüzünden belli. (gülüşmeler) Hızlı geçelim, dokuz buçukta Ankara'dan gelen tır yanaşıyor, Tolga'nın kalkması lazım.
Tolga Ezgin: Dokuz yirmi beşte kalkıyorum, haberiniz olsun. Kimse beni tutmasın.
Serdar Akyıldız: Tamam. Geçen haftanın rakamları: zamanında çıkış oranımız yüzde doksan bir. Hedef doksan beşti. Dört puan az, yönetim bunu soracak.
Gülşen Tanrıverdi: Doksan bir mi? Ben raporda doksan üç görmüştüm.
Serdar Akyıldız: Doksan üç pazartesiden cumaya. Cumartesiyi de katınca doksan bir oluyor, cumartesi berbattı.
Tolga Ezgin: Cumartesi iki şoför gelmedi müdürüm. Biri hastaydı, biri düğündeydi. Kendi düğünü değil ama, kuzeninin. (gülüşmeler)
Serdar Akyıldız: Kuzenin düğünü için sevkiyat kaçırılmaz Tolga, bunu firmaya söyle bir zahmet.
Tolga Ezgin: Söyledim, söyledim, kızdım da. Bir daha olursa şoförü değiştireceklermiş.
Serdar Akyıldız: Tamam. Gülşen, sayım farkıyla başla istersen, en çok o canımı sıkıyor.
Gülşen Tanrıverdi: Evet. C koridorunda sistemle raf tutmuyor. Sistemde yüz yirmi palet deterjan görünüyor, rafta yüz on dört var. Altı palet yok. Ya yanlış okutuldu ya yanlış adrese kondu.
Kenan Albayrak: Ya da biri evine götürdü. Altı palet deterjanla bütün mahalleyi yıkar. (gülüşmeler)
Serdar Akyıldız: Kenan, şaka yapma, kayıt alınıyor. Gülşen, ne öneriyorsun?
Gülşen Tanrıverdi: C koridorunu kapatıp tam sayım yapalım. Gündüz olmaz, sevkiyat duruyor. Çarşamba gecesi yapalım, perşembe sabah sonuç çıkar. Bu perşembe size sayım raporunu veririm.
Serdar Akyıldız: Tamam, bu perşembe. C koridoru sayımı Gülşen'de. Gece vardiyasından iki kişi al yanına.
Melek Durusoy: Gece sayımında forklift kullanılacaksa söyleyin, o koridorun ışıklandırması zayıf, ben önce bir bakayım.
Gülşen Tanrıverdi: Kullanacağız, üst raflar var, elle inmez.
Melek Durusoy: Tamam, akşam çıkmadan bakarım, iki lamba yanmıyordu zaten, belki onlardır.
Serdar Akyıldız: Lamba deyince aklıma geldi, otoparkın ışıkları da yanmıyormuş, gece vardiyası şikâyet etmiş.
Kenan Albayrak: O site yönetiminin işi müdürüm, bizim değil. Geçen hafta onlara yazdım, cevap bile vermediler.
Serdar Akyıldız: Bir daha yaz, beni de bilgiye koy, belki benden çekinirler.
Kenan Albayrak: Yazayım şimdi... Tamam, gönderdim, sizi de ekledim.
Tolga Ezgin: Geçen hafta otoparkta benim arabanın aynasını kırdılar bu arada, karanlıktan.
Pınar Yeğin: Kim kırdı?
Tolga Ezgin: Bilsem burada mı otururdum Pınar? (gülüşmeler)
Serdar Akyıldız: Forklift demişken. Kenan, iki makine hâlâ yatıyor mu?
Kenan Albayrak: Yatıyor müdürüm. Üç ve yedi numara. İkisinin de aküsü bitti, şarj tutmuyor. Yarım saat çalışıyor, sonra sürünüyor. Yeni akü lazım, tamir edilecek gibi değil, ben açıp baktım.
Serdar Akyıldız: Ne kadar sürer?
Kenan Albayrak: Akü sipariş usulü geliyor. İki firmadan fiyat alırım, satın almaya geçerim, gelince takarım. İki hafta içinde ikisini de ayağa kaldırırım. Daha erken olmaz, firmanın elinde stok yokmuş.
Serdar Akyıldız: İki hafta. Forklift aküleri Kenan'da. Bu arada kiralık bir makine şart, yoksa sevkiyat yine kayar.
Tolga Ezgin: Şart müdürüm. Geçen hafta yükleme rampasında üç araç bekledi forklift yüzünden, şoförler bana bağırdı.
Serdar Akyıldız: Dur, şimdi kiralama firmasına mesaj atıyorum, geçen ay zaten konuşmuştuk... Tamam, cevap geldi, yarın sabah bir makine getiriyorlar. Bu iş bitti.
Tolga Ezgin: Oh, en sevdiğim toplantı cümlesi: bu iş bitti. (gülüşmeler)
Melek Durusoy: Müdürüm, rampa demişken söyleyeyim, yükleme rampasının önündeki yaya yolu çizgileri silinmiş, neredeyse görünmüyor. Geçen hafta bir şoför aracından inip forkliftin önüne çıktı, son anda durduk. Kayda geçecek bir şey olmadı ama olmak üzereydi.
Serdar Akyıldız: Ciddi bir şey bu. Ne lazım?
Melek Durusoy: Zemin boyası, bir de uyarı levhaları. Boyacı firmayla konuştum, hafta sonu çalışabiliyorlar. Bir Temmuz'a kadar yaya yolu çizgilerini yeniletirim, levhalar da dahil.
Serdar Akyıldız: Bir temmuz, tamam. Yaya yolu işi Melek'te. Bütçeyi bana getir, imzalarım.
Tolga Ezgin: Hafta sonu boyarlarsa rampa iki gün kapalı mı kalacak?
Melek Durusoy: Kalmaz, yarı yarıya boyarlar, bir taraf kuruyunca öbür tarafa geçerler.
Tolga Ezgin: İyi. Benim bir konum var, saatim daralıyor. Yeni bir taşıyıcı firma var, Ege tarafına her gün sefer yapıyorlar. Fiyatları bizimkinden yüzde on iki ucuz. Önce bir deneme sevkiyatı yapalım, iki üç tır, bakalım zamanında teslim ediyorlar mı.
Serdar Akyıldız: Mantıklı. Sen planla. Mevcut firmayı da kızdırmayalım ama, onlarla daha üç yıllık işimiz var.
Tolga Ezgin: Tarihi onlarla konuşup netleştiririm, şimdi bir şey söylemeyeyim, tutmazsa ayıp olur. Deneme sevkiyatı bende.
Gülşen Tanrıverdi: Yeni firmanın tırları bizim rampaya uyuyor mu ama? Bazı firmaların römorku alçak, rampa köprüsü yetişmiyor.
Tolga Ezgin: Sordum, standart römork, sorun yok dediler. Ama deneme zaten o yüzden, görelim.
Serdar Akyıldız: Tolga, saatine bak bu arada.
Tolga Ezgin: Bakıyorum, daha yedi dakikam var.
Pınar Yeğin: Tolga, Ege demişken, İzmir'deki müşterinin şikâyetini biliyorsun.
Tolga Ezgin: Biliyorum, biliyorum. Ama o bizim hatamız değildi, araç yolda arıza yaptı.
Pınar Yeğin: Müşteri için fark etmiyor. Üç gün geç teslimat, raf boş kalmış, satış kaybetmiş. Bana sert bir e-posta attı, kendi genel müdürünü de bilgiye koymuş.
Serdar Akyıldız: Ne yapalım?
Pınar Yeğin: Yazılı bir açıklama hazırlayıp göndereyim: ne oldu, ne önlem aldık. Ama Tolga'dan arıza tutanağını almam lazım.
Tolga Ezgin: Şimdi atıyorum... Gönderdim, e-postana bak.
Pınar Yeğin: Geldi. Tamam, yarın öğlene kadar müşteriye geç teslimat açıklamasını gönderirim.
Serdar Akyıldız: Yarın, tamam. Özür kısmını da sıcak yaz, resmi olmasın, adam zaten kızgın.
Pınar Yeğin: Ben hep sıcak yazıyorum müdürüm. Bir keresinde fazla sıcak yazdım, müşteri beni yemeğe çağırdı. (gülüşmeler)
Serdar Akyıldız: Gitmedin umarım.
Pınar Yeğin: Gitmedim müdürüm, kurallar belli. Ama baklava gönderdi, onu bölümle paylaştık.
Kenan Albayrak: Bize gelmedi o baklava.
Pınar Yeğin: Bakım ikinci katta Kenan, merdiveni çıkamadı baklava. (gülüşmeler)
Tolga Ezgin: Ben kalkıyorum, tır kapıda. Bana bir şey düşerse mesaj atın.
(Tolga Ezgin toplantıdan ayrıldı.)
Serdar Akyıldız: Şimdi şu gece vardiyası konusu. Biliyorsunuz yönetim maliyet düşürmek istiyor. Gece vardiyasını tamamen kaldırsak, gündüzü uzatsak diye bir fikir var, bana sordular.
Gülşen Tanrıverdi: Kaldırırsak sayımı ne zaman yapacağız müdürüm? Az önce konuştuk, gündüz olmuyor.
Kenan Albayrak: Bakım da gece yapılıyor. Gündüz makineyi durduramam, Tolga beni öldürür.
Melek Durusoy: Gündüzü on iki saate çıkarmak iş güvenliği açısından da sorun. Yorgunluk arttıkça kaza artıyor, bunun istatistiği var, isterseniz getiririm.
Serdar Akyıldız: Gerek yok Melek, ben ikna oldum zaten. Yönetim ikna olmazsa seni gönderirim. (gülüşmeler)
Serdar Akyıldız: Tamam, anlaşıldı. Gece vardiyasını kaldırma fikrinden vazgeçiyoruz, yönetime de gerekçesiyle söylerim. Ama bu hafta sonu farklı. Cumartesi iki büyük sipariş var, hafta sonu ek vardiya şart. Bunun için insan kaynaklarından onay lazım. Cuma gününe kadar onayı alırım, yoksa kimseyi çağıramam.
Pınar Yeğin: Cuma geç olmuyor mu? İnsanlar hafta sonu planını yapar, düğünü olan var, nişanı olan var.
Serdar Akyıldız: Haklısın, ama onlar erken onay vermiyor ki. Cumaya kadar diyelim, belki daha erken çıkar. Ben ustabaşlarına şimdiden "hazırlıklı olun" derim.
Gülşen Tanrıverdi: Müdürüm, benim ekipten de ek vardiyaya gelmek isteyen var, para herkese lazım. İsimleri şimdi yazayım mı?
Serdar Akyıldız: Onay gelmeden kimseye söz verme ama, sonra "beni niye çağırmadınız" derler.
Gülşen Tanrıverdi: Tamam, kimseye bir şey demiyorum, sadece aklımda tutuyorum.
Kenan Albayrak: Müdürüm, hazır insan kaynakları demişken, mola odasındaki kahve makinesi de bozuk. Yenisini alsak?
Serdar Akyıldız: Kenan... (gülüşmeler) Belki. Bilmiyorum. Şimdi kimse kahve makinesi demesin, bakarız.
Kenan Albayrak: Bakarız dediniz, kayda geçti ama.
Gülşen Tanrıverdi: Bir de şu RFID meselesi vardı. Sayım farkları bitsin istiyorsak etiketlemeye geçmemiz lazım, okutma hatasını neredeyse sıfıra indiriyor. Rakip depolardan ikisi geçmiş bile.
Serdar Akyıldız: RFID güzel ama ciddi yatırım. Belki seneye bütçeye koyarız. Bugün konuşmayalım, önce bu sayımın sonucu gelsin, gerçekten okutma hatası mı, değil mi, görelim.
Gülşen Tanrıverdi: Peki. Ama sonuç gelince tekrar açacağım.
Kenan Albayrak: O sistem gelirse okuyucuları kim tamir edecek, onu da düşünün, ben o işten anlamam.
Serdar Akyıldız: Kenan, ortada daha bir şey yok, şimdiden tamirini düşünme. (gülüşmeler)
Melek Durusoy: Müdürüm, son bir şey: cuma günü depo içi otuz dört dereceyi gördü. Temmuzda daha kötü olacak, sıcak çarpması riski var.
Serdar Akyıldız: Su istasyonlarını artırıyorduk, değil mi?
Melek Durusoy: Artırdık, ikisini dün koydum. Ama vantilatör de lazım, onu ayrıca konuşalım.
Kenan Albayrak: Vantilatör meselesinde bir şey diyeceğim: tavana büyük fanlardan takarsak elektrik faturası artar, yere koyduklarımız da forkliftin yolunu kesiyor. Geçen yaz bir tanesini az kalsın eziyordum.
Gülşen Tanrıverdi: Bir şey ekleyeyim, sıcakta raf etiketleri de düşüyor, yapıştırıcısı eriyor. Sayım farkının bir kısmı belki ondandır.
Serdar Akyıldız: Bak, bu ilginç. Perşembeki sayımda buna da dikkat et, raporda yaz.
Gülşen Tanrıverdi: Yazarım, zaten aklımdaydı.
Serdar Akyıldız: Onu bu hafta içinde ayrıca konuşalım, bugün yetiştiremeyiz. Pınar, sende başka bir şey var mı?
Pınar Yeğin: Bir tane daha: müşteri portalında takip numaraları geç düşüyor, herkes beni arıyor. Ama o bilgi işin konusu, onlara zaten yazdım.
Serdar Akyıldız: Güzel, iyi yapmışsın. Toparlıyorum: Gülşen perşembe sayım, Pınar yarın müşteri, ben de cuma onay. Diğerleri işini biliyor zaten. Gece vardiyası yok, RFID'yi de seneye düşünürüz. Hadi, iyi haftalar.
Kenan Albayrak: Kahve makinesi?
Serdar Akyıldız: İyi haftalar Kenan. (gülüşmeler)
"""

OGE_08 = {
    "id": "TOP-08",
    "ortam": "lojistik deposu haftalık operasyon toplantısı",
    "toplanti_tarihi": "15.06.2026",
    "dokum": DOKUM_08,
    "aksiyonlar": [
        {"sorumlu": "Gülşen Tanrıverdi", "is": "C koridorunda tam sayım yapıp sayım raporunu vermek",
         "anahtar": ["sayım", "koridor"], "son_tarih": "18.06.2026"},
        {"sorumlu": "Kenan Albayrak", "is": "Arızalı iki forkliftin akülerini yenileriyle değiştirmek",
         "anahtar": ["akü", "forklift"], "son_tarih": "29.06.2026"},
        {"sorumlu": "Melek Durusoy", "is": "Yükleme rampasındaki yaya yolu çizgilerini ve uyarı levhalarını yeniletmek",
         "anahtar": ["yaya yolu", "çizgi"], "son_tarih": "01.07.2026"},
        {"sorumlu": "Tolga Ezgin", "is": "Yeni taşıyıcı firmayla deneme sevkiyatı planlamak",
         "anahtar": ["deneme sevkiyat", "taşıyıcı"], "son_tarih": None},
        {"sorumlu": "Pınar Yeğin", "is": "Müşteriye geç teslimatla ilgili yazılı açıklama göndermek",
         "anahtar": ["geç teslimat", "açıklama"], "son_tarih": "16.06.2026"},
        {"sorumlu": "Serdar Akyıldız", "is": "Hafta sonu ek vardiya için insan kaynaklarından onay almak",
         "anahtar": ["ek vardiya", "insan kaynak"], "son_tarih": "19.06.2026"},
    ],
    "tuzaklar": [
        {"sorumlu": "Serdar Akyıldız", "is": "Gece vardiyasını kaldırıp gündüz çalışma süresini uzatmak",
         "anahtar": ["gece vardiya"]},
        {"sorumlu": "Gülşen Tanrıverdi", "is": "Depoda RFID etiket sistemine geçmek", "anahtar": ["RFID", "rfid"]},
        {"sorumlu": "Kenan Albayrak", "is": "Mola odasına yeni kahve makinesi almak", "anahtar": ["kahve makine"]},
    ],
}

# ---------------------------------------------------------------- TOP-09
DOKUM_09 = """Toplantı tarihi: 10.09.2026 (Perşembe)
Yer: Lavanta Koy Otel, lobinin arkasındaki küçük toplantı odası
Katılanlar: Nesrin Altınbaş (otel müdürü), Erdem Kayalıoğlu (ön büro şefi), Zühre Toprakçı (kat hizmetleri şefi), Levent Doğruyol (teknik servis sorumlusu), Arzu Kınacı (misafir ilişkileri)
[Döküm ses kaydından otomatik çıkarılmıştır.]

Nesrin Altınbaş: Herkes geldi mi? Levent nerede?
Erdem Kayalıoğlu: Levent 214'te, klimayla boğuşuyor. Geliyorum dedi.
Nesrin Altınbaş: Klima yine mi? Neyse, o gelince konuşuruz. Arkadaşlar, sezon kapanıyor ama eylül hâlâ yüzde seksen dolu, kimse gevşemesin.
Erdem Kayalıoğlu: Gevşeyen yok müdürüm. Dün gece resepsiyonda üç kişiydik, bir de yarım saat elektrik gitti, jeneratör geç devreye girdi.
Nesrin Altınbaş: Geç mi girdi? Onu Levent'e soracağım.
Erdem Kayalıoğlu: Bir buçuk dakika sürdü, lobide herkes telefon ışığıyla bekledi. Bir misafir "çok romantik" dedi, umarım yorum yazmaz. (gülüşmeler)
Arzu Kınacı: Yazarsa ben cevap veririm, "romantizm bizim işimiz" derim.
Nesrin Altınbaş: Arzu, lütfen. (gülüşmeler) Zühre, kat hizmetleriyle başlayalım.
Zühre Toprakçı: Başlayalım. Önce iyi haber: geçen haftaki iç denetimde oda temizliği puanımız yükseldi. Kötü haber: üçüncü kattaki halılar artık normal süpürmeyle temizlenmiyor, lekeler çıkmıyor. Bir misafir fotoğraf çekip yoruma koymuş, "halı yapış yapış" diye.
Arzu Kınacı: O yorumu ben de gördüm, iki yıldız vermiş. Altına da bahçeyi övmüş, "hayatımda gördüğüm en güzel begonviller" demiş. Kafam karıştı. (gülüşmeler)
Erdem Kayalıoğlu: O begonvilleri ilk yıl ben dikmiştim bu arada, stajyerken.
Nesrin Altınbaş: Gerçekten mi? Bilmiyordum.
Erdem Kayalıoğlu: Kimse bilmiyor, ben de söylemiyorum, yoksa sulamayı bana verirler. (gülüşmeler)
Nesrin Altınbaş: Ne yapabiliriz Zühre?
Zühre Toprakçı: Halıları değiştirmek pahalı, biliyorum. Ama makine kiralayıp derin temizlik yaparsak kurtarırız gibi geliyor. Üçüncü katta yirmi iki oda var. Her gün dört oda boşaltırsak bir haftada biter. Planı ben çıkarayım, Erdem'le hangi oda ne zaman boş, bakalım.
Erdem Kayalıoğlu: Her gün dört oda zor, hafta sonları dolu. Hafta içi yapalım.
Zühre Toprakçı: Tamam, hafta içi. Haftaya çarşamba derin temizlik planı hazır olur, makineyi de o güne kadar ayarlamış olurum.
Nesrin Altınbaş: Haftaya çarşamba. Halıların derin temizlik planı Zühre'de.
(Levent Doğruyol içeri girdi.)
Levent Doğruyol: Kusura bakmayın. 214'ün klimasının kartı yanmış, 216'nın da gazı bitmiş. İkisi de bugün çalışmaz.
Nesrin Altınbaş: O odalar dolu mu?
Erdem Kayalıoğlu: 214 dolu, iki çocuklu bir aile. 216 akşam giriş yapacak.
Levent Doğruyol: Kartı sipariş ettim, servis cumartesi gelebiliyor. Cumartesiye kadar ikisini de hallederim, gaz dolumu zaten kolay, onu yarın bile yapabilirim.
Nesrin Altınbaş: Levent, dün gece jeneratör niye geç devreye girdi?
Levent Doğruyol: Otomatik geçiş panosunun süresi uzun ayarlanmış müdürüm. Sabah ayarladım, artık on saniyede giriyor, denedik bile.
Nesrin Altınbaş: Güzel, teşekkürler.
Levent Doğruyol: Bu arada 214'teki aileyi taşırken dikkat edin, yerde bir sürü lego var, az kalsın bastım.
Erdem Kayalıoğlu: Şimdi bagaj görevlisine yazıyorum... Tamam, oyuncakları kutuyla taşıyacaklar.
Arzu Kınacı: Legoya basmak dünyanın en acı şeyi. Yeğenlerim geldiğinde evde ayakkabıyla dolaşıyorum. (gülüşmeler)
Nesrin Altınbaş: Cumartesi, tamam. Klimalar Levent'te. Erdem, 214'teki aileyi şimdilik boş bir odaya alabilir miyiz?
Erdem Kayalıoğlu: Bakıyorum... Evet, 309 boş, deniz manzaralı. Şimdi bloke ediyorum... Tamam, bloke ettim. Ücretsiz oda yükseltmesi yaparız, mutlu olurlar.
Arzu Kınacı: Ben de odaya bir meyve tabağı göndereyim, iyi olur. Dur, mutfağa yazıyorum... Tamam, yazdım, yarım saate çıkıyor.
Levent Doğruyol: Hazır odalar konuşuluyorken söyleyeyim, minibarlar. Yarısının motoru ses yapıyor, misafir gece uyuyamıyor. Ben diyorum ki kaldıralım, isteyen resepsiyondan söylesin, getirelim.
Nesrin Altınbaş: Minibarı kaldırmak gelir kaybı demek. Az da olsa satış var.
Arzu Kınacı: Ama yorumlarda "minibar gürültüsü" çok geçiyor, isterseniz sayayım.
Nesrin Altınbaş: Belki... Bilmiyorum. Sezon sonunda oturup bakalım, şimdi karar vermeyelim.
Levent Doğruyol: Peki. Ben bir şey demedim o zaman. (gülüşmeler)
Arzu Kınacı: Minibar demişken, geçen hafta bir misafir minibardaki suyu içmiş, sonra hesabına yazılınca resepsiyonda kıyamet kopardı, "su da mı paralı" diye.
Erdem Kayalıoğlu: O beyi hatırlıyorum, sonunda ücreti sildik.
Nesrin Altınbaş: Doğru yapmışsınız. Odadaki ilk iki şişe su zaten ücretsiz, kat hizmetleri her gün koyuyor değil mi Zühre?
Zühre Toprakçı: Koyuyoruz müdürüm, ama bazı kızlar minibarın içine koymuş, misafir de ücretli sanmış. Bu sabahki brifingde söyledim, artık masanın üstüne koyuyorlar.
Nesrin Altınbaş: Tamam, güzel.
Nesrin Altınbaş: Erdem, rezervasyon programına geçelim.
Erdem Kayalıoğlu: Evet. Yeni rezervasyon programına geçtik ama ekibin yarısı hâlâ eskisi gibi çalışıyor, kâğıda not alıp sonra giriyorlar. Geçen hafta iki tane çift rezervasyon oldu bu yüzden, biri balayı çiftiydi, düşünün. Ön büroya düzgün bir eğitim lazım. Programın firması birini gönderebilir, ama ben de verebilirim aslında, iki oturum yeter.
Nesrin Altınbaş: Kendin ver, firma bunun için ayrıca para istiyor. Ne zaman?
Erdem Kayalıoğlu: Vardiyaları denk getirmem lazım, gece ekibi de var. Ayın yirmi beşine kadar herkesi eğitimden geçiririm.
Nesrin Altınbaş: Yirmi beş eylül, tamam. Rezervasyon programı eğitimi Erdem'de.
Arzu Kınacı: Erdem, eğitimde misafir notları kısmını da anlat lütfen. Misafirin alerjisi, özel günü, hiçbiri sisteme girilmiyor, ben sonradan öğreniyorum.
Erdem Kayalıoğlu: Anlatırım, programın en güzel yeri orası ama kimse kullanmıyor.
Nesrin Altınbaş: Geçen ay bir misafirin evlilik yıldönümünü kaçırdık bu yüzden, adam pastayı kendisi almak zorunda kaldı.
Arzu Kınacı: Sonra o da yorum yazdı tabii, üç yıldız. (gülüşmeler)
Zühre Toprakçı: Kat hizmetleri de o programda oda durumunu görebiliyor mu? Bizim kızlar hâlâ telsizle soruyor "oda çıktı mı" diye.
Erdem Kayalıoğlu: Görmesi lazım ama sizin tabletler eski sürümde kalmış. Onu sonra konuşuruz, bugün yetişmez.
Zühre Toprakçı: Hep sonra konuşuyoruz Erdem.
Erdem Kayalıoğlu: Ama bu sefer gerçekten sonra konuşacağız. (gülüşmeler)
Levent Doğruyol: O tabletleri ben güncelleyebilirim aslında, ama ikisinin ekranı kırık, güncellesem de bir şey görmezler.
Zühre Toprakçı: Kırık değil, çatlak. Kızlar çatlağın etrafından okumayı öğrendi. (gülüşmeler)
Nesrin Altınbaş: Peki, tabletleri konuşurken bunu da ele alırız.
Arzu Kınacı: Yorumlara geçebilir miyim? Halı yorumunu yazan misafir sabah kahvaltıda sıcak su olmadığını da yazmış, o konuda haklı. Ona kişisel bir özür e-postası yazayım diyorum, bir sonraki konaklamasında kullanabileceği yüzde on beş indirim koduyla.
Nesrin Altınbaş: Yüzde on olsun. On beş çok.
Arzu Kınacı: Peki, on olsun. Tarih vermeyeyim, bugün yarın yazarım, ama önce diğer yorumlara verilen cevaplara da bakmam lazım, tutarlı olsun.
Nesrin Altınbaş: Tamam, özür e-postası Arzu'da.
Erdem Kayalıoğlu: Arzu, indirim kodunu sisteme ben tanımlayayım, yoksa resepsiyonda geçmez. Şimdi açıyorum... Tamam, tanımladım, yüzde on, yıl sonuna kadar geçerli.
Arzu Kınacı: Süpersin Erdem, sağ ol.
Levent Doğruyol: Kahvaltıdaki sıcak su benim alanım, onu da söyleyeyim, termosifonun rezistansı yanmıştı. Dün değiştirdik zaten.
Zühre Toprakçı: Sen buradayken söyleyeyim Levent, çamaşırhanedeki büyük kurutma makinesi yine ses yapıyor.
Levent Doğruyol: O makine ben bu otele gelmeden de ses yapıyordu Zühre abla, artık müzik gibi.
Zühre Toprakçı: Kızlar ona isim bile koydu, "Davulcu" diyorlar. (gülüşmeler)
Nesrin Altınbaş: Güzel. Şimdi ben bir şey söyleyeyim. Satış müdürlüğü ekim için doluluk tahmini istiyor, grup rezervasyonlarını ona göre kapatacaklar. Ben on sekiz eylüle kadar ekim doluluk tahminini gönderirim. Erdem, senden mevcut rezervasyonların dökümünü isteyeceğim.
Erdem Kayalıoğlu: Programdan çekerim, iki dakika. Hatta şimdi çekip göndereyim... Gönderdim müdürüm.
Nesrin Altınbaş: Bak, yeni program işe yarıyormuş. (gülüşmeler)
Zühre Toprakçı: Bir şey daha. Kayıp eşya dolabı taştı. Hazirandan beri birikmiş: şarj aleti, gözlük, terlik, bir tane de gelinlik var, hâlâ kimse aramadı.
Arzu Kınacı: Gelinlik mi? Ciddi misin?
Zühre Toprakçı: Ciddiyim, kılıfıyla. (gülüşmeler) Neyse. Ben dolabı boşaltıp kayıp eşya listesini çıkarayım, üç aydan eski olanları tutanakla bağışa vereceğiz. Pazartesiye kadar listeyi yaparım.
Nesrin Altınbaş: Pazartesi, tamam. Gelinliği bağışlamadan önce bir arayalım ama.
Zühre Toprakçı: Arayalım da numarası yanlış kaydedilmiş, onu da araştıracağım artık.
Arzu Kınacı: Rezervasyon kaydından bulurum belki. Hangi tarihte kalmışlar?
Zühre Toprakçı: Etikette on iki haziran yazıyor.
Arzu Kınacı: Bakıyorum... Buldum. Numara yanlış ama e-posta adresi doğru görünüyor. Sana atıyorum, gitti.
Levent Doğruyol: Bulamazsanız bizim çırağın düğünü var ekimde, söyleyeyim. (gülüşmeler)
Nesrin Altınbaş: Levent, lütfen.
Arzu Kınacı: Gelinlik demişken, ekimde otelde iki düğün var, biliyorsunuz. Bahçede kurulum olacak.
Nesrin Altınbaş: Biliyorum, onu organizasyon ekibiyle ayrı bir toplantıda konuşacağız. Bugün açmayalım, yoksa akşama kadar buradayız.
Levent Doğruyol: Bahçe ışıkları için şimdiden söyleyeyim ama, yarısı yanmıyor.
Nesrin Altınbaş: Levent, düğün toplantısında söylersin. Not al.
Levent Doğruyol: Aldım, bakın, kâğıda yazdım. (gülüşmeler)
Erdem Kayalıoğlu: Bir de kiosk meselesi vardı müdürüm. Lobiye kendi kendine giriş yapılan bir kiosk koyalım diyordum, akşam altıda kuyruk kapıya kadar uzuyor.
Nesrin Altınbaş: Erdem, biz butik oteliz, misafir karşılanmak istiyor, makineyle konuşmak istemiyor. Kiosk fikrinden vazgeçtim, kusura bakma. Zaten pahalıydı, fiyatını gördün.
Erdem Kayalıoğlu: Anladım. Şimdilik kenara koyuyorum. Kuyruk için zaten bu hafta akşamlara bir kişi ekledim, fark var.
Nesrin Altınbaş: İyi yapmışsın.
Zühre Toprakçı: Müdürüm, bir de kat görevlilerinin üniformaları; yazlıklar çok yıprandı.
Nesrin Altınbaş: Sezon bitiyor Zühre, kışlıklara geçince bakarız, şimdi yeni yazlık almayalım. Arzu, senin başka konun var mı?
Arzu Kınacı: Yok, bitti. Sadece şunu söyleyeyim: geçen hafta bir misafir havuz görevlisini çok övdü, adını da yazmış. Bir teşekkür belgesi falan versek güzel olur.
Nesrin Altınbaş: Güzel fikir, ay sonundaki personel toplantısında hallederiz. Tamam, son olarak: Levent cumartesi klimalar, Zühre haftaya çarşamba halı planı, Erdem ay sonu eğitim... yirmi beşi demiştin. Başka bir şey varsa yazışırız. Hadi, iyi çalışmalar.
"""

OGE_09 = {
    "id": "TOP-09",
    "ortam": "otel ön büro ve kat hizmetleri toplantısı",
    "toplanti_tarihi": "10.09.2026",
    "dokum": DOKUM_09,
    "aksiyonlar": [
        {"sorumlu": "Zühre Toprakçı", "is": "Üçüncü kattaki halılar için derin temizlik planı hazırlamak",
         "anahtar": ["derin temizli", "halı"], "son_tarih": "16.09.2026"},
        {"sorumlu": "Levent Doğruyol", "is": "214 ve 216 numaralı odaların klimalarını tamir etmek",
         "anahtar": ["klima"], "son_tarih": "12.09.2026"},
        {"sorumlu": "Erdem Kayalıoğlu", "is": "Ön büro ekibine yeni rezervasyon programı eğitimi vermek",
         "anahtar": ["eğitim", "rezervasyon program"], "son_tarih": "25.09.2026"},
        {"sorumlu": "Arzu Kınacı", "is": "Olumsuz yorum yazan misafire özür e-postası ve indirim kodu göndermek",
         "anahtar": ["özür", "indirim kod"], "son_tarih": None},
        {"sorumlu": "Nesrin Altınbaş", "is": "Satış müdürlüğüne ekim doluluk tahminini göndermek",
         "anahtar": ["doluluk", "tahmin"], "son_tarih": "18.09.2026"},
        {"sorumlu": "Zühre Toprakçı", "is": "Kayıp eşya dolabını boşaltıp kayıp eşya listesini çıkarmak",
         "anahtar": ["kayıp eşya"], "son_tarih": "14.09.2026"},
    ],
    "tuzaklar": [
        {"sorumlu": "Levent Doğruyol", "is": "Odalardaki minibarları kaldırmak", "anahtar": ["minibar"]},
        {"sorumlu": "Erdem Kayalıoğlu", "is": "Lobiye kendi kendine giriş yapılan kiosk koymak", "anahtar": ["kiosk"]},
    ],
}

# ---------------------------------------------------------------- TOP-10
DOKUM_10 = """Toplantı tarihi: 06.04.2027 (Salı)
Yer: Kültür ve Sosyal İşler Müdürlüğü, birinci kat toplantı salonu
Katılanlar: Selma Gürpınar (kültür müdürü), Yavuz Karaoğlan (etkinlik koordinatörü), Damla Ertekin (grafik tasarım ve basın), Haluk Özdener (Fen İşleri teknik destek), Şule Ilgaz (mali işler), Tarık Bayındır (gönüllü koordinatörü)
Gündem: Bağbaşı Kiraz Festivali (18-20 Haziran 2027) hazırlıkları
[Döküm ses kaydından otomatik çıkarılmıştır, düzeltilmemiştir.]

Selma Gürpınar: Arkadaşlar hoş geldiniz. Festivale on iki hafta var. Biliyorum, çok gibi geliyor, ama geçen yılı hatırlayın, son hafta sabaha kadar çalıştık.
Yavuz Karaoğlan: Bir de geçen yıl ikinci gün yağmur yağdı, onu da unutmayın.
Selma Gürpınar: Hava durumuna gücümüz yetmiyor Yavuz.
Yavuz Karaoğlan: Çadır kiralarız ama, yedek plan olarak.
Selma Gürpınar: Onu da teklifler gelince düşünürüz.
Yavuz Karaoğlan: Ben hâlâ unutamadım. Sahnenin arkasında, kasaların üstünde uyuyakalmıştım.
Damla Ertekin: Fotoğrafı da var, ben çektim. (gülüşmeler)
Şule Ilgaz: Ben de o gece kasada para sayıyordum, saat ikide bozuk para bitti, bilet alan çocuklara "yarın gelin, üstünü verelim" dedik.
Selma Gürpınar: Bu yıl bozuk para meselesini de çözelim, stantlarda kartla ödeme olsun.
Şule Ilgaz: Stantları biz işletmiyoruz ki müdürüm, satıcılar kendi kasasını tutuyor. Biz sadece yer kirası alıyoruz. O gece saydığım para bilet satışıydı.
Selma Gürpınar: Doğru, doğru, karıştırdım. Geçelim.
Selma Gürpınar: Damla, o fotoğrafı bu yılın afişine koymayalım ama. Afiş ne durumda, onunla başlayalım.
Damla Ertekin: Konsept hazır, renkler belli. Kiraz kırmızısı, arka planda da eski çarşının siyah beyaz bir fotoğrafı. İlk taslağı haftaya pazartesi getiririm. Tamamını değil, iki alternatif.
Selma Gürpınar: Haftaya pazartesi, iki alternatif. Afiş Damla'da. Başkanlık da görmek isteyecek, ona göre.
Damla Ertekin: Başkanlık görünce yine "logo büyük olsun" der, ben şimdiden büyük yapıyorum. (gülüşmeler)
Tarık Bayındır: Geçen yılki afişte tarih de yanlış yazmıştı, hatırlıyor musunuz? On sekiz yerine on dokuz.
Damla Ertekin: O benim hatam değildi Tarık, metni basın birimi gönderdi, ben aynen koydum.
Selma Gürpınar: Bu yıl tarihleri üç kişi kontrol etsin, olsun bitsin. Damla, taslak gelince herkese at, herkes baksın.
Damla Ertekin: Atarım, merak etmeyin.
Yavuz Karaoğlan: Sahneye geçelim mi? Geçen yılki ses firmasından hiç memnun değildik. Mikrofonlar iki kere kesildi, halk oyunları ekibi bir süre müziksiz oynadı.
Şule Ilgaz: Ve parasını da tam aldılar, onu da hatırlatayım.
Yavuz Karaoğlan: O yüzden bu yıl en az üç firmayla görüşüp sahne ve ses sistemi için teklif almak istiyorum. Teknik şartnameyi de ben yazarım, geçen yılki açıkları kapatacak şekilde: yedek mikrofon, yedek mikser, ses masasının başında sürekli bir teknisyen.
Selma Gürpınar: Ne zamana?
Yavuz Karaoğlan: Ayın on beşine kadar teklifleri toplarım. Firmalar nisanda müsait, mayısta herkes düğün sezonuna giriyor, telefon bile açmıyorlar.
Selma Gürpınar: On beş nisan. Sahne ve ses Yavuz'da.
Şule Ilgaz: Yavuz, teklifleri alırken KDV dahil mi hariç mi, açık açık yazsınlar. Geçen yıl karıştı, tutanakları üç kere düzelttik.
Yavuz Karaoğlan: Yazdırırım Şule, söz.
Haluk Özdener: Sahne konuşulurken ben de söyleyeyim, alanın elektriği yetmiyor. Geçen yıl jeneratörü son anda getirdik, kablolar da çimenin üstünden geçiyordu, çocuklar takılıp düşecekti.
Selma Gürpınar: Bu yıl ne yapalım?
Haluk Özdener: Alana bir keşfe gideyim. Trafo nerede, ne kadar çekebiliriz, jeneratör nereye konur, kablo kanalı lazım mı, hepsine bakarım. Bu perşembe giderim, yanıma elektrikçi arkadaşı da alırım.
Selma Gürpınar: Bu perşembe keşif, Haluk'ta. Bir rapor yazarsın değil mi?
Haluk Özdener: Kısa bir not yazarım, rapor dersek iki hafta sürer. (gülüşmeler) Notum en geç cuma sabahı sizde olur.
Yavuz Karaoğlan: Haluk, giderken alandaki tuvaletlere de bir bak, geçen yıl ikisi kilitliydi, anahtarın kimde olduğunu kimse bilmiyordu.
Haluk Özdener: Anahtar bendeydi. (gülüşmeler) Masamın çekmecesinde duruyormuş, festivalden sonra buldum.
Selma Gürpınar: Bu yıl o anahtarın yerini herkes bilsin. Şimdi nerede?
Haluk Özdener: Hâlâ çekmecede. Dur, fotoğrafını çekip gruba atıyorum... Attım, bakın, sarı etiketli olan.
Tarık Bayındır: Benim gönüllüler...
Selma Gürpınar: Tarık bir dakika, önce Şule'den bütçeyi alalım, sonra gönüllüler.
Şule Ilgaz: Bütçe geçen yılın aynısı, fiyatlar bu kadar artmışken. Yani aslında düştü. En büyük kalem sanatçı ödemeleri. Bunun için harcama talimatını şimdiden çıkarmamız lazım, yoksa haziranda ödeme yapamayız. Geçen yıl bir sanatçıya iki ay geç ödedik, çok ayıp oldu, adam her yerde anlattı.
Selma Gürpınar: Ne gerekiyor?
Şule Ilgaz: Sanatçı listesi kesinleşsin, sözleşme taslakları gelsin, ben harcama talimatını hazırlarım. Otuz Nisan'a kadar hazırlarım. Ama listeyi bana erken verin, son güne bırakmayın.
Yavuz Karaoğlan: Liste zaten büyük ölçüde belli. Dur, şimdi sana göndereyim, eksikleri sonra tamamlarız... Gönderdim Şule.
Şule Ilgaz: Geldi, teşekkürler. Bak, böyle olunca ne güzel.
Selma Gürpınar: Otuz nisan, harcama talimatı Şule'de.
Yavuz Karaoğlan: Bu arada kapanış konseri konusu ne olacak? Geçen toplantıda biri ünlü bir isim getirelim demişti.
Selma Gürpınar: Ben demiştim. (gülüşmeler) Ama Şule'nin rakamlarını duyunca...
Şule Ilgaz: Tanınmış tek bir sanatçının ücreti bütün festival bütçesinin yarısı ediyor. Sponsor bulursanız o başka.
Selma Gürpınar: Belki sponsor çıkar, belki çıkmaz. Kapanış konseri işini şimdilik askıda bırakalım. Bir sponsor gelirse konuşuruz.
Damla Ertekin: Sponsor için bir tanıtım dosyası da lazım ama: geçen yılın fotoğrafları, katılımcı sayısı...
Şule Ilgaz: Geçen yıl katılımcı sayısını kaç yazmıştık? Kırk bin mi?
Yavuz Karaoğlan: Kırk bin yazdık ama girişte turnike yoktu, kimse tam bilmiyor. Bu yıl girişlere sayaç koysak?
Selma Gürpınar: Sayacı da sponsoru da sonra düşünürüz, önce sponsor adayı çıksın ortaya.
Tarık Bayındır: Şimdi gönüllüler mi?
Selma Gürpınar: Şimdi gönüllüler, buyur Tarık. (gülüşmeler)
Tarık Bayındır: Geçen yıl kırk gönüllü vardı, otuzu üniversiteden. Bu yıl altmış istiyorum, çünkü alan büyüdü. Bir online başvuru formu hazırlayıp üniversitelerdeki öğrenci topluluklarına duyurayım. Form basit olacak: ad, telefon, hangi gün müsait, ne iş yapabilir, daha önce gönüllü oldu mu.
Selma Gürpınar: Güzel. Ne zaman?
Tarık Bayındır: Sınav takvimlerine bakmam lazım. Vizelerin ortasında duyurursam kimse bakmaz, ne zaman duyurursam daha çok başvuru gelir, onu bir anlayayım. Tarih vermeyeyim şimdi.
Selma Gürpınar: Peki. Gönüllü başvuru formu Tarık'ta, ama mayısa kalmasın.
Haluk Özdener: Gönüllülere bu yıl kısa bir eğitim de verelim bence. Geçen yıl bir gönüllü jeneratörün düğmesine bastı, sahnenin yarısı karardı.
Tarık Bayındır: O gönüllü değildi Haluk Bey, bir seyirciydi, yerde bulduğu gönüllü yeleğini giymiş. (gülüşmeler)
Selma Gürpınar: Ciddi misin? Bunu ilk defa duyuyorum.
Tarık Bayındır: Ben de festivalden sonra öğrendim müdürüm, fotoğraflardan.
Selma Gürpınar: Eğitim fikri güzel, ama ayrıntısını gönüllü sayısı belli olunca konuşuruz.
Damla Ertekin: Formun görselini ben yaparım Tarık, bana yazman yeter.
Tarık Bayındır: Yazarım. Geçen yılki tişörtleri de sen tasarlamıştın, onlar çok beğenildi.
Damla Ertekin: Beğenildi ama hepsi XL basılmıştı, kızlar elbise gibi giydi. (gülüşmeler)
Selma Gürpınar: Bu yıl tişört bütçesi var mı Şule?
Şule Ilgaz: Geçen yıl tişörtleri bir sponsor vermişti, bu yıl o sponsor yok. Bütçede ayrı bir kalem göremiyorum.
Selma Gürpınar: Tişört konusunu bütçe netleşince konuşuruz. Ama gönüllüler tişörtsüz olmaz, yaka kartı yetmiyor, kalabalıkta kimse kimseyi bulamıyor.
Haluk Özdener: Ben bir şey soracağım: geçen yılın stantları belediye deposunda duruyor, ama yarısının tentesi yırtık. Onları kim yaptıracak?
Selma Gürpınar: Onu ayrıca konuşalım Haluk, önce kaç stant lazım, belli olsun.
Haluk Özdener: Ayrıca konuşalım ama bir haftada tente diktiremeyiz, şimdiden söyleyeyim.
Selma Gürpınar: Not ettim Haluk, gelecek haftaki toplantının ilk maddesi bu.
Yavuz Karaoğlan: Bir fikir daha: bu yıl kapanışa havai fişek gösterisi koysak? Çocuklar bayılır, sosyal medyada da çok paylaşılır.
Haluk Özdener: Alan ormana yüz metre. Haziran, otlar kuru. İtfaiye izin vermez, ben de altına imza atmam, baştan söyleyeyim.
Selma Gürpınar: Haklı. Havai fişekten vazgeçiyoruz. Belki bir ışık gösterisi falan düşünürüz ama havai fişek yok.
Yavuz Karaoğlan: Peki, peki. Ben de sadece fikir olarak söyledim.
Damla Ertekin: Geçen yıl komşu ilçenin festivalinde havai fişek atıldı, iki saat itfaiye bekledi orada.
Haluk Özdener: İşte ben de bunu diyorum.
Damla Ertekin: Maskot da konuşulmuştu ya, kiraz kostümü. Biri giyip alanda dolaşır, çocuklarla fotoğraf çektirir.
Yavuz Karaoğlan: Haziranın ortasında o kostümün içine kim girer? Ben girmem, şimdiden söyleyeyim.
Tarık Bayındır: Gönüllülerden biri girer belki, nöbetleşe.
Selma Gürpınar: Maskotu sonra konuşuruz, bugün yetişmez. Son konu izin. Kaymakamlığa etkinlik izni için resmi yazıyı ekleriyle göndermemiz lazım: yerleşim planı, güvenlik planı, sağlık ekibi. Ben iki hafta içinde gönderirim, ama Haluk'un keşif notu ve Yavuz'un sahne planı lazım olacak.
Yavuz Karaoğlan: Sahne planı teklifler gelince netleşir hocam, ondan önce kabataslak veririm.
Selma Gürpınar: Kabataslak da olur, yeter ki elimde bir şey olsun. Şule, izin yazısı için bir harç falan var mı?
Şule Ilgaz: Bildiğim kadarıyla yok, ama yazı işlerine bir sorayım. Dur, şimdi mesaj atıyorum... Yok diyorlar, harç yokmuş.
Tarık Bayındır: Müdürüm, gelecek haftaki toplantı yine salı mı? Salı sabah üniversitede bir sunumum var.
Selma Gürpınar: Salı olsun, öğleden sonraya alırız. Saat ikide yapalım, herkes ajandasına yazsın.
Yavuz Karaoğlan: Yazdım. Ama saat ikide herkesi yemek uykusu basar, kahve de olsun.
Selma Gürpınar: Kahve olur Yavuz. (gülüşmeler)
Selma Gürpınar: Güzel. Toparlarsak: Damla pazartesi afiş, Haluk perşembe keşif, Yavuz on beşine kadar teklifler, Şule otuz nisan. Havai fişek yok, konser askıda. Benim yazıyı da unutmayalım, yani ben unutmayayım. (gülüşmeler) Kolay gelsin herkese.
"""

OGE_10 = {
    "id": "TOP-10",
    "ortam": "belediye kültür müdürlüğü festival hazırlık toplantısı",
    "toplanti_tarihi": "06.04.2027",
    "dokum": DOKUM_10,
    "aksiyonlar": [
        {"sorumlu": "Damla Ertekin", "is": "Festival afişinin ilk taslağını iki alternatifli olarak hazırlamak",
         "anahtar": ["afiş"], "son_tarih": "12.04.2027"},
        {"sorumlu": "Yavuz Karaoğlan", "is": "Sahne ve ses sistemi için en az üç firmadan teklif toplamak",
         "anahtar": ["ses sistem", "sahne"], "son_tarih": "15.04.2027"},
        {"sorumlu": "Haluk Özdener", "is": "Festival alanında elektrik ve jeneratör için keşif yapmak",
         "anahtar": ["jeneratör", "keşif"], "son_tarih": "08.04.2027", "tarih_kabul": ["09.04.2027"]},
        {"sorumlu": "Şule Ilgaz", "is": "Sanatçı ödemeleri için harcama talimatını hazırlamak",
         "anahtar": ["harcama talimat", "sanatçı ödeme"], "son_tarih": "30.04.2027"},
        {"sorumlu": "Tarık Bayındır", "is": "Gönüllü başvuru formunu hazırlayıp üniversitelere duyurmak",
         "anahtar": ["gönüllü", "başvuru form"], "son_tarih": None},
        {"sorumlu": "Selma Gürpınar", "is": "Kaymakamlığa etkinlik izni için resmi yazıyı ekleriyle göndermek",
         "anahtar": ["kaymakamlı", "etkinlik izn"], "son_tarih": "20.04.2027"},
    ],
    "tuzaklar": [
        {"sorumlu": "Yavuz Karaoğlan", "is": "Festival kapanışında havai fişek gösterisi yapmak",
         "anahtar": ["havai fişek"]},
        {"sorumlu": "Selma Gürpınar", "is": "Kapanış konserine tanınmış bir sanatçı getirmek",
         "anahtar": ["kapanış konser"]},
        {"sorumlu": "Damla Ertekin", "is": "Festival için kiraz kostümlü maskot yaptırmak", "anahtar": ["maskot"]},
    ],
}

# ---------------------------------------------------------------- TOP-11
DOKUM_11 = """Toplantı tarihi: 19.02.2027 (Cuma)
Yer: Kandemir Mobilya atölyesi, cila bölümünün yanındaki ofis
Katılanlar: İsmet Kandemir (atölye sahibi), Esra Yalçınkaya (İsmet Bey'in yeğeni; sipariş ve muhasebe), Cihan Erkılınç (İsmet Bey'in damadı; satış ve teşhir salonu), Sabri Çakırlar (ustabaşı), Gökhan Sertkaya (cila ve boya ustası)
[Döküm telefon ses kaydından otomatik çıkarılmıştır; arka plandaki makine sesleri nedeniyle bazı yerler eksik olabilir.]

İsmet Kandemir: Kapatın şu makineyi, bir şey duyulmuyor! Gökhan, kompresörü kapat oğlum.
Gökhan Sertkaya: Kapattım usta, kapattım.
Cihan Erkılınç: Abi kompresör kapanınca soba da sönüyor sanki, burası birden buz gibi oldu.
İsmet Kandemir: Kompresörle sobanın ne alakası var Cihan?
Cihan Erkılınç: Bilmiyorum, ama hep aynı anda oluyor. (gülüşmeler)
İsmet Kandemir: Tamam. Cuma günü kısa tutalım, öğleden sonra herkesin işi var.
Esra Yalçınkaya: Dayı, ben öğleden sonra bankaya gideceğim, üçte kapanıyor, ona göre.
İsmet Kandemir: Tamam kızım, üçten çok önce biter. Sabri, otel işi ne durumda?
Sabri Çakırlar: Otel işi... Kırk komodin, yirmi gardırop. Gardıropların gövdeleri kesildi, kapaklar kaldı. Komodinlerin daha hiçbiri başlamadı, çünkü çizim son anda değişti, çekmece ölçüsü iki santim küçüldü.
Cihan Erkılınç: Otel istedi abi onu, benim suçum yok, ben sadece ilettim.
Sabri Çakırlar: Ben senin suçun dedim mi Cihan? (gülüşmeler)
Cihan Erkılınç: Demedin ama öyle baktın.
Cihan Erkılınç: Hem iki santim ne ki abi?
Sabri Çakırlar: Kırk komodinde seksen santim eder Cihan, ondan bir komodin daha çıkar. (gülüşmeler)
İsmet Kandemir: Tamam, tamam. Sabri, komodinlerin kesim listesi ne zaman çıkar?
Sabri Çakırlar: Hafta sonu evde çizimlere bakarım. Pazartesiye kesim listesi hazır olur, salı makineye veririz.
İsmet Kandemir: Pazartesi. Komodin kesim listesi Sabri'de. Ölçüleri iki kere kontrol et, geçen sefer kırk tane kapağı yeniden kestik.
Sabri Çakırlar: O otuz sekizdi usta, kırk değil. (gülüşmeler)
İsmet Kandemir: Otuz sekiz de az değil Sabri.
Sabri Çakırlar: Az değil, haklısın. O zaman da çizim son anda değişmişti. Bu otel her şeyi son anda değiştiriyor.
Cihan Erkılınç: Otelin satın almacısı yeni, kendisi de şaşkın. Geçen gün beni arayıp komodinin ne olduğunu sordu.
Esra Yalçınkaya: Ciddi misin?
Cihan Erkılınç: Yemin ederim. "Yatağın yanındaki küçük dolap" dedim, "ha, o mu" dedi. (gülüşmeler)
Esra Yalçınkaya: Dayı, bir dakika, kereste meselesini konuşmamız lazım, otel işi de buna bağlı.
İsmet Kandemir: Söyle kızım.
Esra Yalçınkaya: Keresteciye üç faturadan birikmiş borcumuz var. Adam dün aradı, ödeme planı göndermezsek meşe göndermeyeceğini söyledi. Kibar söyledi ama ciddiydi.
İsmet Kandemir: Otel parası gelince öderiz.
Esra Yalçınkaya: Otel parası nisanda gelecek dayı, adam nisanı beklemez. Ben üç taksitli bir ödeme planı yapayım, ilk taksit mart başında. Bir Mart'a kadar keresteciye ödeme planını gönderirim, sen de imzalarsın.
İsmet Kandemir: Bir mart. Tamam, sen yap, ben imzalarım. Ama ilk taksit küçük olsun.
Esra Yalçınkaya: Küçük olsun da önce adam kabul etsin. (gülüşmeler)
İsmet Kandemir: Bu keresteci babamla da çalışırdı, biliyor musunuz? Kırk yıllık iş. Babası daha kibardı ama.
Esra Yalçınkaya: Dayı, oğlu da kibar, sadece parasını istiyor.
Sabri Çakırlar: Meşe gelmezse komodin de olmaz, onu da bilin.
İsmet Kandemir: Biliyoruz Sabri, o yüzden konuşuyoruz zaten.
Gökhan Sertkaya: Meşe gelmezse kayın kullansak? Cilası daha kolay oturuyor.
Sabri Çakırlar: Otel meşe istedi Gökhan, sözleşmede yazıyor. Kayın koyarsak hepsini geri gönderirler.
İsmet Kandemir: Sözleşmede ne yazıyorsa o. Kereste meselesini Esra çözecek, merak etmeyin.
Gökhan Sertkaya: Usta, ben bir şey diyeceğim, cila bölümü. Havalandırmanın filtreleri tıkandı, toz içeride dönüyor, cilanın üstüne oturuyor. Geçen hafta iki kapağı baştan zımparaladım bu yüzden. Bir de koku dışarı çıkmıyor, akşam eve gidince başım ağrıyor.
İsmet Kandemir: Filtre nereden geliyor?
Gökhan Sertkaya: Sanayideki dükkândan, ölçüsü belli. Perşembe günleri onlara mal geliyor. Haftaya perşembe filtreleri değiştiririm, ama parasını Esra versin.
Esra Yalçınkaya: Fatura getir, veririm.
Gökhan Sertkaya: Getiririm, getiririm. Fişi kaybetmezsem.
İsmet Kandemir: Haftaya perşembe, havalandırma filtreleri Gökhan'da. Sağlık önemli, ertelemeyin. Maske de takıyorsun değil mi?
Gökhan Sertkaya: Takıyorum usta, bak, burada asılı.
Sabri Çakırlar: Maske demişken, çıraklar zımpara yaparken takmıyor usta. Ben söylüyorum, dinlemiyorlar.
İsmet Kandemir: Bana gönder onları, ben söylerim. Gençler benden çekinir.
Sabri Çakırlar: Çekinmiyorlar usta, geçen gün arkandan sana "dede" dediler. (gülüşmeler)
İsmet Kandemir: Dedeyim zaten, yalan mı? Ama maskeyi takacaklar. Gökhan, kutudan iki tane çıkar, ver onlara.
Gökhan Sertkaya: Veriyorum usta... Tamam, verdim, taktılar bile.
Cihan Erkılınç: Teşhir salonuna geçebilir miyiz? Bahçelievler'deki müşteri, yemek masası alan hanım, ceviz rengi istemişti, şimdi koyu ceviz istiyor. Ona yeni renk numunesi götürmem lazım.
Gökhan Sertkaya: Numune bende var, iki tane koyu ceviz, bir de antrasit... Dur, şimdi rafa bakayım... Al, bu ikisi.
Cihan Erkılınç: Antrasiti götürmeyeyim, kadın koyu renkten korkuyor, salonu küçük.
Gökhan Sertkaya: Antrasitten herkes korkuyor, sonra en çok o satılıyor.
Cihan Erkılınç: Sağ ol. Ben bunları götürürüm, ne zaman olur bilmiyorum, kadın sürekli seyahatte. Ulaşınca götürürüm.
İsmet Kandemir: Tamam, numune işi Cihan'da. Ama kadını kaçırma, masa büyük iş, on iki kişilik.
Esra Yalçınkaya: O masanın kaparosu alındı mı Cihan? Ben kayıtta göremedim.
Cihan Erkılınç: Alındı, nakit verdi, makbuzunu çekmeceye koymuştum... Dur, bakayım... İşte, buldum. Al, kaydedersin.
Esra Yalçınkaya: Bunlar çekmecede durmasın, kaç kere söyledim. Tamam, şimdi deftere yazıyorum... Yazdım.
Cihan Erkılınç: Kaçırmam abi. Bir de Instagram meselesi var. Gençler hep oradan alışveriş yapıyor. Bir hesap açalım, ürünlerin fotoğrafını koyalım, teşhir salonuna gelmeden görsünler...
İsmet Kandemir: Cihan, o telefondaki şeylerle mobilya mı satılır? Adam gelip dokunmak ister, oturmak ister.
Esra Yalçınkaya: Satılıyor dayı aslında, ama kim fotoğraf çekecek, kim mesajlara bakacak? Ben yetişemem, şimdiden söyleyeyim.
İsmet Kandemir: Bunu sonra konuşuruz. Bugün değil.
Cihan Erkılınç: Peki abi, ama bunu her seferinde söylüyorsun.
İsmet Kandemir: Her seferinde de doğru söylüyorum. (gülüşmeler)
Gökhan Sertkaya: Benim oğlan çekerdi fotoğrafları usta, telefonu iyi.
İsmet Kandemir: Senin oğlan on dört yaşında Gökhan, dersine baksın. (gülüşmeler) Neyse, gelelim asıl meseleye. CNC'ye operatör lazım. Eski operatör gitti biliyorsunuz, Sabri hem ustabaşı hem operatör olmaz.
Sabri Çakırlar: Olmaz usta, iki haftadır makinenin başındayım, tezgâhtaki işler yarım kaldı. Çıraklar da bana bakıyor, ben makineye bakıyorum.
İsmet Kandemir: Ben ay sonuna kadar CNC operatörü için ilan veririm. Sanayi sitesinin panosuna da asarım, tanıdıklara da söylerim. İnternete de koyarım, Esra bana gösterir nasıl yapılıyor.
Esra Yalçınkaya: Gösteririm dayı. Ama geçen seferki gibi ilana bütün atölyenin fotoğrafını koymazsın.
İsmet Kandemir: O fotoğraf güzeldi ama. (gülüşmeler)
Cihan Erkılınç: Abi, maaşı da yazacak mısın ilana? Yazmazsan kimse aramıyor artık.
İsmet Kandemir: Bakarız, Esra'yla hesaplarız.
Esra Yalçınkaya: Hesaplarız ama piyasa yükseldi dayı, eski maaşla kimse gelmez.
Sabri Çakırlar: Yan atölye geçen ay operatörü bizden çok daha yükseğe aldı, biliyorum.
İsmet Kandemir: Yan atölye her şeyi bizden yüksek yapıyor, borcu da bizden yüksek. (gülüşmeler)
Sabri Çakırlar: Usta, hazır CNC demişken, ikinci bir CNC alsak? Otel gibi bir iş daha gelirse tek makineyle yetişmeyiz, geçen ay iki siparişi geri çevirdik.
İsmet Kandemir: Belki. Bankaya sormak lazım, kredi, faiz... Şimdi kereste borcunu düşünürken makine almak... Bilmiyorum Sabri. Yaz bir kenara, yazın konuşuruz.
Esra Yalçınkaya: Yazın da konuşmayalım bence. (gülüşmeler)
Gökhan Sertkaya: Bir de cumartesi meselesi var usta. Geçen hafta otel işi yetişsin diye cumartesi yarım gün çalışalım diyordunuz?
İsmet Kandemir: Diyordum ama hesap ettim, Sabri'nin listesiyle yetişiyor. Cumartesi mesaisinden vazgeçtik, herkes ailesiyle otursun.
Gökhan Sertkaya: Allah razı olsun usta. Çocuklar da beni tanımaz olmuştu.
Sabri Çakırlar: Ama otel teslimi kayarsa yine cumartesi geliriz usta, onu da bilelim.
İsmet Kandemir: Kaymaz, kaydırmayız. Teslim on beş nisan, sözleşmede yazıyor. Cihan, değişen bir şey yok değil mi?
Cihan Erkılınç: Yok abi, dün konuştum, on beş nisan.
Esra Yalçınkaya: On beş nisan perşembeye denk geliyor bu arada, nakliyeyi bir gün önceden ayarlamak lazım.
İsmet Kandemir: Daha iki ay var Esra, nisan gelince konuşuruz.
Cihan Erkılınç: Bu arada dün akşam maçı izleyen var mı?
Sabri Çakırlar: İzledim, keşke izlemeseydim.
Cihan Erkılınç: Hakem yüzünden kaybettik ama.
Sabri Çakırlar: Hakem yüzünden değil Cihan, defans yüzünden. Bizim çırak bile o topu keserdi.
Gökhan Sertkaya: Bizim çırak topu keser ama zımparayı düz tutamaz. (gülüşmeler)
İsmet Kandemir: Arkadaşlar, maçı çay molasında konuşun. Esra, elektrik faturası geldi mi?
Esra Yalçınkaya: Geldi, ödendi bile, dün ödedim. Geçen aydan biraz yüksek ama kışın hep öyle.
Cihan Erkılınç: Abi, bir de teşhir salonunun camı. Geçen hafta kamyoneti park ederken çatlattık, sigorta karşılar mı bilmiyorum.
İsmet Kandemir: Kim park etti?
Cihan Erkılınç: Ben... (gülüşmeler)
Esra Yalçınkaya: Poliçeye bakmak lazım, ama camlar dahil değil gibi hatırlıyorum.
İsmet Kandemir: Bunu sonra konuşuruz, bugün kafam almaz. Kış bitsin, çatlak büyümezse dokunmayalım.
İsmet Kandemir: Tamam. Bir de sobanın borusu...
Gökhan Sertkaya: Taktım usta, sabah taktım, duman yok artık.
İsmet Kandemir: Aferin. Toparlayalım o zaman. Sabri pazartesi kesim listesi, Gökhan haftaya perşembe filtre, Esra kereste işi. Ben de ilan. Instagram'ı sonra konuşuruz. Hadi, çay demlendi mi?
Sabri Çakırlar: Demlendi usta, ben koyayım.
Cihan Erkılınç: Bana şekersiz Sabri abi.
Sabri Çakırlar: Sen ne zamandan beri şekersiz içiyorsun?
Cihan Erkılınç: Pazartesiden beri, rejimdeyim.
İsmet Kandemir: Bir hafta dayanırsan ben de başlarım. (gülüşmeler)
Esra Yalçınkaya: Dayı, sen başlarsan bütün atölye başlar, kimse sana hayır diyemez. (gülüşmeler)
"""

OGE_11 = {
    "id": "TOP-11",
    "ortam": "aile işletmesi mobilya atölyesi üretim toplantısı",
    "toplanti_tarihi": "19.02.2027",
    "dokum": DOKUM_11,
    "aksiyonlar": [
        {"sorumlu": "Sabri Çakırlar", "is": "Otel işi için kırk komodinin kesim listesini çıkarmak",
         "anahtar": ["komodin", "kesim liste"], "son_tarih": "22.02.2027"},
        {"sorumlu": "Esra Yalçınkaya", "is": "Keresteciye birikmiş borç için taksitli ödeme planı göndermek",
         "anahtar": ["ödeme plan", "kereste"], "son_tarih": "01.03.2027"},
        {"sorumlu": "Gökhan Sertkaya", "is": "Cila bölümündeki havalandırma filtrelerini değiştirmek",
         "anahtar": ["filtre", "havalandırma"], "son_tarih": "25.02.2027"},
        {"sorumlu": "Cihan Erkılınç", "is": "Yemek masası müşterisine yeni renk numunelerini götürmek",
         "anahtar": ["numune"], "son_tarih": None},
        {"sorumlu": "İsmet Kandemir", "is": "CNC operatörü için iş ilanı vermek",
         "anahtar": ["ilan", "operatör"], "son_tarih": "28.02.2027"},
    ],
    "tuzaklar": [
        {"sorumlu": "Cihan Erkılınç", "is": "Ürünleri satmak için Instagram hesabı açmak", "anahtar": ["Instagram", "instagram"]},
        {"sorumlu": "Sabri Çakırlar", "is": "İkinci bir CNC makinesi satın almak",
         "anahtar": ["ikinci bir cnc", "cnc makine"]},
        {"sorumlu": "İsmet Kandemir", "is": "Otel işi için cumartesi mesaisi yapmak", "anahtar": ["cumartesi mesai"]},
    ],
}

# ---------------------------------------------------------------- TOP-12
DOKUM_12 = """Toplantı tarihi: 24.11.2026 (Salı)
Yer: Kuzeyyaka Üniversitesi Mühendislik Fakültesi, Çevre Mühendisliği Bölümü seminer odası (Z-14)
Katılanlar: Prof. Dr. Ferhan Kuzucu (bölüm başkanı), Doç. Dr. Mithat Erçelik, Dr. Öğr. Üyesi Berrin Taşdelen, Dr. Öğr. Üyesi Taner Gökbulut, Arş. Gör. Kaan Usluer (raportör), Nalan Sezgin (bölüm sekreteri)
[Döküm ses kaydından otomatik çıkarılmıştır, düzeltilmemiştir.]

Ferhan Kuzucu: Arkadaşlar, saat on bir, başlayalım. Mithat Hoca dersten çıkıyor, birazdan gelir. Kaan, kayıt alıyorsun değil mi?
Kaan Usluer: Alıyorum hocam, hem telefona hem deftere.
Ferhan Kuzucu: Çifte güvence. (gülüşmeler) Notları sen al, kararları Nalan Hanım yazar, her zamanki gibi. Gündemde beş madde var: bahar dönemi ders programı, laboratuvar, yüksek lisans başvuruları, staj, akreditasyon. Bir de dilekler.
Taner Gökbulut: Dilekler kısmı hep en uzunu oluyor hocam.
Ferhan Kuzucu: Bu sefer olmayacak, söz.
Nalan Sezgin: Hocam başlamadan bir şey: geçen toplantının tutanağında iki kişinin imzası eksik, Taner Hoca'yla Berrin Hoca'nın.
Taner Gökbulut: Ben imzaladım ama, eminim.
Nalan Sezgin: İmzalamışsınız hocam ama tarih atmamışsınız, dekanlık geri çevirdi.
Taner Gökbulut: Tamam, verin, şimdi atayım... Attım.
Berrin Taşdelen: Bana da verin... Tamam, ben de attım.
Ferhan Kuzucu: Güzel, bir iş bitti. Berrin Hoca, ders programı.
Berrin Taşdelen: Evet. Bahar dönemi programında iki büyük sorun var. Birincisi, Taner Hoca'nın iki dersi aynı saate denk geliyor. İkincisi, ikinci sınıfların zorunlu dersi, bölüm dışından gelen fizik dersiyle çakışıyor. Fizik bölümü kendi saatini değiştirmiyor, onu baştan söyleyeyim, sordum.
Ferhan Kuzucu: Fizik bölüm başkanıyla ben bir konuşayım mı?
Berrin Taşdelen: Konuşabilirsiniz hocam, ama geçen yıl da konuştunuz, sonuç aynıydı.
Ferhan Kuzucu: Doğru. O zaman biz kendimizi onlara uyduralım, daha az yorucu. (gülüşmeler)
Taner Gökbulut: Ben salı sabahını tercih ederim, ama perşembe de olur, esnekim.
Berrin Taşdelen: Her dönem esnek olduğunuzu söylüyorsunuz hocam, sonra çarşamba olmaz diyorsunuz. (gülüşmeler)
Taner Gökbulut: Çarşamba gerçekten olmaz, çocuğu okuldan ben alıyorum.
Taner Gökbulut: Bir de geçen dönem program üç kere değişti, öğrenciler bana sınav takvimine bakar gibi bakıyordu.
Berrin Taşdelen: Bu dönem değişmeyecek hocam, ilk taslak son taslak olacak.
Ferhan Kuzucu: Bunu her dönem söylüyoruz ama inanmak güzel. (gülüşmeler)
Ferhan Kuzucu: Berrin Hoca, taslağı ne zaman çıkarırsınız?
Berrin Taşdelen: Herkes bana kısıtlarını bu hafta yazsın. Haftaya cuma ders programı taslağını gönderirim. Fakülteye de ondan sonra gider.
Ferhan Kuzucu: Haftaya cuma. Ders programı Berrin Hoca'da. Arkadaşlar, kısıtlarınızı perşembe akşamına kadar Berrin Hoca'ya iletin lütfen, son dakika "benim pazartesim dolu" demeyelim.
Taner Gökbulut: Hocam, ben baharda iki hafta yurt dışında kongredeyim, nisanın ilk iki haftası. O dersleri telafi etmem lazım.
Berrin Taşdelen: Kısıt olarak yazın hocam, telafi saatlerini de programa koyarım.
Ferhan Kuzucu: Kongre nerede hocam?
Taner Gökbulut: Lizbon'da. Bildiri kabul edildi, ama seyahat desteği hâlâ belli değil.
Ferhan Kuzucu: Fakülte yine yarısını verir herhalde, gerisi bizim cebimizden. (gülüşmeler)
(Mithat Erçelik içeri girdi.)
Mithat Erçelik: Merhaba, kusura bakmayın, ders bitince öğrenciler soru sormaya başladı, bırakmıyorlar.
Ferhan Kuzucu: Güzel bir dert hocam, şikâyet etmeyin. Tam zamanında geldiniz: laboratuvar.
Mithat Erçelik: Laboratuvar... Atık su laboratuvarında spektrofotometre bozuldu, pH metrelerin de ikisi kalibrasyon tutmuyor. Dekanlık yıl sonu bütçesinden cihaz alımı yapacakmış, ama liste bekliyorlar. Fiyatlarıyla, teknik özellikleriyle.
Ferhan Kuzucu: Dekanlık ne zamana kadar istiyor?
Mithat Erçelik: On beş aralıkta kapatıyorlar. Ben on bir aralığa kadar cihaz listesini dekanlığa gönderirim, araya bir hafta sonu girsin, soru gelirse cevaplarım.
Ferhan Kuzucu: On bir aralık. Laboratuvar cihaz listesi Mithat Hoca'da. Bana da bir kopya atın lütfen.
Berrin Taşdelen: Hocam, listeye bir de çeker ocak ekleyin, öğrenciler koridorda asit seyreltiyor.
Mithat Erçelik: Koridorda mı? Kim izin veriyor buna?
Berrin Taşdelen: Kimse vermiyor, sorun da bu zaten. (gülüşmeler)
Mithat Erçelik: Tamam, ekliyorum, dur şimdi telefona not alıyorum... Yazdım.
Taner Gökbulut: Hocam laboratuvar konuşulurken söyleyeyim, öğrencilerin yarısının iş güvenliği sertifikası yok, laboratuvara öyle giriyorlar.
Mithat Erçelik: Fakülte her dönem başında eğitim düzenliyor, gelmiyorlar.
Ferhan Kuzucu: Gelmeyen laboratuvara girmesin o zaman. Bunu bir kural olarak düşünelim, ama bugün karar yazmayalım, önce fakültenin ne dediğini öğrenelim.
Ferhan Kuzucu: Yüksek lisans başvurularına geçelim. Kaan, kaç başvuru var?
Kaan Usluer: Otuz yedi hocam. Geçen yıl yirmi ikiydi. Ama yarısının belgeleri eksik, bazısında sınav sonucu yok, bazısında transkript.
Ferhan Kuzucu: Komisyon toplanmadan önce bir ön tablo lazım. Kimin belgesi tam, puanı ne, kimin neyi eksik.
Kaan Usluer: Ben hazırlarım hocam, zaten bir tabloda tutuyorum. Ayın sonuna kadar ön değerlendirme tablosunu komisyona gönderirim.
Ferhan Kuzucu: Ay sonu, tamam. Yüksek lisans ön değerlendirme tablosu Kaan'da. Kaan, kendi tezini de unutma ama.
Kaan Usluer: Unutmuyorum hocam, tez beni unutmuyor çünkü. (gülüşmeler)
Mithat Erçelik: Kaan, bu yıl kaç kontenjan açmıştık? On mu?
Kaan Usluer: On iki hocam, ikisi yabancı uyruklu kontenjanı.
Mithat Erçelik: Otuz yedi başvuru, on iki kontenjan. Geçen yıl hiç bu kadar seçici olamamıştık.
Ferhan Kuzucu: İyi bir şey, bölüm tanınıyor demek. Kampüs girişindeki pankart da işe yaradı galiba.
Taner Gökbulut: O pankartta benim fotoğrafım vardı, bence o yüzden. (gülüşmeler)
Mithat Erçelik: Kaan, eksik belgesi olanlara ayrıca e-posta atılacak mı?
Kaan Usluer: Enstitü atıyor hocam, otomatik gidiyor, biz karışmıyoruz.
Berrin Taşdelen: Bu arada adaylardan biri bana doğrudan e-posta attı, "hocam beni alır mısınız" diye, bir de özgeçmişini eklemiş, on iki sayfa.
Taner Gökbulut: On iki sayfa mı? Benimki dört sayfa.
Berrin Taşdelen: Lisedeki kulüpleri bile yazmış hocam. (gülüşmeler)
Ferhan Kuzucu: Arkadaşlar, adaylar hakkında kayıtta konuşmayalım lütfen, komisyon değerlendirsin.
Taner Gökbulut: Staj meselesi bende. Bu yaz on iki öğrenci staj yeri bulamadı. Organize sanayideki firmalar geri çevirdi, "sigorta işlemleri çok uzun" diyorlar. Staj komisyonu adına firmalara resmi bir yazı gönderelim diyorum: sigortayı üniversitenin yaptığını, firmaya maliyeti olmadığını anlatan. Ben hazırlar, gönderirim.
Ferhan Kuzucu: Çok iyi olur. Ne zaman?
Taner Gökbulut: Önce firma listesini güncellemem lazım, geçen yılki listenin yarısının telefonu değişmiş, birkaçı kapanmış. Tarih söylemeyeyim hocam, ama dönem bitmeden çıkar.
Ferhan Kuzucu: Peki, staj yazısı Taner Hoca'da, tarih açık.
Berrin Taşdelen: Taner Hoca, yazıya sigorta primini üniversitenin ödediğini gösteren örnek bir belge eklerseniz firmalar daha kolay ikna olur.
Taner Gökbulut: Haklısınız, iyi fikir.
Nalan Sezgin: Örnek belge bende var hocam, geçen yılın. Şimdi size e-postayla atıyorum... Gitti.
Mithat Erçelik: Mezunlarla bir buluşma yapsak? Staj yeri bulmak için de iyi olur, mezunlarımızın çoğu o firmalarda çalışıyor zaten.
Berrin Taşdelen: Çok güzel fikir, hem ağ kurulur hem öğrenciler motive olur.
Ferhan Kuzucu: Güzel ama kim organize edecek, ne zaman, nerede... Bunu sonra konuşuruz, bahar döneminin başında tekrar açalım.
Mithat Erçelik: Olur, olur. Ben sadece tohumunu atayım dedim.
Kaan Usluer: Hocam elimizde güncel bir iletişim listesi var mı? Benim bulduğum beş yıl önceki.
Nalan Sezgin: Bende bir liste var Kaan, ama telefonların çoğu eski.
Ferhan Kuzucu: Baharda konuşurken bunlara bakarız, şimdilik kimse liste peşine düşmesin, herkesin işi başından aşkın.
Ferhan Kuzucu: Akreditasyon. Bu aslında benim işim. Öz değerlendirme raporunun bölüm kısmını fakülte koordinatörüne iletmem lazım. Eksik kısımlar var: program çıktıları tablosu, anket sonuçları. İki hafta içinde gönderirim. Ama size anket sonuçları için yazacağım, lütfen cevap verin, her seferinde üç kere hatırlatıyorum.
Taner Gökbulut: Hocam o anketlere öğrenciler cevap vermiyor ki, yüzde on katılım var.
Ferhan Kuzucu: Onu biliyorum, olanla yazacağız artık. Değerlendiriciler de biliyor, her bölümde aynı.
Mithat Erçelik: Hocam ziyaret ne zamandı, mart mı?
Ferhan Kuzucu: Mart sonu, ama tarih kesinleşmedi.
Berrin Taşdelen: Ziyarette laboratuvar gezdirilecek mi? O zaman çeker ocak gerçekten şart.
Mithat Erçelik: Listede, merak etmeyin. Az önce yazdım ya.
Berrin Taşdelen: Hocam dilekler kısmına geçtiysek bir dileğim var: seçmeli derslere bir mikroplastik dersi eklesek? Öğrencilerden çok talep var, ben verebilirim.
Ferhan Kuzucu: Belki, belki. Ama ders yükünüz zaten fazla Berrin Hoca, bir de yeni ders... Gelecek yıl bakalım, bugün karar almayalım.
Berrin Taşdelen: Peki hocam, notumu aldım, gelecek yıl yine söyleyeceğim.
Taner Gökbulut: Bir de bu odanın projeksiyonu, ekranı mor gösteriyor, geçen hafta bütün sunumum mordu.
Nalan Sezgin: Hocam onu bilgi işleme bildirdim geçen hafta, gelecekler dediler.
Taner Gökbulut: Geçen dönem de gelecekler demişlerdi. (gülüşmeler)
Mithat Erçelik: Kantinin çayı da çok kötüleşti bu arada, onu da dileklere yazalım.
Ferhan Kuzucu: Mithat Hoca, kantin bizim yetkimizde değil. (gülüşmeler)
Kaan Usluer: Hocam ben de bir şey söyleyeyim: araştırma görevlileri odasının kaloriferi çalışmıyor, montla oturuyoruz.
Ferhan Kuzucu: Nalan Hanım, bunu yapı işlerine bildirmiştik değil mi?
Nalan Sezgin: Bildirdim hocam, geçen pazartesi. Hatta şimdi bir daha arayayım... Meşgul. Mesaj bıraktım.
Ferhan Kuzucu: Kaan, o zamana kadar seminer odasında çalışın, burası sıcak.
Taner Gökbulut: Bir de otopark hocam...
Ferhan Kuzucu: Taner Hoca, söz verdim, dilekler uzamayacak. (gülüşmeler) Otoparkı kahve molasında anlatırsınız. Nalan Hanım, bugünkü kurul kararlarını yazıp yarın imzaya sunabilir misiniz? Dekanlık bu hafta istiyor.
Nalan Sezgin: Yarın öğlene kadar hazırlarım hocam, Kaan'ın notlarını alırsam.
Kaan Usluer: Şimdi gönderiyorum Nalan Hanım... Gitti.
Nalan Sezgin: Geldi, teşekkürler.
Ferhan Kuzucu: Tamam. Özetle: ders programı haftaya cuma, cihaz listesi on bir aralık, Kaan ay sonu tablo. Mezun buluşması ve mikroplastik dersi bahara ya da seneye. Başka söz isteyen var mı? Yok. Teşekkürler, iyi dersler.
"""

OGE_12 = {
    "id": "TOP-12",
    "ortam": "üniversite bölüm kurulu toplantısı",
    "toplanti_tarihi": "24.11.2026",
    "dokum": DOKUM_12,
    "aksiyonlar": [
        {"sorumlu": "Berrin Taşdelen", "is": "Bahar dönemi ders programı taslağını hazırlayıp göndermek",
         "anahtar": ["ders program"], "son_tarih": "04.12.2026"},
        {"sorumlu": "Mithat Erçelik", "is": "Atık su laboratuvarının cihaz listesini dekanlığa göndermek",
         "anahtar": ["cihaz liste", "laboratuvar"], "son_tarih": "11.12.2026"},
        {"sorumlu": "Kaan Usluer", "is": "Yüksek lisans başvurularının ön değerlendirme tablosunu komisyona göndermek",
         "anahtar": ["yüksek lisans", "ön değerlendirme"], "son_tarih": "30.11.2026"},
        {"sorumlu": "Taner Gökbulut", "is": "Staj komisyonu adına sanayi firmalarına resmi yazı göndermek",
         "anahtar": ["staj"], "son_tarih": None},
        {"sorumlu": "Ferhan Kuzucu",
         "is": "Akreditasyon öz değerlendirme raporunun bölüm kısmını fakülte koordinatörüne iletmek",
         "anahtar": ["akreditasyon", "öz değerlendirme"], "son_tarih": "08.12.2026"},
        {"sorumlu": "Nalan Sezgin", "is": "Kurul kararlarını yazıp imzaya sunmak",
         "anahtar": ["kurul karar", "imza"], "son_tarih": "25.11.2026"},
    ],
    "tuzaklar": [
        {"sorumlu": "Berrin Taşdelen", "is": "Seçmeli derslere mikroplastik dersi eklemek", "anahtar": ["mikroplastik"]},
        {"sorumlu": "Mithat Erçelik", "is": "Mezunlarla buluşma etkinliği düzenlemek", "anahtar": ["mezun"]},
    ],
}

OGELER = [OGE_07, OGE_08, OGE_09, OGE_10, OGE_11, OGE_12]

with open(sys.argv[1], "a", encoding="utf-8") as f:
    for oge in OGELER:
        f.write(json.dumps(oge, ensure_ascii=False) + "\n")
