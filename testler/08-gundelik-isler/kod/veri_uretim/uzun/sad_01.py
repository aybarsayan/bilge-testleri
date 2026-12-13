import json, sys

OGELER = [
    {
        "id": "SAD-01",
        "tur": "belediye tebligatı",
        "metin": (
            "Sayın Mükellef,\n"
            "Belediyemiz Zabıta Müdürlüğü ekiplerince 4 Şubat 2027 tarihinde yapılan denetim neticesinde, işyerinizin "
            "cephesine izinsiz olarak tesis edildiği tespit edilen ışıklı tabelanın, işbu tebligatın tarafınıza tebliğ "
            "edildiği tarihten itibaren 30 (otuz) gün içerisinde mevzuata uygun hâle getirilmesi ya da sökülmesi "
            "gerekmektedir. Söz konusu süre zarfında gerekli işlemlerin ifa edilmemesi hâlinde, 5326 sayılı Kabahatler "
            "Kanunu ile Belediye Zabıta Yönetmeliği hükümleri uyarınca 3.250,00 TL idari para cezası uygulanacağı "
            "hususunda bilgilerinize sunulur. Tabela ruhsatı talebinde bulunulması durumunda, doldurulmuş başvuru "
            "formu, vergi levhası fotokopisi ve tabelanın ölçülerini gösterir fotoğrafın Belediye Hizmet Binası zemin "
            "katında bulunan Zabıta Müdürlüğü ruhsat bürosuna şahsen ibraz edilmesi icap etmektedir."
        ),
        "kritik": [
            {"ad": "süre", "kabul": ["30 gün", "otuz gün", "30 (otuz) gün", "1 ay", "bir ay"]},
            {"ad": "ceza tutarı", "kabul": ["3.250", "3250", "üç bin iki yüz elli"]},
            {"ad": "gerekli belge", "kabul": ["vergi levha"]},
            {"ad": "başvuru yeri", "kabul": ["zabıta"]},
        ],
        "beklenen": (
            "Belediye zabıtası 4 Şubat 2027'de dükkânınıza baktı. Dükkânınızın önündeki ışıklı tabela izinsiz. "
            "Bu yazı size ulaştıktan sonra 30 gününüz var. Bu sürede tabelayı ya kurallara uygun yapın ya da sökün. "
            "Yapmazsanız 3.250 lira ceza ödersiniz. Tabela için izin almak isterseniz şunları götürün: doldurulmuş "
            "başvuru formu, vergi levhanızın fotokopisi, tabelanın ölçülerini gösteren bir fotoğraf. Bunları kendiniz "
            "götürün. Gideceğiniz yer: belediye binasının giriş katı, Zabıta Müdürlüğü, ruhsat bürosu."
        ),
    },
]

with open(sys.argv[1], "a", encoding="utf-8") as f:
    for o in OGELER:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")
