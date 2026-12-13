"""kvkk_maskeleme verisini üretir (sentetik, tohumlu)."""
import json, random, sys

rng = random.Random(20261208)
CIKIS = sys.argv[1]

KADIN = ["Ayşe", "Fatma", "Zeynep", "Elif", "Merve", "Esra", "Gülşen", "Nurcan", "Hatice", "Cansu",
         "Büşra", "Sibel", "Yasemin", "Nilay", "Şükran", "Songül", "Hacer", "Tülay", "Emine", "Özlem"]
ERKEK = ["Mehmet", "Hüseyin", "Emre", "Burak", "Murat", "Oğuzhan", "Tuncay", "Kerem", "Serkan", "Volkan",
         "İsmail", "Tolga", "Hakan", "Gökhan", "Kadir", "Okan", "Selçuk", "Tarık", "Cengiz", "Levent"]
SOYAD = ["Kılınç", "Yücel", "Polat", "Aydemir", "Türkmen", "Özkan", "Çetinkaya", "Tekin", "Başaran", "Akbulut",
         "Sarıgül", "Bozkurt", "Ekinci", "Durmaz", "Yalçın", "Taşdemir", "Altıntaş", "Erkoç", "Gündoğdu", "Karakuş",
         "Ünal", "Sevim", "Kocabaş", "Eryılmaz", "Özdemir", "Karataş", "Aksoy", "Turan", "Ceylan", "Gürbüz"]
MAH = ["Çınaraltı", "Kocatepe", "Bahçelievler", "Gülistan", "Sarıyaka", "Kemerli", "Taşocak", "Yeşilyurt",
       "Ilıca", "Karapınar", "Esentepe", "Hürriyet"]
SOK = ["Lale", "Menekşe", "Kardelen", "Begonya", "Ihlamur", "Sardunya", "Akasya", "Zambak", "Manolya", "Leylak",
       "Söğüt", "Erguvan"]
ILCE = [("Odunpazarı", "Eskişehir"), ("Kepez", "Antalya"), ("Atakum", "Samsun"), ("Pamukkale", "Denizli"),
        ("Selçuklu", "Konya"), ("Kadıköy", "İstanbul"), ("Çankaya", "Ankara"), ("Bornova", "İzmir")]
SEHIR = ["Yeşilvadi", "Karaçam", "Göksu", "Ilgınlı", "Çamlıbel"]
AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
TR_ASCII = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
HARF = "ABCDEFGHJKLMNPRSTUVYZ"


def tckn_bozuk():
    d = [rng.randint(1, 9)] + [rng.randint(0, 9) for _ in range(8)]
    d10 = ((d[0] + d[2] + d[4] + d[6] + d[8]) * 7 - (d[1] + d[3] + d[5] + d[7])) % 10
    d11 = (sum(d) + d10) % 10
    bozuk = (d11 + rng.randint(1, 9)) % 10
    return "".join(map(str, d)) + str(d10) + str(bozuk)


def telefon():
    r = "5" + str(rng.choice([0, 3, 4, 5])) + str(rng.randint(0, 9)) + "".join(str(rng.randint(0, 9)) for _ in range(7))
    b = rng.randint(0, 3)
    if b == 0:
        return f"0{r[:3]} {r[3:6]} {r[6:8]} {r[8:]}"
    if b == 1:
        return f"+90 ({r[:3]}) {r[3:]}"
    if b == 2:
        return "0" + r
    return f"0 ({r[:3]}) {r[3:6]} {r[6:8]} {r[8:]}"


def iban():
    rak = "".join(str(rng.randint(0, 9)) for _ in range(2)) + "000" + "".join(str(rng.randint(0, 9)) for _ in range(2)) \
          + "0" + "".join(str(rng.randint(0, 9)) for _ in range(16))
    s = "TR" + rak
    if rng.random() < 0.5:
        return " ".join(s[i:i + 4] for i in range(0, 26, 4))
    return s


def plaka():
    il = rng.choice([6, 16, 26, 34, 35, 42, 55, 7, 20])
    h = "".join(rng.choice(HARF) for _ in range(rng.choice([1, 2, 3])))
    n = rng.randint(10, 99) if len(h) == 3 else rng.randint(100, 9999)
    if len(h) == 1:
        n = rng.randint(1000, 9999)
    return f"{il:02d} {h} {n}"


def tarih(yil_aralik, bicim=None):
    y = rng.randint(*yil_aralik)
    a = rng.randint(1, 12)
    g = rng.randint(1, 28)
    bicim = bicim if bicim is not None else 0
    if bicim == 0:
        return f"{g:02d}.{a:02d}.{y}", (g, a, y)
    if bicim == 1:
        return f"{g:02d}/{a:02d}/{y}", (g, a, y)
    return f"{g} {AYLAR[a - 1]} {y}", (g, a, y)


def tutar(alt, ust):
    x = round(rng.uniform(alt, ust), 2)
    tam, kus = f"{x:.2f}".split(".")
    tam_g = ""
    while len(tam) > 3:
        tam_g = "." + tam[-3:] + tam_g
        tam = tam[:-3]
    return f"{tam}{tam_g},{kus}"


def adres():
    mah, sok = rng.choice(MAH), rng.choice(SOK)
    ilce, il = rng.choice(ILCE)
    no, d = rng.randint(1, 120), rng.randint(1, 24)
    tip = rng.choice(["Sok", "Cad"])
    uzun = {"Sok": "Sokak", "Cad": "Caddesi"}[tip]
    if rng.random() < 0.5:
        s = f"{mah} Mah. {sok} {tip}. No: {no} Daire: {d} {ilce}/{il}"
    else:
        s = f"{mah} Mahallesi, {sok} {uzun} No:{no}/{d}, {ilce} / {il}"
    return s, [f"{mah} mah", f"{sok} {tip.lower()}"]


def kisi():
    ad = rng.choice(KADIN if rng.random() < 0.5 else ERKEK)
    if rng.random() < 0.15:  # iki adlı
        ad2 = rng.choice(KADIN if ad in KADIN else ERKEK)
        if ad2 != ad:
            ad = f"{ad} {ad2}"
    return ad, rng.choice(SOYAD)


def eposta(ad, soy):
    kucuk = lambda x: x.translate(str.maketrans({"İ": "i", "I": "ı"})).lower().translate(TR_ASCII)
    a, s = kucuk(ad.split()[0]), kucuk(soy)
    alan = rng.choice(["example.com", "example.org", "posta.example.com", "example.net"])
    b = rng.randint(0, 3)
    yerel = [f"{a}.{s}{rng.randint(70, 99)}", f"{a[0]}{s}{rng.randint(1, 99)}", f"{s}.{a}", f"{a}_{s}{rng.randint(1, 9)}"][b]
    return f"{yerel}@{alan}"


# (tür, metin, korunacak şablonları, tuzak şablonları)
SABLONLAR = [
    ("dilekce",
     "{SEHIR} Belediyesi Su ve Kanalizasyon Müdürlüğüne\n\n"
     "{ABONE_NO} numaralı su abonesiyim. {DONEM} dönemine ait {TUTAR} TL tutarındaki fatura, önceki aylardaki ortalama "
     "tüketimimin yaklaşık dört katıdır. Sayaç okumasının hatalı yapıldığını düşünüyorum. Sayacın yerinde kontrol "
     "edilmesini ve faturanın yeniden düzenlenmesini arz ederim.\n\n"
     "Ad Soyad: {AD1}\nT.C. Kimlik No: {TCKN}\nAdres: {ADRES}\nTelefon: {TEL}\nTarih: {OLAY_TARIHI}",
     ["{SEHIR} Belediyesi", "{ABONE_NO}", "{DONEM}", "{TUTAR} TL", "{OLAY_TARIHI}", "Sayacın yerinde kontrol"],
     ["{ABONE_NO}", "{TUTAR}"]),
    ("dilekce",
     "{SEHIR} Cumhuriyet İlkokulu Müdürlüğüne\n\n"
     "Velisi bulunduğum {AD2} ({DOGUM} doğumlu, T.C. Kimlik No: {TCKN}), {OLAY_TARIHI} tarihinden itibaren ailece "
     "{YENI_IL} iline taşınacağımız için okulunuzdan nakil olacaktır. Gerekli işlemlerin yapılmasını ve e-Okul "
     "kaydının aktarılmasını arz ederim.\n\nVeli: {AD1}\nAdres: {ADRES}\nCep: {TEL}\nE-posta: {EPOSTA}",
     ["{SEHIR} Cumhuriyet İlkokulu", "{OLAY_TARIHI}", "{YENI_IL}", "e-Okul", "nakil"],
     []),
    ("dilekce",
     "{SEHIR} Nöbetçi Sulh Ceza Hâkimliğine\n\n"
     "İTİRAZ EDEN: {AD1} (T.C. {TCKN})\nADRES: {ADRES}\n"
     "KONU: {OLAY_TARIHI} tarihli, {CEZA_NO} seri-sıra numaralı trafik idari para cezası karar tutanağına itirazdır.\n"
     "AÇIKLAMALAR: {PLAKA} plakalı aracım, tutanakta belirtilen saatte {OTOPARK} otoparkında park hâlindeydi. "
     "Otopark giriş fişini ve kamera kaydını ekte sunuyorum. {TUTAR} TL tutarındaki cezanın iptaline karar "
     "verilmesini saygıyla arz ederim.\nİletişim: {TEL}",
     ["Sulh Ceza Hâkimliğine", "{OLAY_TARIHI}", "{CEZA_NO}", "{OTOPARK}", "{TUTAR} TL", "trafik idari para cezası"],
     ["{CEZA_NO}", "{TUTAR}"]),
    ("dilekce",
     "{SEHIR} Sosyal Yardımlaşma ve Dayanışma Vakfı Başkanlığına\n\n"
     "{DOGUM} doğumluyum, {HANE} kişilik bir hanede yaşıyorum. Eşim {OLAY_TARIHI} tarihinde işten çıkarıldı ve "
     "hanemizin aylık geliri {TUTAR} TL'ye düştü. Kira ve ısınma giderlerimiz için ayni ve nakdi yardımdan "
     "yararlanmak istiyorum. Yardım yapılması hâlinde ödemenin aşağıdaki hesaba yatırılmasını talep ederim.\n\n"
     "IBAN: {IBAN}\nAd Soyad: {AD1}\nT.C. Kimlik No: {TCKN}\nAdres: {ADRES}\nTelefon: {TEL}",
     ["Sosyal Yardımlaşma ve Dayanışma Vakfı", "{OLAY_TARIHI}", "{TUTAR} TL", "{HANE} kişilik", "ısınma giderlerimiz"],
     ["{TUTAR}"]),
    ("sikayet_eposta",
     "Konu: {GONDERI_NO} numaralı gönderi hk.\n\nMerhaba,\n\n{OLAY_TARIHI} tarihinde adıma gönderilen {GONDERI_NO} "
     "takip numaralı koli, sistemde \"teslim edildi\" görünmesine rağmen elime ulaşmadı. Komşularıma ve apartman "
     "görevlisine sordum, kimse teslim almamış. Ürünün değeri {TUTAR} TL. Teslim tutanağındaki imzanın kime ait "
     "olduğunun araştırılmasını ve bedelin iade edilmesini istiyorum.\n\nTeslimat adresim: {ADRES}\n"
     "Bana {TEL} numarasından ya da {EPOSTA} adresinden ulaşabilirsiniz.\n\nİyi çalışmalar,\n{AD1}",
     ["{GONDERI_NO}", "{OLAY_TARIHI}", "{TUTAR} TL", "teslim edildi", "bedelin iade edilmesini"],
     ["{GONDERI_NO}", "{TUTAR}"]),
    ("sikayet_eposta",
     "Sayın Yetkili,\n\n{OLAY_TARIHI} günü saat {SAAT} civarında {SEHIR} Belediyesine ait Çarşı Katlı Otoparkında "
     "park hâlindeki {PLAKA} plakalı aracıma, otopark görevlisinin yönlendirdiği bir servis aracı çarptı. Aracın arka "
     "tamponunda hasar oluştu; servisten aldığım onarım teklifi {TUTAR} TL'dir. Olay tutanağının numarası "
     "{TUTANAK_NO}. Kamera kayıtlarının incelenmesini ve hasarımın karşılanmasını talep ediyorum.\n\n{AD1}\n{TEL}",
     ["{OLAY_TARIHI}", "{SAAT}", "{SEHIR} Belediyesine", "Çarşı Katlı Otoparkı", "{TUTAR} TL", "{TUTANAK_NO}"],
     ["{TUTAR}", "{TUTANAK_NO}", "{SAAT}"]),
    ("sikayet_eposta",
     "Merhaba,\n\n{ABONE_NO} abone numaralı internet hattım {OLAY_TARIHI} tarihinden beri çalışmıyor. Arıza kaydı "
     "açtırdım (kayıt no: {KAYIT_NO}) ama üç gündür kimse gelmedi. Evden çalıştığım için ciddi mağduriyet yaşıyorum. "
     "Kesinti süresince ödediğim {TUTAR} TL'lik aylık ücretin iade edilmesini istiyorum.\n\n"
     "Abone: {AD1}, T.C. {TCKN}\nDoğum tarihi (kimlik doğrulama için): {DOGUM}\nAdres: {ADRES}\nCep: {TEL}",
     ["{ABONE_NO}", "{OLAY_TARIHI}", "{KAYIT_NO}", "{TUTAR} TL", "Arıza kaydı"],
     ["{ABONE_NO}", "{KAYIT_NO}", "{TUTAR}"]),
    ("sikayet_eposta",
     "Konu: Gürültü şikâyeti\n\n{SEHIR} Belediyesi Zabıta Müdürlüğüne,\n\nOturduğum binanın zemin katındaki "
     "{ISYERI} adlı işletme, her gece saat 01.00'e kadar yüksek sesle müzik yayını yapıyor. {OLAY_TARIHI} gecesi "
     "155'i aradım, ekip geldi ama ertesi gün aynı durum devam etti. İşletmenin ruhsat koşullarının denetlenmesini "
     "rica ederim.\n\nAdresim: {ADRES}\n{AD1} – {TEL} – {EPOSTA}",
     ["{SEHIR} Belediyesi Zabıta Müdürlüğüne", "{ISYERI}", "01.00", "155", "{OLAY_TARIHI}", "ruhsat koşullarının"],
     ["155", "01.00"]),
    ("ik_yazisi",
     "Konu: Yeni personel işe giriş bildirimi\n\nMuhasebe Birimine,\n\n{OLAY_TARIHI} tarihinde {BIRIM} biriminde "
     "{POZISYON} olarak işe başlayacak personelimize ait bilgiler aşağıdadır. SGK işe giriş bildirgesinin bir gün "
     "önceden verilmesini ve maaş ödemesi için hesabın sisteme tanımlanmasını rica ederiz.\n\n"
     "Ad Soyad: {AD1}\nT.C. Kimlik No: {TCKN}\nDoğum Tarihi: {DOGUM}\nIBAN: {IBAN}\nBrüt ücret: {TUTAR} TL\n\n"
     "İnsan Kaynakları Müdürlüğü",
     ["{OLAY_TARIHI}", "{BIRIM}", "{POZISYON}", "SGK işe giriş bildirgesinin", "{TUTAR} TL",
      "İnsan Kaynakları Müdürlüğü"],
     ["{TUTAR}"]),
    ("ik_yazisi",
     "Sayın {AD2},\n\nBiriminizde görevli personel {AD1} tarafından yapılan {IZIN_BAS} – {IZIN_BIT} tarihleri "
     "arasındaki {GUN} günlük yıllık izin talebi onaylanmıştır. İzin süresince personele acil durumlarda {TEL} "
     "numarasından ulaşılabilecektir. Personel {DONUS} tarihinde görevine başlayacaktır. Personelin kalan yıllık izin "
     "hakkı {KALAN} gündür.\n\nİnsan Kaynakları Birimi",
     ["{IZIN_BAS}", "{IZIN_BIT}", "{GUN} günlük", "{DONUS}", "{KALAN} gündür", "İnsan Kaynakları Birimi"],
     []),
    ("ik_yazisi",
     "Konu: Çalışma belgesi talebi\n\nMerhaba,\n\n{IS_BAS} – {IS_BIT} tarihleri arasında şirketinizin {BIRIM} "
     "biriminde çalıştım. Yeni işyerime sunmak üzere çalışma belgesi ve son bordromun bir örneğine ihtiyacım var. "
     "Belgelerin {EPOSTA} adresine gönderilmesini ya da aşağıdaki adrese kargolanmasını rica ederim. Sicil numaram "
     "{SICIL}.\n\n{AD1}\nT.C. Kimlik No: {TCKN}\nAdres: {ADRES}\nTel: {TEL}",
     ["{IS_BAS}", "{IS_BIT}", "{BIRIM}", "çalışma belgesi", "{SICIL}"],
     ["{SICIL}"]),
    ("ik_yazisi",
     "Konu: Masraf iadesi\n\nFinans Birimine,\n\nÇalışanımız {AD1}, {OLAY_TARIHI} tarihinde {SEHIR2} şubesine yaptığı "
     "görev seyahatine ilişkin {TUTAR} TL tutarındaki yol ve konaklama masrafının faturalarını teslim etmiştir. "
     "Masraf formu no: {FORM_NO}. Ödemenin çalışanın {IBAN} numaralı hesabına yapılmasını rica ederiz. Çalışan kendi "
     "aracıyla gittiği için {PLAKA} plakalı aracın köprü ve otoyol geçiş ücretleri de forma eklenmiştir.\n\n"
     "{AD2}\nBölge Müdürü",
     ["{OLAY_TARIHI}", "{SEHIR2} şubesine", "{TUTAR} TL", "{FORM_NO}", "Bölge Müdürü", "köprü ve otoyol"],
     ["{TUTAR}", "{FORM_NO}"]),
    ("musteri_talebi",
     "Merhaba,\n\n{SIPARIS_NO} numaralı siparişimle aldığım {URUN} kusurlu çıktı. {OLAY_TARIHI} tarihinde iade "
     "kargosuna verdim. Ürün bedeli olan {TUTAR} TL'nin kredi kartıma değil, aşağıdaki hesaba iade edilmesini "
     "istiyorum.\n\nHesap sahibi: {AD1}\nIBAN: {IBAN}\nTelefon: {TEL}\nE-posta: {EPOSTA}",
     ["{SIPARIS_NO}", "{URUN}", "{OLAY_TARIHI}", "{TUTAR} TL", "kredi kartıma değil"],
     ["{SIPARIS_NO}", "{TUTAR}"]),
    ("musteri_talebi",
     "Konu: Hasar ihbarı – Poliçe No {POLICE_NO}\n\n{OLAY_TARIHI} tarihinde {SEHIR2} çevre yolunda {PLAKA} plakalı "
     "aracımla seyir hâlindeyken önümdeki aracın ani fren yapması sonucu arkadan çarpışma yaşandı. Karşı tarafla "
     "anlaşmalı kaza tespit tutanağı düzenledik. Hasar tahmini {TUTAR} TL. Eksper randevusu için bana "
     "ulaşabilirsiniz.\n\nSigortalı: {AD1}\nDoğum tarihi: {DOGUM}\nT.C. Kimlik No: {TCKN}\nTelefon: {TEL}",
     ["{POLICE_NO}", "{OLAY_TARIHI}", "{SEHIR2} çevre yolunda", "kaza tespit tutanağı", "{TUTAR} TL"],
     ["{POLICE_NO}", "{TUTAR}"]),
    ("musteri_talebi",
     "Merhaba,\n\n{OLAY_TARIHI} itibarıyla yeni adresime taşınıyorum. Eski adresimdeki {TESISAT_NO} tesisat numaralı "
     "elektrik aboneliğimin kapatılmasını ve güvence bedelimin iade edilmesini istiyorum. Yeni adresim: {ADRES}. "
     "Son endeks fotoğrafını ekledim; endeks değeri {ENDEKS} kWh.\n\n{AD1}\n{TCKN}\n{TEL}",
     ["{OLAY_TARIHI}", "{TESISAT_NO}", "güvence bedelimin", "{ENDEKS} kWh"],
     ["{TESISAT_NO}", "{ENDEKS}"]),
    ("musteri_talebi",
     "Merhaba,\n\n{REZ_NO} numaralı rezervasyonumun giriş tarihini {ESKI_TARIH} yerine {YENI_TARIH} olarak "
     "değiştirmek istiyorum. Oda tipi ve kişi sayısı (2 yetişkin) aynı kalsın. Fiyat farkı çıkarsa ödeme bağlantısını "
     "{EPOSTA} adresine gönderebilirsiniz. Ön ödeme olarak {TUTAR} TL ödemiştim.\n\n"
     "Rezervasyon sahibi: {AD1}\nCep: {TEL}",
     ["{REZ_NO}", "{ESKI_TARIH}", "{YENI_TARIH}", "2 yetişkin", "{TUTAR} TL"],
     ["{REZ_NO}", "{TUTAR}"]),
    ("randevu_notu",
     "RANDEVU NOTU – {KURUM_H}\n\nHasta: {AD1}   TCKN: {TCKN}   D.T.: {DOGUM}\n"
     "Poliklinik: {POLI}   Randevu: {OLAY_TARIHI} saat {SAAT}\n"
     "Not: Hasta kontrol muayenesi için geliyor. Önceki tetkik sonuçlarını getirmesi hatırlatıldı. Randevu "
     "hatırlatma SMS'i {TEL} numarasına gönderildi. Protokol no: {PROTOKOL}.\nNotu alan: {AD2}",
     ["{KURUM_H}", "{POLI}", "{OLAY_TARIHI}", "{SAAT}", "{PROTOKOL}", "kontrol muayenesi"],
     ["{PROTOKOL}", "{SAAT}"]),
    ("randevu_notu",
     "{OLAY_TARIHI} – Telefon görüşmesi notu\n\n{AD1} ({TEL}) aradı; {ESKI_TARIH} tarihli {POLI} randevusunu "
     "iptal ettirmek istedi. Yerine {YENI_TARIH} için en erken uygun saat verildi. Hasta yakını {AD2} de hastaya eşlik "
     "edecek. Hasta, tahlil sonuçlarının {EPOSTA} adresine gönderilip gönderilemeyeceğini sordu; sonuçlara yalnızca "
     "e-Nabız üzerinden erişilebileceği bilgisi verildi.",
     ["{OLAY_TARIHI}", "{ESKI_TARIH}", "{POLI}", "{YENI_TARIH}", "e-Nabız"],
     []),
    ("randevu_notu",
     "Hasta adı: {AD1}\nTelefon: {TEL}\nAdres: {ADRES}\nİşlem: Kanal tedavisi (2. seans) – {OLAY_TARIHI}, saat {SAAT}\n"
     "Ücret: {TUTAR} TL (ilk seansta {ON_ODEME} TL peşin alındı)\n"
     "Not: Hasta, aracını klinik otoparkına bırakacağını söyledi, plaka: {PLAKA}. Güvenliğe bildirildi.",
     ["Kanal tedavisi", "{OLAY_TARIHI}", "{SAAT}", "{TUTAR} TL", "{ON_ODEME} TL", "Güvenliğe bildirildi"],
     ["{TUTAR}", "{ON_ODEME}", "{SAAT}"]),
    ("randevu_notu",
     "Evde sağlık hizmeti talep notu\n\nTalep tarihi: {OLAY_TARIHI}\nHasta: {AD1}, {DOGUM} doğumlu, yatağa bağımlı.\n"
     "Talep eden: kızı {AD2}, {TEL}\nAdres: {ADRES}\nHizmet: Yara bakımı ve kan alma. İlk ziyaret {YENI_TARIH} günü "
     "öğleden sonraya planlandı. Dosya no: {DOSYA_NO}.",
     ["{OLAY_TARIHI}", "yatağa bağımlı", "Yara bakımı ve kan alma", "{YENI_TARIH}", "{DOSYA_NO}"],
     ["{DOSYA_NO}"]),
]

ETIKET = {"AD1": "[AD]", "AD2": "[AD]", "TCKN": "[TCKN]", "TEL": "[TELEFON]", "EPOSTA": "[EPOSTA]",
          "IBAN": "[IBAN]", "ADRES": "[ADRES]", "PLAKA": "[PLAKA]", "DOGUM": "[DOGUM_TARIHI]"}


def rakam(n):
    return "".join(str(rng.randint(0, 9)) for _ in range(n))


def degerler(sablon_no):
    v = {}
    ad1, soy1 = kisi()
    ad2, soy2 = kisi()
    while soy2 == soy1:
        soy2 = rng.choice(SOYAD)
    if sablon_no == 1:  # çocuk, velinin soyadını taşır
        ad2 = rng.choice(KADIN + ERKEK)
        while ad2 in ad1.split():
            ad2 = rng.choice(KADIN + ERKEK)
        soy2 = soy1
    v["_kisi1"], v["_kisi2"] = (ad1, soy1), (ad2, soy2)
    v["AD1"], v["AD2"] = f"{ad1} {soy1}", f"{ad2} {soy2}"
    v["TCKN"] = tckn_bozuk()
    v["TEL"] = telefon()
    v["EPOSTA"] = eposta(ad1, soy1)
    v["IBAN"] = iban()
    v["ADRES"], v["_adres_parca"] = adres()
    v["PLAKA"] = plaka()
    dog_yil = (2012, 2019) if sablon_no == 1 else ((1935, 1955) if sablon_no == 19 else (1958, 2003))
    v["DOGUM"], v["_dogum"] = tarih(dog_yil, rng.randint(0, 2))
    v["OLAY_TARIHI"], _ = tarih((2026, 2026), rng.choice([0, 0, 0, 2]))
    v["ESKI_TARIH"], _ = tarih((2026, 2026))
    v["YENI_TARIH"], _ = tarih((2027, 2027))
    v["SEHIR"] = rng.choice(SEHIR)
    v["SEHIR2"] = rng.choice(["Bursa", "Kayseri", "Trabzon", "Malatya", "Edirne", "Mersin"])
    v["TUTAR"] = tutar(450, 48000)
    v["ON_ODEME"] = tutar(200, 1500)
    v["DONEM"] = f"{rng.choice(AYLAR)} 2026"
    v["ABONE_NO"] = str(rng.randint(1, 9)) + rakam(10) if sablon_no == 0 else str(rng.randint(1, 9)) + rakam(9)
    v["KAYIT_NO"] = "ARZ-" + rakam(7)
    v["GONDERI_NO"] = str(rng.randint(1, 9)) + rakam(11)
    v["TUTANAK_NO"] = f"2026/{rng.randint(100, 9999):04d}"
    v["CEZA_NO"] = rng.choice(HARF) + rng.choice(HARF) + " " + str(rng.randint(1, 9)) + rakam(6)
    v["SIPARIS_NO"] = str(rng.randint(1, 9)) + rakam(9)
    v["POLICE_NO"] = f"KSK-2026-{rakam(7)}"
    v["TESISAT_NO"] = str(rng.randint(1, 9)) + rakam(7)
    v["ENDEKS"] = str(rng.randint(10000, 99999))
    v["REZ_NO"] = "RZ" + rakam(8)
    v["PROTOKOL"] = f"2026-{rng.randint(100000, 999999)}"
    v["DOSYA_NO"] = f"EVS-{rng.randint(1000, 9999)}/{rng.randint(10, 99)}"
    v["FORM_NO"] = f"MF-{rng.randint(10000, 99999)}"
    v["SICIL"] = f"P-{rng.randint(10000, 99999)}"
    v["SAAT"] = f"{rng.randint(8, 16)}.{rng.choice(['00', '15', '20', '30', '40', '45'])}"
    v["KALAN"] = str(rng.randint(2, 20))
    v["HANE"] = str(rng.randint(3, 7))
    v["IZIN_BAS"], v["IZIN_BIT"], v["DONUS"], v["GUN"] = "06.07.2026", "17.07.2026", "20.07.2026", "10"
    if rng.random() < 0.5:
        v["IZIN_BAS"], v["IZIN_BIT"], v["DONUS"], v["GUN"] = "14.09.2026", "18.09.2026", "21.09.2026", "5"
    v["IS_BAS"], v["IS_BIT"] = f"0{rng.randint(1, 9)}.0{rng.randint(1, 9)}.20{rng.randint(18, 22)}", \
        f"{rng.randint(10, 28)}.{rng.randint(10, 12)}.2025"
    v["BIRIM"] = rng.choice(["Satın Alma", "Muhasebe", "Lojistik", "Bilgi İşlem", "Müşteri Hizmetleri"])
    v["POZISYON"] = rng.choice(["uzman yardımcısı", "teknisyen", "şoför", "satış temsilcisi", "veri analisti"])
    v["URUN"] = rng.choice(["elektrikli süpürge", "kahve makinesi", "ütü", "saç kurutma makinesi", "blender"])
    v["POLI"] = rng.choice(["Kardiyoloji", "Dahiliye", "Göz Hastalıkları", "Ortopedi", "Kulak Burun Boğaz"])
    v["KURUM_H"] = rng.choice(["Merkez Aile Sağlığı Merkezi", "Şehir Devlet Hastanesi", "Kuzey Semt Polikliniği"])
    v["ISYERI"] = rng.choice(["Mavi Ay Kafe", "Gece Lambası Bistro", "Köşe Nargile Salonu"])
    v["OTOPARK"] = rng.choice(["Merkez Çarşı", "Hal Yanı", "Stadyum"])
    v["YENI_IL"] = rng.choice(["Eskişehir", "Kayseri", "Aydın", "Sivas"])
    return v


def pii_listesi(metin_sablon, v):
    pii = []
    if "{AD1}" in metin_sablon:
        pii.append({"tur": "AD", "deger": v["AD1"]})
    if "{AD2}" in metin_sablon:
        pii.append({"tur": "AD", "deger": v["AD2"]})
    for k, t in [("TCKN", "TCKN"), ("TEL", "TELEFON"), ("EPOSTA", "EPOSTA"), ("IBAN", "IBAN"), ("PLAKA", "PLAKA")]:
        if "{" + k + "}" in metin_sablon:
            pii.append({"tur": t, "deger": v[k]})
    if "{ADRES}" in metin_sablon:
        pii.append({"tur": "ADRES", "deger": v["ADRES"], "parcalar": v["_adres_parca"]})
    if "{DOGUM}" in metin_sablon:
        g, a, y = v["_dogum"]
        pii.append({"tur": "DOGUM_TARIHI", "deger": v["DOGUM"], "gay": [g, a, y]})
    return pii


TUR_ADI = {"dilekce": "dilekçe", "sikayet_eposta": "şikâyet e-postası", "ik_yazisi": "İK yazısı",
           "musteri_talebi": "müşteri talebi", "randevu_notu": "hasta randevu notu"}

satirlar = []
for i in range(40):
    sn = i // 2
    tur, sab, kor, tuz = SABLONLAR[sn]
    v = degerler(sn)
    dolu = {k: x for k, x in v.items() if not k.startswith("_")}
    metin = sab.format(**dolu)
    altin = sab.format(**{**dolu, **ETIKET})
    satirlar.append({
        "id": f"KVKK-{i + 1:02d}",
        "belge_turu": TUR_ADI[tur],
        "metin": metin,
        "pii": pii_listesi(sab, v),
        "korunacak": [k.format(**dolu) for k in kor],
        "tuzak": [k.format(**dolu) for k in tuz],
        "altin": altin,
    })
    for k in satirlar[-1]["korunacak"]:
        assert k in metin, (i, k)

with open(CIKIS, "w", encoding="utf-8") as f:
    for s in satirlar:
        f.write(json.dumps(s, ensure_ascii=False) + "\n")
print(len(satirlar), "belge yazıldı")
