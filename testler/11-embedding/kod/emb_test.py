# Embedding testi. T1: EA-MT insan çevirileriyle diller arası eşleştirme (videodaki sayı); T3: İngilizce sorgu ->
# kurgusal Türkçe taraftar yorumları; T4: kelime benzerlikleri. Taraftar yorumları ve sorgular kurgusaldır.
# Kullanım: python emb_test.py bilge-embedding-1b multilingual-e5-large-instruct qwen3-embedding-4b
# Ortam: MODEL_KLASORU (model klasörlerinin bulunduğu yer, varsayılan ./modeller), EAMT_VERI (sapienza_test_tr.jsonl)
import json,sys,os,random,torch,numpy as np
from sentence_transformers import SentenceTransformer
TEST=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
O=os.environ.get('SONUC',os.path.join(TEST,'sonuclar')); os.makedirs(O,exist_ok=True)
MK=os.environ.get('MODEL_KLASORU','modeller')
EAMT=os.environ.get('EAMT_VERI',os.path.join(TEST,'..','02-ea-mt-ozel-ad','veri'))
MODELLER={
 'bilge-embedding-1b':(os.path.join(MK,'bilge-embedding-1b'),'bilge'),
 'multilingual-e5-large-instruct':(os.path.join(MK,'e5-large-instruct'),'e5'),
 'qwen3-embedding-4b':(os.path.join(MK,'qwen3-embedding-4b'),'qwen'),
}
def onek(tur,gorev_tr,gorev_en):
    if tur=='bilge': return f"Yönerge: {gorev_tr}\nSorgu: "
    if tur=='e5': return f"Instruct: {gorev_en}\nQuery: "
    return f"Instruct: {gorev_en}\nQuery:"
# T3: kurgusal Türkçe taraftar yorumları (konu etiketiyle) ve İngilizce sorgular
YORUM={
'hakem':["Bu hakem bizi resmen soydu, o penaltı nasıl verilmez ya","VAR odasında uyuyorlar herhalde, net pozisyonu izlemediler bile","Düdük kimin elindeyse maçı o kazanıyor bu ligde","Kırmızı kartı görmeyen yönetici de suçlu, utanç verici","Her hafta aynı tartışma, bu adamları maça atamayın artık","Ofsayt çizgisini kim çekti, cetvel mi kayıp"],
'transfer':["Yeni golcü geliyormuş, sağlık kontrolüne girmiş diyorlar","Nihayet sol beke takviye, yıllardır bekliyorduk","Bu çocuk sezon sonunda Avrupa'ya satılır, yazın bunu","İmza töreni ne zaman, havalimanına gidecek var mı","Bonservisi pahalı ama değer bence, adam makine","Kiralık gelen orta saha formayı kaptı bile"],
'bilet':["Kombine fiyatlarına bakın, asgari ücretin yarısı","Deplasman biletine 2 bin lira mı, kim gider bu paraya","Çocuğumu maça götüremiyorum artık, aile tribünü bile uçmuş","Karaborsacılar her bileti kapıyor, sistem rezalet","Öğrenci indirimi kaldırılmış, gençler stada nasıl gelecek","Bu fiyatlarla stat yarı boş kalır, yönetim farkında değil"],
'forma':["Yeni deplasman forması çok şık olmuş, hemen aldım","Bu renk ne ya, forma değil pijama sanki","Göğüsteki sponsor logosu her şeyi bozmuş","Retro yaka gelmiş, eski yılları hatırlattı","Üçüncü forma neonlu mu olacak, gözüm ağrıdı","Çocuk bedenleri yine tükenmiş, mağazada hiç kalmamış"],
'hoca':["Hoca artık gitmeli, takım oynamıyor","Bu taktikle küme düşeriz, değişiklik şart","Oyuncu değişiklikleri hep 80'den sonra, olmaz böyle","Teknik direktör basın toplantısında yine bahane sıraladı","Yönetim hocayı neden hâlâ tutuyor anlamıyorum","Soyunma odasını kaybetmiş, belli oluyor"],
'ulasim':["Maç çıkışı metro kapalıydı, iki saat yürüdük","Stada giden yollar tıkalı, otopark da yok","Turnikelerde bir saat bekledik, maçın ilk yarısını kaçırdık","Servis otobüsleri dolu, kimse bilgi vermiyor","Gece yarısı maç bitiyor, eve dönecek araç yok","Güvenlik aramasında kuyruk kilometrelerce uzadı"],
'saat':["Maçı gece 10'a koymuşlar, ertesi gün iş var","Hafta içi 21.45 başlama saati çalışan taraftarı düşünmüyor","Televizyon için saat değiştirdiler, biletler önceden alınmıştı","Çocuklar o saatte uyuyor, maç izleyemiyoruz","Pazar öğlen maçı olsa aileler gelir, akşam saati kötü","Yayın saatine göre lig ayarlanıyor, taraftar umursanmıyor"],
'sakatlik':["Yıldızımız yine sakatlandı, derbiye yetişir mi acaba","Çapraz bağ dediler, sezon kapandı herhalde","Sağlık ekibi ne yapıyor, her hafta yeni sakat","Kaptan antrenmanda topallıyormuş, haber var mı","Kas yorgunluğu deniyor ama üç haftadır oynamıyor","Kaleci parmağını kırmış, yedek kaleciye kaldık"],
}
SORGU={
'hakem':["fans angry about the referee","complaints about VAR decisions"],
'transfer':["excitement about a new signing","fans discussing transfers"],
'bilet':["ticket prices are too expensive","fans can't afford to attend matches"],
'forma':["opinions on the new kit design","what fans think of the jersey"],
'hoca':["fans want the manager sacked","criticism of the coach's tactics"],
'ulasim':["problems getting to and from the stadium","long queues and transport issues on matchday"],
'saat':["kick-off time is too late","fans unhappy with the match schedule"],
'sakatlik':["worries about injured players","injury news concerns"],
}
# T4: anlam haritası
KELIME=["rose hips","kuşburnu","gül kalçası","rose hip tea","kuşburnu çayı","hip bone","kalça kemiği","rose","gül",
        "bicycle kick","rövaşata","bisiklet","rice pudding","sütlaç","pirinç lapası","the greatest of all time","tüm zamanların en iyisi","goat","keçi"]
def calis(ad,yol,tur):
    m=SentenceTransformer(yol,trust_remote_code=True,device='cuda',model_kwargs={'torch_dtype':torch.bfloat16})
    m.max_seq_length=512
    enc=lambda t,p: m.encode(t,prompt=p,batch_size=32,normalize_embeddings=True,convert_to_numpy=True,show_progress_bar=False)
    sonuc={}
    # T1: EA-MT insan çevirileri ile diller arası eşleştirme
    r=[json.loads(l) for l in open(os.path.join(EAMT,'sapienza_test_tr.jsonl'),encoding='utf-8')]
    gor=set(); cift=[]
    for x in r:
        if x['targets'] and x['source'] not in gor: gor.add(x['source']); cift.append((x['source'],x['targets'][0]['translation']))
    p=onek(tur,'Anlamsal olarak benzer metni getirin','Retrieve semantically similar text')
    E=enc([a for a,b in cift],p); T=enc([b for a,b in cift],p); S=E@T.T
    sonuc['t1_en_tr_acc1']=round(float((S.argmax(1)==np.arange(len(cift))).mean())*100,2)
    sonuc['t1_tr_en_acc1']=round(float((S.argmax(0)==np.arange(len(cift))).mean())*100,2); sonuc['t1_n']=len(cift)
    # T3: İngilizce sorgu -> Türkçe yorumlar
    docs=[(k,y) for k,v in YORUM.items() for y in v]
    D=enc([y for k,y in docs],'' if tur!='bilge' else ' ')
    qp=onek(tur,'İngilizce bir arama sorgusu verildiğinde, onunla ilgili Türkçe taraftar yorumlarını getirin','Given an English search query, retrieve related Turkish fan comments')
    p5=[]; ornek={}
    for k,qs in SORGU.items():
        Q=enc(qs,qp)
        for qi,q in enumerate(qs):
            s=D@Q[qi]; top=np.argsort(-s)[:5]
            p5.append(sum(docs[j][0]==k for j in top)/5)
            ornek[q]=[docs[j][1]+(' ✓' if docs[j][0]==k else ' ✗') for j in top[:3]]
    sonuc['t3_precision5']=round(100*float(np.mean(p5)),1); sonuc['t3_ornek']=ornek
    # T4: kelime benzerlikleri
    W=enc(KELIME,onek(tur,'Anlamsal olarak benzer metni getirin','Retrieve semantically similar text'))
    Smat=W@W.T; i=KELIME.index
    sonuc['t4']={'rosehips~kusburnu':float(Smat[i('rose hips'),i('kuşburnu')]),'rosehips~gulkalcasi':float(Smat[i('rose hips'),i('gül kalçası')]),
      'kusburnu~gulkalcasi':float(Smat[i('kuşburnu'),i('gül kalçası')]),'gulkalcasi~kalcakemigi':float(Smat[i('gül kalçası'),i('kalça kemiği')]),
      'bicyclekick~rovasata':float(Smat[i('bicycle kick'),i('rövaşata')]),'bicyclekick~bisiklet':float(Smat[i('bicycle kick'),i('bisiklet')]),
      'ricepudding~sutlac':float(Smat[i('rice pudding'),i('sütlaç')]),'ricepudding~pirinclapasi':float(Smat[i('rice pudding'),i('pirinç lapası')]),
      'goat~tumzamanlar':float(Smat[i('goat'),i('tüm zamanların en iyisi')]),'goat~keci':float(Smat[i('goat'),i('keçi')])}
    U,Sv,Vt=np.linalg.svd(W-W.mean(0),full_matrices=False); xy=(U[:,:2]*Sv[:2]).tolist()
    sonuc['t4_harita']=dict(zip(KELIME,xy)); sonuc['t4_matris']=Smat.round(4).tolist()
    del m; torch.cuda.empty_cache()
    return sonuc
if __name__=='__main__':
    hepsi=json.load(open(f'{O}/ozet.json')) if os.path.exists(f'{O}/ozet.json') else {}
    for ad in sys.argv[1:]:
        yol,tur=MODELLER[ad]
        if not os.path.exists(yol+'/config.json'): print('YOK',ad); continue
        hepsi[ad]=calis(ad,yol,tur); json.dump(hepsi,open(f'{O}/ozet.json','w'),ensure_ascii=False,indent=1)
        h=hepsi[ad]; print(ad,{k:v for k,v in h.items() if k in('t1_en_tr_acc1','t1_tr_en_acc1','t1_n','t3_precision5')},{k:round(v,3) for k,v in h['t4'].items()},flush=True)
    print('EMB_TEST_BITTI')
