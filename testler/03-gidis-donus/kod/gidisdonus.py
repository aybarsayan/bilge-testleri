# Mevzuat gidiş-dönüş çevirisi: TR -> EN -> TR (aynı model), hukuk istemiyle.
# Kullanım: python gidisdonus.py sec | uret <ad> <url> <model> [api] | puan
import json,sys,os,re,random,time,urllib.request,concurrent.futures as cf
TEST=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))          # bu testin klasörü
DEPO=os.path.abspath(os.path.join(TEST,'..','..'))                                # depo kökü (.env burada aranır)
O=os.environ.get('SONUC',os.path.join(TEST,'sonuclar')); os.makedirs(O,exist_ok=True)
MEVZUAT=os.environ.get('MEVZUAT_VERI',os.path.join(DEPO,'testler','01-mevzuat-zaman','veri'))
MADDELER=os.path.join(TEST,'veri','maddeler.json')
I_EN=("You are translating Turkish legislation into English. Translate the following article into English. "
      "Preserve every number, time period, amount, article reference and legal condition exactly. Output only the translation.\n\n{}")
I_TR=("You are translating legislation from English into Turkish. Translate the following article into formal Turkish legal language. "
      "Preserve every number, time period, amount, article reference and legal condition exactly. Output only the translation.\n\n{}")
def sec():
    random.seed(42); S=[]
    for kanun,n in (('657',30),('5237',20)):
        R=[json.loads(l) for l in open(os.path.join(MEVZUAT,kanun,'surumler.jsonl'),encoding='utf-8')]
        son={}
        for r in R:
            if r['durum']!='YururlugeGirmedi' and 200<=len(r['metin'])<=900 and 'Mülga' not in r['metin'][:40]: son[r['madde']]=r
        for r in random.sample(sorted(son.values(),key=lambda r:r['surum_id']),n):
            S.append({'id':f"{kanun}-{r['madde']}-{r['surum_id']}",'kanun':kanun,'madde':r['madde'],'baslik':r['baslik'],'metin':r['metin']})
    json.dump(S,open(MADDELER,'w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(S),'madde secildi')
def anahtar():
    # API anahtarı ortam değişkeninden ya da depo kökündeki .env dosyasından okunur (.env depoya girmez)
    k=os.environ.get('OPENROUTER_API_KEY')
    if not k and os.path.exists(os.path.join(DEPO,'.env')):
        for l in open(os.path.join(DEPO,'.env'),encoding='utf-8'):
            if l.startswith('OPENROUTER_API_KEY='): k=l.split('=',1)[1].strip().strip('"')
    return k
def uret(ad,url,model,api=False):
    S=json.load(open(MADDELER,encoding='utf-8')); f=f'{O}/{ad}.jsonl'
    bitti={json.loads(l)['id'] for l in open(f)} if os.path.exists(f) else set()
    h={'Content-Type':'application/json'}; ek={}
    if api: h['Authorization']='Bearer '+anahtar(); ek={'reasoning':{'enabled':False},'provider':{'quantizations':['fp8'],'require_parameters':True}}
    elif 'qwen' in ad: ek={'chat_template_kwargs':{'enable_thinking':False}}
    def iste(p):
        g=dict(model=model,temperature=0,max_tokens=1500,messages=[{'role':'user','content':p}],**ek)
        for d in range(4):
            try:
                q=urllib.request.Request(url+'/chat/completions',json.dumps(g).encode(),h)
                return (json.load(urllib.request.urlopen(q,timeout=900))['choices'][0]['message']['content'] or '').strip()
            except Exception as e: time.sleep(5*(d+1))
        return None
    def bir(m):
        en=iste(I_EN.format(m['metin'])); tr=iste(I_TR.format(en)) if en else None
        return {'id':m['id'],'en':en,'geri':tr}
    with open(f,'a') as w, cf.ThreadPoolExecutor(int(os.environ.get('ES',4))) as ex:
        for s in ex.map(bir,[m for m in S if m['id'] not in bitti]): w.write(json.dumps(s,ensure_ascii=False)+'\n'); w.flush()
    print(time.strftime('%H:%M:%S'),'GIDISDONUS_BITTI',ad,flush=True)
def chrf(h,r,n=6,b=2):
    h=h.replace(' ',''); r=r.replace(' ',''); P=R=0; k=0
    for i in range(1,n+1):
        from collections import Counter
        H=Counter(h[j:j+i] for j in range(len(h)-i+1)); Rr=Counter(r[j:j+i] for j in range(len(r)-i+1))
        if not H or not Rr: continue
        o=sum((H&Rr).values()); P+=o/sum(H.values()); R+=o/sum(Rr.values()); k+=1
    if not k: return 0
    P/=k; R/=k; return 0 if P+R==0 else 100*(1+b*b)*P*R/(b*b*P+R)
def sayilar(s): return sorted(re.findall(r'\d+',s))
def puan():
    S={m['id']:m for m in json.load(open(MADDELER,encoding='utf-8'))}; out={}
    for f in sorted(os.listdir(O)):
        if not f.endswith('.jsonl') or f.startswith('hakem'): continue
        R=[json.loads(l) for l in open(f'{O}/{f}',encoding='utf-8')]; ok=[r for r in R if r['geri']]
        c=[chrf(r['geri'],S[r['id']]['metin']) for r in ok]
        sy=[sayilar(r['geri'])==sayilar(S[r['id']]['metin']) for r in ok]
        sye=[sayilar(r['en'])==sayilar(S[r['id']]['metin']) for r in ok]
        out[f[:-6]]={'n':len(R),'basarili':len(ok),'chrf_geri':round(sum(c)/len(c),1) if c else None,
                     'sayilar_korundu_en':round(sum(sye)/len(ok),3) if ok else None,'sayilar_korundu_geri':round(sum(sy)/len(ok),3) if ok else None}
    json.dump(out,open(f'{O}/ozet.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v)
if __name__=='__main__':
    a=sys.argv[1]
    if a=='sec': sec()
    elif a=='uret': uret(sys.argv[2],sys.argv[3],sys.argv[4],len(sys.argv)>5)
    else: puan()
