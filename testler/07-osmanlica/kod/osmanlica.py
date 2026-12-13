# Osmanlıca kelime testi. ota_eng: Arap harfli Osmanlıca -> İngilizce; ota_tur: Osmanlıca (kaynaktaki yazımıyla, Latin ya da Arap harfli) -> bugünkü Türkçe
# Kaynak kelime listesi depoda yok; bkz. ../veri/INDIR.md. Kullanım: python osmanlica.py sec | uret <ad> <url> <model> [api] | puan
import json,sys,os,re,csv,random,time,urllib.request,collections,concurrent.futures as cf
TEST=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))          # bu testin klasörü
DEPO=os.path.abspath(os.path.join(TEST,'..','..'))                                # depo kökü (.env burada aranır)
O=os.environ.get('SONUC',os.path.join(TEST,'sonuclar')); os.makedirs(O,exist_ok=True)
V=os.environ.get('OSMANLICA_VERI',os.path.join(TEST,'veri'))   # ota_tur.csv, ota_eng.csv ve sec çıktısı sorular.json
IST={'eng':"Translate the following Ottoman Turkish word (written in Arabic script) into English. Give only the English meaning, without additional explanation.\n\n{}",
     'tur':"Translate the following Ottoman Turkish word into modern Turkish. Give only the modern Turkish equivalent, without additional explanation.\n\n{}"}
def kucuk(s): return s.replace('İ','i').replace('I','ı').lower()
def sec(n=300):
    S=[]
    for t in ('eng','tur'):
        d=collections.defaultdict(list)
        for r in csv.DictReader(open(f'{V}/ota_{t}.csv',encoding='utf-8')): d[r['ota'].strip()].append(r[t].strip())
        if t=='tur': d={k:[x for x in v if kucuk(x)!=kucuk(k)] for k,v in d.items()}; d={k:v for k,v in d.items() if v}
        else: d={k:v for k,v in d.items() if re.search(r'[؀-ۿ]',k)}
        random.seed(42)
        for k in random.sample(sorted(d),n): S.append({'id':f'{t}:{k}','yon':t,'kelime':k,'karsilik':d[k]})
    json.dump(S,open(f'{V}/sorular.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(S),'kelime')
def anahtar():
    # API anahtarı ortam değişkeninden ya da depo kökündeki .env dosyasından okunur (.env depoya girmez)
    k=os.environ.get('OPENROUTER_API_KEY')
    if not k and os.path.exists(os.path.join(DEPO,'.env')):
        for l in open(os.path.join(DEPO,'.env'),encoding='utf-8'):
            if l.startswith('OPENROUTER_API_KEY='): k=l.split('=',1)[1].strip().strip('"')
    return k
def uret(ad,url,model,api=False):
    S=json.load(open(f'{V}/sorular.json',encoding='utf-8')); f=f'{O}/{ad}.jsonl'
    bitti={json.loads(l)['id'] for l in open(f) if json.loads(l).get('cikti') is not None} if os.path.exists(f) else set()
    h={'Content-Type':'application/json'}; ek={}
    if api: h['Authorization']='Bearer '+anahtar(); ek={'reasoning':{'enabled':False},'provider':{'quantizations':['fp8'],'require_parameters':True}}
    if api and os.environ.get('BULUT'): ek={'reasoning':{'effort':'low'}}
    elif 'qwen' in ad: ek={'chat_template_kwargs':{'enable_thinking':False}}
    def bir(s):
        g=dict(model=model,temperature=0,max_tokens=4000 if os.environ.get('BULUT') else 60,messages=[{'role':'user','content':IST[s['yon']].format(s['kelime'])}],**ek)
        for d in range(4):
            try:
                q=urllib.request.Request(url+'/chat/completions',json.dumps(g).encode(),h)
                return {'id':s['id'],'cikti':(json.load(urllib.request.urlopen(q,timeout=300))['choices'][0]['message']['content'] or '').strip()}
            except Exception: time.sleep(5*(d+1))
        return {'id':s['id'],'cikti':None}
    with open(f,'a') as w, cf.ThreadPoolExecutor(int(os.environ.get('ES',4))) as ex:
        for r in ex.map(bir,[s for s in S if s['id'] not in bitti]): w.write(json.dumps(r,ensure_ascii=False)+'\n'); w.flush()
    print(time.strftime('%H:%M:%S'),'OSMANLICA_BITTI',ad,flush=True)
def dogru(c,refs):
    c=kucuk(c)
    for r in refs:
        r=kucuk(re.sub(r'^(a|an|the|to) ','',r.strip()))
        if r and re.search(r'(?<!\w)'+re.escape(r)+r'(?!\w)',c): return True
    return False
def puan():
    S={s['id']:s for s in json.load(open(f'{V}/sorular.json',encoding='utf-8'))}; out={}; tablo={}
    for f in sorted(os.listdir(O)):
        if not f.endswith('.jsonl'): continue
        R={}
        for l in open(f'{O}/{f}',encoding='utf-8'):
            r=json.loads(l)
            if r.get('cikti') is not None: R[r['id']]=r['cikti']
        tablo[f[:-6]]={i:int(dogru(R[i],S[i]['karsilik'])) for i in R}
        out[f[:-6]]={y:(lambda ids:{'n':len(ids),'yuzde':round(100*sum(dogru(R[i],S[i]['karsilik']) for i in ids)/len(ids),1)} if ids else None)([i for i in R if S[i]['yon']==y]) for y in ('eng','tur')}
    json.dump(out,open(f'{O}/ozet.json','w'),ensure_ascii=False,indent=1)
    # Öğe başına doğru/yanlış tablosu (kelime listesini indirmeden yeniden hesaplama için)
    ads=sorted(tablo)
    with open(f'{O}/puanli.csv','w',newline='',encoding='utf-8') as w:
        y=csv.writer(w); y.writerow(['id','yon']+ads)
        for i,s_ in S.items(): y.writerow([i,s_['yon']]+[tablo[a].get(i,'') for a in ads])
    for k,v in out.items(): print(k,v)
if __name__=='__main__':
    a=sys.argv[1]
    if a=='sec': sec()
    elif a=='uret': uret(sys.argv[2],sys.argv[3],sys.argv[4],len(sys.argv)>5)
    else: puan()
