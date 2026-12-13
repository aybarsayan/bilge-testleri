"""fatura_json verisini üretir (sentetik, tohumlu)."""
import json, random, sys
from decimal import Decimal, ROUND_HALF_UP
D2 = lambda x: float(Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

rng = random.Random(4207)
CIKIS = sys.argv[1]
AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

KOK = ["Kardelen", "Ilgaz", "Sedef", "Doruk", "Yakamoz", "Pusula", "Erguvan", "Lacivert", "Çınaraltı", "Anadolu Yıldızı",
       "Beyaz Martı", "Gökkuşağı", "Akasya", "Mavi Yelken", "Kuzey Rüzgârı", "Ekin", "Toprak Ana", "Defne", "Altın Başak"]
FAAL = {
    20: [("Ofis Malzemeleri", [("A4 fotokopi kâğıdı (koli)", 640, 980), ("Toner kartuşu", 1450, 3200),
                               ("Klasör", 38, 95), ("Masa lambası", 420, 900)]),
         ("Bilişim Hizmetleri", [("Yazılım bakım hizmeti (aylık)", 4500, 18000), ("Sunucu barındırma", 2500, 9000),
                                 ("Teknik destek saati", 900, 1800)]),
         ("Yapı Market", [("Plastik boya 15 L", 1350, 2400), ("Matkap ucu seti", 260, 640), ("PVC boru 3 m", 95, 210)]),
         ("Temizlik Ürünleri", [("Yüzey temizleyici 5 L", 180, 390), ("Kâğıt havlu (koli)", 420, 780),
                                ("Çöp torbası (rulo)", 45, 120)]),
         ("Matbaacılık", [("Broşür baskısı (1000 adet)", 2200, 6800), ("Kartvizit (kutu)", 350, 900)]),
         ("Elektrik Malzemeleri", [("LED panel armatür", 520, 1300), ("Kablo NYM 3x2,5 (100 m)", 2400, 4800),
                                   ("Sigorta 16 A", 70, 160)])],
    10: [("Catering Hizmetleri", [("Öğle yemeği (kişi)", 210, 420), ("Toplantı ikramı (kişi)", 120, 260)]),
         ("Lokanta İşletmeciliği", [("Grup yemeği menüsü (kişi)", 350, 780), ("Çay-kahve servisi", 40, 95)])],
    1: [("Unlu Mamuller", [("Ekmek (adet)", 10, 18), ("Un 50 kg", 1150, 1650)]),
        ("Gıda Toptan", [("Un 25 kg", 620, 880), ("Ekmek (adet)", 10, 16)])],
}
TUR = ["Tic. Ltd. Şti.", "San. ve Tic. A.Ş.", "Ltd. Şti.", "A.Ş."]
ALICI = ["Yeşilvadi Belediyesi Destek Hizmetleri Müdürlüğü", "Karaçam Lojistik A.Ş.", "Göksu Eğitim Kurumları Ltd. Şti.",
         "Ilgınlı Tekstil San. A.Ş.", "Çamlıbel Hukuk Bürosu", "Kuzeykent Site Yönetimi"]
KISI = ["Selin Hanım", "Murat Bey", "Gülay Hanım", "Ercan Bey", "Nazlı Hanım", "Tamer Bey"]


def para(x, stil):
    tam, kus = f"{x:.2f}".split(".")
    g = ""
    while len(tam) > 3:
        g = "." + tam[-3:] + g
        tam = tam[:-3]
    tr = f"{tam}{g},{kus}"
    if stil == 0:
        return f"{tr} TL"
    if stil == 1:
        return f"₺{tr}"
    if stil == 2:
        return f"{tr} TRY"
    return f"{tr.replace('.', '')} TL"


def tarih_yaz(g, a, y, stil):
    return [f"{g:02d}.{a:02d}.{y}", f"{g} {AYLAR[a - 1]} {y}", f"{y}-{a:02d}-{g:02d}", f"{g:02d}/{a:02d}/{y}"][stil]


def vkn():
    return str(rng.randint(1, 9)) + "".join(str(rng.randint(0, 9)) for _ in range(9))


def uret(i):
    oran = 20 if i % 40 < 28 else (10 if i % 40 < 34 else 1)
    faal, kalemler = rng.choice(FAAL[oran])
    satici = f"{rng.choice(KOK)} {faal} {rng.choice(TUR)}"
    sv, av = vkn(), vkn()
    pre = "".join(rng.choice("ABCDEFGHKLMNPRSTUVYZ") for _ in range(3))
    if rng.random() < 0.7:
        fno = f"{pre}2026{rng.randint(1, 99999):09d}"
    else:
        fno = f"{rng.choice('ABCDEF')}-{rng.randint(1, 999999):06d}"
    g, a = rng.randint(1, 28), rng.randint(1, 11)
    satirlar, ara = [], 0.0
    secim = rng.sample(kalemler, k=min(len(kalemler), rng.randint(1, 3)))
    for ad, lo, hi in secim:
        adet = rng.randint(1, 40) if hi < 500 else rng.randint(1, 6)
        bf = round(rng.uniform(lo, hi), 2)
        tut = D2(Decimal(adet) * Decimal(str(bf)))
        ara = D2(Decimal(str(ara)) + Decimal(str(tut)))
        satirlar.append((ad, adet, bf, tut))
    kdv = D2(Decimal(str(ara)) * oran / 100)
    top = D2(Decimal(str(ara)) + Decimal(str(kdv)))
    ps = rng.randint(0, 3)
    ts = rng.randint(0, 3)
    tarih = tarih_yaz(g, a, 2026, ts)
    vade = tarih_yaz(min(g + 15, 28), a + 1, 2026, ts)
    alici = rng.choice(ALICI)
    irs = f"IRS-{rng.randint(10000, 99999)}"
    ettn = f"{rng.getrandbits(32):08x}-{rng.getrandbits(16):04x}-4{rng.getrandbits(12):03x}-a{rng.getrandbits(12):03x}-{rng.getrandbits(48):012x}"
    kal = "\n".join(f"{ad}   {adet} x {para(bf, ps)}   =  {para(tut, ps)}" for ad, adet, bf, tut in satirlar)
    bicim = i % 6
    if bicim == 0:
        metin = (f"{satici.translate(str.maketrans({'i': 'İ', 'ı': 'I'})).upper()}\nVergi Dairesi: Merkez   VKN: {sv}\n\ne-ARŞİV FATURA\nFatura No: {fno}\n"
                 f"Fatura Tarihi: {tarih}\nETTN: {ettn}\n\nSAYIN\n{alici}\nVKN: {av}\n\n{kal}\n\n"
                 f"Mal Hizmet Toplam Tutarı: {para(ara, ps)}\nHesaplanan KDV (%{oran}): {para(kdv, ps)}\n"
                 f"Vergiler Dahil Toplam Tutar: {para(top, ps)}\nÖdenecek Tutar: {para(top, ps)}\n"
                 f"Son ödeme tarihi: {vade}")
        tur = "fatura"
    elif bicim == 1:
        kisi = rng.choice(KISI)
        metin = (f"Merhaba {kisi},\n\nmuhasebeye girilmesi için faturayı aşağıya yapıştırıyorum, pdf açılmadı bende o "
                 f"yüzden metin olarak kopyaladım. dağınık oldu kusura bakmayın\n\n"
                 f"   Fatura   No :  {fno}     Tarih :{tarih}\nSatıcı : {satici}  (VKN {sv})\n"
                 f"Alıcı: {alici}   VKN/TCKN: {av}\n{kal}\nAra Toplam ..... {para(ara, ps)}\n"
                 f"KDV %{oran} ..... {para(kdv, ps)}\nGENEL TOPLAM ..... {para(top, ps)}\n\n"
                 f"İrsaliye no {irs}, ödemeyi {vade} tarihine kadar yapmamız gerekiyor.\nKolay gelsin")
        tur = "e-posta"
    elif bicim == 2:
        fis = rng.randint(1, 4999)
        z = rng.randint(100, 999)
        metin = (f"{satici}\n{rng.choice(['Cumhuriyet Cad.', 'Atatürk Bulvarı', 'İstasyon Sok.'])} No:{rng.randint(1, 90)}\n"
                 f"V.D. Kordon  V.N. {sv}\nTARİH: {tarih}   SAAT: {rng.randint(9, 20)}:{rng.randint(10, 59)}\n"
                 f"FİŞ NO: {fno}   Z NO: {z}\n" + "\n".join(f"{ad} *{para(tut, 0).replace(' TL', '')}" for ad, _, _, tut in satirlar)
                 + f"\nARA TOPLAM *{para(ara, 0).replace(' TL', '')}\nTOPKDV (%{oran}) *{para(kdv, 0).replace(' TL', '')}\n"
                 f"TOPLAM *{para(top, 0).replace(' TL', '')}\nNAKİT *{para(top, 0).replace(' TL', '')}\nMALİ FİŞ")
        tur = "fiş/makbuz"
    elif bicim == 3:
        metin = (f"{alici.split(' Müdürlüğü')[0]} Satın Alma Birimine\n\n"
                 f"{satici} (VKN: {sv}) tarafından kurumumuza {tarih} tarihinde düzenlenen {fno} numaralı faturada "
                 f"teslim edilen ürünlerin bir kısmı kusurlu çıkmıştır. Faturada mal ve hizmet bedeli {para(ara, ps)}, "
                 f"%{oran} oranında KDV {para(kdv, ps)} olmak üzere toplam {para(top, ps)} yazılıdır. "
                 f"Kusurlu ürünlerin iadesi ve fatura bedelinin buna göre düzeltilmesi için gereğini arz ederim.\n\n"
                 f"Kurum VKN: {av}\nİrsaliye: {irs}")
        tur = "dilekçe"
    elif bicim == 4:
        metin = (f"SATICI:{satici}|VKN:{sv}|   FATURA NO:{fno} | DÜZENLEME TARİHİ:{tarih} | "
                 f"ALICI:{alici} VKN:{av} |  " + " | ".join(f"{ad} {adet}ad {para(tut, ps)}" for ad, adet, _, tut in satirlar)
                 + f" | MATRAH {para(ara, ps)} | KDV(%{oran}) {para(kdv, ps)} |TOPLAM {para(top, ps)}| VADE {vade}")
        tur = "fatura (tek satır)"
    else:
        metin = (f"---------- İletilen ileti ----------\nKimden: muhasebe@{rng.choice(['ornekfirma', 'tedarikci-ornek'])}.com.tr\n"
                 f"Konu: {fno} nolu faturanız\n\nSayın yetkili, {alici} adına kesilen faturanın özeti aşağıdadır.\n\n"
                 f"| Satıcı | {satici} |\n| Satıcı VKN | {sv} |\n| Fatura No | {fno} |\n| Tarih | {tarih} |\n"
                 f"| Sipariş No | SP-{rng.randint(100000, 999999)} |\n| Matrah | {para(ara, ps)} |\n"
                 f"| KDV Oranı | %{oran} |\n| KDV Tutarı | {para(kdv, ps)} |\n| Toplam | {para(top, ps)} |\n\n"
                 f"Alıcı VKN: {av}\nSaygılarımızla")
        tur = "e-posta (iletilen)"
    beklenen = {"satici": satici, "vkn": sv, "fatura_no": fno, "tarih": f"{g:02d}.{a:02d}.2026",
                "ara_toplam": ara, "kdv_orani": oran, "kdv": kdv, "toplam": top}
    return {"id": f"FATURA-{i + 1:02d}", "belge_turu": tur, "metin": metin, "dogru": beklenen,
            "alici_vkn": av}


satirlar = [uret(i) for i in range(40)]
rng.shuffle(satirlar)
for k, s in enumerate(satirlar):
    s["id"] = f"FATURA-{k + 1:02d}"
with open(CIKIS, "w", encoding="utf-8") as f:
    for s in satirlar:
        f.write(json.dumps(s, ensure_ascii=False) + "\n")
print(len(satirlar), "belge")
