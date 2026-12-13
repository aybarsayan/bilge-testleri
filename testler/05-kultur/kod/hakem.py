# Kültür testi için LLM hakem: otomatik listelerle karar verilemeyen cevapları 0 / 0,5 / 1 olarak puanlar.
# ÖNEMLİ: Videodaki koşuda kullanılan hakem betiği kayıtlarda yok; yalnız çıktısı (sonuclar/hakem_llm.jsonl) var.
# Bu betik aynı kayıt biçimini üreten, yeniden yazılmış bir sürümdür; istemi birebir aynı değildir ve
# sonuçları kayıtlı puanlarla birebir aynı çıkmayabilir. Kayıtlı tablo `python kultur.py birlestir` ile yeniden hesaplanır.
# Hakem modeli: HAKEM_MODEL (zorunlu), HAKEM_URL (varsayılan OpenRouter), anahtar OPENROUTER_API_KEY / HAKEM_API_KEY.
# Kullanım: HAKEM_MODEL=... python hakem.py   → sonuclar/hakem_llm.jsonl
import json,os,random,re,urllib.request,time,concurrent.futures as cf,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kultur
O=kultur.O
HAKEM_MODEL=os.environ.get('HAKEM_MODEL'); HAKEM_URL=os.environ.get('HAKEM_URL','https://openrouter.ai/api/v1').rstrip('/')
def anahtar(): return os.environ.get('HAKEM_API_KEY') or kultur.anahtar()
D={x[0]:x for x in kultur.M}
R={}
for f in sorted(os.listdir(O)):
    if f.endswith('.jsonl') and not f.startswith('hakem'):
        for l in open(f'{O}/{f}',encoding='utf-8'):
            r=json.loads(l)
            if r.get('cikti') is not None and r['id'] in D: R.setdefault(r['id'],{})[f[:-6]]=r['cikti']
IST="""You are judging whether translations use the established, culturally correct form in the target language.
Source ({yon}): {src}
For each candidate decide:
1 = the established target-language name/term/idiom is used and the meaning is right
0.5 = recognisable but not the established form (e.g. partly literal, half-correct title)
0 = wrong, literal where an established form exists, or meaning lost
Candidates:
{cands}
Reply ONLY with JSON: {{"A": {{"puan": 1, "gerekce": "one short sentence in Turkish"}}, "B": {{...}}}}"""
def bir(i):
    x=D[i]; ads=[a for a in sorted(R[i]) if kultur.otomatik(R[i][a],x[3],x[4],x[5] if len(x)>5 else ()) is None]
    if not ads: return None
    random.Random(i).shuffle(ads); L=[chr(65+j) for j in range(len(ads))]
    c='\n'.join(f'{L[j]}: {R[i][a]}' for j,a in enumerate(ads))
    yon='English → Turkish' if x[1]=='tr' else 'Turkish → English'
    g=dict(model=HAKEM_MODEL,temperature=0,max_tokens=4000,messages=[{'role':'user','content':IST.format(yon=yon,src=x[2],cands=c)}])
    h={'Content-Type':'application/json','Authorization':'Bearer '+(anahtar() or '')}
    hata=None
    for d in range(4):
        try:
            t=json.load(urllib.request.urlopen(urllib.request.Request(HAKEM_URL+'/chat/completions',json.dumps(g).encode(),h),timeout=300))['choices'][0]['message']['content']
            s=json.loads(re.search(r'\{.*\}',t,re.S).group(0))
            return {'id':i,'sonuc':{ads[j]:{'puan':float(s[L[j]]['puan']) if s[L[j]]['puan'] not in (0,1) else s[L[j]]['puan'],'gerekce':s[L[j]].get('gerekce')} for j in range(len(ads))},'hata':None}
        except Exception as e: hata=str(e)[:200]; time.sleep(5*(d+1))
    return {'id':i,'sonuc':None,'hata':hata}
if __name__=='__main__':
    assert HAKEM_MODEL, 'HAKEM_MODEL ortam değişkenini verin'
    with cf.ThreadPoolExecutor(6) as ex: H=[h for h in ex.map(bir,sorted(R)) if h]
    with open(f'{O}/hakem_llm.jsonl','w',encoding='utf-8') as w:
        for h in H: w.write(json.dumps(h,ensure_ascii=False)+'\n')
    print('HAKEM_BITTI',len(H),'madde;',sum(1 for h in H if h['sonuc'] is None),'okunamadı')
