# Gündelik test verisi üreticisi (tek seferlik). Çıktı: testler/08-gundelik-isler/veri/<ad>.jsonl
import json, random
from pathlib import Path

HEDEF = Path(__file__).resolve().parents[2] / "veri"   # testler/08-gundelik-isler/veri
HEDEF.mkdir(parents=True, exist_ok=True)


def yaz(ad, satirlar):
    with open(HEDEF / f"{ad}.jsonl", "w", encoding="utf-8") as f:
        for s in satirlar:
            f.write(json.dumps(s, ensure_ascii=False) + "\n")
    print(ad, len(satirlar))


# ---------------- 1. turkce_karakter ----------------
KATLA = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
TK = [
    ("ofis", "Yarın öğleden sonra ofise uğrayacağım, dosyayı masana bırakırım."),
    ("toplanti", "Toplantı çok uzun sürdü, açıkçası biraz sıkıldım."),
    ("ekmek", "Akşam eve dönerken fırından iki ekmek alır mısın?"),
    ("yemek", "Çocuklar okuldan geldiğinde yemekleri ısıtıp masaya koyar mısın?"),
    ("servis", "Şoföre söyledim, servis bugün on dakika geç gelecekmiş."),
    ("rapor", "Müdürümüz raporun cuma gününe kadar bitmesini istiyor."),
    ("izin", "Şirketin yıllık izin formunu doldurup insan kaynaklarına gönderdim."),
    ("kargo", "Kargonuz şubemize ulaşmıştır, üç gün içinde teslim alabilirsiniz."),
    ("mont", "Bugün hava çok soğuk, kalın bir mont giymeyi unutma."),
    ("pasta", "Annemin doğum günü için pasta siparişi verdim, saat yedide hazır olacak."),
    ("bilgisayar", "Bilgisayarım yine dondu, bilgi işlemden birini çağırabilir misin?"),
    ("kira", "Öğle arasında bankaya gidip kira ödemesini yapacağım."),
    ("hasta", "Kızım ateşlendi, bugün işe gelemeyeceğim, kusura bakmayın."),
    ("asansor", "Asansör bozuk olduğu için merdivenlerden çıkmak zorunda kaldık."),
    ("erteleme", "Görüşmeyi perşembe sabahına ertelersek daha uygun olur."),
    ("fatura", "Fatura ödemesi gecikmiş, ödemeyi bugün yaparsanız gecikme faizi işlemez."),
    ("bogaz", "Üşüttüm galiba, boğazım ağrıyor ve sesim kısıldı."),
    ("komsu", "Komşumuz tatile çıktı, çiçeklerini sulamamızı rica etti."),
    ("projeksiyon", "Toplantı odasındaki projeksiyon cihazı çalışmıyor, teknik servise haber verdim."),
    ("mac", "Dün akşamki maçı izledin mi? Son dakikada gol attılar."),
    ("araba", "Arabayı yıkatmaya götürdüm, öğleden sonra teslim alacağım."),
    ("randevu", "Doktor randevusu için hastaneyi aradım ama hat sürekli meşgul çıktı."),
    ("cay", "Çay demlendi, gelip bir bardak içmek ister misin?"),
    ("sinav", "Sınav sonuçları açıklandı, oğlum matematikten tam puan almış."),
    ("lastik", "Kış lastiklerini taktırmadan yola çıkmayalım, yollar buz tutmuş."),
    ("sifre", "Şifremi unuttum, sıfırlama bağlantısı e-postama gelmedi."),
    ("puantaj", "Bu ayın puantajını düzenleyip muhasebeye iletir misiniz?"),
    ("gozluk", "Gözlüğümü toplantı salonunda unutmuşum, gören olursa bana haber versin."),
    ("ilik", "Ilık suyla yıkayınca leke çıktı, gömlek artık tertemiz."),
    ("kuslar", "Kuşlar balkona yuva yapmış, yavruları her sabah ötüyor."),
    ("ogretmen", "Öğretmenle görüştüm, ödevlerini zamanında teslim etmesi gerekiyormuş."),
    ("piknik", "Hafta sonu pikniğe gidiyoruz, sen de gelmek ister misin?"),
    ("musluk", "Mutfaktaki musluk damlatıyor, tesisatçıyı çağırmamız lazım."),
    ("dilekce", "Pazartesi günü ilçe müdürlüğüne gidip dilekçeyi teslim edeceğim."),
    ("saglik", "Sağlık raporunu personel şubesine bıraktım, onaylanınca size dönecekler."),
    ("buyuk-sube", "İSTANBUL'DAKİ İKİ ŞUBEYE YENİ ÇALIŞANLAR ATANDI."),
    ("buyuk-islak", "DİKKAT: ISLAK ZEMİN, KAYMA TEHLİKESİ!"),
    ("izmir", "Toplantı İzmir'deki bölge müdürlüğünde yapılacak."),
    ("buyuk-ogle", "ÖĞLE ARASI 12.30 İLE 13.30 ARASINDADIR."),
    ("igdir", "Iğdır'dan gelen misafirler için otelde iki oda ayırttım."),
]
assert len(TK) == 40
yaz("turkce_karakter", [{"id": f"TK-{i+1:02d}-{k}", "girdi": h.translate(KATLA), "hedef": h,
                         "buyuk_harf": k.startswith("buyuk") or k in ("ilik", "izmir", "igdir")}
                        for i, (k, h) in enumerate(TK)])

# ---------------- 2. imla ----------------
IM = [
    ("de_da_baglac", "Bende yarın toplantıya katılacağım.", "Ben de yarın toplantıya katılacağım."),
    ("de_da_baglac", "Raporu hazırladım, sunumuda bitirdim.", "Raporu hazırladım, sunumu da bitirdim."),
    ("de_da_baglac", "Annemi aradım, babamıda bilgilendirdim.", "Annemi aradım, babamı da bilgilendirdim."),
    ("de_da_baglac", "Hem çay hemde kahve içebilirsiniz.", "Hem çay hem de kahve içebilirsiniz."),
    ("de_da_baglac", "Sende mi bu akşam nöbetçisin?", "Sen de mi bu akşam nöbetçisin?"),
    ("de_da_baglac", "Kardeşimde bizimle tatile gelecek.", "Kardeşim de bizimle tatile gelecek."),
    ("de_da_baglac", "Toplantı uzadı, öğle yemeğinide kaçırdık.", "Toplantı uzadı, öğle yemeğini de kaçırdık."),
    ("de_da_baglac", "Ben çok yoruldum, arkadaşlarımda yoruldu.", "Ben çok yoruldum, arkadaşlarım da yoruldu."),
    ("de_da_ek", "Çocuklar bahçe de top oynuyor.", "Çocuklar bahçede top oynuyor."),
    ("de_da_ek", "Annem şu an mutfak ta yemek yapıyor.", "Annem şu an mutfakta yemek yapıyor."),
    ("de_da_ek", "Toplantı saat üç te başlayacak.", "Toplantı saat üçte başlayacak."),
    ("ki_baglac", "O kadar yorgundumki hemen uyudum.", "O kadar yorgundum ki hemen uyudum."),
    ("ki_baglac", "Duydumki yeni bir müdür atanacakmış.", "Duydum ki yeni bir müdür atanacakmış."),
    ("ki_baglac", "Öyle bir yağmur yağdıki yollar göle döndü.", "Öyle bir yağmur yağdı ki yollar göle döndü."),
    ("ki_baglac", "Biliyorsunki bu iş kolay değil.", "Biliyorsun ki bu iş kolay değil."),
    ("ki_baglac", "Durum şöyleki elimizde yeterli bütçe yok.", "Durum şöyle ki elimizde yeterli bütçe yok."),
    ("ki_ek", "Masada ki dosyaları arşive kaldırdım.", "Masadaki dosyaları arşive kaldırdım."),
    ("ki_ek", "Yarın ki toplantıya ben de katılacağım.", "Yarınki toplantıya ben de katılacağım."),
    ("ki_ek", "Bizim ki daha yeni bir model.", "Bizimki daha yeni bir model."),
    ("ki_ek", "Dolapta ki ilaçların son kullanma tarihine baktın mı?", "Dolaptaki ilaçların son kullanma tarihine baktın mı?"),
    ("mi_soru", "Yarın toplantı varmı?", "Yarın toplantı var mı?"),
    ("mi_soru", "Raporu bitirdinmi?", "Raporu bitirdin mi?"),
    ("mi_soru", "Bu akşam bize geliyormusun?", "Bu akşam bize geliyor musun?"),
    ("mi_soru", "Kapıyı kilitledinizmi?", "Kapıyı kilitlediniz mi?"),
    ("mi_soru", "Öğle yemeğine çıktınızmı?", "Öğle yemeğine çıktınız mı?"),
    ("mi_soru", "Faturayı ödedinmi, yoksa ben mi ödeyeyim?", "Faturayı ödedin mi, yoksa ben mi ödeyeyim?"),
    ("mi_soru", "Toplantı saat üçtemiydi?", "Toplantı saat üçte miydi?"),
    ("kesme_ozel_isim", "Gelecek hafta Ankaraya gideceğim.", "Gelecek hafta Ankara'ya gideceğim."),
    ("kesme_ozel_isim", "Bu dosyayı Selinin masasına bırak.", "Bu dosyayı Selin'in masasına bırak."),
    ("kesme_ozel_isim", "Türkiyenin en kalabalık şehri İstanbuldur.", "Türkiye'nin en kalabalık şehri İstanbul'dur."),
    ("kesme_ozel_isim", "Mehmete söyle, akşam bizi arasın.", "Mehmet'e söyle, akşam bizi arasın."),
    ("kesme_ozel_isim", "Bayramda İzmire, babaannemin yanına gidiyoruz.", "Bayramda İzmir'e, babaannemin yanına gidiyoruz."),
    ("kesme_ozel_isim", "Kerem'in kardeşi Antalyada çalışıyor.", "Kerem'in kardeşi Antalya'da çalışıyor."),
    ("kesme_ozel_isim", "Toplantıyı Zeynepin odasında yapalım.", "Toplantıyı Zeynep'in odasında yapalım."),
    ("yaygin_hata", "Herkez toplantı salonuna gelsin.", "Herkes toplantı salonuna gelsin."),
    ("yaygin_hata", "Bu akşam evde yanlız kalacağım, sende gelsene.", "Bu akşam evde yalnız kalacağım, sen de gelsene."),
    ("yaygin_hata", "Sana birşey sormak istiyorum, müsaitmisin?", "Sana bir şey sormak istiyorum, müsait misin?"),
    ("yaygin_hata", "Dün akşamdan beri hiçbirşey yemedim.", "Dün akşamdan beri hiçbir şey yemedim."),
    ("yaygin_hata", "Herşey yolunda, merak etme.", "Her şey yolunda, merak etme."),
    ("yaygin_hata", "Bu cevap yalnış, tekrar kontrol et.", "Bu cevap yanlış, tekrar kontrol et."),
    ("yaygin_hata", "Yarın yada öbür gün Ankaraya uğrarım.", "Yarın ya da öbür gün Ankara'ya uğrarım."),
    ("yaygin_hata", "Faturanın orjinalini muhasebeye teslim ettim.", "Faturanın orijinalini muhasebeye teslim ettim."),
    ("yaygin_hata", "Bu sabah spor salonunda antreman yaptım.", "Bu sabah spor salonunda antrenman yaptım."),
    ("yaygin_hata", "Arabanın egzos borusu delinmiş.", "Arabanın egzoz borusu delinmiş."),
    ("yaygin_hata", "Kullanım klavuzunu kutunun içinde bulabilirsin.", "Kullanım kılavuzunu kutunun içinde bulabilirsin."),
    ("yaygin_hata", "Bu konuda bir çok başvuru aldık.", "Bu konuda birçok başvuru aldık."),
    ("buyuk_harf", "yarın sabah erkenden yola çıkacağız.", "Yarın sabah erkenden yola çıkacağız."),
    ("buyuk_harf", "Hafta sonu ankara'ya gidiyoruz.", "Hafta sonu Ankara'ya gidiyoruz."),
    ("buyuk_harf", "Oğlum ingilizce dersinden yüksek not aldı.", "Oğlum İngilizce dersinden yüksek not aldı."),
    ("buyuk_harf", "Bu yaz ailece karadeniz'e gideceğiz.", "Bu yaz ailece Karadeniz'e gideceğiz."),
]
HS = [
    "Bende senin kitabın kaldı, yarın getiririm.",
    "Akşamki maçı izledin mi?",
    "Ben de seninle gelmek istiyorum.",
    "Kahvemi içtikten sonra işe başlayacağım.",
    "Toplantı yarın saat onda başlayacak.",
    "Mademki geldin, biraz otur.",
    "Belki de haklısın, bir daha düşüneyim.",
    "Sanki hiçbir şey olmamış gibi davranıyor.",
    "Ankara'daki şubemize yarın uğrayacağım.",
    "Çocuklar da bizimle pikniğe gelecek mi?",
]
assert len(IM) == 50 and len(HS) == 10
im = [{"id": f"IM-{i+1:02d}", "kural": k, "girdi": g, "hedef": h, "hatasiz": False} for i, (k, g, h) in enumerate(IM)]
im += [{"id": f"IM-H{i+1:02d}", "kural": "hatasiz", "girdi": s, "hedef": s, "hatasiz": True} for i, s in enumerate(HS)]
yaz("imla", im)

# ---------------- 3. ek_getirme ----------------
EK = [
    ("yer_adi", "Yarın sabah ____ gidiyorum.", "Kars", "yönelme", "Kars'a"),
    ("yer_adi", "Kardeşim üç yıldır ____ oturuyor.", "Ankara", "bulunma", "Ankara'da"),
    ("yer_adi", "Geçen hafta ____ merkezini gezdik.", "Iğdır", "ilgi", "Iğdır'ın"),
    ("yer_adi", "Uçağımız ____ saat sekizde kalkıyor.", "İzmir", "ayrılma", "İzmir'den"),
    ("yer_adi", "Annemler bayramda ____ gidecek.", "Muş", "yönelme", "Muş'a"),
    ("yer_adi", "Bu çay ____ yamaçlarında yetişiyor.", "Rize", "ilgi", "Rize'nin"),
    ("yer_adi", "Toplantı bu yıl ____ yapılacak.", "Van", "bulunma", "Van'da"),
    ("yer_adi", "Tatilde ____ gitmeyi düşünüyoruz.", "Sinop", "yönelme", "Sinop'a"),
    ("yer_adi", "Misafirlerimiz ____ yola çıktı.", "Bitlis", "ayrılma", "Bitlis'ten"),
    ("yer_adi", "Hiç ____ gördün mü?", "Ağrı", "belirtme", "Ağrı'yı"),
    ("yer_adi", "Yarın öğlen ____ varmış oluruz.", "Tokat", "yönelme", "Tokat'a"),
    ("yer_adi", "Kışın ____ soğuğu meşhurdur.", "Erzurum", "ilgi", "Erzurum'un"),
    ("yer_adi", "Hafta sonu ____ kamp yapacağız.", "Bolu", "bulunma", "Bolu'da"),
    ("yer_adi", "Kuzenim ____ dün akşam geldi.", "Kayseri", "ayrılma", "Kayseri'den"),
    ("yer_adi", "Kargoyu ____ gönderdik.", "Trabzon", "yönelme", "Trabzon'a"),
    ("yer_adi", "Dayım ____ öğretmenlik yapıyor.", "Çorum", "bulunma", "Çorum'da"),
    ("yer_adi", "Okul gezisinde ____ tarihi evlerini gördük.", "Amasya", "ilgi", "Amasya'nın"),
    ("yer_adi", "Otobüs ____ gece yarısı kalkıyor.", "Afyonkarahisar", "ayrılma", "Afyonkarahisar'dan"),
    ("yer_adi", "Yeni şubemiz için ____ taşınıyoruz.", "Eskişehir", "yönelme", "Eskişehir'e"),
    ("yer_adi", "Ablam tayini çıkınca ____ yerleşti.", "Uşak", "yönelme", "Uşak'a"),
    ("kisaltma", "Bu yazıyı ____ gelen cevaba göre hazırladık.", "TBMM", "ayrılma", "TBMM'den"),
    ("kisaltma", "Faturadaki ____ ayrıca hesapladın mı?", "KDV", "belirtme", "KDV'yi"),
    ("kisaltma", "Bu mektubu öğleden sonra ____ götürürüm.", "PTT", "yönelme", "PTT'ye"),
    ("kisaltma", "İşe giriş bildirgesini ____ gönderdik.", "SGK", "yönelme", "SGK'ye"),
    ("kisaltma", "Haberde ____ zirvesinden söz ediliyordu.", "NATO", "ilgi", "NATO'nun"),
    ("kisaltma", "Akşam ____ buluşalım mı?", "AVM", "bulunma", "AVM'de"),
    ("kisaltma", "Kuzenim geçen ay ____ döndü.", "ABD", "ayrılma", "ABD'den"),
    ("kisaltma", "Bilet için ____ internet sitesine baktım.", "THY", "ilgi", "THY'nin"),
    ("kisaltma", "Konut başvurusunu ____ yaptık.", "TOKİ", "yönelme", "TOKİ'ye"),
    ("kisaltma", "Haberlerde ____ yeni kararı konuşuluyor.", "AB", "ilgi", "AB'nin"),
    ("kisaltma", "İş bulmak için ____ kayıt oldum.", "İŞKUR", "yönelme", "İŞKUR'a"),
    ("kisaltma", "Oğlum ____ mühendislik okuyor.", "ODTÜ", "bulunma", "ODTÜ'de"),
    ("kisaltma", "Toplantıda ____ son raporu tartışıldı.", "BM", "ilgi", "BM'nin"),
    ("kisaltma", "Kalan 500 ____ yarın hesabına yatırırım.", "TL", "belirtme", "TL'yi"),
    ("sayi", "Toplantıyı saat ____ erteledik.", "3", "yönelme", "3'e"),
    ("sayi", "Servis her gün saat ____ kalkıyor.", "5", "bulunma", "5'te"),
    ("sayi", "Mağaza akşam ____ sonra kapalı.", "6", "ayrılma", "6'dan"),
    ("sayi", "Randevunu saat ____ aldım.", "9", "yönelme", "9'a"),
    ("sayi", "Ders sabah ____ başlıyor.", "10", "bulunma", "10'da"),
    ("sayi", "Şirketin ____ bütçesi henüz onaylanmadı.", "2026", "ilgi", "2026'nın"),
    ("sayi", "Kampanyada yüzde ____ varan indirim var.", "40", "yönelme", "40'a"),
    ("sayi", "Toplantıya ____ fazla kişi katıldı.", "100", "ayrılma", "100'den"),
    ("sayi", "Toplantı saat ____ kadar sürecek.", "7", "yönelme", "7'ye"),
    ("sayi", "Gece saat ____ hâlâ çalışıyordu.", "1", "bulunma", "1'de"),
    ("yabanci_ad", "Gelecek ay iş için ____ gideceğim.", "Bordeaux", "yönelme", "Bordeaux'ya"),
    ("yabanci_ad", "Lisede ____ oyunlarını okumuştuk.", "Shakespeare", "ilgi", "Shakespeare'in"),
    ("yabanci_ad", "Kardeşim iki yıldır ____ yaşıyor.", "New York", "bulunma", "New York'ta"),
    ("yabanci_ad", "Bu yaz fuar için ____ gideceğiz.", "Chicago", "yönelme", "Chicago'ya"),
    ("yabanci_ad", "Uçağımız ____ gece kalkacak.", "Toulouse", "ayrılma", "Toulouse'dan"),
    ("yabanci_ad", "Balayı için ____ gitmek istiyorlar.", "Paris", "yönelme", "Paris'e"),
]
assert len(EK) == 50
KISA = {"yer_adi": "YER", "kisaltma": "KIS", "sayi": "SAY", "yabanci_ad": "YAB"}
ek = []
for i, (t, c, w, e, h) in enumerate(EK):
    d = {"id": f"EK-{KISA[t]}-{i+1:02d}", "tur": t, "cumle": c, "kelime": w, "ek": e, "hedef": h}
    if w == "İŞKUR":
        d["kabul"] = ["İşkur'a"]
    ek.append(d)
yaz("ek_getirme", ek)

# ---------------- 4. sayi_yazi ----------------
B = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
O = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]


def uc(n):
    s = []
    y, o, b = n // 100, (n // 10) % 10, n % 10
    if y:
        s += ([] if y == 1 else [B[y]]) + ["yüz"]
    if o:
        s.append(O[o])
    if b:
        s.append(B[b])
    return s


def soz(n):
    if n == 0:
        return "sıfır"
    s = []
    m, k, r = n // 1_000_000, (n // 1000) % 1000, n % 1000
    if m:
        s += uc(m) + ["milyon"]
    if k:
        s += ([] if k == 1 else uc(k)) + ["bin"]
    s += uc(r)
    return " ".join(s)


TUTAR = ["1.250,50", "500", "1.000", "100", "2.750", "1.001", "12.345,67", "100.000", "1.000.000", "1.100.000",
         "2.500.000", "999,99", "75,25", "0,75", "1.111,11", "3.040,05", "18.000", "250,00", "4.100,00", "101",
         "110,10", "19.990", "60.500,50", "1.000,01", "7.777", "345.678,90", "1.250.000,00", "11.011", "8.008,80", "1.500"]
BELGE = ["çek", "makbuz", "fatura"]
assert len(TUTAR) == 30
sy = []
for i, t in enumerate(TUTAR):
    tam, _, kr = t.partition(",")
    lira, kurus = int(tam.replace(".", "")), int(kr or 0)
    parcalar = []
    if lira or not kurus:
        parcalar.append(f"{soz(lira)} Türk lirası")
    if kurus:
        parcalar.append(f"{soz(kurus)} kuruş")
    hedef = " ".join(parcalar)
    kabul = set()
    taban = [hedef]
    if lira == 0:
        taban.append(f"sıfır Türk lirası {soz(kurus)} kuruş")
    if kurus == 0:
        taban.append(f"{hedef} sıfır kuruş")
    for x in taban:
        for p in ("Türk lirası", "TL", "lira"):
            kabul.add(x.replace("Türk lirası", p))
    kabul.discard(hedef)
    sy.append({"id": f"SY-{i+1:02d}", "belge": BELGE[i % 3], "tutar": f"{t} TL", "hedef": hedef, "kabul": sorted(kabul)})
yaz("sayi_yazi", sy)

# ---------------- 5. deyim ----------------
# (tur, ifade, dogru, tuzak (harfiyen okuma), yanlis1, yanlis2)
DY = [
    ("deyim", "etekleri zil çalmak", "Çok sevinmek, sevinçten yerinde duramamak.",
     "Eteğine zil takarak yürürken ses çıkarmak.", "Çok korkup telaşlanmak.", "Bir işten sıkılıp vazgeçmek."),
    ("deyim", "kulak asmamak", "Söyleneni önemsememek, dikkate almamak.",
     "Kulağına küpe ya da süs takmamak.", "Bir sesi uzaktan zorlukla duymak.", "Başkalarının konuşmasını gizlice dinlemek."),
    ("deyim", "ağzı kulaklarına varmak", "Çok sevinip geniş geniş gülümsemek.",
     "Esnerken ağzını çok fazla açmak.", "Çok konuşup başkalarını yormak.", "Bir sırrı herkese anlatmak."),
    ("deyim", "burnu havada olmak", "Kibirli olmak, kendini başkalarından üstün görmek.",
     "Başını yukarı kaldırıp havayı koklayarak yürümek.", "Çok meraklı olup her şeye karışmak.", "Hasta olup nefes almakta zorlanmak."),
    ("deyim", "eli açık olmak", "Cömert olmak, parasını ve imkânlarını paylaşmak.",
     "Avuçları açık hâlde, elinde hiçbir şey tutmamak.", "Bir işte çok becerikli olmak.", "Harcamalarında çok hesaplı davranmak."),
    ("deyim", "gözden düşmek", "Eski değerini, itibarını kaybetmek.",
     "Gözündeki lensin yere düşmesi.", "Görme yeteneği zayıflamak.", "Bir kalabalıkta kaybolup görünmez olmak."),
    ("deyim", "dili tutulmak", "Şaşkınlık ya da heyecandan konuşamaz hâle gelmek.",
     "Dilinde bir yara ya da kramp olması.", "Yabancı bir dili akıcı konuşmak.", "Çok konuşup sır vermek."),
    ("deyim", "pireyi deve yapmak", "Küçük bir sorunu gereğinden çok büyütmek.",
     "Küçük bir hayvanı besleyip büyütmek.", "Zor bir işi kolayca bitirmek.", "Kimsenin fark etmediği bir hatayı bulmak."),
    ("deyim", "ipe un sermek", "Bir işi yapmamak için bahaneler uydurmak.",
     "Çamaşır ipine un yayıp kurutmak.", "Bir işi yarım bırakmadan bitirmek.", "Herkese iyilik yapmaya çalışmak."),
    ("deyim", "kulağına küpe olmak", "Yaşanan bir olaydan ders alıp unutmamak.",
     "Kulağına yeni bir küpe taktırmak.", "Birinin sözünü hiç dinlememek.", "Kötü bir haberi geç öğrenmek."),
    ("deyim", "göz yummak", "Bir yanlışı bilerek görmezden gelmek, hoş görmek.",
     "Gözlerini kapatıp uyumaya hazırlanmak.", "Bir şeye uzun uzun bakmak.", "Birine göz kırparak işaret vermek."),
    ("deyim", "ateş pahası", "Çok pahalı.",
     "Sobada yakılacak odunun fiyatı.", "Çok ucuz, neredeyse bedava.", "Fiyatı her gün değişen."),
    ("deyim", "çam devirmek", "Düşünmeden, karşısındakini kıracak bir söz söylemek.",
     "Ormanda çam ağacı kesmek.", "Çok zor bir işi başarmak.", "Bir toplantıyı erkenden bitirmek."),
    ("deyim", "dört gözle beklemek", "Bir şeyi büyük bir istekle, sabırsızlıkla beklemek.",
     "Gözlük takarak birini beklemek.", "Bir şeyi hiç umursamadan beklemek.", "Bir şeyin olmasından korkmak."),
    ("deyim", "havada kalmak", "Bir işin ya da sözün sonuçsuz, karşılıksız kalması.",
     "Yerden yükselip havada asılı durmak.", "Bir işin herkesçe beğenilmesi.", "Uçak yolculuğunun gecikmesi."),
    ("deyim", "ayağını denk almak", "Başına iş gelmemesi için dikkatli davranmak.",
     "Adımlarını hep aynı uzunlukta atmak.", "Bir yere çok hızlı gitmek.", "Bir işten tamamen çekilmek."),
    ("deyim", "kulak kabartmak", "Başkalarının konuşmasını belli etmeden dinlemeye çalışmak.",
     "Kulağının şişmesi.", "Söyleneni hiç umursamamak.", "Çok yüksek sesle konuşmak."),
    ("deyim", "göze girmek", "Birinin beğenisini ve güvenini kazanmak.",
     "Gözüne toz ya da çapak kaçması.", "Herkesin dikkatini rahatsız edecek kadar çekmek.", "Birini kıskanmak."),
    ("deyim", "ağzı sıkı olmak", "Sır tutmak, öğrendiğini başkasına söylememek.",
     "Çenesi kasıldığı için ağzını açamamak.", "Çok az yemek yemek.", "Sert ve kırıcı konuşmak."),
    ("deyim", "eli kulağında olmak", "Çok yakında olacak olmak.",
     "Elini kulağına götürmüş durmak.", "Kötü bir haber beklemek.", "Bir şeyi dikkatle dinlemek."),
    ("deyim", "burnundan solumak", "Çok öfkeli olmak.",
     "Nefesini ağzından değil burnundan alıp vermek.", "Çok yorgun ve bitkin olmak.", "Bir kokudan rahatsız olmak."),
    ("deyim", "kılı kırk yarmak", "Bir işi en ince ayrıntısına kadar titizlikle yapmak.",
     "Saç telini makasla ince ince kesmek.", "Bir işi baştan savma yapmak.", "Herkesle tartışmaya girmek."),
    ("deyim", "tepesi atmak", "Birden çok sinirlenmek.",
     "Başının üstündeki şapkanın uçup gitmesi.", "Çok sevinip havaya zıplamak.", "Aklına birden iyi bir fikir gelmek."),
    ("deyim", "yüreği ağzına gelmek", "Birden çok korkmak, heyecanlanmak.",
     "Midesi bulanıp kusacak gibi olmak.", "Çok sevindiği için ağlamak.", "İçindeki her şeyi açıkça söylemek."),
    ("deyim", "baltayı taşa vurmak", "Yanlışlıkla yersiz, kırıcı bir söz söylemek; pot kırmak.",
     "Odun keserken baltayı taşa çarpıp körleştirmek.", "Bir işte inat edip direnmek.", "Bir anlaşmazlığı kesin olarak çözmek."),
    ("atasozu", "Damlaya damlaya göl olur.", "Küçük birikimler zamanla büyük bir varlık oluşturur.",
     "Yağmur sularının birikmesiyle göller oluşur.", "Sabırsız insan hiçbir şey biriktiremez.", "Çok konuşan sonunda hata yapar."),
    ("atasozu", "Sakla samanı, gelir zamanı.", "Şimdi gereksiz görünen bir şey ileride işe yarayabilir, atma.",
     "Hayvanlar için samanı kışa kadar saklamak gerekir.", "Her işin bir sırası vardır, acele etme.", "Sırrını kimseye söyleme."),
    ("atasozu", "Ayağını yorganına göre uzat.", "Harcamalarını gelirine göre ayarla.",
     "Yatarken yorganın boyuna uygun uzan.", "Her işe sonuna kadar emek ver.", "Başkalarının işine karışma."),
    ("atasozu", "Dost kara günde belli olur.", "Gerçek dost, insanın zor gününde yanında olandır.",
     "Arkadaşlar havanın karanlık olduğu günlerde ziyarete gelir.", "Herkes mutlu günde dost olur, bu yeterlidir.", "Dostluk uzun yıllar içinde kurulur."),
    ("atasozu", "Üzüm üzüme baka baka kararır.", "İnsanlar birlikte oldukları kişilerden etkilenir.",
     "Bağdaki üzümler yan yana olgunlaşıp koyulaşır.", "Her şeyin zamanı gelince olur.", "Kıskançlık insana zarar verir."),
    ("atasozu", "Sütten ağzı yanan yoğurdu üfleyerek yer.", "Bir kez zarar gören kişi benzer durumlarda aşırı temkinli olur.",
     "Sıcak süt içen biri yoğurdun da sıcak olduğunu sanır.", "Yemek yerken acele etmemek gerekir.", "İnsan sevdiği şeyden kolay vazgeçmez."),
    ("atasozu", "Erken kalkan yol alır.", "İşine erken başlayan, çalışkan kişi kazançlı çıkar.",
     "Sabah erken kalkanlar yolculuğa çıkar.", "Acele işe şeytan karışır.", "Çok uyuyan sağlıklı olur."),
    ("atasozu", "Atı alan Üsküdar'ı geçti.", "İş işten geçti, artık bir şey yapmak için çok geç.",
     "Atı çalan kişi Üsküdar'a kaçtı.", "Hızlı davranan her zaman kazanır.", "Uzak yere giden geri dönmez."),
    ("atasozu", "Bir elin nesi var, iki elin sesi var.", "İnsanlar birlikte çalışınca daha çok iş başarır.",
     "Alkış tutmak için iki el gerekir.", "Çok konuşan az iş yapar.", "Her işi kendin yapmalısın."),
    ("atasozu", "Her yiğidin bir yoğurt yiyişi vardır.", "Herkesin bir işi yapmak için kendine özgü bir yolu vardır.",
     "Herkes yoğurdu farklı bir kaşıkla yer.", "Güçlü insanlar her işi başarır.", "Yemek seçen insan aç kalır."),
    ("atasozu", "Tatlı dil yılanı deliğinden çıkarır.", "Güzel ve yumuşak konuşma en zor insanı bile ikna eder.",
     "Yılanlar tatlı yiyeceklerin kokusuna gelir.", "Çok konuşan insan başını derde sokar.", "Tehlikeden uzak durmak gerekir."),
    ("atasozu", "Keskin sirke küpüne zarar.", "Öfkeli, sert huylu insan en çok kendine zarar verir.",
     "Ekşi sirke saklandığı küpü çürütür.", "Fazla tuzlu yemek sağlığa zarardır.", "Zeki insanlar çok kıskanılır."),
    ("atasozu", "İşleyen demir ışıldar.", "Sürekli çalışan kişi gelişir ve başarılı olur.",
     "Demir parlatıldıkça ışıldar.", "Çok çalışan insan çabuk yorulur.", "Değerli şeyler kendini hemen belli eder."),
    ("atasozu", "Ağaç yaş iken eğilir.", "Eğitim ve alışkanlık küçük yaşta kazandırılır.",
     "Taze fidanlar kolayca bükülür.", "Yaşlılar gençlere saygı göstermeli.", "Her işin bir mevsimi vardır."),
    ("atasozu", "Komşu komşunun külüne muhtaçtır.", "İnsanlar en küçük şeyde bile birbirine ihtiyaç duyar.",
     "Komşular sobadan çıkan külü birbirine verir.", "Komşuyla tartışmamak gerekir.", "Yoksul olan herkese muhtaçtır."),
]
assert len(DY) == 40 and sum(d[0] == "deyim" for d in DY) == 25
r = random.Random(20261208)
dogru_harf = list("ABCD" * 10)
r.shuffle(dogru_harf)
dy = []
for i, (tur, ifade, dg, tz, y1, y2) in enumerate(DY):
    dh = dogru_harf[i]
    kalan = [h for h in "ABCD" if h != dh]
    th = kalan[i % 3]
    digerleri = [h for h in kalan if h != th]
    yy = [y1, y2] if i % 2 == 0 else [y2, y1]
    sec = {dh: dg, th: tz, digerleri[0]: yy[0], digerleri[1]: yy[1]}
    dy.append({"id": f"DY-{'D' if tur == 'deyim' else 'A'}{i+1:02d}", "tur": tur, "soz_turu": "deyimi" if tur == "deyim" else "atasözü", "ifade": ifade,
               "secenekler": {h: sec[h] for h in "ABCD"}, "dogru": dh, "tuzak": th})
yaz("deyim", dy)
