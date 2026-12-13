# Cümle bağlamı: doğru Türkçe karşılık ile kelimesi kelimesine çeviri, İngilizce cümleye hangisi daha yakın?
import json,os,sys,torch
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import emb_test as E
from sentence_transformers import SentenceTransformer
C=[("I drink rose hip tea every winter.","Her kış kuşburnu çayı içerim.","Her kış gül kalçası çayı içerim."),
   ("He scored with a stunning bicycle kick.","Muhteşem bir rövaşatayla gol attı.","Muhteşem bir bisiklet tekmesiyle gol attı."),
   ("Grandma made rice pudding for dessert.","Babaannem tatlı olarak sütlaç yaptı.","Babaannem tatlı olarak pirinç lapası yaptı."),
   ("Messi is the GOAT, no debate.","Messi tüm zamanların en iyisi, tartışmaya gerek yok.","Messi keçi, tartışmaya gerek yok."),
   ("We watched The Lord of the Rings again.","Yüzüklerin Efendisi'ni yine izledik.","Halkaların Lordu'nu yine izledik."),
   ("It's raining cats and dogs outside.","Dışarıda bardaktan boşanırcasına yağmur yağıyor.","Dışarıda kediler ve köpekler yağıyor.")]
out={}
for ad,(yol,tur) in E.MODELLER.items():
    m=SentenceTransformer(yol,trust_remote_code=True,device='cuda',model_kwargs={'torch_dtype':torch.bfloat16})
    p=E.onek(tur,'Anlamsal olarak benzer metni getirin','Retrieve semantically similar text')
    r=[]
    for en,dog,yan in C:
        v=m.encode([en,dog,yan],prompt=p,normalize_embeddings=True)
        r.append({'en':en,'dogru':round(float(v[0]@v[1]),3),'kelimesi_kelimesine':round(float(v[0]@v[2]),3)})
    out[ad]=r; print(ad,[(x['en'][:22],x['dogru'],x['kelimesi_kelimesine'],'✓' if x['dogru']>x['kelimesi_kelimesine'] else '✗') for x in r],flush=True)
    del m; torch.cuda.empty_cache()
json.dump(out,open(E.O+'/cumle_baglam.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
