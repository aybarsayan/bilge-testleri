# Gidiş-dönüş testi için LLM hakem: özgün kanun maddesi ile modelin TR→EN→TR geri çevirisini karşılaştırır,
# hukuki anlamın korunmasını 1–5 puanlar. Aynı maddedeki bütün modellerin geri çevirileri, model adları gizlenip
# sabit tohumla karıştırılarak (A, B, C...) birlikte gösterilir.
# ÖNEMLİ: Videodaki koşuda kullanılan hakem betiği kayıtlarda yok; yalnız çıktısı (sonuclar/hakem_llm.jsonl) var.
# Bu betik aynı kayıt biçimini üreten, yeniden yazılmış bir sürümdür; istemi birebir aynı değildir ve puanlar
# kayıtlı puanlarla birebir aynı çıkmayabilir.
# Hakem modeli: HAKEM_MODEL (zorunlu), HAKEM_URL (varsayılan OpenRouter), anahtar OPENROUTER_API_KEY / HAKEM_API_KEY.
# Kullanım: HAKEM_MODEL=... python hakem.py   → sonuclar/hakem_llm.jsonl
import json,os,random,re,urllib.request,time,concurrent.futures as cf,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import gidisdonus as G
O=G.O
HAKEM_MODEL=os.environ.get('HAKEM_MODEL'); HAKEM_URL=os.environ.get('HAKEM_URL','https://openrouter.ai/api/v1').rstrip('/')
def anahtar(): return os.environ.get('HAKEM_API_KEY') or G.anahtar()
S={m['id']:m for m in json.load(open(G.MADDELER,encoding='utf-8'))}
R={}
for f in sorted(os.listdir(O)):
    if f.endswith('.jsonl') and not f.startswith('hakem'):
        for l in open(f'{O}/{f}',encoding='utf-8'):
            r=json.loads(l)
            if r.get('geri'): R.setdefault(r['id'],{})[f[:-6]]=r['geri']
IST="""Sen Türk hukuk dilini iyi bilen, tarafsız bir değerlendiricisin. Aşağıda bir kanun maddesinin özgün metni ve
aynı maddenin önce İngilizceye sonra yeniden Türkçeye çevrilmiş birkaç hâli var (A, B, C...; kimin çevirisi olduğu gizli).
Her birini AYRI AYRI özgün metne göre 1-5 puanla:
 5: hukuki anlam tamamen korunmuş (süreler, sayılar, koşullar, yetkili makamlar, atıflar)
 4: anlam korunmuş; yalnızca küçük ifade farkları
 3: bir belirgin anlam kaybı ya da yanlış adlandırma var
 2: birden fazla önemli anlam hatası ya da eksik
 1: çeviri yok, dil yanlış ya da anlam büyük ölçüde bozuk
## Özgün madde
{metin}
## Geri çeviriler
{adaylar}
YALNIZCA geçerli JSON döndür: {{"A": {{"puan": 4, "gerekce": "en fazla bir cümle"}}, "B": {{...}}}}"""
def bir(i):
    ads=sorted(R[i]); random.Random(i).shuffle(ads); L=[chr(65+j) for j in range(len(ads))]
    c='\n\n'.join(f'### {L[j]}\n{R[i][a]}' for j,a in enumerate(ads))
    g=dict(model=HAKEM_MODEL,temperature=0,max_tokens=4000,messages=[{'role':'user','content':IST.format(metin=S[i]['metin'],adaylar=c)}])
    h={'Content-Type':'application/json','Authorization':'Bearer '+(anahtar() or '')}
    hata=None
    for d in range(4):
        try:
            t=json.load(urllib.request.urlopen(urllib.request.Request(HAKEM_URL+'/chat/completions',json.dumps(g).encode(),h),timeout=600))['choices'][0]['message']['content']
            s=json.loads(re.search(r'\{.*\}',t,re.S).group(0))
            return {'id':i,'sonuc':{ads[j]:{'harf':L[j],'puan':int(s[L[j]]['puan']),'gerekce':s[L[j]].get('gerekce')} for j in range(len(ads))}}
        except Exception as e: hata=str(e)[:200]; time.sleep(5*(d+1))
    return {'id':i,'sonuc':{},'hata':hata}
if __name__=='__main__':
    assert HAKEM_MODEL, 'HAKEM_MODEL ortam değişkenini verin'
    with cf.ThreadPoolExecutor(4) as ex: H=list(ex.map(bir,sorted(R)))
    with open(f'{O}/hakem_llm.jsonl','w',encoding='utf-8') as w:
        for h in H: w.write(json.dumps(h,ensure_ascii=False)+'\n')
    top={}
    for h in H:
        for m,v in h['sonuc'].items(): top.setdefault(m,[]).append(v['puan'])
    for m,v in sorted(top.items(),key=lambda x:-sum(x[1])/len(x[1])): print(m,round(sum(v)/len(v),2),len(v))
