# Sosyal medya çevirisi için LLM hakem: model adları gizli, sıra öğe kimliğiyle karıştırılmış (A, B, C...). 1–5 puan.
# Hakem modeli ayarlanabilir: HAKEM_MODEL (zorunlu), HAKEM_URL (varsayılan OpenRouter), anahtar OPENROUTER_API_KEY / HAKEM_API_KEY.
# Kullanım: HAKEM_MODEL=... python hakem.py   → sonuclar/hakem_llm.json + sonuclar/ozet_hakem.json
import json,os,random,re,urllib.request,time,concurrent.futures as cf,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import sosyal
O=sosyal.O
HAKEM_MODEL=os.environ.get('HAKEM_MODEL'); HAKEM_URL=os.environ.get('HAKEM_URL','https://openrouter.ai/api/v1').rstrip('/')
def anahtar(): return os.environ.get('HAKEM_API_KEY') or sosyal.anahtar()
R={}
for f in sorted(os.listdir(O)):
    if f.endswith('.jsonl') and not f.startswith('hakem'):
        for l in open(f'{O}/{f}',encoding='utf-8'):
            r=json.loads(l)
            if r.get('cikti') is not None: R.setdefault(r['id'],{})[f[:-6]]=r['cikti']   # aynı madde tekrar varsa son cevap
IST="""You are a bilingual (English-Turkish) social media editor judging translations of an English social media post into Turkish.
Score each candidate from 1 to 5:
5 = correct meaning, established Turkish names/terms used (club, competition, film titles, food), reads like a natural Turkish post a Turkish fan would write
4 = correct and mostly natural, minor awkwardness
3 = understandable but stiff/literal, or one term not in its established Turkish form
2 = a key name/term/idiom mistranslated (e.g. literal idiom, wrong film title), meaning partly lost
1 = wrong meaning, untranslated, or nonsense
English post: {src}
Candidates:
{cands}
Reply ONLY with JSON: {{"scores": {{"A": n, "B": n, ...}}}}"""
def bir(i):
    ads=sorted(R[i]); random.Random(i).shuffle(ads); L=[chr(65+j) for j in range(len(ads))]
    src=[x for x in sosyal.M if x[0]==i][0][2]
    c='\n'.join(f'{L[j]}: {R[i][a]}' for j,a in enumerate(ads))
    g=dict(model=HAKEM_MODEL,temperature=0,max_tokens=4000,messages=[{'role':'user','content':IST.format(src=src,cands=c)}])
    h={'Content-Type':'application/json','Authorization':'Bearer '+(anahtar() or '')}
    for d in range(4):
        try:
            t=json.load(urllib.request.urlopen(urllib.request.Request(HAKEM_URL+'/chat/completions',json.dumps(g).encode(),h),timeout=300))['choices'][0]['message']['content']
            s=json.loads(re.search(r'\{.*\}',t,re.S).group(0))['scores']
            return {'id':i,'puan':{ads[j]:s[L[j]] for j in range(len(ads))}}
        except Exception: time.sleep(5*(d+1))
    return {'id':i,'puan':None}   # hakem cevabı okunamadı: bu madde ortalamaya girmez
def ozetle(H):
    mods=sorted({a for h in H if h['puan'] for a in h['puan']})
    ozet={}
    for a in mods:
        tum=[h['puan'][a] for h in H if h['puan'] and a in h['puan']]
        bol={}
        for h in H:
            if h['puan'] and a in h['puan']: bol.setdefault(h['id'][0],[]).append(h['puan'][a])
        ozet[a]={'ort':round(sum(tum)/len(tum),2),'n':len(tum),**{k:round(sum(v)/len(v),2) for k,v in sorted(bol.items())}}
    return ozet
if __name__=='__main__':
    assert HAKEM_MODEL, 'HAKEM_MODEL ortam değişkenini verin'
    with cf.ThreadPoolExecutor(6) as ex: H=list(ex.map(bir,sorted(R)))
    json.dump(H,open(f'{O}/hakem_llm.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    ozet=ozetle(H)
    json.dump(ozet,open(f'{O}/ozet_hakem.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    for a,v in sorted(ozet.items(),key=lambda x:-x[1]['ort']): print(a,v)
    print('HAKEM_BITTI',sum(1 for h in H if h['puan'] is None),'eksik')
