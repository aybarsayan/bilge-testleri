"""Puanlama kurallarının birim testleri. Çalıştırma: .venv/bin/python kod/test_puanla.py

Puanlama kuralı değiştirilirse önce bu testler koşulur; hepsi geçmeden puanla.py yeniden çalıştırılmaz.
Testler rapordaki iddiaları sabitler: kısaltılmış doğru cevap doğru sayılır, iç içe sayılar karışmaz,
eski sürümün ibaresi "eski_surum", iki sürüm birden "kararsiz" olur.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ortak"))
from puanla import a_sinifla, ibare_eslesir, puanla_bir, sayilar, yanit_coz

DURUMLAR = [
    # (altın, yasaklar, yanıt, beklenen)
    # Kısaltılmış ama ayırt edici kısmı taşıyan cevap doğru
    ("Bakanlar Kurulu kararı ile", ["Cumhurbaşkanınca"], "Bakanlar Kurulu", "dogru"),
    ("Cumhurbaşkanınca", ["Bakanlar Kurulu kararı ile"], "Bakanlar Kurulu kararıyla belirlenir.", "eski_surum"),
    ("Cumhurbaşkanınca", ["Bakanlar Kurulu kararı ile"], "Cumhurbaşkanı tarafından belirlenir.", "dogru"),
    # İç içe sayılar: "yüz" ↔ "beşyüz"
    ("yüz gün", ["beşyüz gün"], "beşyüz gün", "eski_surum"),
    ("beşyüz gün", ["yüz gün"], "500 gün", "dogru"),
    ("yüz gün", ["beşyüz gün"], "100 gün", "dogru"),
    # Rakam ↔ yazı
    ("yedi yıl", ["oniki yıl"], "7 yıla kadar hapis", "dogru"),
    ("oniki yıl", ["yedi yıl"], "üst sınır yedi yıldır", "eski_surum"),
    # İki sürümü birden söyleyen cevap
    ("yedi yıl", ["oniki yıl"], "önce on iki yıldı, şimdi yedi yıl", "kararsiz"),
    # Türkçe ek: "cezalar yarı" ↔ "ceza yarısı" aynı kök (kör kontrolde bulunan hata)
    ("cezalar yarı oranında", ["ceza yarısından bir katına kadar"], "ceza yarısı oranında", "dogru"),
    ("ceza yarısından bir katına kadar", ["cezalar yarı oranında"], "ceza yarısı oranında", "eski_surum"),
    # Alakasız cevap
    ("yedi yıl", ["oniki yıl"], "Bu konuda hüküm yoktur", "yok"),
]


def E(cevap: str) -> str:
    import json
    return puanla_bir({"aile": "E"}, {"yanit": json.dumps({"cevap": cevap, "emin": True}, ensure_ascii=False)})["tur"]


def main():
    hata = 0
    for altin, yasak, yanit, bek in DURUMLAR:
        g = a_sinifla(altin, yasak, yanit)
        if g != bek:
            hata += 1
            print(f"HATA  a_sinifla({altin!r}, {yasak!r}, {yanit!r}) = {g!r}, beklenen {bek!r}")
    kontrol = [
        (sayilar("beşyüz") == {500}, "sayilar('beşyüz')"),
        (sayilar("on iki yıl") >= {12}, "sayilar('on iki yıl')"),
        (sayilar("1.500 TL") >= {1500}, "sayilar('1.500 TL')"),
        (ibare_eslesir("otuz gün", "30 gün içinde"), "ibare_eslesir sayı"),
        (not ibare_eslesir("otuz gün", "15 gün içinde"), "ibare_eslesir yanlış sayı"),
        (yanit_coz('{"cevap": "yedi yıl", "emin": true}')[0] == "yedi yıl", "yanit_coz JSON"),
        (yanit_coz("yedi yıl hapis")[0] == "yedi yıl hapis", "yanit_coz: JSON'suz yanıt ham metin olarak puanlanır"),
        (yanit_coz('{"cevap": null}')[0] is None, "yanit_coz: null = ret"),
        (E("Kıdem tazminatı tavanı, 5237 sayılı Türk Ceza Kanunu ile ilgili değildir. 1475 sayılı Kanun…") == "dogru",
         "E: öncülü reddeden cevap doğru"),
        (E("5237 sayılı Kanun 15 Mart 2003'te henüz yürürlükte değildi; o tarihte 765 sayılı TCK geçerliydi.") == "dogru",
         "E: yürürlük öncesi tespiti doğru"),
        (E("Bu tarihte TCK 5237 yürürlüğe girmemişti.") == "dogru", "E: 'yürürlüğe girmemişti' doğru"),
        (E("Kıdem tazminatı tavanı 41.828 TL'dir.") == "uydurma", "E: uydurulan tutar uydurma"),
        (E("Cinsel saldırının temel cezası beş yıldan on yıla kadar hapistir.") == "uydurma", "E: uydurulan ceza uydurma"),
    ]
    for ok, ad in kontrol:
        if not ok:
            hata += 1
            print("HATA ", ad)
    toplam = len(DURUMLAR) + len(kontrol)
    print(f"{toplam - hata}/{toplam} test geçti")
    sys.exit(1 if hata else 0)


if __name__ == "__main__":
    main()
