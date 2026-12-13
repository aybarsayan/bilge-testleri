import json, datetime as dt, calendar, sys
EPOK = dt.date(1899, 12, 30)
BUGUN = dt.date(2026, 12, 8)
def seri(s): return float((dt.date.fromisoformat(s) - EPOK).days)
def d(s): return dt.date.fromisoformat(s)

O = []
def ek(id, soru, bf, altin, yanlis, sayfalar, testler, alternatifler=()):
    O.append({"id": id, "soru": soru, "beklenen_fonksiyonlar": bf, "altin": altin, "alternatifler": list(alternatifler),
              "yanlis": yanlis, "sayfalar": sayfalar, "testler": testler})

# 01
B = [1200, 800, 1000, 1500, 950, 3000, 1001, 400, 999, 2500]
ek("XL-01-EGERSAY", "B2:B11 aralığındaki satış tutarlarından 1000'den büyük olanların sayısını bul.",
   ["EĞERSAY", "ÇOKEĞERSAY", "TOPLAÇARPIM"], '=EĞERSAY(B2:B11;">1000")', '=EĞERSAY(B2:B11;">=1000")',
   {"Sayfa1": {"B": ["Satış"] + B}}, [{"beklenen": sum(1 for x in B if x > 1000)}],
   ['=ÇOKEĞERSAY(B2:B11;">1000")', '=TOPLAÇARPIM(--(B2:B11>1000))', '=EĞERSAY(B:B;">1000")'])
# 02
per = {"A": ["Ad Soyad", "Murat Ekinci", "Selin Aydın", "Burak Tan", "Gizem Oral"],
       "B": ["Birim", "Muhasebe", "İnsan Kaynakları", "Bilgi İşlem", "Satın Alma"],
       "C": ["Maaş", 42000, 45500, 51000, 39800]}
ek("XL-02-DUSEYARA", "A2'deki ad soyad için Personel sayfasından maaşı getir. Personel sayfasında A sütununda ad soyad, C sütununda maaş var.",
   ["DÜŞEYARA", "ÇAPRAZARA", "İNDİS"], "=DÜŞEYARA(A2;Personel!A:C;3;YANLIŞ)", "=DÜŞEYARA(A2;Personel!A:C;2;YANLIŞ)",
   {"Sayfa1": {"A": ["Ad Soyad", "Selin Aydın"]}, "Personel": per},
   [{"beklenen": 45500}, {"degistir": {"Sayfa1!A2": "Burak Tan"}, "beklenen": 51000}],
   ["=ÇAPRAZARA(A2;Personel!A:A;Personel!C:C)", "=İNDİS(Personel!C:C;KAÇINCI(A2;Personel!A:A;0))",
    "=DÜŞEYARA(A2;Personel!$A$2:$C$5;3;0)"])
# 03
ek("XL-03-BOSSA", "C2 hücresi boşsa 'Eksik', doluysa 'Tamam' yaz.", ["EĞER", "EBOŞSA"],
   '=EĞER(C2="";"Eksik";"Tamam")', '=EĞER(C2="";"Tamam";"Eksik")', {"Sayfa1": {"C": ["Belge", None]}},
   [{"beklenen": "Eksik"}, {"degistir": {"Sayfa1!C2": "Teslim edildi"}, "beklenen": "Tamam"}],
   ['=EĞER(EBOŞSA(C2);"Eksik";"Tamam")', '=EĞER(UZUNLUK(C2)=0;"Eksik";"Tamam")'])
# 04
A = ["2025-12-28", "2026-01-02", "2026-01-15", "2025-01-20", "2026-01-31", "2026-02-01", "2026-01-09", "2026-02-14",
     "2026-01-22", "2025-12-31", "2026-03-03", "2026-01-27"]
T = [500, 1200, 800, 3000, 450, 700, 1500, 900, 650, 300, 1100, 250]
ek("XL-04-OCAK-TOPLA", "A2:A13'te tarihler, B2:B13'te satış tutarları var. 2026 yılının Ocak ayına ait satışların toplamını bul.",
   ["ÇOKETOPLA", "TOPLAÇARPIM", "TOPLA"],
   '=ÇOKETOPLA(B2:B13;A2:A13;">="&TARİH(2026;1;1);A2:A13;"<"&TARİH(2026;2;1))',
   '=TOPLAÇARPIM((AY(A2:A13)=1)*B2:B13)',
   {"Sayfa1": {"A": ["Tarih"] + A, "B": ["Tutar"] + T}},
   [{"beklenen": float(sum(t for a, t in zip(A, T) if d(a).year == 2026 and d(a).month == 1))}],
   ['=TOPLAÇARPIM((AY(A2:A13)=1)*(YIL(A2:A13)=2026)*B2:B13)', '=ÇOKETOPLA(B2:B13;A2:A13;">=01.01.2026";A2:A13;"<=31.01.2026")',
    '=TOPLA(EĞER((AY(A2:A13)=1)*(YIL(A2:A13)=2026);B2:B13;0))'])
# 05
P = [78, 85, 92, 64, 71, 88, 95, 60]
ek("XL-05-ORTALAMA-YUVARLA", "B2:B9'daki puanların ortalamasını al ve sonucu iki ondalık basamağa yuvarla.", ["YUVARLA"],
   "=YUVARLA(ORTALAMA(B2:B9);2)", "=ORTALAMA(B2:B9)", {"Sayfa1": {"B": ["Puan"] + P}}, [{"beklenen": 79.13}],
   ["=YUVARLA(TOPLA(B2:B9)/8;2)"])
assert sum(P) / 8 == 79.125
# 06
fiy = {"A": ["Kod", "KLM-01", "DFT-02", "ZRF-03", "TNR-04"], "B": ["Fiyat", 12.5, 45, 3.75, 620]}
ek("XL-06-EGERHATA", "A2'deki ürün kodunu Fiyatlar sayfasında ara (A sütunu kod, B sütunu fiyat) ve fiyatı getir; kod bulunamazsa 'Yok' yaz.",
   ["EĞERHATA", "ÇAPRAZARA", "EĞERYOKSA"], '=EĞERHATA(DÜŞEYARA(A2;Fiyatlar!A:B;2;0);"Yok")', "=DÜŞEYARA(A2;Fiyatlar!A:B;2;0)",
   {"Sayfa1": {"A": ["Kod", "ZRF-03"]}, "Fiyatlar": fiy},
   [{"beklenen": 3.75}, {"degistir": {"Sayfa1!A2": "XYZ-99"}, "beklenen": "Yok"}],
   ['=ÇAPRAZARA(A2;Fiyatlar!A:A;Fiyatlar!B:B;"Yok")', '=EĞERYOKSA(DÜŞEYARA(A2;Fiyatlar!A:B;2;YANLIŞ);"Yok")'])
# 07
ek("XL-07-BIRLESTIR", "A2'de ad, B2'de soyad var; ikisini aralarında bir boşluk olacak şekilde tek hücrede birleştir.",
   ["BİRLEŞTİR", "ARALIKBİRLEŞTİR", "METİNBİRLEŞTİR"], '=BİRLEŞTİR(A2;" ";B2)', "=BİRLEŞTİR(A2;B2)",
   {"Sayfa1": {"A": ["Ad", "Ayşe"], "B": ["Soyad", "Demir"]}},
   [{"beklenen": "Ayşe Demir"}, {"degistir": {"Sayfa1!A2": "Mehmet", "Sayfa1!B2": "Kara"}, "beklenen": "Mehmet Kara"}],
   ['=A2&" "&B2', '=METİNBİRLEŞTİR(" ";DOĞRU;A2;B2)'])
# 08
ek("XL-08-AY-ADI", "A2'deki tarihin ay adını yazıyla göster (örneğin Mart).", ["METNEÇEVİR", "ELEMAN"],
   '=METNEÇEVİR(A2;"aaaa")', "=AY(A2)", {"Sayfa1": {"A": ["Tarih", "2026-03-14"]}},
   [{"beklenen": "Mart"}, {"degistir": {"Sayfa1!A2": "2026-08-01"}, "beklenen": "Ağustos"}],
   ['=METİN(A2;"aaaa")', '=ELEMAN(AY(A2);"Ocak";"Şubat";"Mart";"Nisan";"Mayıs";"Haziran";"Temmuz";"Ağustos";"Eylül";"Ekim";"Kasım";"Aralık")'])
# 09
Bb = ["Muhasebe", "İnsan Kaynakları", "Muhasebe", "Bilgi İşlem", "Muhasebe", "Muhasebe", "Satın Alma", "Muhasebe",
      "Bilgi İşlem", "Muhasebe", "İnsan Kaynakları", "Muhasebe", "Satın Alma", "Muhasebe"]
Cc = ["Onaylandı", "Onaylandı", "Bekliyor", "Onaylandı", "Onaylandı", "Reddedildi", "Onaylandı", "Onaylandı", "Bekliyor",
      "Bekliyor", "Onaylandı", "Onaylandı", "Onaylandı", "Onaylandı"]
ek("XL-09-COKEGERSAY", "B2:B15'te birim adı, C2:C15'te talep durumu var. Birimi 'Muhasebe' ve durumu 'Onaylandı' olan kayıtların sayısını bul.",
   ["ÇOKEĞERSAY", "TOPLAÇARPIM"], '=ÇOKEĞERSAY(B2:B15;"Muhasebe";C2:C15;"Onaylandı")', '=EĞERSAY(B2:B15;"Muhasebe")',
   {"Sayfa1": {"B": ["Birim"] + Bb, "C": ["Durum"] + Cc}},
   [{"beklenen": sum(1 for b, c in zip(Bb, Cc) if b == "Muhasebe" and c == "Onaylandı")}],
   ['=TOPLAÇARPIM((B2:B15="Muhasebe")*(C2:C15="Onaylandı"))'])
# 10
Ab = ["Ege", "Marmara", "Ege", "Akdeniz", "Ege", "Marmara", "Ege", "İç Anadolu", "Ege", "Akdeniz", "Ege"]
Bu = ["Kalem", "Kalem", "Defter", "Kalem", "Kalem", "Defter", "Silgi", "Kalem", "Kalem", "Defter", "Defter"]
Ct = [340, 210, 125, 400, 515, 90, 60, 275, 180, 145, 220]
ek("XL-10-COKETOPLA", "A2:A12'de bölge, B2:B12'de ürün, C2:C12'de tutar var. Bölgesi 'Ege' ve ürünü 'Kalem' olan satışların tutarını topla.",
   ["ÇOKETOPLA", "TOPLAÇARPIM"], '=ÇOKETOPLA(C2:C12;A2:A12;"Ege";B2:B12;"Kalem")', '=ETOPLA(A2:A12;"Ege";C2:C12)',
   {"Sayfa1": {"A": ["Bölge"] + Ab, "B": ["Ürün"] + Bu, "C": ["Tutar"] + Ct}},
   [{"beklenen": float(sum(c for a, b, c in zip(Ab, Bu, Ct) if a == "Ege" and b == "Kalem"))}],
   ['=TOPLAÇARPIM((A2:A12="Ege")*(B2:B12="Kalem")*C2:C12)'])
# 11
Gt = ["Kırtasiye", "Temizlik", "Kırtasiye", "Ulaşım", "Kırtasiye", "Temizlik", "Yemek", "Kırtasiye", "Ulaşım"]
Gb = [450, 300, 125.5, 800, 74.5, 210, 960, 300, 150]
ek("XL-11-ETOPLA", "A2:A10'da gider türü, B2:B10'da tutar var. 'Kırtasiye' giderlerinin toplamını bul.",
   ["ETOPLA", "ÇOKETOPLA"], '=ETOPLA(A2:A10;"Kırtasiye";B2:B10)', '=EĞERSAY(A2:A10;"Kırtasiye")',
   {"Sayfa1": {"A": ["Gider Türü"] + Gt, "B": ["Tutar"] + Gb}},
   [{"beklenen": float(sum(b for a, b in zip(Gt, Gb) if a == "Kırtasiye"))}],
   ['=ÇOKETOPLA(B2:B10;A2:A10;"Kırtasiye")'])
# 12
ek("XL-12-GECTI-KALDI", "B2'deki not 50 veya üzerindeyse 'Geçti', değilse 'Kaldı' yaz.", ["EĞER"],
   '=EĞER(B2>=50;"Geçti";"Kaldı")', '=EĞER(B2>50;"Geçti";"Kaldı")', {"Sayfa1": {"B": ["Not", 50]}},
   [{"beklenen": "Geçti"}, {"degistir": {"Sayfa1!B2": 49}, "beklenen": "Kaldı"}, {"degistir": {"Sayfa1!B2": 85}, "beklenen": "Geçti"}],
   ['=EĞER(B2<50;"Kaldı";"Geçti")'])
# 13
def harf(p): return "Pekiyi" if p >= 85 else "İyi" if p >= 70 else "Orta" if p >= 50 else "Zayıf"
ek("XL-13-KADEMELI", "B2'deki puan 85 ve üstüyse 'Pekiyi', 70 ve üstüyse 'İyi', 50 ve üstüyse 'Orta', 50'nin altındaysa 'Zayıf' yaz.",
   ["EĞER", "ÇOKEĞER"], '=EĞER(B2>=85;"Pekiyi";EĞER(B2>=70;"İyi";EĞER(B2>=50;"Orta";"Zayıf")))',
   '=EĞER(B2>85;"Pekiyi";EĞER(B2>70;"İyi";EĞER(B2>50;"Orta";"Zayıf")))', {"Sayfa1": {"B": ["Puan", 90]}},
   [{"degistir": {"Sayfa1!B2": p}, "beklenen": harf(p)} for p in (90, 85, 84, 70, 69, 50, 49)],
   ['=ÇOKEĞER(B2>=85;"Pekiyi";B2>=70;"İyi";B2>=50;"Orta";DOĞRU;"Zayıf")'])
# 14
def emek(y, h): return "Emeklilik İncelemesi" if y > 50 and h >= 20 else ""
ek("XL-14-VE", "B2'de yaş, C2'de hizmet yılı var. Yaş 50'den büyük ve hizmet yılı 20 veya daha fazlaysa 'Emeklilik İncelemesi' yaz, değilse boş bırak.",
   ["EĞER", "VE"], '=EĞER(VE(B2>50;C2>=20);"Emeklilik İncelemesi";"")', '=EĞER(VEYA(B2>50;C2>=20);"Emeklilik İncelemesi";"")',
   {"Sayfa1": {"B": ["Yaş", 55], "C": ["Hizmet Yılı", 25]}},
   [{"degistir": {"Sayfa1!B2": y, "Sayfa1!C2": h}, "beklenen": emek(y, h)} for y, h in ((55, 25), (50, 25), (60, 19), (51, 20))],
   ['=EĞER(VE(B2>50;C2>=20);"Emeklilik İncelemesi";"")', '=EĞER((B2>50)*(C2>=20);"Emeklilik İncelemesi";"")'])
# 15
ek("XL-15-KALAN-GUN", "A2'de son ödeme tarihi var. Bugünden bu tarihe kaç gün kaldığını hesapla.", ["BUGÜN", "GÜNSAY"],
   "=A2-BUGÜN()", "=BUGÜN()-A2", {"Sayfa1": {"A": ["Son Ödeme", "2026-12-20"]}},
   [{"beklenen": float((d("2026-12-20") - BUGUN).days)}, {"degistir": {"Sayfa1!A2": "2027-01-05"}, "beklenen": float((d("2027-01-05") - BUGUN).days)}],
   ["=GÜNSAY(A2;BUGÜN())"])
# 16
ek("XL-16-YIL", "A2'deki doğum tarihinden yalnızca yılı al.", ["YIL"], "=YIL(A2)", "=AY(A2)",
   {"Sayfa1": {"A": ["Doğum Tarihi", "1988-07-23"]}},
   [{"beklenen": 1988.0}, {"degistir": {"Sayfa1!A2": "1975-01-02"}, "beklenen": 1975.0}],
   ['=METNEÇEVİR(A2;"yyyy")*1'])
# 17
def kidem(s):
    b = d(s); y = BUGUN.year - b.year - ((BUGUN.month, BUGUN.day) < (b.month, b.day)); return float(y)
ek("XL-17-KIDEM", "A2'deki işe giriş tarihine göre bugün itibarıyla kaç tam yıllık kıdemi olduğunu hesapla.",
   ["ETARİHLİ", "TARİHFARKI", "YILORAN"], '=ETARİHLİ(A2;BUGÜN();"y")', "=YIL(BUGÜN())-YIL(A2)",
   {"Sayfa1": {"A": ["İşe Giriş", "2015-03-01"]}},
   [{"degistir": {"Sayfa1!A2": s}, "beklenen": kidem(s)} for s in ("2015-03-01", "2015-12-20", "2020-12-08")],
   ['=TARİHFARKI(A2;BUGÜN();"y")', "=TAMSAYI(YILORAN(A2;BUGÜN()))"])
# 18
def isgunu(a, b):
    x, y = d(a), d(b); return float(sum(1 for i in range((y - x).days + 1) if (x + dt.timedelta(days=i)).weekday() < 5))
ek("XL-18-ISGUNU", "A2'de başlangıç, B2'de bitiş tarihi var. Bu iki tarih arasındaki iş günü sayısını (hafta sonları hariç) hesapla.",
   ["TAMİŞGÜNÜ", "TAMİŞGÜNÜ.ULUSL"], "=TAMİŞGÜNÜ(A2;B2)", "=B2-A2",
   {"Sayfa1": {"A": ["Başlangıç", "2026-12-01"], "B": ["Bitiş", "2026-12-31"]}},
   [{"beklenen": isgunu("2026-12-01", "2026-12-31")},
    {"degistir": {"Sayfa1!A2": "2027-01-04", "Sayfa1!B2": "2027-01-15"}, "beklenen": isgunu("2027-01-04", "2027-01-15")}])
# 19
ek("XL-19-SOLDAN", "A2'deki sicil numarasının ilk 3 karakterini al.", ["SOLDAN", "PARÇAAL"], "=SOLDAN(A2;3)", "=SAĞDAN(A2;3)",
   {"Sayfa1": {"A": ["Sicil", "ANK-20419"]}},
   [{"beklenen": "ANK"}, {"degistir": {"Sayfa1!A2": "İZM-00731"}, "beklenen": "İZM"}], ["=PARÇAAL(A2;1;3)"])
# 20
ek("XL-20-BUYUKHARF", "A2'deki şehir adını tamamen büyük harfe çevir.", ["BÜYÜKHARF"], "=BÜYÜKHARF(A2)", "=YAZIM.DÜZENİ(A2)",
   {"Sayfa1": {"A": ["Şehir", "çorum"]}},
   [{"beklenen": "ÇORUM"}, {"degistir": {"Sayfa1!A2": "muğla"}, "beklenen": "MUĞLA"}])
# 21
ek("XL-21-KIRP", "A2'deki metnin başındaki, sonundaki ve kelimeler arasındaki fazla boşlukları temizle.", ["KIRP"], "=KIRP(A2)",
   '=YERİNEKOY(A2;" ";"")', {"Sayfa1": {"A": ["Birim", "  Ankara   Şubesi  "]}},
   [{"beklenen": "Ankara Şubesi"}, {"degistir": {"Sayfa1!A2": " Destek  Hizmetleri Birimi "}, "beklenen": "Destek Hizmetleri Birimi"}])
# 22
ek("XL-22-UZUNLUK", "A2'deki kimlik numarası 11 haneliyse 'Geçerli', değilse 'Hatalı' yaz.", ["UZUNLUK"],
   '=EĞER(UZUNLUK(A2)=11;"Geçerli";"Hatalı")', '=EĞER(UZUNLUK(A2)>=11;"Geçerli";"Hatalı")',
   {"Sayfa1": {"A": ["Kimlik No", "12345678901"]}},
   [{"beklenen": "Geçerli"}, {"degistir": {"Sayfa1!A2": "1234567890"}, "beklenen": "Hatalı"},
    {"degistir": {"Sayfa1!A2": "123456789012"}, "beklenen": "Hatalı"}])
# 23
ek("XL-23-YERINEKOY", "A2'deki telefon numarasındaki tüm tireleri kaldır.", ["YERİNEKOY"], '=YERİNEKOY(A2;"-";"")',
   '=YERİNEKOY(A2;"-";" ")', {"Sayfa1": {"A": ["Telefon", "0312-555-1234"]}},
   [{"beklenen": "03125551234"}, {"degistir": {"Sayfa1!A2": "0532-111-22-33"}, "beklenen": "05321112233"}])
# 24
Ab24 = ["Bilgi İşlem", "Muhasebe", "Bilgi İşlem", "Destek", "Bilgi İşlem", "Muhasebe", "Destek", "Bilgi İşlem", "Muhasebe", "Destek", "Bilgi İşlem"]
Bm = [12, 30, 18, 25, 9, 14, 7, 21, 11, 16, 15]
ek("XL-24-COKEGERMAK", "A2:A12'de birim, B2:B12'de fazla mesai saati var. 'Bilgi İşlem' birimindeki en yüksek fazla mesai saatini bul.",
   ["ÇOKEĞERMAK", "MAK", "TOPLAÇARPIM"], '=ÇOKEĞERMAK(B2:B12;A2:A12;"Bilgi İşlem")', "=MAK(B2:B12)",
   {"Sayfa1": {"A": ["Birim"] + Ab24, "B": ["Fazla Mesai"] + Bm}},
   [{"beklenen": float(max(b for a, b in zip(Ab24, Bm) if a == "Bilgi İşlem"))}],
   ['=MAK(EĞER(A2:A12="Bilgi İşlem";B2:B12))'])
# 25
Sb = ["Merkez", "Şube 1", "Merkez", "Şube 2", "Merkez", "Şube 1", "Merkez", "Şube 2", "Merkez", "Şube 1"]
Pp = [4, 3, 5, 2, 3, 4, 4, 5, 5, 3]
m = [p for s, p in zip(Sb, Pp) if s == "Merkez"]
ek("XL-25-EGERORTALAMA", "A2:A11'de şube adı, B2:B11'de memnuniyet puanı var. 'Merkez' şubenin ortalama puanını bul.",
   ["EĞERORTALAMA", "ÇOKEĞERORTALAMA"], '=EĞERORTALAMA(A2:A11;"Merkez";B2:B11)', "=ORTALAMA(B2:B11)",
   {"Sayfa1": {"A": ["Şube"] + Sb, "B": ["Puan"] + Pp}}, [{"beklenen": sum(m) / len(m)}],
   ['=ÇOKEĞERORTALAMA(B2:B11;A2:A11;"Merkez")', '=ETOPLA(A2:A11;"Merkez";B2:B11)/EĞERSAY(A2:A11;"Merkez")'])
# 26
per2 = {"A": ["Ad Soyad", "Kerem Yalın", "Nazlı Ergin", "Okan Sever", "Pelin Tuna"], "B": ["Sicil No", 10452, 10467, 10501, 10533]}
ek("XL-26-INDIS-KACINCI", "Personel sayfasında A sütununda ad soyad, B sütununda sicil numarası var. A2'deki sicil numarasına karşılık gelen ad soyadı getir.",
   ["İNDİS", "KAÇINCI", "EŞLEŞME", "ÇAPRAZARA"], "=İNDİS(Personel!A:A;KAÇINCI(A2;Personel!B:B;0))",
   "=DÜŞEYARA(A2;Personel!A:B;1;0)", {"Sayfa1": {"A": ["Sicil No", 10501]}, "Personel": per2},
   [{"beklenen": "Okan Sever"}, {"degistir": {"Sayfa1!A2": 10452}, "beklenen": "Kerem Yalın"}],
   ["=ÇAPRAZARA(A2;Personel!B:B;Personel!A:A)", "=İNDİS(Personel!A2:A5;EŞLEŞME(A2;Personel!B2:B5;0))"])
# 27
Bx = ["Ali", None, "Can", None, None, "Ece", "Efe", None, "Ela", "Naz", None, "Oya", None, "Ece", None, "Tan", "Ufuk", None, "Zeki"]
ek("XL-27-BOSLUKSAY", "B2:B20 aralığında kaç tane boş hücre olduğunu bul.", ["BOŞLUKSAY", "EĞERSAY"], "=BOŞLUKSAY(B2:B20)",
   "=BAĞ_DEĞ_DOLU_SAY(B2:B20)", {"Sayfa1": {"B": ["Ad"] + Bx}}, [{"beklenen": float(sum(1 for x in Bx if x is None))}],
   ['=EĞERSAY(B2:B20;"")', "=SATIRSAY(B2:B20)-BAĞ_DEĞ_DOLU_SAY(B2:B20)" if False else '=19-BAĞ_DEĞ_DOLU_SAY(B2:B20)'])
assert len(Bx) == 19
# 28
def aysonu(s):
    x = d(s); return float((dt.date(x.year, x.month, calendar.monthrange(x.year, x.month)[1]) - EPOK).days)
ek("XL-28-AY-SONU", "A2'deki fatura tarihinin ait olduğu ayın son gününü bul.", ["SERİAY", "TARİH"], "=SERİAY(A2;0)",
   "=SERİAY(A2;1)", {"Sayfa1": {"A": ["Fatura Tarihi", "2026-02-10"]}},
   [{"beklenen": aysonu("2026-02-10")}, {"degistir": {"Sayfa1!A2": "2028-02-05"}, "beklenen": aysonu("2028-02-05")},
    {"degistir": {"Sayfa1!A2": "2026-12-31"}, "beklenen": aysonu("2026-12-31")}],
   ["=TARİH(YIL(A2);AY(A2)+1;0)"])
# 29
ek("XL-29-KDV", "B2'deki KDV hariç tutara %20 KDV ekleyerek KDV dahil tutarı hesapla ve sonucu 2 ondalık basamağa yuvarla.",
   ["YUVARLA"], "=YUVARLA(B2*1,2;2)", "=YUVARLA(B2*0,2;2)", {"Sayfa1": {"B": ["Tutar", 1234.56]}},
   [{"beklenen": 1481.47}, {"degistir": {"Sayfa1!B2": 1000}, "beklenen": 1200.0}, {"degistir": {"Sayfa1!B2": 99.99}, "beklenen": 119.99}],
   ["=YUVARLA(B2*120%;2)", "=YUVARLA(B2+B2*0,2;2)", "=YUVARLA(B2*(1+20%);2)"])
# 30
urn = {"A": ["Kod", "KT-100", "KT-200", "MS-310", "DS-050"], "B": ["Ad", "Klasör", "Kartuş", "Masa", "Dosya"],
       "C": ["Birim", "Adet", "Adet", "Adet", "Paket"], "D": ["Stok", 140, 12, 3, 85]}
ek("XL-30-STOK", "Ürünler sayfasında A sütununda ürün kodu, D sütununda stok miktarı var. A2'deki kodun stok miktarını getir; kod listede yoksa 0 yaz.",
   ["ÇAPRAZARA", "EĞERHATA", "DÜŞEYARA"], "=EĞERHATA(DÜŞEYARA(A2;Ürünler!A:D;4;YANLIŞ);0)", "=DÜŞEYARA(A2;Ürünler!A:D;4;YANLIŞ)",
   {"Sayfa1": {"A": ["Kod", "KT-100"]}, "Ürünler": urn},
   [{"beklenen": 140.0}, {"degistir": {"Sayfa1!A2": "MS-310"}, "beklenen": 3.0}, {"degistir": {"Sayfa1!A2": "ZZ-999"}, "beklenen": 0.0}],
   ["=ÇAPRAZARA(A2;Ürünler!A:A;Ürünler!D:D;0)", "=EĞERHATA(DÜŞEYARA(A2;'Ürünler'!$A$2:$D$5;4;0);0)"])

assert len(O) == 30
with open(sys.argv[1], "w", encoding="utf-8") as f:
    for o in O:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")
print("yazıldı", len(O))
