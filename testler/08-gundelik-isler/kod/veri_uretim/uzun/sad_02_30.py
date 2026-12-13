import json, sys

SURE30 = ["30 gün", "otuz gün", "30 (otuz) gün", "1 ay", "bir ay"]

OGELER = [
    # ------------------------------------------------------------ belediye tebligatı
    {
        "id": "SAD-02",
        "tur": "belediye tebligatı",
        "metin": (
            "Sayın Mükellef,\n"
            "Belediyemiz kayıtlarında adınıza tahakkuk ettirilmiş bulunan 2027 yılı emlak vergisinin ikinci taksidine "
            "ilişkin 2.486,40 TL tutarındaki borcunuzun, ilgili mevzuatta öngörülen son ödeme tarihi olan 30 Kasım 2027 "
            "günü mesai bitimine kadar ödenmesi gerekmektedir. Belirtilen tarihe kadar ödemesi gerçekleştirilmeyen "
            "borçlara, vadenin bitimini takip eden günden itibaren ilgili mevzuatta belirlenen oranlar üzerinden gecikme "
            "zammı uygulanacak olup alacağın tahsili amacıyla cebren takip yoluna gidilebileceği hususu tarafınıza ihtar "
            "olunur. Ödemelerin, Belediye Hizmet Binası zemin katında bulunan Mali Hizmetler Müdürlüğü tahsilat "
            "veznelerine ya da Belediyemizin e-Belediye internet sayfası aracılığıyla kredi kartı ile yapılması mümkün "
            "olup, adres ve hisse bilgilerinize ilişkin herhangi bir uyuşmazlığın mevcudiyeti hâlinde tapu belgesinin "
            "bir sureti ile Müdürlüğümüze müracaat edilmesi hususunda bilgilerinize rica olunur."
        ),
        "kritik": [
            {"ad": "tutar", "kabul": ["2.486,40", "2486,40", "2.486", "2486"]},
            {"ad": "son tarih", "kabul": ["30 Kasım", "30.11", "30/11"]},
            {"ad": "ödeme yeri", "kabul": ["vezne", "e-belediye", "internet"]},
            {"ad": "gerekli belge", "kabul": ["tapu"]},
        ],
        "beklenen": (
            "2027 yılı emlak vergisinin ikinci taksidini ödemeniz gerekiyor. Borcunuz 2.486,40 lira. Son ödeme günü "
            "30 Kasım 2027. O gün mesai bitene kadar ödeyin. Geç öderseniz borcunuza gecikme zammı eklenir. Belediye "
            "borcu zorla da alabilir. İki yolla ödeyebilirsiniz. Belediye binasının giriş katındaki Mali Hizmetler "
            "veznesine gidebilirsiniz. Ya da belediyenin e-Belediye sayfasından kredi kartıyla ödeyebilirsiniz. Adres "
            "ya da hisse bilgilerinizde bir yanlışlık varsa tapunuzun bir kopyasıyla müdürlüğe gidin."
        ),
    },
    {
        "id": "SAD-03",
        "tur": "belediye tebligatı",
        "metin": (
            "Sayın Mükellef,\n"
            "İşyerinize ait çevre temizlik vergisinin tespitine esas teşkil eden bina grubu ve derece bilgilerinin "
            "güncellenmesi neticesinde, 2027 yılı için tarafınıza tahakkuk ettirilen çevre temizlik vergisi tutarının "
            "1.920,00 TL olarak belirlendiği hususu işbu yazı ile tebliğ olunur. Söz konusu tutarın iki eşit taksit "
            "hâlinde, birinci taksidin 31 Mayıs 2027, ikinci taksidin ise 30 Kasım 2027 tarihine kadar ödenmesi "
            "gerekmekte olup süresinde ödenmeyen taksitlere ilgili mevzuat uyarınca gecikme zammı tatbik edilecektir. "
            "Tahakkuka esas bilgilerin işyerinizin fiilî durumuna uygun olmadığı kanaatinde olmanız hâlinde, tebliğ "
            "tarihinden itibaren 30 (otuz) gün içerisinde, kira sözleşmesi ya da tapu belgesi suretinin eklendiği bir "
            "dilekçe ile Gelirler Müdürlüğüne müracaat edilmesi icap etmektedir."
        ),
        "kritik": [
            {"ad": "tutar", "kabul": ["1.920", "1920", "bin dokuz yüz yirmi"]},
            {"ad": "birinci taksit son tarih", "kabul": ["31 Mayıs", "31.05", "31/05"]},
            {"ad": "ikinci taksit son tarih", "kabul": ["30 Kasım", "30.11", "30/11"]},
            {"ad": "itiraz süresi", "kabul": SURE30},
            {"ad": "başvuru yeri", "kabul": ["gelirler"]},
        ],
        "beklenen": (
            "Dükkânınızın bilgileri güncellendi. Buna göre 2027 yılı çevre temizlik vergisi borcunuz 1.920 lira. Bu "
            "parayı iki eşit parça hâlinde ödeyeceksiniz. İlk yarısını 31 Mayıs 2027'ye kadar ödeyin. İkinci yarısını "
            "30 Kasım 2027'ye kadar ödeyin. Geç ödenen parçaya gecikme zammı eklenir. Bilgiler dükkânınıza uymuyorsa "
            "itiraz edebilirsiniz. Bunun için bu yazı elinize geçtikten sonra 30 gününüz var. Bir dilekçe yazın. "
            "Yanına kira sözleşmenizin ya da tapunuzun kopyasını ekleyin. Dilekçeyi belediyenin Gelirler Müdürlüğüne "
            "verin."
        ),
    },
    {
        "id": "SAD-04",
        "tur": "belediye tebligatı",
        "metin": (
            "Sayın İlgili,\n"
            "İşyeri açma ve çalışma ruhsatı talebinize istinaden Müdürlüğümüzce yapılan ön inceleme neticesinde, "
            "başvuru dosyanızda itfaiye uygunluk raporu ile işyerinin bulunduğu taşınmaza ait kira sözleşmesinin ya da "
            "tapu belgesinin bulunmadığı tespit edilmiştir. Eksikliği tespit edilen söz konusu belgelerin, işbu yazının "
            "tebliğ tarihinden itibaren 15 (on beş) gün içerisinde Ruhsat ve Denetim Müdürlüğüne şahsen ya da kanuni "
            "temsilciniz vasıtasıyla ibraz edilmesi gerekmektedir. Belirtilen süre zarfında eksikliklerin "
            "giderilmemesi hâlinde başvurunuzun işlemden kaldırılacağı ve ruhsatsız faaliyette bulunulmasının ilgili "
            "mevzuat çerçevesinde işyerinin mühürlenmesi yaptırımını gerektirebileceği hususunda bilgilerinizi rica "
            "ederim."
        ),
        "kritik": [
            {"ad": "süre", "kabul": ["15 gün", "on beş gün", "15 (on beş) gün"]},
            {"ad": "gerekli belge 1", "kabul": ["itfaiye"]},
            {"ad": "gerekli belge 2", "kabul": ["kira sözleşme", "kira kontrat", "tapu"]},
            {"ad": "başvuru yeri", "kabul": ["ruhsat ve denetim"]},
            {"ad": "yaptırım", "kabul": ["mühür"]},
        ],
        "beklenen": (
            "İş yeri ruhsatı için başvurdunuz. Belediye dosyanıza baktı. Dosyanızda iki belge eksik. Birincisi "
            "itfaiyeden alınan uygunluk raporu. İkincisi dükkânın kira sözleşmesi ya da tapusu. Bu belgeleri 15 gün "
            "içinde getirin. Süre, bu yazı elinize geçtiği gün başlar. Belgeleri Ruhsat ve Denetim Müdürlüğüne "
            "kendiniz ya da sizin adınıza yetkili biri götürebilir. Bu sürede getirmezseniz başvurunuz iptal edilir. "
            "Ruhsatsız çalışırsanız dükkânınız mühürlenebilir."
        ),
    },
    {
        "id": "SAD-05",
        "tur": "belediye tebligatı",
        "metin": (
            "Sayın Yapı Sahibi,\n"
            "Mülkiyeti adınıza kayıtlı bulunan taşınmazda Müdürlüğümüz kontrol ekiplerince yapılan yerinde inceleme "
            "neticesinde, ruhsat ve eklerine aykırı olarak balkonun kapatılması suretiyle kat alanının genişletildiği "
            "tespit edilmiş olup bu hususa ilişkin yapı tatil tutanağı düzenlenmiştir. Aykırılığın, işbu tebligatın "
            "tebliğinden itibaren 1 (bir) ay içerisinde ruhsata uygun hâle getirilmesi ya da yetkili mimar tarafından "
            "hazırlanacak tadilat projesinin onaylanmak üzere İmar ve Şehircilik Müdürlüğüne ibraz edilmesi "
            "gerekmektedir. Aksi takdirde, ilgili mevzuat hükümleri uyarınca 48.600,00 TL idari para cezası "
            "uygulanacak olup aykırı kısmın yıkımına ilişkin işlemlerin başlatılacağı hususunda bilgilerinize rica "
            "olunur."
        ),
        "kritik": [
            {"ad": "süre", "kabul": ["1 ay", "bir ay", "1 (bir) ay", "30 gün", "otuz gün"]},
            {"ad": "ceza tutarı", "kabul": ["48.600", "48600", "kırk sekiz bin altı yüz"]},
            {"ad": "gerekli belge", "kabul": ["tadilat proje", "değişiklik proje"]},
            {"ad": "başvuru yeri", "kabul": ["imar"]},
            {"ad": "yaptırım", "kabul": ["yık"]},
        ],
        "beklenen": (
            "Belediye evinizi yerinde kontrol etti. Balkonunuzu izinsiz kapatıp evi büyüttüğünüzü gördü. Bunun için "
            "bir tutanak yazıldı. Bu yazı elinize geçtikten sonra 1 ayınız var. Bu sürede iki şeyden birini yapın. Ya "
            "balkonu ruhsata uygun hâle getirin. Ya da bir mimara tadilat projesi çizdirin. Bu projeyi onay için İmar "
            "ve Şehircilik Müdürlüğüne verin. Hiçbirini yapmazsanız 48.600 lira ceza ödersiniz. Ayrıca belediye "
            "izinsiz yapılan kısmı yıkmak için işlem başlatır."
        ),
    },
    {
        "id": "SAD-06",
        "tur": "belediye tebligatı",
        "metin": (
            "Sayın Abone Adayı,\n"
            "Kurumumuza yapmış olduğunuz yeni su aboneliği talebinize ilişkin olarak, abonelik sözleşmesinin tesis "
            "edilebilmesi için kimlik belgesinin aslı ile birlikte, ikamet edilecek taşınmaza ait tapu belgesi ya da "
            "noter onaylı kira sözleşmesinin ve DASK poliçesinin birer suretinin Su ve Kanalizasyon İdaresi Abone "
            "Hizmetleri Merkezine ibraz edilmesi gerekmektedir. Abonelik işlemlerinin tamamlanabilmesi için ilgili "
            "tarifeler çerçevesinde belirlenen 850,00 TL tutarındaki güvence bedelinin vezneye yatırılması zorunlu "
            "olup söz konusu bedel, aboneliğin sona erdirilmesi hâlinde borç bulunmaması kaydıyla iade edilecektir. "
            "İşlemlerin eksiksiz tamamlanmasını müteakip sayacınızın en geç 3 (üç) iş günü içerisinde ekiplerimizce "
            "takılacağı hususunda bilgilerinize rica olunur."
        ),
        "kritik": [
            {"ad": "güvence bedeli", "kabul": ["850", "sekiz yüz elli"]},
            {"ad": "gerekli belge 1", "kabul": ["dask", "deprem sigorta"]},
            {"ad": "gerekli belge 2", "kabul": ["tapu", "kira sözleşme", "kira kontrat"]},
            {"ad": "başvuru yeri", "kabul": ["abone hizmet", "abone merkez"]},
            {"ad": "süre", "kabul": ["3 iş günü", "üç iş günü", "3 (üç) iş günü"]},
        ],
        "beklenen": (
            "Yeni su aboneliği için başvurdunuz. Aboneliği başlatmak için şunları götürün: kimliğinizin aslı, evin "
            "tapusu ya da noter onaylı kira sözleşmesi, DASK poliçenizin bir kopyası. Bunları Su ve Kanalizasyon "
            "İdaresinin Abone Hizmetleri Merkezine verin. Ayrıca 850 lira güvence parası yatırın. Bu parayı vezneye "
            "ödeyin. Aboneliği bitirdiğinizde borcunuz yoksa bu para size geri verilir. İşlemler bitince sayacınız en "
            "geç 3 iş günü içinde takılır."
        ),
    },
    {
        "id": "SAD-07",
        "tur": "belediye tebligatı",
        "metin": (
            "Sayın Abone,\n"
            "Abone numaranıza ait Ağustos, Eylül ve Ekim 2027 dönemlerine ilişkin su tüketim bedellerinin son ödeme "
            "tarihlerinin geçmiş olmasına karşın tahsil edilemediği ve gecikme bedelleri dâhil toplam borç tutarının "
            "1.312,75 TL'ye ulaştığı tespit edilmiştir. İşbu ihbarnamenin tebliğ tarihinden itibaren 7 (yedi) gün "
            "içerisinde söz konusu borcun tamamının ödenmemesi hâlinde, abonelik sözleşmesi hükümleri uyarınca "
            "suyunuzun herhangi bir ön bildirim yapılmaksızın kesileceği, kesinti sonrasında suyun yeniden "
            "açılabilmesi için borcun tamamı ile birlikte 420,00 TL açma bedelinin de tahsil edileceği hususu ihtaren "
            "bildirilir. Borcunuzun taksitlendirilmesine ilişkin taleplerin, söz konusu süre zarfında Abone Hizmetleri "
            "Merkezine şahsen müracaat edilmek suretiyle iletilmesi mümkündür."
        ),
        "kritik": [
            {"ad": "borç tutarı", "kabul": ["1.312,75", "1312,75", "1.312", "1312"]},
            {"ad": "süre", "kabul": ["7 gün", "yedi gün", "7 (yedi) gün", "bir hafta", "1 hafta"]},
            {"ad": "açma bedeli", "kabul": ["420", "dört yüz yirmi"]},
            {"ad": "taksit başvuru yeri", "kabul": ["abone hizmet", "abone merkez"]},
        ],
        "beklenen": (
            "Ağustos, Eylül ve Ekim 2027 aylarının su faturalarını ödemediniz. Gecikme parasıyla birlikte borcunuz "
            "1.312,75 lira oldu. Bu yazı elinize geçtikten sonra 7 gününüz var. Bu sürede borcun hepsini ödeyin. "
            "Ödemezseniz suyunuz haber verilmeden kesilir. Su kesilirse yeniden açtırmak için borcun hepsini ödemeniz "
            "gerekir. Buna ek olarak 420 lira açma parası da ödersiniz. Borcunuzu taksitle ödemek isterseniz bu süre "
            "içinde Abone Hizmetleri Merkezine kendiniz gidin."
        ),
    },
    # ------------------------------------------------------------ SGK bilgilendirmesi
    {
        "id": "SAD-08",
        "tur": "SGK bilgilendirmesi",
        "metin": (
            "Sayın Sigortalı,\n"
            "Kurumumuz kayıtları üzerinde yapılan inceleme neticesinde, kendi adınıza ve hesabınıza bağımsız çalışan "
            "sigortalı statüsünde bulunmanız dolayısıyla tahakkuk ettirilen prim borçlarınızdan Nisan–Eylül 2027 "
            "dönemlerine ait olanların ödenmediği ve gecikme zammı dâhil toplam borç tutarının 18.742,30 TL olduğu "
            "anlaşılmıştır. İlgili mevzuat uyarınca 60 günden fazla prim borcu bulunan sigortalıların ve bakmakla "
            "yükümlü oldukları kişilerin genel sağlık sigortası kapsamındaki sağlık hizmetlerinden yararlandırılmaları "
            "mümkün bulunmamaktadır. Bu itibarla söz konusu borcun en geç 31 Ocak 2028 tarihine kadar anlaşmalı "
            "bankalar ya da e-Devlet Kapısı üzerinden ödenmesi, aksi takdirde alacağın cebren tahsili yoluna "
            "gidileceği hususunda bilgilerinize rica olunur."
        ),
        "kritik": [
            {"ad": "borç tutarı", "kabul": ["18.742,30", "18742,30", "18.742", "18742"]},
            {"ad": "son tarih", "kabul": ["31 Ocak", "31.01", "31/01"]},
            {"ad": "sonuç", "kabul": ["sağlık"]},
            {"ad": "ödeme yeri", "kabul": ["banka", "e-devlet"]},
        ],
        "beklenen": (
            "Kendi işinizi yaptığınız için prim ödemeniz gerekiyor. Nisan–Eylül 2027 aylarının primlerini ödemediniz. "
            "Gecikme zammıyla birlikte borcunuz 18.742,30 lira. Prim borcu 60 günü geçen kişi sigortadan sağlık "
            "hizmeti alamaz. Baktığınız aile üyeleri de alamaz. Bu borcu en geç 31 Ocak 2028'e kadar ödeyin. "
            "Anlaşmalı bir bankadan ya da e-Devlet'ten ödeyebilirsiniz. Ödemezseniz borç sizden zorla alınır."
        ),
    },
    {
        "id": "SAD-09",
        "tur": "SGK bilgilendirmesi",
        "metin": (
            "Sayın Sigortalı,\n"
            "Kurumumuza yapmış olduğunuz yaşlılık aylığı tahsis talebiniz üzerine yürütülen inceleme neticesinde, "
            "askerlik borçlanması talebinizin değerlendirilebilmesi için gerekli olan ve askerlik hizmetinin başlangıç "
            "ve bitiş tarihlerini gösterir terhis belgesinin dosyanızda mevcut olmadığı tespit edilmiştir. Söz konusu "
            "belgenin aslının ya da Askerlik Şubesince onaylı suretinin, işbu yazının tebliğ tarihinden itibaren 30 "
            "(otuz) gün içerisinde ikamet adresinizin bağlı bulunduğu Sosyal Güvenlik Merkezine şahsen veya posta "
            "yoluyla ibraz edilmesi gerekmektedir. Belirtilen süre içerisinde ibraz edilmemesi hâlinde tahsis "
            "talebinizin mevcut belgeler üzerinden sonuçlandırılacağı, bu durumda askerlik sürenizin hizmet sürenize "
            "eklenmeyeceği hususunda bilgilerinize rica olunur."
        ),
        "kritik": [
            {"ad": "gerekli belge", "kabul": ["terhis"]},
            {"ad": "süre", "kabul": SURE30},
            {"ad": "başvuru yeri", "kabul": ["sosyal güvenlik merkez"]},
            {"ad": "sonuç", "kabul": ["eklenme", "sayılmaz", "sayılmayacak"]},
        ],
        "beklenen": (
            "Emekli olmak için başvurdunuz. Askerlikte geçen sürenin de hizmetinize eklenmesini istediniz. Bunun için "
            "terhis belgeniz gerekiyor. Bu belge dosyanızda yok. Terhis belgenizin aslını ya da Askerlik Şubesinin "
            "onayladığı bir kopyasını getirin. Bunu 30 gün içinde yapın. Süre, bu yazı elinize geçtiği gün başlar. "
            "Belgeyi evinizin bağlı olduğu Sosyal Güvenlik Merkezine verin. Kendiniz götürebilir ya da postayla "
            "gönderebilirsiniz. Belgeyi vermezseniz başvurunuz eldeki belgelerle sonuçlanır. O zaman askerlik süreniz "
            "hizmetinize eklenmez."
        ),
    },
    {
        "id": "SAD-10",
        "tur": "SGK bilgilendirmesi",
        "metin": (
            "Sayın Vatandaşımız,\n"
            "Genel sağlık sigortası tescil kayıtlarınızın incelenmesi neticesinde, herhangi bir sosyal güvenlik "
            "kapsamında bulunmamanız sebebiyle sağlık hizmeti sunucularınca yapılan provizyon sorgulamalarında "
            "müstehaklığınızın sağlanamadığı ve gelir tespitinizin henüz yapılmadığı anlaşılmıştır. Gelir tespiti "
            "işleminin yapılabilmesi için ikamet ettiğiniz yerdeki Sosyal Yardımlaşma ve Dayanışma Vakfına 15 Mart "
            "2027 tarihine kadar şahsen müracaat edilmesi gerekmektedir. Belirtilen tarihe kadar müracaat edilmemesi "
            "hâlinde, ilgili mevzuat uyarınca en yüksek prim tutarı üzerinden aylık 2.640 TL genel sağlık sigortası "
            "primi tahakkuk ettirileceği ve tahakkuk eden primlerin ödenmemesi durumunda sağlık hizmetlerinden "
            "yararlanmanızın mümkün olmayacağı hususunda bilgilerinize rica olunur."
        ),
        "kritik": [
            {"ad": "son tarih", "kabul": ["15 Mart", "15.03", "15/03"]},
            {"ad": "başvuru yeri", "kabul": ["sosyal yardımlaşma", "vakf"]},
            {"ad": "aylık prim", "kabul": ["2.640", "2640"]},
        ],
        "beklenen": (
            "Sağlık sigortası kaydınıza baktık. Hiçbir sigortanız yok. Bu yüzden hastanede sigortanız görünmüyor. "
            "Gelirinizin ne kadar olduğu da henüz belirlenmedi. Bunun için 15 Mart 2027'ye kadar oturduğunuz yerdeki "
            "Sosyal Yardımlaşma ve Dayanışma Vakfına gidin. Kendiniz gidin. Gitmezseniz her ay 2.640 lira sağlık "
            "sigortası primi ödemeniz gerekir. Bu, en yüksek prim tutarıdır. Bu primleri ödemezseniz sağlık hizmeti "
            "alamazsınız."
        ),
    },
    {
        "id": "SAD-11",
        "tur": "SGK bilgilendirmesi",
        "metin": (
            "Sayın İşveren,\n"
            "İlgili mevzuat kapsamında Kurumumuza yapmış olduğunuz prim borcu yapılandırma başvurunuz incelenmiş olup "
            "başvurunuzun kabulüne karar verilmiştir. Yapılandırılan toplam 25.680,00 TL tutarındaki borcunuzun, "
            "tercihiniz doğrultusunda 12 (on iki) eşit taksitte ve aylık 2.140,00 TL olarak ödenmesi gerekmekte olup "
            "birinci taksidin son ödeme tarihi 30 Haziran 2027'dir. Müteakip taksitlerin ise izleyen her ayın son iş "
            "gününe kadar ödenmesi icap etmektedir. Bir takvim yılı içerisinde ikiden fazla taksidin süresinde "
            "ödenmemesi ya da cari aya ait primlerin ödenmemesi hâlinde yapılandırmadan doğan haklarınızın kaybedileceği "
            "ve borcun tamamının gecikme zammı ile birlikte tahsil edileceği hususunda bilgilerinize rica olunur."
        ),
        "kritik": [
            {"ad": "aylık taksit", "kabul": ["2.140", "2140"]},
            {"ad": "taksit sayısı", "kabul": ["12 taksit", "on iki taksit", "12 eşit", "on iki eşit", "12 (on iki)", "12 ay"]},
            {"ad": "ilk taksit son tarih", "kabul": ["30 Haziran", "30.06", "30/06"]},
            {"ad": "toplam borç", "kabul": ["25.680", "25680"]},
            {"ad": "bozulma koşulu", "kabul": ["ikiden fazla", "2'den fazla", "üç taksit", "3 taksit"]},
        ],
        "beklenen": (
            "Prim borcunuzu taksitle ödemek için başvurdunuz. Başvurunuz kabul edildi. Toplam borcunuz 25.680 lira. "
            "Bu borcu 12 eşit taksitte ödeyeceksiniz. Her taksit 2.140 lira. İlk taksidin son günü 30 Haziran 2027. "
            "Sonraki taksitleri her ayın son iş gününe kadar ödeyin. Bir yıl içinde ikiden fazla taksidi zamanında "
            "ödemezseniz bu hakkı kaybedersiniz. O ayın primini ödemezseniz de aynısı olur. O zaman borcun hepsini "
            "gecikme zammıyla birlikte ödemeniz gerekir."
        ),
    },
    {
        "id": "SAD-12",
        "tur": "SGK bilgilendirmesi",
        "metin": (
            "Sayın Sigortalı,\n"
            "Kurumumuza yapmış olduğunuz doğum borçlanması talebiniz doğrultusunda, borçlanılması talep edilen 720 "
            "günlük süreye ilişkin borçlanma tutarı, başvuru tarihindeki prime esas kazanç alt sınırı esas alınarak "
            "96.480,00 TL olarak hesaplanmıştır. Söz konusu tutarın, işbu yazının tebliğ tarihinden itibaren 1 (bir) ay "
            "içerisinde Kurumumuzla anlaşmalı bankalardan herhangi birine ya da e-Devlet Kapısı üzerinden ödenmesi "
            "gerekmektedir. Belirtilen süre içerisinde ödemenin yapılmaması hâlinde borçlanma talebiniz geçersiz "
            "sayılacak olup aynı süreler için yeniden borçlanma talebinde bulunulması hâlinde borçlanma tutarının yeni "
            "başvuru tarihindeki kazanç tutarları üzerinden hesaplanacağı hususunda bilgilerinize rica olunur."
        ),
        "kritik": [
            {"ad": "borçlanma tutarı", "kabul": ["96.480", "96480"]},
            {"ad": "süre", "kabul": ["1 ay", "bir ay", "1 (bir) ay", "30 gün", "otuz gün"]},
            {"ad": "borçlanılan gün", "kabul": ["720 gün", "yedi yüz yirmi gün"]},
            {"ad": "ödeme yeri", "kabul": ["banka", "e-devlet"]},
            {"ad": "sonuç", "kabul": ["geçersiz"]},
        ],
        "beklenen": (
            "Doğumdan sonra çalışmadığınız günleri sigortanıza saydırmak için başvurdunuz. 720 günlük süre için "
            "ödemeniz gereken tutar hesaplandı. Bu tutar 96.480 lira. Bu yazı elinize geçtikten sonra 1 ay içinde "
            "ödeyin. Anlaşmalı bir bankadan ya da e-Devlet'ten ödeyebilirsiniz. Bu sürede ödemezseniz başvurunuz "
            "geçersiz olur. Sonra yeniden başvurursanız tutar, yeni başvuru günündeki rakamlara göre baştan "
            "hesaplanır."
        ),
    },
    {
        "id": "SAD-13",
        "tur": "SGK bilgilendirmesi",
        "metin": (
            "Sayın İşveren,\n"
            "İşyeriniz adına Kurumumuza verilmesi gereken 2027 yılı Mart ayına ait aylık prim ve hizmet belgesinin "
            "yasal süresi içerisinde verilmediğinin tespit edilmesi üzerine, ilgili mevzuat hükümleri uyarınca "
            "tarafınıza 7.420,00 TL tutarında idari para cezası uygulanmasına karar verilmiştir. Söz konusu cezaya "
            "ilişkin itirazların, işbu tebligatın tebliğ tarihinden itibaren 15 (on beş) gün içerisinde, gerekçeli bir "
            "dilekçe ile belgenin süresinde verildiğini ya da gecikmenin mücbir sebepten kaynaklandığını tevsik eden "
            "belgeler eklenmek suretiyle Sosyal Güvenlik İl Müdürlüğüne yapılması gerekmektedir. Süresi içerisinde "
            "itiraz edilmemesi ve ödeme yapılmaması hâlinde cezanın kesinleşeceği ve kesinleşen alacağın cebren tahsil "
            "edileceği hususunda bilgilerinize rica olunur."
        ),
        "kritik": [
            {"ad": "ceza tutarı", "kabul": ["7.420", "7420"]},
            {"ad": "itiraz süresi", "kabul": ["15 gün", "on beş gün", "15 (on beş) gün"]},
            {"ad": "itiraz yeri", "kabul": ["il müdürlüğ"]},
            {"ad": "dönem", "kabul": ["Mart ayı", "Mart 2027", "2027 Mart"]},
        ],
        "beklenen": (
            "İş yerinizin 2027 Mart ayına ait prim ve hizmet belgesini zamanında vermediniz. Bu yüzden size 7.420 "
            "lira para cezası verildi. Bu cezaya itiraz edebilirsiniz. Bunun için 15 gününüz var. Süre, bu yazı "
            "elinize geçtiği gün başlar. Neden itiraz ettiğinizi bir dilekçeyle yazın. Belgeyi zamanında verdiğinizi "
            "gösteren kâğıtları ekleyin. Gecikme elinizde olmayan bir sebepten olduysa bunu gösteren kâğıtları ekleyin. "
            "Dilekçeyi Sosyal Güvenlik İl Müdürlüğüne verin. İtiraz etmez ve ödemezseniz ceza kesinleşir. Sonra para "
            "sizden zorla alınır."
        ),
    },
    # ------------------------------------------------------------ vergi dairesi yazısı
    {
        "id": "SAD-14",
        "tur": "vergi dairesi yazısı",
        "metin": (
            "Sayın Mükellef,\n"
            "Dairemiz kayıtlarına göre 2025 takvim yılına ilişkin gelir vergisinden kaynaklanan ve vadesinde ödenmemiş "
            "bulunan 9.615,00 TL asıl alacak ile buna bağlı gecikme zammının, işbu ödeme emrinin tebliğ tarihinden "
            "itibaren 15 (on beş) gün içerisinde Dairemiz veznesine ya da anlaşmalı bankalara ödenmesi veya aynı süre "
            "içerisinde mal bildiriminde bulunulması gerekmektedir. Belirtilen süre içerisinde ödeme yapılmaması ya da "
            "mal bildiriminde bulunulmaması hâlinde, ilgili mevzuat uyarınca mal varlığınız üzerine haciz "
            "uygulanacağı tabiidir. Ödeme emrine konu borcun bulunmadığı, kısmen ödendiği veya zaman aşımına uğradığı "
            "iddiasında bulunulması hâlinde, aynı süre içerisinde vergi mahkemesinde dava açılabileceği hususu tebliğ "
            "olunur."
        ),
        "kritik": [
            {"ad": "borç tutarı", "kabul": ["9.615", "9615"]},
            {"ad": "süre", "kabul": ["15 gün", "on beş gün", "15 (on beş) gün"]},
            {"ad": "mal bildirimi", "kabul": ["mal bildir", "mallarınızı bildir", "malvarlığınızı bildir", "mal varlığınızı bildir"]},
            {"ad": "yaptırım", "kabul": ["haciz", "hacz", "el kon"]},
            {"ad": "dava yeri", "kabul": ["vergi mahkeme"]},
        ],
        "beklenen": (
            "2025 yılı gelir vergisi borcunuzu zamanında ödemediniz. Borcunuz 9.615 lira. Buna gecikme zammı da "
            "eklenir. Bu yazı elinize geçtikten sonra 15 gününüz var. Bu sürede borcu vergi dairesinin veznesine ya da "
            "anlaşmalı bir bankaya ödeyin. Ödeyemiyorsanız aynı sürede mallarınızı vergi dairesine bildirin. Buna mal "
            "bildirimi denir. İkisini de yapmazsanız mallarınıza haciz konur. Borcunuz olmadığını düşünüyorsanız dava "
            "açabilirsiniz. Bir kısmını ödediyseniz ya da borç zaman aşımına uğradıysa da dava açabilirsiniz. Davayı "
            "aynı süre içinde vergi mahkemesinde açın."
        ),
    },
    {
        "id": "SAD-15",
        "tur": "vergi dairesi yazısı",
        "metin": (
            "Sayın Mükellef,\n"
            "Dairemizce yapılan çapraz kontroller neticesinde, adınıza kayıtlı bulunan konutun 2026 takvim yılında "
            "kiraya verildiği ve elde edilen kira gelirinin beyan sınırını aştığı hâlde yıllık gelir vergisi "
            "beyannamesinin verilmediği tespit edilmiştir. Bu itibarla söz konusu kira gelirine ilişkin beyannamenin, "
            "işbu davet yazısının tebliğ tarihinden itibaren 30 (otuz) gün içerisinde Hazır Beyan Sistemi aracılığıyla "
            "ya da Dairemize şahsen müracaat edilmek suretiyle verilmesi gerekmektedir. Beyanname ekinde kira "
            "sözleşmesinin bir sureti ile kira bedelinin tahsil edildiğini gösterir banka dekontlarının ibraz edilmesi "
            "icap etmektedir. Süresinde beyanda bulunulmaması hâlinde verginin Dairemizce resen tarh edileceği ve vergi "
            "ziyaı cezası uygulanacağı hususunda bilgilerinize rica olunur."
        ),
        "kritik": [
            {"ad": "süre", "kabul": SURE30},
            {"ad": "konu", "kabul": ["kira gelir"]},
            {"ad": "gerekli belge 1", "kabul": ["kira sözleşme", "kira kontrat"]},
            {"ad": "gerekli belge 2", "kabul": ["dekont"]},
            {"ad": "yaptırım", "kabul": ["ceza"]},
        ],
        "beklenen": (
            "Evinizi 2026 yılında kiraya verdiniz. Aldığınız kira geliri beyan sınırını geçti. Ama bu gelir için vergi "
            "beyannamesi vermediniz. Bu yazı elinize geçtikten sonra 30 gününüz var. Bu sürede beyannamenizi verin. "
            "İnternetten Hazır Beyan Sistemi ile verebilirsiniz. Ya da vergi dairesine kendiniz gidebilirsiniz. "
            "Beyannamenin yanına kira sözleşmenizin bir kopyasını ekleyin. Kirayı aldığınızı gösteren banka "
            "dekontlarını da ekleyin. Zamanında vermezseniz vergiyi vergi dairesi kendisi hesaplar. Ayrıca size ceza "
            "da kesilir."
        ),
    },
    {
        "id": "SAD-16",
        "tur": "vergi dairesi yazısı",
        "metin": (
            "Sayın Mükellef,\n"
            "Dairemiz yoklama memurlarınca 12 Ekim 2027 tarihinde vergi kayıtlarınızda beyan etmiş olduğunuz işyeri "
            "adresinde yapılan yoklama neticesinde, adreste herhangi bir ticari faaliyetin sürdürülmediği ve "
            "işyerinizin başka bir şahıs tarafından kullanıldığı tespit edilmiş olup bu hususa ilişkin yoklama fişi "
            "tanzim edilmiştir. Faaliyetinize devam ediyor olmanız hâlinde, işbu yazının tebliğinden itibaren 10 (on) "
            "gün içerisinde, güncel işyeri adresinize ait kira sözleşmesi veya tapu belgesi ile birlikte Dairemiz "
            "Mükellef Hizmetleri Servisine şahsen müracaat ederek adres değişikliği bildiriminde bulunmanız "
            "gerekmektedir. Aksi takdirde mükellefiyet kaydınızın resen terkin edileceği ve ilgili mevzuat uyarınca "
            "özel usulsüzlük cezası uygulanacağı hususunda bilgilerinize rica olunur."
        ),
        "kritik": [
            {"ad": "süre", "kabul": ["10 gün", "on gün", "10 (on) gün"]},
            {"ad": "gerekli belge", "kabul": ["kira sözleşme", "kira kontrat", "tapu"]},
            {"ad": "başvuru yeri", "kabul": ["mükellef hizmet"]},
            {"ad": "sonuç", "kabul": ["terkin", "kaydınız kapat", "kaydınızı kapat", "kaydınız silin", "kaydınızı sil"]},
            {"ad": "ceza", "kabul": ["ceza"]},
        ],
        "beklenen": (
            "Vergi dairesinden görevliler 12 Ekim 2027'de iş yerinizin kayıtlı adresine gitti. Orada hiçbir ticari iş "
            "yapılmıyordu. İş yerini başka biri kullanıyordu. Bu durum bir kâğıda yazıldı. İşinize hâlâ devam "
            "ediyorsanız yeni adresinizi bildirin. Bunun için 10 gününüz var. Süre, bu yazı elinize geçtiği gün "
            "başlar. Yeni iş yerinizin kira sözleşmesini ya da tapusunu alın. Vergi dairesinin Mükellef Hizmetleri "
            "bölümüne kendiniz gidin. Gitmezseniz vergi kaydınız kapatılır. Ayrıca size ceza kesilir."
        ),
    },
    {
        "id": "SAD-17",
        "tur": "vergi dairesi yazısı",
        "metin": (
            "Sayın Mükellef,\n"
            "2027 yılı Nisan dönemine ait katma değer vergisi beyannamesinin kanuni süresinden sonra verildiğinin "
            "tespit edilmesi üzerine, ilgili mevzuat hükümleri çerçevesinde adınıza 2.300,00 TL tutarında usulsüzlük "
            "cezası kesilmiş olup söz konusu ceza ihbarnamesi işbu yazı ekinde tarafınıza tebliğ edilmektedir. Ceza "
            "ihbarnamesine karşı, tebliğ tarihinden itibaren 30 (otuz) gün içerisinde yetkili vergi mahkemesinde dava "
            "açılması mümkündür. Belirtilen süre içerisinde dava açılmaması hâlinde cezanın kesinleşeceği ve "
            "kesinleşen cezanın vadesinde ödenmemesi durumunda ilgili mevzuat uyarınca gecikme zammı uygulanacağı "
            "hususunda bilgilerinize rica olunur."
        ),
        "kritik": [
            {"ad": "ceza tutarı", "kabul": ["2.300", "2300", "iki bin üç yüz"]},
            {"ad": "süre", "kabul": SURE30},
            {"ad": "dava yeri", "kabul": ["vergi mahkeme"]},
            {"ad": "dönem", "kabul": ["Nisan"]},
        ],
        "beklenen": (
            "2027 yılı Nisan ayının KDV (katma değer vergisi) beyannamesini geç verdiniz. Bu yüzden size 2.300 lira "
            "ceza kesildi. Ceza kâğıdı bu yazının ekinde. Cezaya karşı dava açabilirsiniz. Bunun için 30 gününüz var. "
            "Süre, bu yazı elinize geçtiği gün başlar. Davayı vergi mahkemesinde açın. Dava açmazsanız ceza "
            "kesinleşir. Kesinleşen cezayı zamanında ödemezseniz gecikme zammı eklenir."
        ),
    },
    {
        "id": "SAD-18",
        "tur": "vergi dairesi yazısı",
        "metin": (
            "Sayın İlgili,\n"
            "Dairemize intikal eden bilgilerden, murisiniz adına kayıtlı taşınmazlar ile banka mevduatının ölüm yoluyla "
            "tarafınıza intikal ettiği, ancak bu intikale ilişkin veraset ve intikal vergisi beyannamesinin henüz "
            "verilmediği anlaşılmıştır. Söz konusu beyannamenin, ölüm tarihinden itibaren 4 (dört) ay içerisinde, "
            "mahkemeden ya da noterden alınacak mirasçılık belgesi, taşınmazlara ait tapu kayıtları ve bankalardan "
            "temin edilecek ölüm tarihi itibarıyla düzenlenmiş hesap bakiye yazıları eklenmek suretiyle Dairemize "
            "verilmesi gerekmektedir. Beyannamenin süresinde verilmemesi hâlinde verginin resen tarh edileceği ve ceza "
            "uygulanacağı, ayrıca vergi ödenmeden ilgili taşınmazların mirasçılar adına tescili ile mevduatın "
            "ödenmesinin mümkün olmayacağı hususunda bilgilerinize rica olunur."
        ),
        "kritik": [
            {"ad": "süre", "kabul": ["4 ay", "dört ay", "4 (dört) ay"]},
            {"ad": "gerekli belge 1", "kabul": ["mirasçılık belge", "veraset ilam"]},
            {"ad": "gerekli belge 2", "kabul": ["tapu"]},
            {"ad": "gerekli belge 3", "kabul": ["bakiye"]},
        ],
        "beklenen": (
            "Ölen yakınınızdan size ev, arsa gibi taşınmaz mallar ve bankada para kaldı. Bunun için veraset ve intikal "
            "vergisi beyannamesi vermeniz gerekiyor. Bunu henüz vermediniz. Beyannameyi ölüm tarihinden sonraki 4 ay "
            "içinde verin. Yanına şunları ekleyin: mahkemeden ya da noterden alacağınız mirasçılık belgesi, "
            "mülklerin tapu kayıtları, bankalardan alacağınız hesap bakiye yazıları. Bu yazılar ölüm günündeki parayı "
            "göstermeli. Beyannameyi vergi dairesine verin. Zamanında vermezseniz vergiyi vergi dairesi kendisi "
            "hesaplar. Size ceza da kesilir. Ayrıca vergi ödenmeden mülkler sizin adınıza geçmez. Bankadaki parayı da "
            "alamazsınız."
        ),
    },
    {
        "id": "SAD-19",
        "tur": "vergi dairesi yazısı",
        "metin": (
            "Sayın Mükellef,\n"
            "Adınıza kayıtlı bulunan motorlu taşıta ilişkin 2027 yılı motorlu taşıtlar vergisinin ikinci taksidi olan "
            "4.215,00 TL'nin son ödeme tarihinin 31 Temmuz 2027 olduğu hususu hatırlatılır. Söz konusu tutarın "
            "belirtilen tarihe kadar Dairemiz veznesine, anlaşmalı bankalara ya da İnternet Vergi Dairesi aracılığıyla "
            "ödenmesi gerekmekte olup süresinde ödenmeyen tutara ilgili mevzuat uyarınca vade tarihinden itibaren "
            "gecikme zammı uygulanacaktır. Ayrıca motorlu taşıtlar vergisi borcu bulunan araçların satış ve devir "
            "işlemlerinin, borcun tamamı ödenmedikçe noterlerce gerçekleştirilmesinin mümkün olmadığı hususu da "
            "dikkate alınarak gerekli ödemenin vaktinde yapılması hususunda bilgilerinize rica olunur."
        ),
        "kritik": [
            {"ad": "tutar", "kabul": ["4.215", "4215"]},
            {"ad": "son tarih", "kabul": ["31 Temmuz", "31.07", "31/07"]},
            {"ad": "ödeme yeri", "kabul": ["internet vergi dairesi", "vezne", "banka"]},
            {"ad": "sonuç", "kabul": ["satış", "satama", "satılama", "devred", "devir"]},
        ],
        "beklenen": (
            "Aracınızın 2027 yılı motorlu taşıtlar vergisinin ikinci taksidini ödemeniz gerekiyor. Tutar 4.215 lira. "
            "Son ödeme günü 31 Temmuz 2027. Parayı vergi dairesinin veznesine, anlaşmalı bir bankaya ya da İnternet "
            "Vergi Dairesine ödeyebilirsiniz. Geç öderseniz gecikme zammı eklenir. Vergi borcu olan araç satılamaz. "
            "Borcun hepsini ödemeden noterde aracı satamaz ya da devredemezsiniz."
        ),
    },
    # ------------------------------------------------------------ okul duyurusu
    {
        "id": "SAD-20",
        "tur": "okul duyurusu",
        "metin": (
            "Sayın Veli,\n"
            "2027-2028 eğitim öğretim yılında ilkokul birinci sınıfa başlayacak öğrencilerin kayıt işlemleri, adrese "
            "dayalı kayıt sistemi esas alınarak e-Okul Sistemi üzerinden otomatik olarak gerçekleştirilecek olup kayıt "
            "işlemlerinin tamamlanabilmesi amacıyla velilerin 23–27 Ağustos 2027 tarihleri arasında Okul Müdürlüğüne "
            "bizzat müracaat etmeleri gerekmektedir. Müracaat esnasında öğrenciye ait 2 (iki) adet vesikalık "
            "fotoğraf ile velinin kimlik belgesinin ibraz edilmesi ve öğrencinin sağlık durumuna ilişkin bilgi "
            "formunun doldurulması icap etmektedir. Belirtilen tarihler arasında müracaat edemeyecek velilerin, "
            "kayıt işlemlerinde aksaklık yaşanmaması bakımından okul idaresiyle önceden irtibata geçmeleri hususunda "
            "bilgilerinizi rica ederim."
        ),
        "kritik": [
            {"ad": "gerekli belge (fotoğraf)", "kabul": ["2 vesikalık", "iki vesikalık", "2 adet vesikalık",
                                                        "iki adet vesikalık", "2 (iki) adet vesikalık", "2 fotoğraf",
                                                        "iki fotoğraf"]},
            {"ad": "başlangıç tarihi", "kabul": ["23 Ağustos", "23.08", "23/08", "23–27", "23-27"]},
            {"ad": "bitiş tarihi", "kabul": ["27 Ağustos", "27.08", "27/08", "23–27", "23-27"]},
            {"ad": "başvuru yeri", "kabul": ["okul müdür", "okulun müdür"]},
            {"ad": "gerekli belge (kimlik)", "kabul": ["kimlik", "kimliğ"]},
        ],
        "beklenen": (
            "Çocuğunuz 2027-2028 yılında ilkokul birinci sınıfa başlayacak. Kaydı, adresinize göre e-Okul sistemi "
            "kendiliğinden yapacak. Ama kaydın tamamlanması için okula gelmeniz gerekiyor. 23 Ağustos ile 27 Ağustos "
            "2027 arasında okul müdürlüğüne kendiniz gelin. Yanınıza şunları alın: çocuğunuzun 2 vesikalık "
            "fotoğrafı, kendi kimliğiniz. Okulda çocuğunuzun sağlık durumuyla ilgili bir form dolduracaksınız. Bu "
            "günlerde gelemeyecekseniz okulla önceden konuşun."
        ),
    },
    {
        "id": "SAD-21",
        "tur": "okul duyurusu",
        "metin": (
            "Sayın Veli,\n"
            "2027-2028 eğitim öğretim yılı birinci döneminde öğrencilerimizin akademik gelişim süreçlerinin, "
            "devam-devamsızlık durumlarının ve okul içi davranışlarının değerlendirilmesi ile ailelerimizle iş birliği "
            "imkânlarının artırılması amacıyla, 14 Ekim 2027 tarihinde saat 17.30'da okulumuz konferans salonunda "
            "genel veli toplantısı icra edilecek olup toplantının akabinde sınıf öğretmenlerimizle ilgili dersliklerde "
            "bireysel görüşme yapılması planlanmaktadır. Öğrencilerimizin eğitim süreçlerinin sağlıklı bir şekilde "
            "yürütülebilmesi bakımından toplantıya velilerimizin bizzat iştirakleri büyük önem arz etmekte olup "
            "mazereti sebebiyle katılım sağlayamayacak velilerimizin en geç 12 Ekim 2027 tarihine kadar sınıf "
            "öğretmeniyle irtibata geçmeleri hususunda bilgilerinizi rica ederim."
        ),
        "kritik": [
            {"ad": "toplantı tarihi", "kabul": ["14 Ekim", "14.10", "14/10"]},
            {"ad": "saat", "kabul": ["17.30", "17:30", "17,30", "beş buçuk"]},
            {"ad": "yer", "kabul": ["konferans salon"]},
            {"ad": "mazeret bildirme son tarihi", "kabul": ["12 Ekim", "12.10", "12/10"]},
            {"ad": "kime haber verilecek", "kabul": ["sınıf öğretmen"]},
        ],
        "beklenen": (
            "Okulda veli toplantısı yapılacak. Toplantı 14 Ekim 2027'de, saat 17.30'da. Yer okulun konferans salonu. "
            "Toplantıda çocuğunuzun dersleri, devamsızlığı ve okuldaki davranışları konuşulacak. Toplantıdan sonra "
            "sınıf öğretmeniyle sınıfta tek tek görüşebilirsiniz. Toplantıya kendiniz gelmeniz çok önemli. "
            "Gelemeyecekseniz en geç 12 Ekim 2027'ye kadar sınıf öğretmenine haber verin."
        ),
    },
    {
        "id": "SAD-22",
        "tur": "okul duyurusu",
        "metin": (
            "Sayın Veli,\n"
            "Velisi bulunduğunuz öğrencinin ikamet adresinin değişmesi sebebiyle okulumuzdan başka bir okula nakil "
            "talebinde bulunulması hâlinde, nakil işlemlerinin ilgili mevzuat çerçevesinde e-Okul Veli Bilgilendirme "
            "Sistemi üzerinden ya da nakil yapılmak istenen okul müdürlüğüne şahsen müracaat edilmek suretiyle "
            "başlatılması gerekmektedir. Müracaat esnasında yeni adresi gösterir, e-Devlet üzerinden alınmış yerleşim "
            "yeri belgesi ile veli dilekçesinin ibraz edilmesi icap etmekte olup nakil talepleri ders yılı içerisinde "
            "2 Kasım 2027 tarihine kadar kabul edilecektir. Nakil işlemi tamamlanıncaya kadar öğrencinin okulumuzdaki "
            "derslere devam etmesi zorunlu olup bu süre zarfında devam edilmeyen günlerin özürsüz devamsızlık olarak "
            "kaydedileceği hususunda bilgilerinizi rica ederim."
        ),
        "kritik": [
            {"ad": "son tarih", "kabul": ["2 Kasım", "02.11", "2.11", "2/11", "02/11"]},
            {"ad": "gerekli belge 1", "kabul": ["yerleşim yeri", "ikametgâh", "ikametgah", "adres belge"]},
            {"ad": "gerekli belge 2", "kabul": ["dilekçe"]},
            {"ad": "başvuru yeri", "kabul": ["e-okul", "yeni okul", "gideceği okul", "istenen okul"]},
            {"ad": "devam zorunluluğu", "kabul": ["devamsız"]},
        ],
        "beklenen": (
            "Taşındığınız için çocuğunuzu başka bir okula aldırmak isteyebilirsiniz. Bunun için iki yolla "
            "başvurabilirsiniz. İnternetten e-Okul Veli Bilgilendirme Sistemi ile başvurabilirsiniz. Ya da "
            "çocuğunuzun gideceği yeni okulun müdürlüğüne kendiniz gidebilirsiniz. Başvururken iki belge verin. Biri "
            "e-Devlet'ten alacağınız yerleşim yeri belgesi. Bu belge yeni adresinizi gösterir. Diğeri sizin "
            "yazacağınız dilekçe. Nakil başvuruları 2 Kasım 2027'ye kadar alınır. Nakil bitene kadar çocuğunuz bu "
            "okula gelmeye devam etmeli. Gelmediği günler özürsüz devamsızlık sayılır."
        ),
    },
    {
        "id": "SAD-23",
        "tur": "okul duyurusu",
        "metin": (
            "Sayın Veli,\n"
            "Okul Aile Birliğimiz tarafından, maddi imkânları kısıtlı olup akademik başarı gösteren öğrencilerimize "
            "2027-2028 eğitim öğretim yılı boyunca 8 (sekiz) ay süreyle aylık 1.500,00 TL karşılıksız burs verilmesi "
            "kararlaştırılmıştır. Burs programına başvuruda bulunmak isteyen velilerimizin, hanede yaşayan bireylerin "
            "toplam gelirini gösterir gelir belgesi ile öğrencinin bir önceki yıla ait karne fotokopisini doldurulmuş "
            "başvuru formuna ekleyerek en geç 20 Kasım 2027 tarihine kadar okulumuz Rehberlik Servisine teslim "
            "etmeleri gerekmektedir. Süresi içerisinde teslim edilmeyen ya da eksik belgeyle yapılan başvuruların "
            "değerlendirmeye alınmayacağı, değerlendirme sonuçlarının ise Aralık ayının ilk haftası içerisinde "
            "velilere bildirileceği hususunda bilgilerinizi rica ederim."
        ),
        "kritik": [
            {"ad": "son tarih", "kabul": ["20 Kasım", "20.11", "20/11"]},
            {"ad": "aylık burs", "kabul": ["1.500", "1500", "bin beş yüz"]},
            {"ad": "gerekli belge 1", "kabul": ["gelir belge"]},
            {"ad": "gerekli belge 2", "kabul": ["karne"]},
            {"ad": "başvuru yeri", "kabul": ["rehberlik"]},
        ],
        "beklenen": (
            "Okul Aile Birliği bazı öğrencilere burs verecek. Burs, ailesinin parası az olan ama derslerinde başarılı "
            "öğrenciler için. Burs geri ödenmez. Her ay 1.500 lira verilecek. 2027-2028 okul yılında 8 ay boyunca "
            "verilecek. Başvurmak için şunları hazırlayın: başvuru formu, evde yaşayanların toplam gelirini gösteren "
            "gelir belgesi, çocuğunuzun geçen yılki karnesinin fotokopisi. Bunları en geç 20 Kasım 2027'ye kadar "
            "okulun Rehberlik Servisine verin. Geç ya da eksik verilen başvurulara bakılmaz. Sonuçlar Aralık ayının "
            "ilk haftasında size bildirilir."
        ),
    },
    {
        "id": "SAD-24",
        "tur": "okul duyurusu",
        "metin": (
            "Sayın Veli,\n"
            "Okulumuz pansiyonunda 2027-2028 eğitim öğretim yılında parasız ya da paralı yatılı olarak barınmak "
            "isteyen öğrencilerin başvurularının en geç 10 Eylül 2027 tarihine kadar Okul Müdürlüğüne yapılması "
            "gerekmektedir. Başvuru dosyasında, öğrencinin toplu yaşama engel bir hastalığının bulunmadığını gösterir "
            "sağlık raporu, ailenin ikamet adresini gösterir yerleşim yeri belgesi ve veli tarafından imzalanmış "
            "taahhütnamenin bulunması zorunludur. Paralı yatılı olarak kabul edilen öğrencilerin yıllık pansiyon "
            "ücreti olan 18.000,00 TL'nin, ilk taksidi kayıt esnasında olmak üzere 4 (dört) eşit taksitte okul "
            "pansiyon hesabına yatırılması icap etmekte olup taksitlerin süresinde ödenmemesi hâlinde öğrencinin "
            "pansiyonla ilişiğinin kesileceği hususunda bilgilerinizi rica ederim."
        ),
        "kritik": [
            {"ad": "son tarih", "kabul": ["10 Eylül", "10.09", "10/09"]},
            {"ad": "gerekli belge", "kabul": ["sağlık rapor"]},
            {"ad": "yıllık ücret", "kabul": ["18.000", "18000", "on sekiz bin"]},
            {"ad": "taksit sayısı", "kabul": ["4 eşit", "dört eşit", "4 taksit", "dört taksit", "4 (dört)"]},
            {"ad": "yaptırım", "kabul": ["ilişiğ", "çıkarıl"]},
        ],
        "beklenen": (
            "Çocuğunuz 2027-2028 yılında okulun pansiyonunda kalabilir. Parasız ya da paralı kalmak için "
            "başvurabilirsiniz. Başvurunuzu en geç 10 Eylül 2027'ye kadar okul müdürlüğüne yapın. Başvuruya şunları "
            "ekleyin: çocuğunuzun toplu yaşamaya engel bir hastalığı olmadığını gösteren sağlık raporu, adresinizi "
            "gösteren yerleşim yeri belgesi, sizin imzaladığınız taahhütname. Çocuğunuz paralı kalacaksa yıllık ücret "
            "18.000 lira. Bu parayı 4 eşit taksitte okulun pansiyon hesabına yatırın. İlk taksidi kayıt sırasında "
            "ödeyin. Taksitleri zamanında ödemezseniz çocuğunuz pansiyondan çıkarılır."
        ),
    },
    # ------------------------------------------------------------ banka bilgilendirmesi
    {
        "id": "SAD-25",
        "tur": "banka bilgilendirmesi",
        "metin": (
            "Değerli Müşterimiz,\n"
            "Bankamız ile aranızda akdedilmiş bulunan kredi kartı üyelik sözleşmesi hükümleri çerçevesinde, kartınıza "
            "ait yıllık kart üyelik ücreti olan 1.250,00 TL'nin 15 Ocak 2028 tarihli hesap özetinize yansıtılacağı "
            "hususunu bilgilerinize sunarız. Söz konusu ücretin tahakkuk ettirilmesini istememeniz hâlinde, hesap özeti "
            "tarihinden önce kartınızın kullanımına son verilerek kart sözleşmesinin feshedilmesi talebinizin Müşteri "
            "İletişim Merkezimize ya da herhangi bir şubemize iletilmesi gerekmektedir. Ücretin hesap özetinize "
            "yansıtılmasını müteakip 30 (otuz) gün içerisinde kartınızın kapatılması talebinde bulunmanız durumunda, "
            "tahsil edilen ücret, kartın kullanılmayan dönemi ile orantılı olarak tarafınıza iade edilecektir."
        ),
        "kritik": [
            {"ad": "ücret", "kabul": ["1.250", "1250", "bin iki yüz elli"]},
            {"ad": "tarih", "kabul": ["15 Ocak", "15.01", "15/01"]},
            {"ad": "başvuru yeri", "kabul": ["müşteri iletişim", "şube"]},
            {"ad": "iade süresi", "kabul": SURE30},
            {"ad": "iade", "kabul": ["iade", "geri öden", "geri veril", "geri al"]},
        ],
        "beklenen": (
            "Kredi kartınızın yıllık ücreti 1.250 lira. Bu ücret 15 Ocak 2028 tarihli hesap özetinize (ekstrenize) "
            "yazılacak. Bu ücreti ödemek istemiyorsanız kartınızı kapatın. Bunu hesap özeti tarihinden önce yapın. "
            "Bunun için bankanın Müşteri İletişim Merkezine ya da bir şubeye başvurun. Ücret hesap özetinize "
            "yazıldıktan sonra da kartı kapatabilirsiniz. Bunu 30 gün içinde yaparsanız ücretin bir kısmı size geri "
            "verilir. Geri verilen para, kartı kullanmadığınız süreye göre hesaplanır."
        ),
    },
    {
        "id": "SAD-26",
        "tur": "banka bilgilendirmesi",
        "metin": (
            "Sayın Müşterimiz,\n"
            "Bankamızdan kullanmış olduğunuz ihtiyaç kredisine ilişkin olarak 5 Mart 2027 vade tarihli 6.830,00 TL "
            "tutarındaki taksidin vadesinde ödenmemiş olduğu tespit edilmiş olup ödenmemiş taksit tutarına vade "
            "tarihinden itibaren sözleşmede belirlenen oranda gecikme faizi işletilmektedir. İşbu bildirimin "
            "tarafınıza ulaşmasından itibaren 30 (otuz) gün içerisinde gecikmiş taksit tutarının gecikme faizi ile "
            "birlikte ödenmemesi hâlinde, kredi sözleşmesi hükümleri uyarınca kalan borcun tamamının muaccel "
            "kılınabileceği ve alacağın tahsili amacıyla yasal takip başlatılabileceği, ayrıca ödeme performansınıza "
            "ilişkin bilgilerin Kredi Kayıt Bürosu kayıtlarına yansıtılacağı hususunu bilgilerinize sunarız."
        ),
        "kritik": [
            {"ad": "taksit tutarı", "kabul": ["6.830", "6830"]},
            {"ad": "vade tarihi", "kabul": ["5 Mart", "05.03", "5.03", "5/03", "05/03"]},
            {"ad": "süre", "kabul": SURE30},
            {"ad": "sonuç", "kabul": ["borcun tamam", "borcun hepsi", "bütün borc", "tüm borc", "muaccel"]},
            {"ad": "kredi sicili", "kabul": ["kredi kayıt", "kkb", "sicil"]},
        ],
        "beklenen": (
            "Bankadan ihtiyaç kredisi çektiniz. 5 Mart 2027'de ödemeniz gereken 6.830 liralık taksidi ödemediniz. Bu "
            "taksite o günden beri gecikme faizi işliyor. Bu yazı size ulaştıktan sonra 30 gününüz var. Bu sürede "
            "geciken taksidi faiziyle birlikte ödeyin. Ödemezseniz banka kalan borcun tamamını bir anda isteyebilir. "
            "Parasını almak için yasal takip de başlatabilir. Ayrıca geç ödemeniz Kredi Kayıt Bürosu kayıtlarına "
            "işlenir."
        ),
    },
    {
        "id": "SAD-27",
        "tur": "banka bilgilendirmesi",
        "metin": (
            "Değerli Müşterimiz,\n"
            "Bankamız nezdinde adınıza açılmış bulunan vadesiz mevduat hesabınızda son 2 (iki) yıllık dönem "
            "içerisinde herhangi bir işlem gerçekleştirilmediği tespit edilmiş olup hesabınızın güncel bakiyesi 312,40 "
            "TL'dir. Bankacılık hizmetleri sözleşmesi hükümleri çerçevesinde, işbu bildirimin tarihinden itibaren 90 "
            "(doksan) gün içerisinde hesabınızda herhangi bir işlem yapılmaması ya da hesabın kullanımına devam "
            "edileceğine ilişkin talimat verilmemesi hâlinde hesabınızın kapatılacağı ve mevcut bakiyenin, adınıza "
            "açılacak ve faiz işletilmeyecek bir hesaba aktarılarak talep edilinceye kadar muhafaza edileceği hususunu "
            "bilgilerinize sunarız. Hesabınızın açık tutulmasını talep etmeniz hâlinde, kimlik belgenizle birlikte "
            "herhangi bir şubemize başvurmanız ya da mobil bankacılık uygulamamız üzerinden talimat vermeniz yeterli "
            "olacaktır."
        ),
        "kritik": [
            {"ad": "süre", "kabul": ["90 gün", "doksan gün", "90 (doksan) gün", "3 ay", "üç ay"]},
            {"ad": "bakiye", "kabul": ["312,40", "312"]},
            {"ad": "işlemsiz süre", "kabul": ["2 yıl", "iki yıl", "2 (iki) yıl"]},
            {"ad": "başvuru yeri", "kabul": ["şube", "mobil"]},
            {"ad": "gerekli belge", "kabul": ["kimlik", "kimliğ"]},
        ],
        "beklenen": (
            "Bankamızdaki vadesiz hesabınızda 2 yıldır hiçbir işlem yapılmadı. Hesabınızda şu an 312,40 lira var. Bu "
            "yazının tarihinden sonra 90 gününüz var. Bu sürede hesabınızda bir işlem yapın. Ya da hesabı kullanmaya "
            "devam edeceğinizi bize bildirin. Yapmazsanız hesabınız kapatılır. İçindeki para, faiz işlemeyen başka "
            "bir hesaba aktarılır. Siz isteyene kadar orada bekler. Hesabınızın açık kalmasını istiyorsanız "
            "kimliğinizle bir şubemize gelin. Ya da mobil bankacılık uygulamamızdan bize bildirin."
        ),
    },
    {
        "id": "SAD-28",
        "tur": "banka bilgilendirmesi",
        "metin": (
            "Değerli Müşterimiz,\n"
            "Bankamız ile aranızda akdedilmiş bulunan kredi kartı üyelik sözleşmesinin ücretlere ilişkin hükümlerinde "
            "değişiklik yapılmasına karar verilmiş olup söz konusu değişiklikler 1 Şubat 2028 tarihinden itibaren "
            "yürürlüğe girecektir. Bu kapsamda nakit avans işlemlerinde tahsil edilmekte olan işlem ücreti 45,00 "
            "TL'den 60,00 TL'ye yükseltilecektir. Yapılan değişikliği kabul etmemeniz hâlinde, işbu bildirimin "
            "tarafınıza ulaşmasından itibaren 30 (otuz) gün içerisinde herhangi bir ücret ödemeksizin sözleşmeyi "
            "feshetme hakkınız bulunmakta olup fesih talebinizin şubelerimiz ya da Müşteri İletişim Merkezimiz "
            "aracılığıyla iletilmesi gerekmektedir. Belirtilen süre içerisinde itirazda bulunulmaması ve kartınızın "
            "kullanılmaya devam edilmesi hâlinde değişikliklerin tarafınızca kabul edilmiş sayılacağı hususunu "
            "bilgilerinize sunarız."
        ),
        "kritik": [
            {"ad": "yürürlük tarihi", "kabul": ["1 Şubat", "01.02", "1.02", "1/02", "01/02"]},
            {"ad": "eski ücret", "kabul": ["45 TL", "45 lira", "45,00"]},
            {"ad": "yeni ücret", "kabul": ["60 TL", "60 lira", "60,00"]},
            {"ad": "itiraz süresi", "kabul": SURE30},
            {"ad": "ücretsiz fesih", "kabul": ["ücretsiz", "ücret ödemeden", "ücret ödemeksizin", "ücret ödemez",
                                               "para ödemeden"]},
        ],
        "beklenen": (
            "Banka, kredi kartı sözleşmesindeki bazı ücretleri değiştiriyor. Değişiklik 1 Şubat 2028'de başlıyor. "
            "Karttan nakit para çektiğinizde ödediğiniz ücret artıyor. Bu ücret 45 liradan 60 liraya çıkıyor. Bu "
            "değişikliği kabul etmiyorsanız sözleşmeyi bitirebilirsiniz. Bunun için hiçbir ücret ödemezsiniz. Bu "
            "yazı size ulaştıktan sonra 30 gününüz var. Kartı kapatmak için bir şubeye ya da Müşteri İletişim "
            "Merkezine başvurun. Bu sürede itiraz etmez ve kartı kullanmaya devam ederseniz değişikliği kabul etmiş "
            "sayılırsınız."
        ),
    },
    {
        "id": "SAD-29",
        "tur": "banka bilgilendirmesi",
        "metin": (
            "Değerli Müşterimiz,\n"
            "Bankamız ücret tarifesinde yapılan güncelleme kapsamında, ortalama aylık bakiyesi 5.000,00 TL'nin altında "
            "kalan vadesiz mevduat hesaplarından 1 Mart 2028 tarihinden itibaren her üç aylık dönem sonunda 90,00 TL "
            "hesap işletim ücreti tahsil edilmesine karar verilmiştir. Maaşınızın Bankamız aracılığıyla ödenmesi ya da "
            "hesabınızın emekli aylığı ödemesine aracılık etmesi hâlinde söz konusu ücret tahsil edilmeyecek olup bu "
            "durumun tespiti için gerekli bilgilerin Bankamızca kayıtlardan resen kontrol edileceği tabiidir. Ücret "
            "uygulamasını kabul etmemeniz durumunda, işbu bildirimin tarihinden itibaren 30 (otuz) gün içerisinde "
            "herhangi bir masraf ödemeksizin hesabınızı kapatma hakkınızın bulunduğu hususunu bilgilerinize sunarız."
        ),
        "kritik": [
            {"ad": "ücret", "kabul": ["90 TL", "90 lira", "90,00", "doksan lira"]},
            {"ad": "bakiye sınırı", "kabul": ["5.000", "5000", "beş bin"]},
            {"ad": "başlangıç tarihi", "kabul": ["1 Mart", "01.03", "1.03", "1/03", "01/03"]},
            {"ad": "muafiyet", "kabul": ["maaş", "emekli"]},
            {"ad": "kapatma süresi", "kabul": SURE30},
        ],
        "beklenen": (
            "Banka bazı hesaplardan yeni bir ücret alacak. Bu ücret 1 Mart 2028'de başlıyor. Hesabınızdaki para ayda "
            "ortalama 5.000 liradan azsa ücret ödersiniz. Ücret üç ayda bir 90 lira. Maaşınız bu bankaya yatıyorsa bu "
            "ücreti ödemezsiniz. Emekli aylığınızı bu bankadan alıyorsanız da ödemezsiniz. Banka bunu kendi "
            "kayıtlarından kontrol eder. Bu ücreti kabul etmiyorsanız hesabınızı kapatabilirsiniz. Bunun için hiçbir "
            "masraf ödemezsiniz. Bu yazının tarihinden sonra 30 gününüz var."
        ),
    },
    {
        "id": "SAD-30",
        "tur": "banka bilgilendirmesi",
        "metin": (
            "Sayın Müşterimiz,\n"
            "Bankamızdan kullanmış olduğunuz konut kredisinin vadesinden önce kapatılmasına ilişkin talebiniz alınmış "
            "olup 10 Nisan 2027 tarihi itibarıyla hesaplanan erken kapama tutarı, kalan anapara, işlemiş faiz ve "
            "sözleşmede öngörülen erken ödeme ücreti dâhil olmak üzere toplam 41.300,00 TL'dir. Erken kapama işleminin "
            "gerçekleştirilebilmesi için söz konusu tutarın en geç 10 Nisan 2027 tarihinde saat 17.00'ye kadar kredi "
            "ödeme hesabınızda hazır bulundurulması gerekmekte olup belirtilen tarihte hesapta yeterli bakiye "
            "bulunmaması hâlinde talebiniz iptal edilecek ve kredi ödeme planınız mevcut hâliyle devam edecektir. "
            "Kredinin kapatılmasını müteakip taşınmaz üzerindeki ipoteğin kaldırılmasına ilişkin yazının 5 (beş) iş "
            "günü içerisinde ilgili Tapu Müdürlüğüne gönderileceği hususunu bilgilerinize sunarız."
        ),
        "kritik": [
            {"ad": "kapama tutarı", "kabul": ["41.300", "41300"]},
            {"ad": "son tarih", "kabul": ["10 Nisan", "10.04", "10/04"]},
            {"ad": "saat", "kabul": ["17.00", "17:00", "saat 17", "saat beş"]},
            {"ad": "sonuç", "kabul": ["iptal"]},
            {"ad": "ipotek süresi", "kabul": ["5 iş günü", "beş iş günü", "5 (beş) iş günü"]},
        ],
        "beklenen": (
            "Konut kredinizi erken kapatmak istediniz. Bunun için ödemeniz gereken toplam para 41.300 lira. Bu tutarın "
            "içinde kalan anapara, işlemiş faiz ve erken ödeme ücreti var. Bu parayı en geç 10 Nisan 2027'de saat "
            "17.00'ye kadar kredi ödeme hesabınıza yatırın. O gün hesapta yeterli para yoksa isteğiniz iptal olur. "
            "Krediniz eski ödeme planıyla devam eder. Kredi kapanınca banka, evinizin üzerindeki ipoteğin kaldırılması "
            "için tapu müdürlüğüne yazı gönderir. Bunu 5 iş günü içinde yapar."
        ),
    },
]

with open(sys.argv[1], "a", encoding="utf-8") as f:
    for o in OGELER:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")
