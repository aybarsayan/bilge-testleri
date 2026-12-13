# EA-MT (özel ad çevirisi) testi.
# Kullanım: python eamt.py uret <ad> <base_url> <model> [api]   |   python eamt.py puan
# Veri: EAMT_VERI klasöründe sapienza_test_tr.jsonl ve bilgem_1375.jsonl (bkz. ../veri/INDIR.md)
import json,sys,os,time,csv,urllib.request,concurrent.futures as cf
TEST=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))          # bu testin klasörü
DEPO=os.path.abspath(os.path.join(TEST,'..','..'))                                # depo kökü (.env burada aranır)
O=os.environ.get('SONUC',os.path.join(TEST,'sonuclar')); os.makedirs(O,exist_ok=True)
D=os.environ.get('EAMT_VERI',os.path.join(TEST,'veri'))
ISTEM="Translate the following segment into Turkish, without additional explanation.\n\n{}"
# TranslateGemma için istem EAMT_ISTEM ortam değişkeniyle verilir (bkz. README: modelin kendi şablonundaki istem)
ISTEM=os.environ.get('EAMT_ISTEM',ISTEM).replace(chr(92)+'n',chr(10))
def yukle(f): return [json.loads(l) for l in open(f'{D}/{f}')]
def anahtar():
    # API anahtarı ortam değişkeninden ya da depo kökündeki .env dosyasından okunur (.env depoya girmez)
    k=os.environ.get('OPENROUTER_API_KEY')
    if not k and os.path.exists(os.path.join(DEPO,'.env')):
        for l in open(os.path.join(DEPO,'.env'),encoding='utf-8'):
            if l.startswith('OPENROUTER_API_KEY='): k=l.split('=',1)[1].strip().strip('"')
    return k
def uret(ad,url,model,api=False):
    test=yukle('sapienza_test_tr.jsonl'); alt={r['id'] for r in yukle('bilgem_1375.jsonl')}
    sira=[r for r in test if r['id'] in alt]+[r for r in test if r['id'] not in alt]  # önce TÜBİTAK alt kümesi
    if os.environ.get('SADECE_ALT'): sira=sira[:len(alt)]
    f=f'{O}/{ad}.jsonl'; bitti=set()
    if os.path.exists(f):
        for l in open(f):
            r=json.loads(l)
            if r.get('cikti') is not None: bitti.add(r['id'])
    h={'Content-Type':'application/json'}
    ek={}
    if api: h['Authorization']='Bearer '+anahtar(); ek={'reasoning':{'enabled':False},'provider':{'quantizations':['fp8'],'require_parameters':True}}
    if api and os.environ.get('EAMT_BULUT'): ek={'reasoning':{'effort':'low'}}  # kapali bulut modelleri: fp8 filtresi yok, dusunme kapatilamiyor -> en dusuk
    elif 'qwen' in ad: ek={'chat_template_kwargs':{'enable_thinking':False}}
    def bir(r):
        g=dict(model=model,temperature=0,max_tokens=4000 if os.environ.get('EAMT_BULUT') else 300,messages=[{'role':'user','content':ISTEM.format(r['source'])}],**ek)
        for d in range(4):
            try:
                q=urllib.request.Request(url+'/chat/completions',json.dumps(g).encode(),h)
                c=json.load(urllib.request.urlopen(q,timeout=600))['choices'][0]['message']['content']
                return {'id':r['id'],'cikti':(c or '').strip()}
            except Exception as e: err=str(e)[:200]; time.sleep(5*(d+1))
        return {'id':r['id'],'cikti':None,'hata':err}
    is_=[r for r in sira if r['id'] not in bitti]; n=0; hata=0
    with open(f,'a') as w, cf.ThreadPoolExecutor(int(os.environ.get('ES',4))) as ex:
        for s in ex.map(bir,is_):
            w.write(json.dumps(s,ensure_ascii=False)+'\n'); w.flush(); n+=1; hata+=s['cikti'] is None
            if n%250==0: print(time.strftime('%H:%M:%S'),ad,n,'/',len(is_),'hata',hata,flush=True)
    print(time.strftime('%H:%M:%S'),'URETIM_BITTI',ad,n,'hata',hata,flush=True)
def tr_kucuk(s): return s.replace('İ','i').replace('I','ı').lower()
def puan():
    test={r['id']:r for r in yukle('sapienza_test_tr.jsonl')}; alt={r['id'] for r in yukle('bilgem_1375.jsonl')}
    sonuc={}; tablo={}
    for f in sorted(os.listdir(O)):
        if not f.endswith('.jsonl'): continue
        ad=f[:-6]; C={}
        for l in open(f'{O}/{f}'):
            r=json.loads(l)
            if r.get('cikti') is not None: C[r['id']]=r['cikti']
        def m(ids,kat):
            ok=[i for i in ids if i in C]
            if not ok: return None
            k=sum(any((t['mention'] in C[i]) if kat else (tr_kucuk(t['mention']) in tr_kucuk(C[i])) for t in test[i]['targets']) for i in ok)
            return {'n':len(ok),'dogru':k,'yuzde':round(100*k/len(ok),2)}
        tablo[ad]={i:int(any(tr_kucuk(t['mention']) in tr_kucuk(C[i]) for t in test[i]['targets'])) for i in C}
        sonuc[ad]={'alt_1375':m(alt,0),'alt_1375_kati':m(alt,1),'tam_test':m(list(test),0),'alt_disi':m([i for i in test if i not in alt],0)}
        tur={}
        for i in alt:
            if i in C:
                for e in test[i]['entity_types']:
                    a=tur.setdefault(e,[0,0]); a[1]+=1; a[0]+=any(tr_kucuk(t['mention']) in tr_kucuk(C[i]) for t in test[i]['targets'])
        sonuc[ad]['tur_alt']={k:round(100*a/b,1) for k,(a,b) in sorted(tur.items(),key=lambda x:-x[1][1]) if b>=10}
    json.dump(sonuc,open(f'{O}/ozet.json','w'),ensure_ascii=False,indent=1)
    # Öğe başına doğru/yanlış tablosu (veri setini indirmeden yeniden hesaplama için): id, alt_1375, <model>...
    ads=sorted(tablo)
    with open(f'{O}/puanli.csv','w',newline='',encoding='utf-8') as w:
        y=csv.writer(w); y.writerow(['id','alt_1375']+ads)
        for i in test: y.writerow([i,int(i in alt)]+[tablo[a].get(i,'') for a in ads])
    for ad,s in sonuc.items(): print(ad,{k:(v['yuzde'],v['n']) if v and 'yuzde' in v else v for k,v in s.items() if k!='tur_alt'})
if __name__=='__main__':
    if sys.argv[1]=='uret': uret(sys.argv[2],sys.argv[3],sys.argv[4],len(sys.argv)>5)
    else: puan()
