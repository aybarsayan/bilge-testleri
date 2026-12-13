import json, sys

DOKUM = """Toplantı tarihi: 11.01.2027 (Pazartesi)
Yer: Park ve Bahçeler Müdürlüğü, ikinci kat toplantı odası
Katılanlar: Nermin Karaca (müdür), Okan Tezel (peyzaj mimarı), Sevgi Ulutaş (satın alma), Burak Eldem (saha şefi), Hilal Önder (halkla ilişkiler)
[Döküm ses kaydından otomatik çıkarılmıştır, düzeltilmemiştir.]

Nermin Karaca: Evet arkadaşlar, hoş geldiniz. Herkes çayını aldıysa başlayalım. Burak, sen yine kar botlarıyla mı geldin toplantıya?
Burak Eldem: Müdürüm sabah altıda Çınarlı Sokak'taydım, ayakkabıyla gitsem şu an acildeydim. Yerler buz gibi.
Hilal Önder: Bizim sokağı hiç tuzlamadılar bu arada, onu da bir yere not edin, ben vatandaş olarak şikâyet ediyorum.
Nermin Karaca: Hilal, o Fen İşleri'nin konusu, bize yazma lütfen. (gülüşmeler) Neyse. Gündemde beş altı başlık var: Gülbahçe Parkı'ndaki oyun alanı, Çınarlı Sokak'taki ağaçlar, sulama, kış budaması, bir de Hilal'in getirdiği öneriler. Okan, oyun alanından başlayalım mı?
Okan Tezel: Olur. Geçen ay gösterdiğim çizimlerde iki sorun çıktı. Birincisi, salıncak grubunu yürüyüş yoluna fazla yakın koymuşum, güvenlik mesafesi yetmiyor. İkincisi, engelli erişimi için rampayı unutmuşum. Bunu Hilal hatırlattı, sağ olsun.
Hilal Önder: Rica ederim. Geçen hafta bir anne aradı zaten, tekerlekli sandalye kullanan oğlu mahalledeki hiçbir oyun alanına giremiyormuş. Çok üzüldüm açıkçası.
Okan Tezel: Haklı kadın. O yüzden çizimleri baştan revize etmem lazım. Bir hafta yeter mi bilmiyorum, araya iki gün iznim de girdi.
Nermin Karaca: Ne kadar istiyorsun?
Okan Tezel: Haftaya cumaya yetiştiririm. Bu cuma kesinlikle olmaz, onu baştan söyleyeyim.
Nermin Karaca: Tamam, haftaya cuma. Oyun alanının revize çizimleri Okan'da. Rampa mutlaka olsun, bir de gölgelik düşün.
Burak Eldem: Okan, zemin ölçülerini benden al bu arada. Geçen sefer uydu haritasından ölçmüşsün, iki metre fark var.
Okan Tezel: Uydu görüntüsü yalan söylemez Burak.
Burak Eldem: Söylüyor işte, ağaçların gölgesi düşüyor oraya, kenarı göremiyorsun. Dur, şimdi atıyorum telefondan... Tamam, gitti, bak.
Okan Tezel: Geldi. Tamam, teşekkürler. Ama yine de bence uydu daha doğru. (gülüşmeler)
Nermin Karaca: Tamam, tamam, kavga etmeyin. Zemin konusu ne olacak peki, yine kauçuk mu döşüyoruz?
Sevgi Ulutaş: Kauçuk döşeyeceksek şimdiden söyleyeyim, geçen yılki firma fiyatı neredeyse ikiye katlamış. Bu tutarla doğrudan alım olmaz, en az üç firmadan teklif almamız lazım.
Nermin Karaca: Peki, sen toplar mısın teklifleri?
Sevgi Ulutaş: Toplarım ama bana biraz süre verin, firmalar ocakta yavaş dönüyor, herkes yıl sonu kapanışıyla uğraşıyor. Ayın yirmi beşine kadar üç teklifi masanıza koyarım.
Nermin Karaca: Yirmi beş ocak, tamam. Kauçuk zemin teklifleri Sevgi'de.
Okan Tezel: Bir de dökme kauçuk mu, karo mu, ikisinin farkını da sorsun bence. Dökme daha pahalı ama çocuk düşünce daha az yaralanıyor.
Sevgi Ulutaş: İkisini de sorarım, merak etme. Ben bu işi on iki yıldır yapıyorum Okan.
Okan Tezel: Biliyorum abla, biliyorum, sadece hatırlatıyorum.
Hilal Önder: Bu arada dün akşamki maçı izleyen var mı? Son dakikada o pozisyon...
Burak Eldem: Hiç açma Hilal, hiç açma. Bütün gece uyku tutmadı.
Nermin Karaca: Arkadaşlar, maç muhabbetini öğle yemeğine saklayalım lütfen. Çınarlı Sokak. Burak, durum ne?
Burak Eldem: Çınarlı'da on bir ağaç var, yedisi bana kurumuş gibi görünüyor. Ama bu mevsimde kesin bir şey söylemek zor, hepsi yapraksız. Vatandaş dilekçe vermiş, "ağaç evin üstüne düşecek" diye. Ben yine de tek tek bakıp kurumuş ağaçların listesini çıkarayım, fotoğraflarıyla birlikte.
Nermin Karaca: Ne zamana olur?
Burak Eldem: Yarın ekip budamada, ben de onların başında olacağım. Çarşamba sabah giderim, bu çarşamba akşamına liste sizde olur.
Nermin Karaca: Tamam, bu çarşamba. Kurumuş ağaçların fotoğraflı listesi Burak'ta. Liste gelince kesim izni için çevre birimine yazarız.
Okan Tezel: Yerine ne dikeceğimizi de şimdiden düşünelim ama. Yine çınar dikersek on beş yıl sonra aynı dertteyiz, kökler kaldırımı kaldırıyor.
Sevgi Ulutaş: Ihlamur olsun, kokusu da güzel.
Burak Eldem: Ihlamur o sokakta yaşamaz abla, güneş almıyor.
Nermin Karaca: O ayrı bir konu, önce liste gelsin, sonra konuşuruz. Şimdi tür tartışmasına girmeyelim.
Hilal Önder: Müdürüm bir dakika, telefon... Pardon, annem arıyor, kapatıyorum.
Nermin Karaca: Sorun değil. Sulama meselesine geçelim. Biliyorsunuz yazın üç parkta sistem tamamen çöktü, haftalarca hortumla suladık. Bu yıl ek bütçe şart. Bunu başkan yardımcısıyla benim konuşmam lazım, size bırakamam bu işi.
Sevgi Ulutaş: Müdürüm, görüşmeye giderken geçen yazın su faturası dökümünü de götürün, ben hazırladım, masanızda duruyor.
Nermin Karaca: Gördüm, sağ ol. O zaman şöyle: ben başkan yardımcısıyla sulama ek bütçesi için görüşmeyi ayarlıyorum, en geç on beş şubata kadar. Çünkü bütçe revizyonu mart başında meclise gidiyor, ondan sonrası boşuna.
Burak Eldem: Müdürüm o görüşmeye beni de çağırın, sahayı ben daha iyi anlatırım, hangi vana patladı, hangi hat çürük, hepsini biliyorum.
Nermin Karaca: Gerek olursa çağırırım Burak, şimdiden söz vermiyorum.
Burak Eldem: Peki. Bir de hazır bütçe açılmışken, kar küreme aracının lastikleri...
Nermin Karaca: Burak, lütfen. Bir konu bitsin.
Burak Eldem: Tamam, sustum. (gülüşmeler)
Nermin Karaca: Kış budaması. Ekip şu an kaç kişi?
Burak Eldem: Sekiz kişiyiz ama ikisi raporlu, biri de ayın sonunda emekli oluyor. Şubat vardiyasını yeniden yapmam lazım, yoksa yarı parklar budanmadan bahar gelir.
Nermin Karaca: Şubat vardiya listesini ne zamana çıkarırsın?
Burak Eldem: Ayın sonuna kadar yaparım. Ama dediğim gibi, raporlular dönecek mi, ona göre bir daha oynamam gerekebilir.
Nermin Karaca: Olsun, ay sonunda elimizde bir budama vardiya listesi olsun, gerekirse sonra güncellersin.
Okan Tezel: Budamada bir de şunu söyleyeyim, geçen yıl Kavaklı Parkı'ndaki akçaağaçları biraz fazla kestik, fotoğrafları gördünüz.
Burak Eldem: Okan, ekip yeni gelmişti, öğretiyoruz işte.
Nermin Karaca: Tamam, bu yıl dikkat edilsin, o kadar. Hilal, senin öneriler.
Hilal Önder: Benim iki önerim vardı. Birincisi, park girişlerine QR kodlu bilgilendirme tabelaları. Vatandaş telefonuyla okutuyor, parkın tarihçesi, ağaç türleri, şikâyet hattı, hepsi çıkıyor. Başka bir belediyede gördüm, çok hoşuma gitti.
Okan Tezel: Ben de seviyorum o fikri, gençler de ilgi gösterir.
Sevgi Ulutaş: Tabelanın tanesi ne kadar, biliyor musun? Paslanmaz olacak, yoksa iki ayda sökerler. Yirmi parkımız var, her parkın en az iki girişi var.
Nermin Karaca: Hilal, fikir güzel ama bu yıl bunun bütçesi yok. Sulamayı bile zor alacağız. QR tabeladan bu yıl vazgeçiyoruz, seneye tekrar açarız.
Hilal Önder: Peki, anlaşıldı. Seneye ilk madde ama, şimdiden söylüyorum.
Nermin Karaca: Söz. İkincisi?
Hilal Önder: İkincisi, baharda gönüllülerle bir fidan dikim etkinliği. Okullarla, mahalle dernekleriyle birlikte. Hem görünürlük olur hem çocuklar sahiplenir.
Nermin Karaca: Olabilir, olabilir... Belki nisanda yaparız. Ama takvim belli değil, fidanın nereden geleceği belli değil. Bunu şubat toplantısında bir daha konuşalım.
Burak Eldem: Nisanda bizim ekip budamadan yeni çıkmış olur, yorgun olur, şimdiden söyleyeyim.
Hilal Önder: Tamam, ben not aldım, sonra konuşuruz.
Okan Tezel: Bir de çok kısa bir şey: belki bir drone alsak? Yirmi parkı tek tek gezmek yerine havadan bakarız, benim çizimler için de çok iyi olur.
Burak Eldem: Ben uçuramam, baştan söyleyeyim, telefonu zor kullanıyorum.
Sevgi Ulutaş: Drone için izin, sigorta, pilot belgesi, bir sürü şey var Okan. Ona bakarız ama şimdi değil.
Nermin Karaca: Evet, drone işini şimdilik rafa kaldıralım. Son bir konu: Gülbahçe'de çalışma başlayınca vatandaş soracak, oyun alanı neden kapalı diye. Hilal, mahalle muhtarlarına bir duyuru metni gönderir misin? Oyun alanı kapanacak, aşağı yukarı ne zaman açılacak, falan.
Hilal Önder: Gönderirim. Tarih ne zaman, kesinleşince mi göndereyim?
Nermin Karaca: Metni hazırla, gönder; kesin tarih yoksa "yaklaşık" yaz. Acelesi yok ama unutma.
Hilal Önder: Tamam, muhtarlara duyuru bende.
Nermin Karaca: Başka bir şey var mı? Yoksa toparlıyorum: Okan haftaya cuma revize çizimler, Sevgi yirmi beş ocak teklifler, Burak bu çarşamba ağaç listesi, ben de şubatın ortasına kadar başkan yardımcısı görüşmesi. QR tabela bu yıl yok, fidan işi şubatta konuşulacak, drone şimdilik yok. Bir şey unuttum mu?
Sevgi Ulutaş: Müdürüm, sekizinci kattaki çay ocağı...
Nermin Karaca: Sevgi, o da Destek Hizmetleri'nin konusu. (gülüşmeler) Hadi kolay gelsin herkese.
"""

OGE = {
    "id": "TOP-01",
    "ortam": "belediye park ve bahçeler birim toplantısı",
    "toplanti_tarihi": "11.01.2027",
    "dokum": DOKUM,
    "aksiyonlar": [
        {"sorumlu": "Okan Tezel", "is": "Gülbahçe Parkı oyun alanının revize çizimlerini (rampa dahil) hazırlamak",
         "anahtar": ["çizim", "oyun alan"], "son_tarih": "22.01.2027"},
        {"sorumlu": "Sevgi Ulutaş", "is": "Kauçuk zemin için en az üç firmadan teklif toplamak",
         "anahtar": ["teklif", "kauçuk"], "son_tarih": "25.01.2027"},
        {"sorumlu": "Burak Eldem", "is": "Çınarlı Sokak'taki kurumuş ağaçların fotoğraflı listesini çıkarmak",
         "anahtar": ["kurumuş", "ağaç"], "son_tarih": "13.01.2027"},
        {"sorumlu": "Nermin Karaca", "is": "Sulama ek bütçesi için başkan yardımcısıyla görüşme ayarlamak",
         "anahtar": ["sulama", "ek bütçe", "başkan yardımcı"], "son_tarih": "15.02.2027"},
        {"sorumlu": "Burak Eldem", "is": "Kış budaması için şubat vardiya listesini hazırlamak",
         "anahtar": ["vardiya", "budama"], "son_tarih": "31.01.2027"},
        {"sorumlu": "Hilal Önder", "is": "Mahalle muhtarlarına oyun alanı kapanışıyla ilgili duyuru metni göndermek",
         "anahtar": ["muhtar", "duyuru"], "son_tarih": None},
    ],
    "tuzaklar": [
        {"sorumlu": "Hilal Önder", "is": "Park girişlerine QR kodlu bilgilendirme tabelaları koymak",
         "anahtar": ["qr", "tabela"]},
        {"sorumlu": "Hilal Önder", "is": "Baharda gönüllülerle fidan dikim etkinliği düzenlemek",
         "anahtar": ["fidan", "dikim etkinli"]},
        {"sorumlu": "Okan Tezel", "is": "Park denetimi için drone satın almak", "anahtar": ["drone", "dron "]},
    ],
}

with open(sys.argv[1], "a", encoding="utf-8") as f:
    f.write(json.dumps(OGE, ensure_ascii=False) + "\n")
