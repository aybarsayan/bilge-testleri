# Base model testi: çoktan seçmeli (harf log-olasılığı, birkaç örnekli) + bayt başına bit (bpb).
# Kullanım: python base_test.py <ad> <hf_klasor>
# Ortam: BASE_VERI (belebele_tur.jsonl, tmmlu/, atasozu_test.jsonl, isteğe bağlı mevzuat.txt / genel_tr.txt; bkz. ../veri/INDIR.md)
#        SONUC (çıktı klasörü, varsayılan ../sonuclar). Model BF16, CUDA.
import json,sys,os,glob,math,time,torch
from transformers import AutoTokenizer, AutoModelForCausalLM
TEST=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
ad,yol=sys.argv[1],sys.argv[2]; V=os.environ.get('BASE_VERI',os.path.join(TEST,'veri')); O=os.environ.get('SONUC',os.path.join(TEST,'sonuclar')); os.makedirs(O,exist_ok=True)
tok=AutoTokenizer.from_pretrained(yol)
try: m=AutoModelForCausalLM.from_pretrained(yol,dtype=torch.bfloat16,device_map='cuda').eval()
except Exception as e:
    print('CausalLM olmadi, ImageTextToText deneniyor:',str(e)[:200],flush=True)
    from transformers import AutoModelForImageTextToText
    m=AutoModelForImageTextToText.from_pretrained(yol,dtype=torch.bfloat16,device_map='cuda').eval()
print('model sinifi',type(m).__name__,flush=True)
def log(*a): print(time.strftime('%H:%M:%S'),ad,*a,flush=True)
@torch.no_grad()
def harf_sec(istem,harfler):
    ids=tok(istem,return_tensors='pt').input_ids.cuda()
    lp=torch.log_softmax(m(ids).logits[0,-1].float(),-1)
    sk=[]
    for h in harfler:
        t=tok(' '+h,add_special_tokens=False).input_ids; t2=tok(h,add_special_tokens=False).input_ids
        sk.append(max(lp[t[0]].item(),lp[t2[0]].item()))
    return harfler[max(range(len(harfler)),key=lambda i:sk[i])]
def mc(ad_,ornekler,sorular,bicim,harfler):
    on=''.join(bicim(o)+' '+o['_cevap']+'\n\n' for o in ornekler); d=0
    for s in sorular: d+= harf_sec(on+bicim(s),harfler)==s['_cevap']
    return {'n':len(sorular),'dogruluk':round(100*d/len(sorular),2)}
S={}
# Belebele (TR okuduğunu anlama, 4 şık), 3 örnekli
B=[json.loads(l) for l in open(f'{V}/belebele_tur.jsonl',encoding='utf-8')]
for b in B: b['_cevap']='ABCD'[int(b['correct_answer_num'])-1]
bb=lambda b:f"Metin: {b['flores_passage']}\nSoru: {b['question']}\nA) {b['mc_answer1']}\nB) {b['mc_answer2']}\nC) {b['mc_answer3']}\nD) {b['mc_answer4']}\nCevap:"
S['belebele']=mc('belebele',B[:3],B[3:],bb,list('ABCD')); log('belebele',S['belebele'])
# TurkishMMLU (5 şık), 5 örnekli (dev), konu konu
tm={}; top=[0,0]
for f in sorted(glob.glob(f'{V}/tmmlu/test_*.json')):
    k=os.path.basename(f)[5:-5]; T=json.load(open(f)); Dv=json.load(open(f'{V}/tmmlu/dev_{k}.json'))
    for x in T+Dv: x['_cevap']=x['answer']
    tb=lambda x:"Soru: "+x['question'].strip()+"\n"+"\n".join(f"{h}) {c}" for h,c in zip('ABCDE',x['choices']))+"\nCevap:"
    r=mc(k,Dv[:5],T,tb,list('ABCDE')); tm[k]=r['dogruluk']; top[0]+=r['dogruluk']*r['n']/100; top[1]+=r['n']
S['turkishmmlu']={'n':top[1],'dogruluk':round(100*top[0]/top[1],2),'konular':tm}; log('tmmlu',S['turkishmmlu'])
# Atasözü anlamı (4 şık), 3 örnekli
A=[json.loads(l) for l in open(f'{V}/atasozu_test.jsonl',encoding='utf-8')]
for a in A: a['_cevap']=a['answer']
ab=lambda a:f"Soru: {a['question']}\nA) {a['A']}\nB) {a['B']}\nC) {a['C']}\nD) {a['D']}\nCevap:"
S['atasozu']=mc('atasozu',A[:3],A[3:],ab,list('ABCD')); log('atasozu',S['atasozu'])
# Bayt başına bit (düşük = Türkçeyi daha iyi tahmin ediyor), 2048 tokenlık parçalar
@torch.no_grad()
def bpb(metin):
    ids=tok(metin,add_special_tokens=False).input_ids; nll=0.0
    for i in range(0,len(ids),2048):
        p=ids[i:i+2048]
        if len(p)<2: break
        x=torch.tensor([p]).cuda(); out=m(x,labels=x); nll+=out.loss.float().item()*(len(p)-1)
    return round(nll/math.log(2)/len(metin.encode('utf-8')),4)
for k,f in (('mevzuat',f'{V}/mevzuat.txt'),('genel_tr',f'{V}/genel_tr.txt')):
    if not os.path.exists(f): log('bpb atlandı, dosya yok:',f); continue
    S['bpb_'+k]=bpb(open(f,encoding='utf-8').read()); log('bpb',k,S['bpb_'+k])
json.dump(S,open(f'{O}/{ad}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); log('BASE_TEST_BITTI')
