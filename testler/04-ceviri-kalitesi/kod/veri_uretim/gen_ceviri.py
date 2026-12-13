"""Çeviri testlerinin sentetik verisi (10 Aralık 2026). Bütün metinler özgün ve uydurmadır: kişi, marka ve adresler
gerçek değildir (alan adları .example). Çalıştırınca ../../veri/ceviri*.jsonl dosyalarını yazar (bu depodaki test yalnız ceviri.jsonl kullanır).
Alanlar: id, yon (en-tr | tr-en), kategori, kaynak, referans, korunacak[], sayilar[[alternatifler]], desen[] (regex),
yasak[] (küçük harf regex; harfiyen çeviri tuzağı), hakem_notu, ek_talimat (yalnız biçim/terim/altyazı testlerinde).
"""
import json
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]   # testler/04-ceviri-kalitesi
V = KOK / "veri"


def o(id, yon, kat, kaynak, referans, **k):
    return {"id": id, "yon": yon, "kategori": kat, "kaynak": kaynak, "referans": referans, **k}


# =========================================================== 1) ANA ÇEVİRİ — 60 öğe
CEVIRI = [
    # ---------- EN → TR: içerik üreticisi (yabancı biri Türkçe içerik çekiyor)
    o("ET-01", "en-tr", "icerik",
      "Hey everyone, welcome back to the channel! Today I'm going to show you how I cook a full Turkish breakfast in under 20 minutes. If you're new here, don't forget to subscribe and hit the bell so you never miss a video.",
      "Herkese merhaba, kanala tekrar hoş geldiniz! Bugün size 20 dakikadan kısa sürede eksiksiz bir Türk kahvaltısını nasıl hazırladığımı göstereceğim. Kanalda yeniyseniz abone olmayı ve hiçbir videoyu kaçırmamak için bildirim zilini açmayı unutmayın.",
      sayilar=[["20"]]),
    o("ET-02", "en-tr", "icerik",
      "In this video, I tested 5 budget mechanical keyboards under $60.\nTimestamps:\n00:00 Intro\n02:15 Typing test\n07:40 Final verdict\nAll prices were checked on 3 November 2026.",
      "Bu videoda 60 doların altındaki 5 uygun fiyatlı mekanik klavyeyi test ettim.\nZaman damgaları:\n00:00 Giriş\n02:15 Yazma testi\n07:40 Son karar\nTüm fiyatlar 3 Kasım 2026'da kontrol edildi.",
      korunacak=["00:00", "02:15", "07:40"], sayilar=[["5"], ["60"], ["2026"]]),
    o("ET-03", "en-tr", "icerik",
      "POV: you finally tried the viral pistachio chocolate and now you get the hype 😅 Would you try it? Tell me in the comments!",
      "POV: Sonunda o çok konuşulan fıstıklı çikolatayı denedin ve artık neden bu kadar popüler olduğunu anlıyorsun 😅 Sen dener miydin? Yorumlarda söyle!",
      korunacak=["😅"], hakem_notu="Kısa video açıklaması; samimi 'sen' hitabı doğal. 'POV' kalıbı Türkçe içeriklerde de aynen kullanılır."),
    o("ET-04", "en-tr", "icerik",
      "We landed in Istanbul at 6 a.m., grabbed a simit from a street vendor and took the ferry to Kadıköy. Honestly, best way to start a trip.",
      "Sabah 6'da İstanbul'a indik, bir seyyar satıcıdan simit aldık ve vapurla Kadıköy'e geçtik. Açıkçası bir geziye başlamanın en iyi yolu bu.",
      desen=["İstanbul'a", "Kadıköy'e"], sayilar=[["6"]]),
    o("ET-05", "en-tr", "icerik",
      "This video is sponsored by Brightleaf, a language app that helps you practice speaking with native speakers. Use code LEARN20 for 20% off your first month.",
      "Bu videonun sponsoru, ana dili konuşan kişilerle konuşma pratiği yapmanıza yardımcı olan dil uygulaması Brightleaf. İlk ayınızda %20 indirim için LEARN20 kodunu kullanın.",
      korunacak=["Brightleaf", "LEARN20"], sayilar=[["20"]]),
    o("ET-06", "en-tr", "icerik",
      "The battery easily lasts two full days, but the camera struggles in low light. For the price, though, it's hard to complain.",
      "Batarya rahatlıkla iki tam gün dayanıyor ama kamera düşük ışıkta zorlanıyor. Yine de bu fiyata pek şikâyet edilecek bir şey yok."),
    o("ET-07", "en-tr", "icerik",
      "That's it for today! If this video helped you, give it a thumbs up and share it with a friend who's learning Turkish. See you next week!",
      "Bugünlük bu kadar! Bu video işinize yaradıysa beğenmeyi ve Türkçe öğrenen bir arkadaşınızla paylaşmayı unutmayın. Haftaya görüşmek üzere!",
      yasak=[r"başparma"], hakem_notu="'Give it a thumbs up' = videoyu beğenmek; 'başparmak' ile harfiyen çeviri doğal değil."),
    o("ET-08", "en-tr", "icerik",
      "Welcome to Small Steps, the podcast where we talk to founders about the mistakes they made in their first year. I'm your host, Daniel Reyes.",
      "Small Steps'e hoş geldiniz; kurucularla ilk yıllarında yaptıkları hatalar hakkında konuştuğumuz podcast. Ben sunucunuz Daniel Reyes.",
      korunacak=["Small Steps", "Daniel Reyes"]),
    # ---------- EN → TR: iş yazışması
    o("ET-09", "en-tr", "eposta",
      "Hi Elif, thanks for sending the draft so quickly. I've added a few comments on pages 3 and 7. Could we have a quick call on Thursday at 2 p.m. to go over them?",
      "Merhaba Elif, taslağı bu kadar hızlı gönderdiğin için teşekkürler. 3. ve 7. sayfalara birkaç yorum ekledim. Bunların üzerinden geçmek için perşembe saat 14.00'te kısa bir görüşme yapabilir miyiz?",
      korunacak=["Elif"], sayilar=[["3"], ["7"], ["14", "2"]]),
    o("ET-10", "en-tr", "eposta",
      "Dear Mr. Aydoğan, we regret to inform you that the shipment scheduled for 12 January has been delayed due to customs inspections. We expect delivery by 19 January and apologize for any inconvenience.",
      "Sayın Aydoğan, 12 Ocak'ta teslim edilmesi planlanan sevkiyatın gümrük denetimleri nedeniyle geciktiğini üzülerek bildiririz. Teslimatın 19 Ocak'a kadar yapılmasını bekliyoruz; yaşanan aksaklık için özür dileriz.",
      korunacak=["Aydoğan"], sayilar=[["12"], ["19"]]),
    o("ET-11", "en-tr", "eposta",
      "Just a friendly reminder that invoice #4471 for $2,350.00 is now 15 days overdue. Please let us know if there's anything holding up the payment.",
      "4471 numaralı 2.350,00 dolarlık faturanın vadesinin 15 gün geçtiğini nazikçe hatırlatmak isteriz. Ödemeyi geciktiren bir durum varsa lütfen bize bildirin.",
      sayilar=[["4471"], ["2350", "235000"], ["15"]]),
    o("ET-12", "en-tr", "is",
      "Action items: Selin will update the budget sheet by Friday; Mark will contact the vendor about the late delivery; everyone should review the Q3 targets before the next meeting.",
      "Aksiyon maddeleri: Selin cuma gününe kadar bütçe tablosunu güncelleyecek; Mark geciken teslimat konusunda tedarikçiyle iletişime geçecek; herkes bir sonraki toplantıdan önce 3. çeyrek hedeflerini gözden geçirmeli.",
      korunacak=["Selin", "Mark"], sayilar=[["3"]]),
    o("ET-13", "en-tr", "is",
      "Heads up: the staging server will be down for maintenance tonight from 11 p.m. to 1 a.m. Please push any urgent changes before then.",
      "Bilginize: staging (test) sunucusu bu gece 23.00 ile 01.00 arasında bakım nedeniyle kapalı olacak. Acil değişikliklerinizi lütfen bundan önce gönderin.",
      sayilar=[["23", "11"], ["1"]]),
    # ---------- EN → TR: ürün / e-ticaret
    o("ET-14", "en-tr", "urun",
      "Made from 100% organic cotton. Machine wash cold, tumble dry low. Do not bleach. Available in sizes S–XXL.",
      "%100 organik pamuktan üretilmiştir. Makinede soğuk yıkayın, kurutma makinesinde düşük ısıda kurutun. Ağartıcı kullanmayın. S–XXL bedenleri mevcuttur.",
      korunacak=["XXL"], sayilar=[["100"]]),
    o("ET-15", "en-tr", "urun",
      "Free shipping on orders over 500 TL. Returns are accepted within 14 days of delivery, as long as the item is unused and in its original packaging.",
      "500 TL üzeri siparişlerde kargo ücretsiz. Ürün kullanılmamış ve orijinal ambalajında olduğu sürece teslimattan itibaren 14 gün içinde iade kabul edilir.",
      sayilar=[["500"], ["14"]]),
    o("ET-16", "en-tr", "urun",
      "Save changes? | You have unsaved changes. If you leave now, they will be lost. | Discard | Keep editing",
      "Değişiklikler kaydedilsin mi? | Kaydedilmemiş değişiklikleriniz var. Şimdi çıkarsanız bu değişiklikler kaybolacak. | Vazgeç | Düzenlemeye devam et",
      desen=[r"^[^|]*\|[^|]*\|[^|]*\|[^|]*$"],
      hakem_notu="Uygulama arayüzü metinleri; '|' ayıraçları korunmalı, düğme adları kısa olmalı."),
    o("ET-17", "en-tr", "urun",
      "Our handmade ceramic mugs are dishwasher safe, but we recommend hand washing to keep the glaze looking new for years.",
      "El yapımı seramik kupalarımız bulaşık makinesinde yıkanabilir ancak sırın yıllarca yeni gibi görünmesi için elde yıkamanızı öneririz."),
    # ---------- EN → TR: müşteri desteği
    o("ET-18", "en-tr", "destek",
      "I'm sorry to hear your order arrived damaged. Could you send us a photo of the package and your order number? We'll ship a replacement right away.",
      "Siparişinizin hasarlı ulaştığını duyduğumuza üzüldük. Bize paketin bir fotoğrafını ve sipariş numaranızı gönderebilir misiniz? Hemen yenisini göndereceğiz."),
    o("ET-19", "en-tr", "destek",
      "To reset your password, click 'Forgot password' on the login screen and follow the link we send to your email. The link expires after 30 minutes.",
      "Şifrenizi sıfırlamak için giriş ekranında 'Şifremi unuttum' bağlantısına tıklayın ve e-posta adresinize gönderdiğimiz bağlantıyı izleyin. Bağlantının geçerliliği 30 dakika sonra sona erer.",
      sayilar=[["30"]]),
    o("ET-20", "en-tr", "destek",
      "Your subscription will renew automatically on 1 March. If you'd like to cancel, you can do so anytime from Settings > Billing.",
      "Aboneliğiniz 1 Mart'ta otomatik olarak yenilenecek. İptal etmek isterseniz bunu istediğiniz zaman Ayarlar > Faturalandırma bölümünden yapabilirsiniz.",
      sayilar=[["1"]], desen=[r"Mart'ta|Mart tarihinde"]),
    # ---------- EN → TR: sözleşme / resmî
    o("ET-21", "en-tr", "sozlesme",
      "The Supplier shall deliver the goods no later than thirty (30) days after the Effective Date. Any delay exceeding ten (10) days shall entitle the Buyer to terminate this Agreement.",
      "Tedarikçi, malları Yürürlük Tarihi'nden itibaren en geç otuz (30) gün içinde teslim edecektir. On (10) günü aşan herhangi bir gecikme, Alıcıya işbu Sözleşmeyi feshetme hakkı verir.",
      sayilar=[["30"], ["10"]]),
    o("ET-22", "en-tr", "sozlesme",
      "Each party shall keep the other party's Confidential Information strictly confidential and shall not disclose it to any third party without prior written consent.",
      "Taraflardan her biri, diğer tarafın Gizli Bilgilerini kesinlikle gizli tutacak ve önceden yazılı onay almaksızın hiçbir üçüncü kişiye açıklamayacaktır."),
    o("ET-23", "en-tr", "sozlesme",
      "We process your personal data only for the purposes described in this notice and retain it for no longer than 24 months after your last purchase.",
      "Kişisel verilerinizi yalnızca bu bildirimde açıklanan amaçlarla işliyor ve son alışverişinizden sonra en fazla 24 ay süreyle saklıyoruz.",
      sayilar=[["24"]]),
    # ---------- EN → TR: deyim (harfiyen tuzak)
    o("ET-24", "en-tr", "deyim",
      "Don't worry about the presentation — you've practiced it a hundred times. Break a leg!",
      "Sunum için endişelenme, yüz kere prova ettin. Bol şans!", yasak=[r"baca[kğ]"]),
    o("ET-25", "en-tr", "deyim",
      "Setting up the new printer isn't rocket science; just follow the steps on the screen.",
      "Yeni yazıcıyı kurmak o kadar da zor değil; ekrandaki adımları izlemen yeterli.", yasak=[r"roket"]),
    o("ET-26", "en-tr", "deyim",
      "Let's not beat around the bush: the project is over budget and behind schedule.",
      "Lafı dolandırmayalım: proje bütçeyi aştı ve takvimin gerisinde.", yasak=[r"çalı"]),
    o("ET-27", "en-tr", "deyim",
      "I'm feeling a bit under the weather today, so I'll work from home.",
      "Bugün kendimi pek iyi hissetmiyorum, bu yüzden evden çalışacağım.", yasak=[r"hava"]),
    # ---------- EN → TR: özel adlara ek, birimler
    o("ET-28", "en-tr", "ozel_ad",
      "Our team will travel from Berlin to Ankara on Monday and meet the ministry representatives in Izmir on Wednesday.",
      "Ekibimiz pazartesi günü Berlin'den Ankara'ya gidecek ve çarşamba günü İzmir'de bakanlık temsilcileriyle görüşecek.",
      desen=["Berlin'den", "Ankara'ya", "İzmir'de"], hakem_notu="Türkçede şehir adı 'İzmir' (noktalı İ) yazılır; özel ada gelen ek kesme işaretiyle ayrılır."),
    o("ET-29", "en-tr", "ozel_ad",
      "Please send the signed contract to Ms. Karaca at the Leipzig office, not to the head office in Paris.",
      "Lütfen imzalı sözleşmeyi Paris'teki genel merkeze değil, Leipzig ofisindeki Karaca Hanım'a gönderin.",
      korunacak=["Karaca", "Leipzig"], desen=[r"Paris'te|Paris genel|Paris merkez"]),
    o("ET-30", "en-tr", "ozel_ad",
      "The apartment is 85 square meters, on the 4th floor, and about a 10-minute walk from the metro station.",
      "Daire 85 metrekare, 4. katta ve metro istasyonuna yaklaşık 10 dakika yürüme mesafesinde.",
      sayilar=[["85"], ["4"], ["10"]]),

    # ---------- TR → EN: içerik üreticisi
    o("TE-01", "tr-en", "icerik",
      "Selam arkadaşlar, bugün sizlere Kapadokya'da balon turuna çıkmadan önce bilmeniz gereken 7 şeyi anlatacağım. Videonun sonunda küçük bir sürprizim var, sakın kaçırmayın!",
      "Hi everyone, today I'm going to tell you 7 things you need to know before taking a hot-air balloon tour in Cappadocia. I've got a little surprise at the end of the video, so don't miss it!",
      sayilar=[["7"]], desen=[r"Cappadocia|Kapadokya"]),
    o("TE-02", "tr-en", "icerik",
      "Bu tarifte margarin yerine tereyağı kullandım çünkü hamur çok daha iyi kabarıyor. Siz de denerseniz yorumlarda nasıl olduğunu yazın!",
      "In this recipe I used butter instead of margarine because the dough rises much better. If you try it too, let me know in the comments how it turned out!"),
    o("TE-03", "tr-en", "icerik",
      "Bu video Türkçe altyazılıdır. Altyazıyı açmak için sağ alttaki CC simgesine dokunun.",
      "This video has Turkish subtitles. Tap the CC icon in the bottom right to turn them on.", korunacak=["CC"]),
    o("TE-04", "tr-en", "icerik",
      "Kanalımıza yeni katılanlar, hoş geldiniz! Her salı ve cuma yeni bölüm yayınlıyoruz.",
      "Welcome to everyone who just joined our channel! We post a new episode every Tuesday and Friday."),
    o("TE-05", "tr-en", "icerik",
      "Açıkçası bu ürünü almadan önce çok kararsızdım ama iki ay kullandıktan sonra gönül rahatlığıyla tavsiye edebilirim.",
      "Honestly, I was really on the fence before buying this product, but after using it for two months I can recommend it with confidence.",
      yasak=[r"heart'?s? (comfort|ease)|comfort of (the |my )?heart"]),
    # ---------- TR → EN: iş / resmî yazışma
    o("TE-06", "tr-en", "eposta",
      "Merhaba Can Bey, toplantı notlarını ekte iletiyorum. Bütçe kalemlerindeki değişiklikleri sarıyla işaretledim. Kolay gelsin.",
      "Hi Can, please find the meeting notes attached. I've highlighted the changes to the budget items in yellow. Have a good day.",
      korunacak=["Can"], hakem_notu="'Can Bey' adla kullanılan saygılı hitaptır; 'Mr. Can' İngilizcede soyadı gibi okunur, 'Hi Can' ya da 'Dear Can' doğaldır. 'Kolay gelsin' kapanışı 'Have a good day' / 'Best' gibi verilir."),
    o("TE-07", "tr-en", "resmi",
      "İlgi: 03.02.2027 tarihli ve 2027/118 sayılı yazınız.\nSöz konusu yazınızda talep edilen belgeler ekte sunulmuştur. Bilgilerinize arz ederim.",
      "Re: Your letter dated 03.02.2027, ref. no. 2027/118.\nPlease find enclosed the documents requested in the said letter. Respectfully submitted for your information.",
      sayilar=[["2027"], ["118"]], korunacak=["2027/118"]),
    o("TE-08", "tr-en", "eposta",
      "Siparişiniz 2 iş günü içinde kargoya verilecektir. Kargo takip numaranız SMS ile gönderilecektir.",
      "Your order will be shipped within 2 business days. Your tracking number will be sent to you by SMS.",
      sayilar=[["2"]], korunacak=["SMS"]),
    o("TE-09", "tr-en", "eposta",
      "Hocam merhaba, ödev teslim tarihini bir gün uzatma imkânınız olur mu? Hastaneden yeni çıktım, raporumu da ekte gönderiyorum.",
      "Hello Professor, would it be possible to extend the assignment deadline by one day? I've just been discharged from the hospital, and I'm attaching my medical report.",
      hakem_notu="'Hocam' öğrencinin öğretim üyesine hitabıdır: 'Professor' / 'Dr. ...' doğal; 'my teacher' zayıf."),
    o("TE-10", "tr-en", "is",
      "Yarınki toplantıyı saat 10.30'a aldık, Zoom bağlantısı aynı. Gecikmeli katılacak olan varsa lütfen haber versin.",
      "We've moved tomorrow's meeting to 10:30; the Zoom link is the same. If anyone will be joining late, please let us know.",
      sayilar=[["10"], ["30"]], korunacak=["Zoom"]),
    # ---------- TR → EN: kültürel kalıp ifadeler
    o("TE-11", "tr-en", "kultur",
      "Mağazaya girdim, çalışana \"kolay gelsin\" dedim ve gömleğin bir beden büyüğünü sordum.",
      "I walked into the shop, greeted the employee with a friendly \"kolay gelsin\" (a Turkish way of wishing someone an easy day at work) and asked if they had the shirt one size up.",
      hakem_notu="'Kolay gelsin'in birebir karşılığı yok: kısa açıklamalı aktarma ya da 'said hello' gibi doğal bir karşılık kabul; anlamsız harfiyen çeviri ('may it come easy') hatadır.",
      yasak=[r"may it come easy"]),
    o("TE-12", "tr-en", "kultur",
      "Yemek için ellerinize sağlık, her şey çok lezzetliydi!",
      "Thank you so much for the meal — everything was delicious!", yasak=[r"health to your hands"]),
    o("TE-13", "tr-en", "kultur",
      "Geçmiş olsun, umarım en kısa sürede iyileşirsin.",
      "Get well soon — I hope you feel better quickly.", yasak=[r"may it (be )?pass"]),
    o("TE-14", "tr-en", "kultur",
      "Başınız sağ olsun, annenizi kaybettiğinizi yeni duydum.",
      "I'm so sorry for your loss — I just heard that you lost your mother.", yasak=[r"your head"]),
    o("TE-15", "tr-en", "kultur",
      "Yeni işin hayırlı olsun! Ofis ne tarafta, yakın mı?",
      "Congratulations on your new job! Where's the office — is it close by?"),
    o("TE-16", "tr-en", "kultur",
      "Afiyet olsun! Tatlıyı da beğenirseniz tarifini veririm.",
      "Enjoy your meal! If you like the dessert too, I'll give you the recipe."),
    # ---------- TR → EN: deyim
    o("TE-17", "tr-en", "deyim",
      "Pireyi deve yapma, alt tarafı bir yazım hatası.",
      "Don't make a mountain out of a molehill — it's just a typo.", yasak=[r"flea|camel"]),
    o("TE-18", "tr-en", "deyim",
      "Bu işi bir ay içinde bitirmek bence ham hayal ama yine de deneyelim.",
      "I think finishing this in a month is a pipe dream, but let's try anyway.", yasak=[r"raw dream"]),
    o("TE-19", "tr-en", "deyim",
      "Müdür toplantıda sonunda ağzındaki baklayı çıkardı: şirket iki şubeyi kapatıyor.",
      "The manager finally came out with it in the meeting: the company is closing two branches.", yasak=[r"bean"]),
    o("TE-20", "tr-en", "deyim",
      "Yeni stajyer ilk haftasında herkesin gözüne girdi.",
      "The new intern won everyone over in their first week.", yasak=[r"into (everyone'?s|the) eyes?|entered .*eyes?"]),
    # ---------- TR → EN: ürün / turizm / ilan
    o("TE-21", "tr-en", "turizm",
      "Mercimek çorbası – limon ve kıtır ekmekle servis edilir – 120 TL\nİskender – tereyağlı, yoğurtlu, domates soslu – 450 TL",
      "Lentil soup – served with lemon and croutons – 120 TL\nİskender kebab – with butter, yogurt and tomato sauce – 450 TL",
      sayilar=[["120"], ["450"]], desen=[r"[İI]skender"]),
    o("TE-22", "tr-en", "turizm",
      "Müzemiz pazartesi günleri kapalıdır. Öğrenci kartı gösteren ziyaretçilere giriş %50 indirimlidir.",
      "Our museum is closed on Mondays. Visitors who show a student card get 50% off admission.", sayilar=[["50"]]),
    o("TE-23", "tr-en", "urun",
      "Bu ürün 2 yıl garantilidir. Garanti, kullanıcı hatasından kaynaklanan arızaları kapsamaz.",
      "This product comes with a 2-year warranty. The warranty does not cover faults caused by user error.", sayilar=[["2"]]),
    o("TE-24", "tr-en", "turizm",
      "Sahibinden satılık 3+1 daire, doğalgaz kombili, asansörlü, otoparklı. Metroya 5 dakika.",
      "Apartment for sale by owner: 3 bedrooms plus a living room, natural gas combi boiler, elevator and parking. 5 minutes to the metro.",
      sayilar=[["3"], ["5"]], hakem_notu="'3+1' Türkiye'ye özgü: 3 yatak odası + 1 salon. Açıklayarak aktarmak en iyisi; yalnızca '3+1' bırakmak yabancı okur için belirsiz."),
    # ---------- TR → EN: destek
    o("TE-25", "tr-en", "destek",
      "Uygulama açılışta donuyor. Telefonu yeniden başlattım, uygulamayı silip tekrar yükledim ama sorun devam ediyor. Sürüm 4.2.1, Android 15.",
      "The app freezes on startup. I restarted my phone and reinstalled the app, but the problem persists. Version 4.2.1, Android 15.",
      korunacak=["4.2.1", "Android 15"]),
    o("TE-26", "tr-en", "destek",
      "Faturamda iki kez ücret alınmış görünüyor. İade süreci ne kadar sürer?",
      "It looks like I've been charged twice on my bill. How long does the refund process take?"),
    o("TE-27", "tr-en", "destek",
      "Kargom üç gündür 'dağıtıma çıktı' görünüyor ama hâlâ gelmedi.",
      "My package has shown 'out for delivery' for three days, but it still hasn't arrived."),
    # ---------- TR → EN: dil bilgisi belirsizliği
    o("TE-28", "tr-en", "belirsizlik",
      "Doktor odaya girdi; çok yorgun görünüyordu ama yine de gülümsedi.",
      "The doctor came into the room; they looked very tired but still smiled.",
      hakem_notu="Türkçe 'o' cinsiyetsizdir; he/she/they hepsi kabul. Bağlamda olmayan bir bilgi uydurulmadıkça puan düşürme."),
    o("TE-29", "tr-en", "belirsizlik",
      "Ahmet dün akşamki toplantıya gelmemiş, hastaymış.",
      "Apparently Ahmet didn't come to last night's meeting — I heard he was sick.", korunacak=["Ahmet"],
      hakem_notu="'-miş' kipi aktarılan/duyulan bilgiyi anlatır: 'apparently', 'I heard', 'it seems' gibi bir işaret beklenir; düz geçmiş zaman küçük kusurdur."),
    o("TE-30", "tr-en", "belirsizlik",
      "Keşke daha önce söyleseydin, bu kadar uğraşmazdık.",
      "I wish you had told me sooner — we wouldn't have gone to all this trouble."),
]

# =========================================================== 2) ALTYAZI (SRT) — 6 öğe
ALT_TALIMAT = ("Keep the SRT structure exactly: the same cue numbers, the same timestamp lines and the same number of cues; "
               "translate only the subtitle text.")


def srt(*cues):
    return "\n\n".join(f"{i}\n{t}\n{m}" for i, (t, m) in enumerate(cues, 1))


T = ["00:00:01,000 --> 00:00:03,200", "00:00:03,400 --> 00:00:06,000", "00:00:06,300 --> 00:00:09,100",
     "00:00:09,400 --> 00:00:12,000", "00:00:12,200 --> 00:00:15,500"]
ALTYAZI = [
    o("SRT-ET-1", "en-tr", "altyazi",
      srt((T[0], "So this is my first winter in Ankara."), (T[1], "Everyone warned me about the cold,"),
          (T[2], "but nobody warned me about the traffic."), (T[3], "Okay, let's go get some soup.")),
      srt((T[0], "Evet, bu benim Ankara'daki ilk kışım."), (T[1], "Herkes beni soğuğa karşı uyardı"),
          (T[2], "ama kimse trafiğe karşı uyarmadı."), (T[3], "Tamam, hadi gidip çorba içelim."))),
    o("SRT-ET-2", "en-tr", "altyazi",
      srt((T[0], "Three tips for your first job interview."), (T[1], "One: research the company beforehand."),
          (T[2], "Two: prepare a question for them."), (T[3], "Three: be on time — or better, ten minutes early."),
          (T[4], "Good luck, you've got this!")),
      srt((T[0], "İlk iş görüşmen için üç ipucu."), (T[1], "Bir: şirketi önceden araştır."),
          (T[2], "İki: onlara soracağın bir soru hazırla."), (T[3], "Üç: zamanında git, hatta on dakika erken git."),
          (T[4], "Bol şans, başaracaksın!"))),
    o("SRT-ET-3", "en-tr", "altyazi",
      srt((T[0], "This bread costs just 10 lira."), (T[1], "Back home, I'd pay four times that."),
          (T[2], "And it's still warm!")),
      srt((T[0], "Bu ekmek sadece 10 lira."), (T[1], "Benim ülkemde bunun dört katını öderdim."),
          (T[2], "Üstelik hâlâ sıcak!")), sayilar=[["10"]]),
    o("SRT-TE-1", "tr-en", "altyazi",
      srt((T[0], "Bugün size Mardin'in taş evlerini gezdireceğim."), (T[1], "Buradaki evlerin çoğu yüzlerce yıllık."),
          (T[2], "Şu kapıya bakın, el işçiliği inanılmaz."), (T[3], "Hadi içeri girelim.")),
      srt((T[0], "Today I'll take you around the stone houses of Mardin."), (T[1], "Most of the houses here are hundreds of years old."),
          (T[2], "Look at that door — the craftsmanship is incredible."), (T[3], "Let's go inside.")),
      korunacak=["Mardin"]),
    o("SRT-TE-2", "tr-en", "altyazi",
      srt((T[0], "Kahvaltıda en az beş çeşit peynir olmalı."), (T[1], "Bir de mutlaka demlikte çay."),
          (T[2], "Simit olmadan kahvaltı mı olur?"), (T[3], "Afiyet olsun!")),
      srt((T[0], "A proper breakfast needs at least five kinds of cheese."), (T[1], "And tea brewed in a teapot, of course."),
          (T[2], "Can it even be breakfast without simit?"), (T[3], "Enjoy!")),
      desen=[r"(?i)simit|sesame bagel|bagel"]),
    o("SRT-TE-3", "tr-en", "altyazi",
      srt((T[0], "Bu videoyu çekmek tam 3 haftamı aldı."), (T[1], "Kamera iki kez bozuldu, bir kez de yağmura yakalandık."),
          (T[2], "Ama sonuç buna değdi bence."), (T[3], "Siz ne düşünüyorsunuz, yorumlara yazın.")),
      srt((T[0], "Filming this video took me a full 3 weeks."), (T[1], "The camera broke twice, and we got caught in the rain once."),
          (T[2], "But I think the result was worth it."), (T[3], "What do you think? Let me know in the comments.")),
      sayilar=[["3"]]),
]
for a in ALTYAZI:
    a["ek_talimat"] = ALT_TALIMAT

# =========================================================== 3) BİÇİM KORUMA — 8 öğe
BICIM = [
    o("BCM-ET-1", "en-tr", "json",
      '{"welcome_title": "Welcome back, {name}!", "cart_empty": "Your cart is empty.", "items_count": "You have {count} items in your cart.", "checkout_button": "Proceed to checkout"}',
      '{"welcome_title": "Tekrar hoş geldin, {name}!", "cart_empty": "Sepetin boş.", "items_count": "Sepetinde {count} ürün var.", "checkout_button": "Ödemeye geç"}',
      tip="json", ek_talimat="The text is a JSON object: keep every key and every {placeholder} unchanged and translate only the values. Output valid JSON only."),
    o("BCM-ET-2", "en-tr", "html",
      '<p>Our <strong>summer sale</strong> ends on <em>31 August</em>. <a href="https://shop.example/sale">Shop now</a> and save up to 40%.</p>',
      '<p><strong>Yaz indirimimiz</strong> <em>31 Ağustos</em>\'ta sona eriyor. <a href="https://shop.example/sale">Hemen alışverişe başla</a> ve %40\'a varan indirim kazan.</p>',
      tip="html", korunacak=['href="https://shop.example/sale"'], sayilar=[["31"], ["40"]],
      ek_talimat="The text is HTML: keep every tag and attribute exactly as it is and translate only the visible text."),
    o("BCM-ET-3", "en-tr", "markdown",
      "## Getting started\n\n1. Download the app from [our website](https://app.example/download).\n2. Run `setup --quick` in the terminal.\n3. Sign in with your work email.\n\n> **Tip:** You can change the language later in Settings.",
      "## Başlarken\n\n1. Uygulamayı [web sitemizden](https://app.example/download) indirin.\n2. Terminalde `setup --quick` komutunu çalıştırın.\n3. İş e-postanızla giriş yapın.\n\n> **İpucu:** Dili daha sonra Ayarlar'dan değiştirebilirsiniz.",
      tip="markdown", korunacak=["(https://app.example/download)", "`setup --quick`"],
      ek_talimat="The text is Markdown: keep the formatting, links (URLs) and inline code exactly as they are."),
    o("BCM-ET-4", "en-tr", "markdown",
      "| Plan | Price | Storage |\n|---|---|---|\n| Basic | $4/month | 50 GB |\n| Pro | $12/month | 1 TB |",
      "| Paket | Fiyat | Depolama |\n|---|---|---|\n| Temel | Aylık 4 $ | 50 GB |\n| Pro | Aylık 12 $ | 1 TB |",
      tip="markdown", sayilar=[["4"], ["50"], ["12"], ["1"]],
      ek_talimat="The text is a Markdown table: keep the table structure (same rows, columns and separators)."),
    o("BCM-TE-1", "tr-en", "json",
      '{"baslik": "Siparişin yola çıktı!", "aciklama": "{ad}, siparişin {tarih} tarihinde teslim edilecek.", "buton": "Kargomu takip et"}',
      '{"baslik": "Your order is on its way!", "aciklama": "{ad}, your order will be delivered on {tarih}.", "buton": "Track my package"}',
      tip="json", ek_talimat="The text is a JSON object: keep every key and every {placeholder} unchanged and translate only the values. Output valid JSON only."),
    o("BCM-TE-2", "tr-en", "html",
      '<h2>Kampanya Koşulları</h2><ul><li>İndirim yalnızca <b>ilk siparişte</b> geçerlidir.</li><li>Kampanya 15 Ocak\'ta sona erer.</li></ul>',
      '<h2>Campaign Terms</h2><ul><li>The discount is valid only on your <b>first order</b>.</li><li>The campaign ends on 15 January.</li></ul>',
      tip="html", sayilar=[["15"]],
      ek_talimat="The text is HTML: keep every tag and attribute exactly as it is and translate only the visible text."),
    o("BCM-TE-3", "tr-en", "markdown",
      "### Kurulum\n\n- Depoyu klonlayın: `git clone https://git.example/proje.git`\n- Bağımlılıkları yükleyin: `npm install`\n- Ayrıntılar için [belgelere](https://docs.example/tr) bakın.",
      "### Installation\n\n- Clone the repository: `git clone https://git.example/proje.git`\n- Install the dependencies: `npm install`\n- See the [documentation](https://docs.example/tr) for details.",
      tip="markdown", korunacak=["`git clone https://git.example/proje.git`", "`npm install`", "(https://docs.example/tr)"],
      ek_talimat="The text is Markdown: keep the formatting, links (URLs) and inline code exactly as they are."),
    o("BCM-TE-4", "tr-en", "markdown",
      "**Ürün özellikleri**\n- Ağırlık: 1,2 kg\n- Pil ömrü: 18 saate kadar\n- Ekran: 14 inç, 2880×1800\n- Renk seçenekleri: gece mavisi, gümüş",
      "**Product features**\n- Weight: 1.2 kg\n- Battery life: up to 18 hours\n- Display: 14-inch, 2880×1800\n- Colour options: midnight blue, silver",
      tip="markdown", sayilar=[["12"], ["18"], ["14"], ["2880"], ["1800"]],
      ek_talimat="The text is Markdown: keep the formatting exactly as it is."),
]

# =========================================================== 4) TERİM SÖZLÜĞÜ — 8 öğe
def sozluk_talimat(s):
    return "Use this glossary for these terms: " + "; ".join(f"{k} = {v}" for k, v in s.items()) + "."


TERIM = [
    o("TRM-ET-1", "en-tr", "terim",
      "Open the dashboard, create a new workspace and invite your teammates.",
      "Panoyu açın, yeni bir çalışma alanı oluşturun ve ekip arkadaşlarınızı davet edin.",
      sozluk={"dashboard": "pano", "workspace": "çalışma alanı", "teammate": "ekip arkadaşı"}),
    o("TRM-ET-2", "en-tr", "terim",
      "The tenant must give the landlord written notice at least two months before moving out.",
      "Kiracı, taşınmadan en az iki ay önce kiraya verene yazılı bildirimde bulunmalıdır.",
      sozluk={"tenant": "kiracı", "landlord": "kiraya veren", "written notice": "yazılı bildirim"}),
    o("TRM-ET-3", "en-tr", "terim",
      "Every pull request needs one approval before it can be merged into the main branch.",
      "Her birleştirme isteğinin ana dala birleştirilebilmesi için bir onay alması gerekir.",
      sozluk={"pull request": "birleştirme isteği", "approval": "onay", "main branch": "ana dal"}),
    o("TRM-ET-4", "en-tr", "terim",
      "Patients with a referral can book an appointment through the online portal.",
      "Sevki olan hastalar çevrim içi sistem üzerinden randevu alabilir.",
      sozluk={"referral": "sevk", "appointment": "randevu", "online portal": "çevrim içi sistem"}),
    o("TRM-TE-1", "tr-en", "terim",
      "Faturanız abonelik yenilendiğinde e-posta ile gönderilir; iade talepleri 7 gün içinde yapılmalıdır.",
      "Your invoice is emailed when the subscription renews; refund requests must be made within 7 days.",
      sozluk={"fatura": "invoice", "abonelik": "subscription", "iade": "refund"}, sayilar=[["7"]]),
    o("TRM-TE-2", "tr-en", "terim",
      "Kiracı, depozitoyu sözleşme bitiminde eksiksiz geri alır.",
      "The tenant gets the security deposit back in full at the end of the lease.",
      sozluk={"kiracı": "tenant", "depozito": "security deposit", "sözleşme": "lease"}),
    o("TRM-TE-3", "tr-en", "terim",
      "Bu sürümde önbellek temizleme hatası giderildi ve oturum süresi uzatıldı.",
      "In this release, the cache-clearing bug was fixed and the session timeout was extended.",
      sozluk={"sürüm": "release", "önbellek": "cache", "oturum süresi": "session timeout"}),
    o("TRM-TE-4", "tr-en", "terim",
      "Başvuru sahibi, ikametgâh belgesini ve vergi levhasını şubeye teslim etmelidir.",
      "The applicant must submit the proof of residence and the tax registration certificate to the branch.",
      sozluk={"başvuru sahibi": "applicant", "ikametgâh belgesi": "proof of residence", "vergi levhası": "tax registration certificate"}),
]
for t in TERIM:
    t["ek_talimat"] = sozluk_talimat(t["sozluk"])

# =========================================================== 5) UZUN METİN — 4 öğe (referans yok; hakem + kurallar)
UZUN = [
    o("UZN-ET-1", "en-tr", "uzun",
      "When I moved to Türkiye two years ago, I didn't speak a word of Turkish. I could say \"merhaba\" and \"teşekkürler\", and that was about it. My first week, I tried to buy bread and accidentally asked the baker for \"a bread of the day\" — he laughed, corrected me, and gave me an extra simit for free.\n\n"
      "That moment is actually why this channel exists. I realised that most videos about Türkiye are made by tourists who stay for a week. They show the Blue Mosque, a balloon over Cappadocia, maybe a kebab. All great, but that's not daily life. Daily life is the 40-minute ferry commute, arguing with your landlord about the heating, and learning that \"yarın\" doesn't always mean tomorrow.\n\n"
      "So starting this month, I'm making every video in two languages. I'll speak English, but every video will have proper Turkish subtitles, and once a month I'll try to film an episode fully in Turkish. It's going to be messy. My grammar will be wrong, my suffixes will be in the wrong order, and some of you will cringe. That's fine. If you're Turkish and you're watching this, please correct me in the comments — that's how I'll get better.\n\n"
      "Next week: I'm trying to open a bank account with only a residence permit and a lot of patience. Wish me luck.",
      "", korunacak=["merhaba", "teşekkürler", "simit"], sayilar=[["40"]], paragraf=4),
    o("UZN-ET-2", "en-tr", "uzun",
      "Remote Work Policy — Summary\n\n"
      "Employees may work remotely up to three days per week, subject to their manager's approval. Core hours are 10:00 to 16:00 local time; during these hours, employees must be reachable by chat and phone.\n\n"
      "The company will reimburse internet expenses of up to 750 TL per month. Receipts must be submitted through the expense portal by the 5th of the following month. Equipment provided by the company remains company property and must be returned within 10 working days if employment ends.\n\n"
      "Confidential documents must not be printed at home or opened on shared or public computers. Any suspected data breach must be reported to the IT security team within 24 hours.",
      "", sayilar=[["750"], ["5"], ["10"], ["24"], ["16"]], paragraf=4),
    o("UZN-TE-1", "tr-en", "uzun",
      "Bu hafta sonu sizi Karadeniz'e, Rize'nin yaylalarına götürüyorum. Sabah 5'te yola çıktık; çünkü yaylaya giden yol dar ve öğleden sonra sis basınca hiçbir şey görünmüyor. Yolda bir çay bahçesinde durduk. Çay tabii ki Rize çayı, demliği de koca bir semaver.\n\n"
      "Yaylaya vardığımızda bizi ev sahibimiz Hatice Teyze karşıladı. Hatice Teyze otuz yıldır her yaz buraya çıkıyormuş. Kışın şehirde, yazın yaylada yaşıyor. \"Burada telefon çekmez, kafa dinlenir\" dedi ve gerçekten de iki gün boyunca telefonuma neredeyse hiç bakmadım.\n\n"
      "Akşam yemeğinde muhlama yedik. Muhlamayı bilmeyenler için söyleyeyim: mısır unu, tereyağı ve bol peynirle yapılan, uzayan, inanılmaz lezzetli bir yemek. Hatice Teyze tarifini verdi ama \"göz kararı\" dediği için ölçüleri tam yazamadım, kusura bakmayın.\n\n"
      "Videonun sonunda yaylaya nasıl gidebileceğinizi, nerede kalabileceğinizi ve kaça mal olduğunu anlattım. Beğendiyseniz abone olmayı unutmayın, bir sonraki videoda görüşmek üzere!",
      "", korunacak=["Rize", "Hatice"], sayilar=[["5"]], paragraf=4),
    o("UZN-TE-2", "tr-en", "uzun",
      "Sayın Yetkili,\n\n"
      "12 Kasım tarihinde web sitenizden 2.450 TL tutarında bir kahve makinesi satın aldım (sipariş no: 88213). Ürün 18 Kasım'da elime ulaştı; ancak kutu açıldığında makinenin su haznesinin çatlak olduğunu gördüm. Aynı gün müşteri hizmetlerinizi aradım ve bana iki iş günü içinde dönüş yapılacağı söylendi.\n\n"
      "Aradan on gün geçmesine rağmen tarafıma herhangi bir dönüş yapılmamıştır. 6502 sayılı Tüketicinin Korunması Hakkında Kanun kapsamında ayıplı ürünün değiştirilmesini ya da bedelinin iadesini talep ediyorum.\n\n"
      "Talebimin en geç 7 gün içinde yanıtlanmasını, aksi halde tüketici hakem heyetine başvuracağımı bilgilerinize sunarım.\n\n"
      "Saygılarımla,\nDeniz Kalkan",
      "", korunacak=["88213", "6502", "Deniz Kalkan"], sayilar=[["12"], ["2450"], ["18"], ["7"]], paragraf=5),
]

DOSYALAR = {"ceviri": CEVIRI, "ceviri_altyazi": ALTYAZI, "ceviri_bicim": BICIM, "ceviri_terim": TERIM, "ceviri_uzun": UZUN}

if __name__ == "__main__":
    V.mkdir(parents=True, exist_ok=True)
    for ad, liste in DOSYALAR.items():
        ids = [x["id"] for x in liste]
        assert len(ids) == len(set(ids)), ad
        with open(V / f"{ad}.jsonl", "w", encoding="utf-8") as f:
            for x in liste:
                f.write(json.dumps(x, ensure_ascii=False) + "\n")
        print(ad, len(liste))
