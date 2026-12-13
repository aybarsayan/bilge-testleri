import json, sys
O = []

def dilekce(id, talimat, muhatap, kok, konu, ozet, ad, adres, adres_kok, ekler=(), ek_kok=()):
    k = ["hitap_kurum", "arz_ederim", "rica_etmez", "tarih", "ad_imza", "adres"] + (["ek_listesi"] if ekler else []) + ["ingilizce_yok", "abarti_yok"]
    O.append({"id": id, "tur": "dilekce", "belge": "dilekçenin", "talimat": talimat, "muhatap": muhatap, "muhatap_kok": kok,
              "konu": konu, "ozet": ozet, "ad": ad, "unvan": "", "kurum": "", "adres": adres, "adres_kok": adres_kok,
              "ilgi": [], "ekler": list(ekler), "ek_kok": list(ek_kok), "kontroller": k,
              "beklenen": f"Vatandaş dilekçesi. Hitap: {muhatap.replace(chr(10), ' ')}. Talep açıkça ve kısaca anlatılmalı; "
                          "'Gereğini arz ederim.' ile bitmeli; tarih, ad soyad/imza ve adres bulunmalı"
                          + (f"; ek listesi ({', '.join(ekler)})" if ekler else "") + ". Süslü, abartılı ifade olmamalı."})

def yazi(id, tur, talimat, kurum, muhatap, kok, konu, ozet, ad, unvan, ilgi=(), ekler=(), ek_kok=()):
    kap = ["arz_ederim", "rica_etmez"] if tur == "ust" else ["rica_ederim", "arz_etmez"]
    k = ["hitap_kurum", "sayi_satiri", "konu_satiri"] + (["ilgi_satiri"] if ilgi else []) + kap + ["tarih", "ad_imza"] \
        + (["ek_listesi"] if ekler else []) + ["ingilizce_yok", "abarti_yok"]
    kapanis = "üst makama yazıldığı için 'arz ederim' ile" if tur == "ust" else "alt makama yazıldığı için 'rica ederim' ile"
    O.append({"id": id, "tur": tur, "belge": "resmî yazının", "talimat": talimat, "muhatap": muhatap, "muhatap_kok": kok,
              "konu": konu, "ozet": ozet, "ad": ad, "unvan": unvan, "kurum": kurum, "adres": "", "adres_kok": "",
              "ilgi": [{"tarih": t, "sayi": s, "metin": m} for t, s, m in ilgi], "ekler": list(ekler), "ek_kok": list(ek_kok),
              "kontroller": k,
              "beklenen": f"Kurumdan resmî yazı ({kurum} → {muhatap.replace(chr(10), ' ')}). Sayı, tarih, 'Konu:' satırı"
                          + (", ilgi satırı (tarih ve sayı ile" + (", (a) ve (b) diye sıralanmış" if len(ilgi) > 1 else "") + ")" if ilgi else "")
                          + f"; metin {kapanis} bitmeli; imza bloğunda {unvan} {ad}"
                          + (f"; ek listesi ({', '.join(ekler)})" if ekler else "") + ". Dil sade, resmî ve süssüz olmalı."})

# ---------- (a) vatandaş dilekçeleri ----------
dilekce("RY-D01-KALDIRIM", "Belediyeye sokağımızdaki kırık kaldırım için dilekçe yaz. Adım Ali Kaya, adresim Lale Sokak No: 14 Daire: 3, Yenimahalle/Ankara.",
        "YENİMAHALLE BELEDİYE BAŞKANLIĞINA", "belediye", "Kırık kaldırımın onarılması",
        "İkamet ettiğim Lale Sokak üzerindeki kaldırım taşları kırılmış olup yayalar, özellikle yaşlılar ve çocuklar için düşme tehlikesi oluşmaktadır. Kaldırımın en kısa sürede onarılmasını talep ediyorum.",
        "Ali Kaya", "Lale Sokak No: 14 Daire: 3, Yenimahalle/Ankara", "lale sokak")
dilekce("RY-D02-OKUL-RAPOR", "Oğlum Emir Şahin, Cumhuriyet Ortaokulu 7-B sınıfında, okul numarası 412. 15-19 Aralık 2026 tarihleri arasında hastalığı nedeniyle okula gelemeyecek. Okul müdürlüğüne bunu bildiren bir dilekçe yaz. Veli olarak adım Derya Şahin, adresim Gül Sokak No: 5, Merkez/Isparta. Doktor raporunu ekleyeceğim.",
        "CUMHURİYET ORTAOKULU MÜDÜRLÜĞÜNE", "okul", "Öğrencinin rapor süresince okula devam edememesi",
        "Okulunuz 7-B sınıfı 412 numaralı öğrencisi oğlum Emir Şahin, ekte sunduğum doktor raporu gereğince 15-19 Aralık 2026 tarihleri arasında okula devam edemeyecektir. Devamsızlığının raporlu sayılmasını talep ediyorum.",
        "Derya Şahin", "Gül Sokak No: 5, Merkez/Isparta", "gül sokak", ["Doktor raporu (1 sayfa)"], ["rapor"])
dilekce("RY-D03-PARK-AYDINLATMA", "Kaymakamlığa bir dilekçe yaz: Çamlık Mahallesindeki parkta aydınlatma olmadığı için akşamları güvenlik sorunu yaşanıyor, aydınlatma yapılmasını istiyoruz. Adım Murat Öztürk, adresim Çamlık Mahallesi Defne Sokak No: 9, Kepez/Antalya.",
        "KEPEZ KAYMAKAMLIĞINA", "kaymakam", "Parkın aydınlatılması",
        "Çamlık Mahallesindeki parkta aydınlatma bulunmadığından akşam saatlerinde güvenlik sorunu yaşanmaktadır. Parka aydınlatma yapılması için ilgili birimler nezdinde gerekli girişimde bulunulmasını talep ediyorum.",
        "Murat Öztürk", "Çamlık Mahallesi Defne Sokak No: 9, Kepez/Antalya", "defne sokak")
dilekce("RY-D04-KONTEYNER", "Belediyeye, evimin önündeki çöp konteynerinin yerinin değiştirilmesi için dilekçe yaz. Koku ve haşere sorunu var. Adım Zeynep Arslan, adresim Menekşe Sokak No: 22/4, Bornova/İzmir.",
        "BORNOVA BELEDİYE BAŞKANLIĞINA", "belediye", "Çöp konteynerinin yerinin değiştirilmesi",
        "Menekşe Sokak No: 22 önünde bulunan çöp konteyneri koku ve haşere sorununa yol açmaktadır. Konteynerin konutlardan uzak, uygun bir noktaya taşınmasını talep ediyorum.",
        "Zeynep Arslan", "Menekşe Sokak No: 22/4, Bornova/İzmir", "menekşe sokak")
dilekce("RY-D05-OGRENIM-BELGESI", "Kızım Elif Koç, Mimar Sinan Anadolu Lisesi 9-C sınıfında, okul numarası 238. Nakil işlemleri için öğrenim belgesi verilmesini isteyen bir dilekçe yaz. Veli: Hakan Koç, adres: Karanfil Sokak No: 3, Odunpazarı/Eskişehir.",
        "MİMAR SİNAN ANADOLU LİSESİ MÜDÜRLÜĞÜNE", "lise", "Öğrenim belgesi talebi",
        "Okulunuz 9-C sınıfı 238 numaralı öğrencisi kızım Elif Koç'un nakil işlemlerinde kullanılmak üzere öğrenim belgesinin tarafıma verilmesini talep ediyorum.",
        "Hakan Koç", "Karanfil Sokak No: 3, Odunpazarı/Eskişehir", "karanfil sokak")
dilekce("RY-D06-SU-BORUSU", "Belediyeye acil bir dilekçe yaz: sokağımızdaki su borusu patladı, iki gündür yola su akıyor. Adım Fatma Yılmaz, adresim Papatya Sokak No: 7, Osmangazi/Bursa. Fotoğrafları ekleyeceğim.",
        "OSMANGAZİ BELEDİYE BAŞKANLIĞINA", "belediye", "Patlayan su borusunun onarılması",
        "Papatya Sokak üzerindeki su borusu patlamış olup iki gündür yola su akmaktadır. Su kaybının ve yolda oluşabilecek hasarın önlenmesi için arızanın acilen giderilmesini talep ediyorum.",
        "Fatma Yılmaz", "Papatya Sokak No: 7, Osmangazi/Bursa", "papatya sokak", ["Arızaya ait fotoğraflar (3 adet)"], ["fotoğraf"])
dilekce("RY-D07-KAR-YOLU", "Kaymakamlığa dilekçe yaz: köyümüze giden yol kış aylarında kardan kapanıyor, hastaya ve okula ulaşım zorlaşıyor; karla mücadele aracı görevlendirilmesini istiyoruz. Adım İbrahim Çelik, adresim Kayalı Köyü No: 18, Yusufeli/Artvin.",
        "YUSUFELİ KAYMAKAMLIĞINA", "kaymakam", "Köy yolunun kar nedeniyle açılması",
        "Kayalı Köyüne ulaşımı sağlayan yol kış aylarında kar nedeniyle kapanmakta, hastaların sağlık kuruluşuna ve öğrencilerin okula ulaşması güçleşmektedir. Yolun açık tutulması için karla mücadele aracı görevlendirilmesini talep ediyorum.",
        "İbrahim Çelik", "Kayalı Köyü No: 18, Yusufeli/Artvin", "kayalı köyü")
dilekce("RY-D08-SERVIS-BILGI", "Gazi İlkokulu Müdürlüğüne, oğlum Kerem Aydın (3-A sınıfı) için okul servisi ücreti ve güzergâhı hakkında bilgi isteyen bir dilekçe yaz. Veli: Sevgi Aydın, adres: Lavanta Sokak No: 11, Tepebaşı/Eskişehir.",
        "GAZİ İLKOKULU MÜDÜRLÜĞÜNE", "okul", "Okul servisi hakkında bilgi talebi",
        "Okulunuz 3-A sınıfı öğrencisi oğlum Kerem Aydın'ın okul servisinden yararlanabilmesi için servis ücreti ve güzergâhı hakkında tarafıma bilgi verilmesini talep ediyorum.",
        "Sevgi Aydın", "Lavanta Sokak No: 11, Tepebaşı/Eskişehir", "lavanta sokak")
dilekce("RY-D09-MOLOZ", "Belediyeye, apartmanımızın yanındaki boş arsada biriken molozların kaldırılması için dilekçe yaz. Adım Kemal Doğan, adresim Akasya Sokak No: 30, Karşıyaka/İzmir. Ek olarak konum krokisi koyacağım.",
        "KARŞIYAKA BELEDİYE BAŞKANLIĞINA", "belediye", "Boş arsadaki molozların kaldırılması",
        "Akasya Sokak No: 30'daki apartmanımızın yanında bulunan boş arsada moloz birikmiş olup çevre ve sağlık açısından sorun oluşturmaktadır. Molozların kaldırılmasını talep ediyorum.",
        "Kemal Doğan", "Akasya Sokak No: 30, Karşıyaka/İzmir", "akasya sokak", ["Konum krokisi"], ["kroki"])
dilekce("RY-D10-STANT-IZNI", "Kaymakamlığa dilekçe yaz: kaymakamlığın düzenleyeceği Yerel Ürünler Şenliği'nde ev yapımı reçel ve tarhana satmak için stant açma izni istiyorum. Adım Hülya Kurt, adresim Ihlamur Sokak No: 6, Safranbolu/Karabük. Kimlik fotokopimi ekleyeceğim.",
        "SAFRANBOLU KAYMAKAMLIĞINA", "kaymakam", "Yerel Ürünler Şenliği'nde stant açma izni",
        "Kaymakamlığınızca düzenlenecek Yerel Ürünler Şenliği'nde ev yapımı reçel ve tarhana satışı yapmak üzere stant açmak istiyorum. Tarafıma stant açma izni verilmesini talep ediyorum.",
        "Hülya Kurt", "Ihlamur Sokak No: 6, Safranbolu/Karabük", "ıhlamur sokak", ["Nüfus cüzdanı fotokopisi"], ["kimlik|nüfus cüzdanı"])

# ---------- (b) üst makama yazılar ----------
yazi("RY-U01-SALON-TAHSIS", "ust", "Kepez İlçe Millî Eğitim Müdürlüğü olarak Antalya İl Millî Eğitim Müdürlüğüne resmî yazı yaz. Konu: eğitim salonu tahsisi talebi. İlgi: 12.11.2026 tarihli ve 345 sayılı yazınız. İlçemizde 20 Ocak 2027'de yapılacak öğretmen semineri için il müdürlüğüne ait eğitim salonunun bir günlüğüne tahsisini istiyoruz. Yazıyı İlçe Millî Eğitim Müdürü Selim Erdem imzalayacak.",
     "KEPEZ İLÇE MİLLÎ EĞİTİM MÜDÜRLÜĞÜ", "ANTALYA İL MİLLÎ EĞİTİM MÜDÜRLÜĞÜNE", "eğitim", "Eğitim salonu tahsisi",
     "İlgi yazı kapsamında ilçemizde 20 Ocak 2027 tarihinde düzenlenecek öğretmen seminerinde kullanılmak üzere Müdürlüğünüze ait eğitim salonunun bir gün süreyle Müdürlüğümüze tahsis edilmesi hususunu",
     "Selim Erdem", "İlçe Millî Eğitim Müdürü", [("12.11.2026", "345", "12.11.2026 tarihli ve 345 sayılı yazınız.")])
yazi("RY-U02-TOREN-PROGRAMI", "ust", "Safranbolu Kaymakamlığı olarak Karabük Valiliğine resmî yazı yaz: ilçemizin 2027 yılı resmî tören programını onaya sunuyoruz. Program ekte. İmza: Kaymakam Okan Tekin.",
     "SAFRANBOLU KAYMAKAMLIĞI", "KARABÜK VALİLİĞİNE", "valili", "2027 yılı resmî tören programı",
     "İlçemizde 2027 yılında düzenlenecek resmî törenlere ilişkin program hazırlanmış olup ekte sunulmuştur. Programın onaylanması hususunu",
     "Okan Tekin", "Kaymakam", [], ["2027 yılı resmî tören programı"], ["program"])
yazi("RY-U03-GOREVDE-YUKSELME", "ust", "Isparta İl Sağlık Müdürlüğü olarak Sağlık Bakanlığına (Personel Genel Müdürlüğü) resmî yazı yaz: görevde yükselme eğitimine katılacak 3 personelimizin listesini gönderiyoruz. İlgi: (a) 03.10.2026 tarihli ve 1187 sayılı yazınız, (b) 28.10.2026 tarihli ve 1342 sayılı yazınız. Liste ekte. İmza: İl Sağlık Müdürü Nesrin Ateş.",
     "ISPARTA İL SAĞLIK MÜDÜRLÜĞÜ", "SAĞLIK BAKANLIĞINA\n(Personel Genel Müdürlüğü)", "bakanlı", "Görevde yükselme eğitimine katılacak personel",
     "İlgi (a) ve (b) yazılar gereğince Müdürlüğümüzde görev yapan ve görevde yükselme eğitimine katılacak 3 personele ait liste ekte sunulmuştur. Bilgilerinizi",
     "Nesrin Ateş", "İl Sağlık Müdürü",
     [("03.10.2026", "1187", "03.10.2026 tarihli ve 1187 sayılı yazınız."), ("28.10.2026", "1342", "28.10.2026 tarihli ve 1342 sayılı yazınız.")],
     ["Personel listesi (1 sayfa)"], ["liste"])
yazi("RY-U04-SEMPOZYUM-ODENEK", "ust", "Fakülte dekanlığı olarak Rektörlüğe resmî yazı yaz: 15-16 Nisan 2027'de fakültemizde düzenlenecek Kamu Yönetimi Sempozyumu için 40.000 TL ek ödenek talep ediyoruz. Bütçe tablosu ekte. İmza: Dekan Prof. Dr. Levent Uçar.",
     "İKTİSADİ VE İDARİ BİLİMLER FAKÜLTESİ DEKANLIĞI", "REKTÖRLÜK MAKAMINA", "rektör", "Sempozyum için ek ödenek talebi",
     "Fakültemizce 15-16 Nisan 2027 tarihlerinde düzenlenecek Kamu Yönetimi Sempozyumu giderlerinde kullanılmak üzere 40.000 TL ek ödenek tahsis edilmesi hususunu",
     "Prof. Dr. Levent Uçar", "Dekan", [], ["Bütçe tablosu"], ["bütçe"])
yazi("RY-U05-CATI-ONARIM", "ust", "Bornova'daki Yavuz Selim Ortaokulu Müdürlüğü olarak Bornova İlçe Millî Eğitim Müdürlüğüne resmî yazı yaz: son fırtınada okulun çatısı hasar gördü, keşif yapılıp onarılmasını talep ediyoruz. İlgi: 05.11.2026 tarihli ve 77 sayılı yazımız. Hasar fotoğrafları ekte. İmza: Okul Müdürü Gökhan Ersoy.",
     "YAVUZ SELİM ORTAOKULU MÜDÜRLÜĞÜ", "BORNOVA İLÇE MİLLÎ EĞİTİM MÜDÜRLÜĞÜNE", "eğitim", "Okul çatısının onarımı",
     "Son fırtınada okulumuz binasının çatısı hasar görmüştür. Öğrencilerimizin güvenliği açısından çatıda keşif yapılarak gerekli onarımın yaptırılması hususunu",
     "Gökhan Ersoy", "Okul Müdürü", [("05.11.2026", "77", "05.11.2026 tarihli ve 77 sayılı yazımız.")], ["Hasar fotoğrafları (4 adet)"], ["fotoğraf"])
yazi("RY-U06-YAKIT-RAPORU", "ust", "Bölge müdürlüğü olarak bağlı olduğumuz Genel Müdürlüğe resmî yazı yaz: bölgemizdeki hizmet araçlarının 2026 yılı üçüncü çeyrek yakıt gideri raporunu sunuyoruz. İlgi: 14.07.2026 tarihli ve 2210 sayılı Genel Müdürlük yazısı. Rapor ekte. İmza: Bölge Müdürü Aslı Karaca.",
     "BÖLGE MÜDÜRLÜĞÜ", "GENEL MÜDÜRLÜK MAKAMINA", "genel müdürlü|makam", "Üçüncü çeyrek yakıt gideri raporu",
     "İlgi yazı gereğince Bölge Müdürlüğümüz hizmet araçlarının 2026 yılı üçüncü çeyreğine ait yakıt gideri raporu hazırlanarak ekte sunulmuştur. Bilgilerinizi",
     "Aslı Karaca", "Bölge Müdürü", [("14.07.2026", "2210", "14.07.2026 tarihli ve 2210 sayılı yazı.")], ["Yakıt gideri raporu"], ["rapor"])
yazi("RY-U07-BINA-GUCLENDIRME", "ust", "Isparta İl Tarım ve Orman Müdürlüğü olarak Isparta Valiliğine resmî yazı yaz: hizmet binamızın deprem dayanıklılık incelemesinde güçlendirme gerektiği belirlendi, bunun için ödenek tahsisini talep ediyoruz. Ön rapor ekte. İmza: İl Tarım ve Orman Müdürü Yusuf Kaplan.",
     "ISPARTA İL TARIM VE ORMAN MÜDÜRLÜĞÜ", "ISPARTA VALİLİĞİNE", "valili", "Hizmet binasının güçlendirilmesi için ödenek talebi",
     "Müdürlüğümüz hizmet binasında yapılan deprem dayanıklılık incelemesinde binanın güçlendirilmesi gerektiği tespit edilmiştir. Güçlendirme çalışmaları için gerekli ödeneğin tahsis edilmesi hususunu",
     "Yusuf Kaplan", "İl Tarım ve Orman Müdürü", [], ["Deprem dayanıklılık ön raporu"], ["rapor"])
yazi("RY-U08-ASFALT-PROGRAMI", "ust", "Belediyenin Fen İşleri Müdürlüğü olarak Başkanlık Makamına resmî yazı yaz: 2027 yılı asfalt ve yol bakım programını onaya sunuyoruz. Program ekte. İmza: Fen İşleri Müdürü Cem Aksoy.",
     "FEN İŞLERİ MÜDÜRLÜĞÜ", "BAŞKANLIK MAKAMINA", "başkanlı|makam", "2027 yılı asfalt ve yol bakım programı",
     "Müdürlüğümüzce 2027 yılında yapılacak asfalt ve yol bakım çalışmalarına ilişkin program hazırlanmış olup ekte sunulmuştur. Makamlarınızca onaylanması hususunu",
     "Cem Aksoy", "Fen İşleri Müdürü", [], ["2027 yılı asfalt ve yol bakım programı"], ["program"])
yazi("RY-U09-PERSONEL-TALEBI", "ust", "İlçe Gençlik Hizmetleri ve Spor Müdürlüğü olarak Eskişehir Gençlik ve Spor İl Müdürlüğüne resmî yazı yaz: ilçemizdeki spor salonunda personel yetersiz, 2 personel görevlendirilmesini istiyoruz. İlgi: 21.10.2026 tarihli ve 512 sayılı yazınız. İmza: İlçe Müdürü Ebru Sönmez.",
     "İLÇE GENÇLİK HİZMETLERİ VE SPOR MÜDÜRLÜĞÜ", "ESKİŞEHİR GENÇLİK VE SPOR İL MÜDÜRLÜĞÜNE", "spor", "Spor salonuna personel görevlendirilmesi",
     "İlgi yazı kapsamında yapılan değerlendirmede ilçemizdeki spor salonunda personel sayısının yetersiz olduğu görülmüştür. Salonun hizmetlerinin aksamaması için 2 personel görevlendirilmesi hususunu",
     "Ebru Sönmez", "İlçe Müdürü", [("21.10.2026", "512", "21.10.2026 tarihli ve 512 sayılı yazınız.")])
yazi("RY-U10-SECMELI-DERS", "ust", "Meslek Yüksekokulu Müdürlüğü olarak Rektörlüğe resmî yazı yaz: 2026-2027 bahar yarıyılında açılacak seçmeli derslerin listesini onaya sunuyoruz. İlgi: 30.09.2026 tarihli ve 4410 sayılı yazınız. Liste ekte. İmza: Yüksekokul Müdürü Doç. Dr. Tuncay Bilgin.",
     "MESLEK YÜKSEKOKULU MÜDÜRLÜĞÜ", "REKTÖRLÜĞÜNE", "rektör", "Bahar yarıyılı seçmeli ders listesi",
     "İlgi yazı gereğince Yüksekokulumuzda 2026-2027 eğitim-öğretim yılı bahar yarıyılında açılacak seçmeli derslerin listesi ekte sunulmuştur. Onaylanması hususunu",
     "Doç. Dr. Tuncay Bilgin", "Yüksekokul Müdürü", [("30.09.2026", "4410", "30.09.2026 tarihli ve 4410 sayılı yazınız.")], ["Seçmeli ders listesi"], ["liste"])

# ---------- (c) alt makama yazılar ----------
yazi("RY-A01-TATBIKAT", "alt", "Bornova İlçe Millî Eğitim Müdürlüğü olarak okul müdürlüklerine resmî yazı yaz: 17 Aralık 2026'da tüm okullarda deprem tatbikatı yapılacak; tatbikat sonuç formu 24 Aralık 2026'ya kadar müdürlüğümüze gönderilsin. Form ekte. İmza: İlçe Millî Eğitim Müdürü Nuri Aksu.",
     "BORNOVA İLÇE MİLLÎ EĞİTİM MÜDÜRLÜĞÜ", "OKUL MÜDÜRLÜKLERİNE", "okul|dağıtım", "Deprem tatbikatı",
     "İlçemizdeki tüm okullarda 17 Aralık 2026 tarihinde deprem tatbikatı yapılacaktır. Tatbikatın planlanan şekilde yapılması ve ekte gönderilen tatbikat sonuç formunun doldurularak en geç 24 Aralık 2026 tarihine kadar Müdürlüğümüze gönderilmesi hususunda bilgilerinizi ve gereğini",
     "Nuri Aksu", "İlçe Millî Eğitim Müdürü", [], ["Tatbikat sonuç formu"], ["form"])
yazi("RY-A02-BUTCE-TEKLIF", "alt", "Belediye Başkanlığı olarak tüm birim müdürlüklerine resmî yazı yaz: 2027 yılı bütçe tekliflerinin 15.01.2027 tarihine kadar Mali Hizmetler Müdürlüğüne gönderilmesini istiyoruz. İmza: Belediye Başkan Yardımcısı Orhan Kılıç.",
     "ODUNPAZARI BELEDİYE BAŞKANLIĞI", "BİRİM MÜDÜRLÜKLERİNE", "müdürlük|dağıtım", "2027 yılı bütçe teklifleri",
     "Birimlerinizin 2027 yılı bütçe tekliflerinin hazırlanarak en geç 15.01.2027 tarihine kadar Mali Hizmetler Müdürlüğüne gönderilmesi hususunda bilgilerinizi ve gereğini",
     "Orhan Kılıç", "Belediye Başkan Yardımcısı")
yazi("RY-A03-ASI-STOK", "alt", "Isparta İl Sağlık Müdürlüğü olarak ilçe sağlık müdürlüklerine resmî yazı yaz: grip aşısı stok durumunun ekteki tabloyla 11.12.2026 tarihine kadar bildirilmesini istiyoruz. İlgi: Sağlık Bakanlığının 02.12.2026 tarihli ve 9821 sayılı yazısı. Tablo ekte. İmza: İl Sağlık Müdürü Nesrin Ateş.",
     "ISPARTA İL SAĞLIK MÜDÜRLÜĞÜ", "İLÇE SAĞLIK MÜDÜRLÜKLERİNE", "sağlık|dağıtım", "Grip aşısı stok durumu",
     "İlgi yazı gereğince ilçenizdeki grip aşısı stok durumunun ekteki tabloya işlenerek en geç 11.12.2026 tarihine kadar Müdürlüğümüze bildirilmesi hususunda bilgilerinizi ve gereğini",
     "Nesrin Ateş", "İl Sağlık Müdürü", [("02.12.2026", "9821", "Sağlık Bakanlığının 02.12.2026 tarihli ve 9821 sayılı yazısı.")], ["Stok bildirim tablosu"], ["tablo"])
yazi("RY-A04-YURTDISI-PLAN", "alt", "Rektörlük olarak fakülte dekanlıklarına resmî yazı yaz: akademik personelin 2027 yılı yurt dışı görevlendirme planlarının 29.01.2027 tarihine kadar Personel Daire Başkanlığına bildirilmesini istiyoruz. İmza: Rektör Yardımcısı Prof. Dr. Sibel Yalçın.",
     "REKTÖRLÜK", "FAKÜLTE DEKANLIKLARINA", "dekan|dağıtım", "2027 yılı yurt dışı görevlendirme planları",
     "Fakültenizde görevli akademik personelin 2027 yılı yurt dışı görevlendirme planlarının en geç 29.01.2027 tarihine kadar Personel Daire Başkanlığına bildirilmesi hususunda bilgilerinizi ve gereğini",
     "Prof. Dr. Sibel Yalçın", "Rektör Yardımcısı")
yazi("RY-A05-YASLI-LISTESI", "alt", "Safranbolu Kaymakamlığı olarak mahalle muhtarlıklarına resmî yazı yaz: mahallelerinde yalnız yaşayan 65 yaş üstü vatandaşların ekteki forma işlenerek 18.12.2026 tarihine kadar kaymakamlığa gönderilmesini istiyoruz. Form ekte. İmza: Kaymakam Okan Tekin.",
     "SAFRANBOLU KAYMAKAMLIĞI", "MAHALLE MUHTARLIKLARINA", "muhtar|dağıtım", "Yalnız yaşayan yaşlı vatandaşların tespiti",
     "Mahallenizde yalnız yaşayan 65 yaş üstü vatandaşların ekteki forma işlenerek en geç 18.12.2026 tarihine kadar Kaymakamlığımıza gönderilmesi hususunda bilgilerinizi ve gereğini",
     "Okan Tekin", "Kaymakam", [], ["Bilgi formu"], ["form"])
yazi("RY-A06-TASARRUF", "alt", "Isparta İl Tarım ve Orman Müdürlüğü olarak şube müdürlüklerine resmî yazı yaz: tasarruf tedbirleri kapsamında kırtasiye ve enerji tüketiminin azaltılması için gerekli önlemlerin alınmasını istiyoruz. İlgi: 18.11.2026 tarihli ve 2026/14 sayılı Genelge. İmza: İl Tarım ve Orman Müdürü Yusuf Kaplan.",
     "ISPARTA İL TARIM VE ORMAN MÜDÜRLÜĞÜ", "ŞUBE MÜDÜRLÜKLERİNE", "şube|dağıtım", "Tasarruf tedbirleri",
     "İlgi Genelge kapsamında birimlerinizde kırtasiye ve enerji tüketiminin azaltılması için gerekli önlemlerin alınması hususunda bilgilerinizi ve gereğini",
     "Yusuf Kaplan", "İl Tarım ve Orman Müdürü", [("18.11.2026", "2026/14", "18.11.2026 tarihli ve 2026/14 sayılı Genelge.")])
yazi("RY-A07-HIZMETICI-DUYURU", "alt", "Bornova İlçe Millî Eğitim Müdürlüğü olarak okul müdürlüklerine duyuru yazısı yaz: öğretmenlerin hizmet içi eğitim başvuruları 26.12.2026 tarihine kadar yalnızca elektronik sistem üzerinden yapılacak, e-posta ile gönderilen başvurular kabul edilmeyecek; bunun öğretmenlere duyurulmasını istiyoruz. İmza: İlçe Millî Eğitim Müdürü Nuri Aksu.",
     "BORNOVA İLÇE MİLLÎ EĞİTİM MÜDÜRLÜĞÜ", "OKUL MÜDÜRLÜKLERİNE", "okul|dağıtım", "Hizmet içi eğitim başvuruları",
     "Öğretmenlerin hizmet içi eğitim başvuruları 26.12.2026 tarihine kadar yalnızca elektronik sistem üzerinden yapılacak olup e-posta ile gönderilen başvurular değerlendirmeye alınmayacaktır. Bu hususun okulunuz öğretmenlerine duyurulması hususunda bilgilerinizi ve gereğini",
     "Nuri Aksu", "İlçe Millî Eğitim Müdürü")
yazi("RY-A08-KIS-LASTIGI", "alt", "Genel Müdürlük olarak bölge müdürlüklerine resmî yazı yaz: hizmet araçlarının kış lastiği değişiminin 15.12.2026 tarihine kadar tamamlanmasını ve sonucun bildirilmesini istiyoruz. İmza: Genel Müdür Yardımcısı Mehmet Ali Gür.",
     "GENEL MÜDÜRLÜK", "BÖLGE MÜDÜRLÜKLERİNE", "bölge|dağıtım", "Hizmet araçlarının kış lastiği değişimi",
     "Bölgenizdeki hizmet araçlarının kış lastiği değişiminin en geç 15.12.2026 tarihine kadar tamamlanması ve sonucun Genel Müdürlüğümüze bildirilmesi hususunda bilgilerinizi ve gereğini",
     "Mehmet Ali Gür", "Genel Müdür Yardımcısı")
yazi("RY-A09-IZIN-PLANI", "alt", "Eskişehir Gençlik ve Spor İl Müdürlüğü olarak ilçe müdürlüklerine resmî yazı yaz: personelin 2027 yılı izin planlarının ekteki tabloya işlenerek 08.01.2027 tarihine kadar gönderilmesini istiyoruz. Tablo ekte. İmza: İl Müdürü Kadir Yurt.",
     "ESKİŞEHİR GENÇLİK VE SPOR İL MÜDÜRLÜĞÜ", "İLÇE MÜDÜRLÜKLERİNE", "ilçe|dağıtım", "2027 yılı personel izin planları",
     "Birimlerinizde görevli personelin 2027 yılı izin planlarının ekteki tabloya işlenerek en geç 08.01.2027 tarihine kadar Müdürlüğümüze gönderilmesi hususunda bilgilerinizi ve gereğini",
     "Kadir Yurt", "İl Müdürü", [], ["İzin planı tablosu"], ["tablo"])
yazi("RY-A10-ZIYARET-SAATI", "alt", "Devlet hastanesi başhekimliği olarak Sağlık Bakım Hizmetleri Müdürlüğüne resmî yazı yaz: hasta ziyaret saatleri 1 Ocak 2027'den itibaren hafta içi 13.00-15.00 ve 18.00-20.00 olarak düzenlendi; servislere duyurulmasını istiyoruz. İlgi: 25.11.2026 tarihli ve 615 sayılı yazımız. İmza: Başhekim Serkan Avcı.",
     "DEVLET HASTANESİ BAŞHEKİMLİĞİ", "SAĞLIK BAKIM HİZMETLERİ MÜDÜRLÜĞÜNE", "bakım", "Hasta ziyaret saatleri",
     "İlgi yazı kapsamında hasta ziyaret saatleri 1 Ocak 2027 tarihinden itibaren hafta içi 13.00-15.00 ve 18.00-20.00 saatleri arası olarak yeniden düzenlenmiştir. Bu hususun tüm servislere duyurulması hususunda bilgilerinizi ve gereğini",
     "Serkan Avcı", "Başhekim", [("25.11.2026", "615", "25.11.2026 tarihli ve 615 sayılı yazımız.")])

assert len(O) == 30 and len({o["id"] for o in O}) == 30
with open(sys.argv[1], "w", encoding="utf-8") as f:
    for o in O:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")
print("yazıldı", len(O))
