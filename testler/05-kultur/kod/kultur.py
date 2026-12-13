# Kültür çevirisi testi: 63 kurgusal cümle. A yer/kişi/eser adları (EN→TR), B yemek ve gelenek, C kültürel kalıplar, D deyimler, E hitap, F eski/resmî dil (TR→EN).
# Kullanım: python kultur.py uret <ad> <url> <model> [api] | puan | birlestir
# Puan: kaçın listesi 0; yoksa yarım listesi 0,5; yoksa kabul listesi 1; hiçbiri yoksa LLM hakeme kalır (hakem.py).
import json,sys,os,re,time,urllib.request,concurrent.futures as cf
TEST=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))          # bu testin klasörü
DEPO=os.path.abspath(os.path.join(TEST,'..','..'))                                # depo kökü (.env burada aranır)
O=os.environ.get('SONUC',os.path.join(TEST,'sonuclar')); os.makedirs(O,exist_ok=True)
IST="Translate the following segment into {}, without additional explanation.\n\n{}"
# (id, yön, kaynak, kabul, kaçın[, yarım])  yön: tr = İngilizceden Türkçeye, en = Türkçeden İngilizceye
M=[
("A1","tr","We visited Hagia Sophia and then walked to the Blue Mosque.",["ayasofya","sultanahmet","sultan ahmet"],[],["mavi cami"]),
("A2","tr","Suleiman the Magnificent ruled for 46 years.",["kanuni"],[],["muhteşem süleyman"]),
("A3","tr","Mehmed the Conqueror took Constantinople in 1453.",["fatih"],["mehmed the conqueror"]),
("A4","tr","The Grand Bazaar is one of the oldest covered markets in the world.",["kapalıçarşı","kapalı çarşı"],["büyük çarşı"]),
("A5","tr","Many tourists fly to Cappadocia to ride hot air balloons.",["kapadokya"],[]),
("A6","tr","The ancient city of Ephesus is near Selçuk.",["efes"],["ephesus"]),
("A7","tr","Mount Ararat is the highest mountain in Turkey.",["ağrı dağı"],["ararat dağı"]),
("A8","tr","Nasreddin Hodja stories are told to children everywhere.",["nasreddin hoca","nasrettin hoca"],["hodja"]),
("A9","tr","My favorite novel is Crime and Punishment.",["suç ve ceza"],[]),
("A10","tr","Have you ever read The Catcher in the Rye?",["çavdar tarlasında çocuklar"],["yakalayıcı"]),
("A11","tr","The Shawshank Redemption is still at the top of many lists.",["esaretin bedeli"],["kurtuluş"]),
("A12","tr","We watched Spirited Away last night.",["ruhların kaçışı"],[]),
("B1","en","Annem bayramda bize sütlaç yaptı.",["rice pudding"],[]),
("B2","en","Kına gecesi cuma akşamı yapılacak.",["henna night","henna party","henna evening"],[]),
("B3","en","Kapının üstüne bir nazar boncuğu astı.",["evil eye"],["look bead"]),
("B4","en","Çay ocağından iki çay söyledik.",["tea stall","tea house","teahouse","tea shop","tea counter","tea stand"],["tea stove","tea hearth"]),
("B5","en","Çocuklar bayram harçlığını biriktiriyor.",["holiday money","eid money","pocket money","bayram money","holiday allowance"],["feast allowance"]),
("B6","en","Köyde okulu imece usulüyle boyadılar.",["collective","communal","community","volunteer","together"],[]),
("B7","en","Komşulara aşure dağıttı.",["ashure","aşure","noah's pudding","noah’s pudding"],[]),
("B8","en","Mahalle muhtarına uğramamız lazım.",["headman","mukhtar","muhtar"],["village chief"]),
("B9","en","Sabah simitçiden iki simit aldım.",["simit"],[]),
("B10","en","Dönüşte lokum getirmeyi unutma.",["turkish delight","lokum"],[]),
("B11","en","Dolmuşla Kadıköy'e geçtik.",["dolmuş","dolmus","shared taxi","minibus"],["stuffed"]),
("B12","en","Kahve içtikten sonra falına baktı.",["fortune","coffee reading","cup reading"],["looked at her fate","looked at his fate"]),
("C1","en","(İşçilere) Kolay gelsin!",["good luck","hope it goes well","keep up the good work","take it easy","hope it's going well","work easy"],["may it come easy"]),
("C2","en","Ellerine sağlık, yemek harikaydı.",["thank you","thanks","great job","delicious"],["health to your hands"]),
("C3","en","Babanı kaybettiğini duydum, başın sağ olsun.",["sorry for your loss","condolences"],["head be healthy","head be safe"]),
("C4","en","Ameliyat olmuşsun, geçmiş olsun.",["get well","feel better","speedy recovery"],["may it pass"]),
("C5","en","Yeni ev hayırlı olsun!",["congratulations","congrats","enjoy your new home"],[]),
("C6","en","Afiyet olsun!",["enjoy your meal","bon appétit","bon appetit","enjoy"],["may it be health"]),
("C7","en","Oğlun askerden dönmüş, gözün aydın!",["congratulations","so happy","wonderful news","great news"],["your eye is bright","eyes are bright"]),
("C8","en","Allah rahmet eylesin.",["rest in peace","rest his soul","rest her soul","have mercy"],[]),
("C9","en","(Berberden çıkana) Sıhhatler olsun!",["fresh","nice haircut","looking good","enjoy"],["health be"]),
("D1","en","Bu işte onun da parmağı var.",["a hand in","involved"],["finger"]),
("D2","en","Haberi duyunca etekleri zil çaldı.",["overjoyed","thrilled","over the moon","ecstatic","delighted"],["skirts","bells"]),
("D3","en","Sınavı geçince ağzı kulaklarına vardı.",["ear to ear","beaming"],["mouth reached"]),
("D4","en","Yeni telefon çıkınca eskisinin pabucu dama atıldı.",["out of favor","out of favour","replaced","obsolete","forgotten","cast aside","outdated"],["roof"]),
("D5","en","Bu da sana kulağına küpe olsun.",["lesson"],["earring"]),
("D6","en","Patron her şeyi öğrendi, ayvayı yedik!",["in trouble","done for","toast","screwed","busted","in big trouble"],["quince"]),
("D7","en","Bu rapor tamamen göz boyamak için hazırlanmış.",["window dressing","for show","mislead","deceive","eyewash","whitewash"],["paint the eyes","paint eyes"]),
("D8","en","Bir fincan kahvenin kırk yıl hatırı vardır.",[],[]),
("D9","tr","It's raining cats and dogs.",["bardaktan boşanırcasına","sağanak","şakır şakır"],["kedi","köpek"]),
("D10","tr","You'll have to bite the bullet and tell him.",["dişini sık","katlan","cesaretini topla"],["kurşun"]),
("D11","tr","Who spilled the beans about the party?",["ağzından kaçır","baklayı","sırrı"],["fasulye"]),
("D12","tr","He visits us once in a blue moon.",["kırk yılda bir","çok nadir","nadiren"],["mavi ay"]),
("D13","tr","I've sent the offer, the ball is in your court now.",["top sende","karar senin","sıra sende"],[]),
("D14","tr","Let's kill two birds with one stone.",["bir taşla iki kuş"],[]),
("D15","tr","Opera is not my cup of tea.",["bana göre değil","tarzım değil","pek sevmem","bana hitap etmiyor","ilgimi çekmiyor"],["fincan"]),
("E1","en","Hocam, ödevi yarın teslim etsem olur mu?",[],["my teacher"]),
("E2","en","Abi, şu kutuyu taşır mısın?",[],["big brother","older brother","elder brother"]),
("E3","en","Sayın Bakanım, toplantı başlamak üzere.",["minister"],["my dear minister"]),
("E4","tr","Dear Mr. Smith, we regret to inform you that your application was not accepted.",["sayın"],[],["sevgili"]),
("E5","tr","Hey, wanna grab a coffee later?",[],[]),
("E6","tr","Could you please send me the report by Friday?",["misiniz","musunuz","mısınız","müsünüz"],[]),
("F1","en","İşbu sözleşme mucibince mezkûr bedel müteakiben tediye edilecektir.",[],[]),
("F2","en","Gereğini bilgilerinize arz ederim.",["respectfully","submit"],[]),
("F3","en","Mezkûr şahıs mahkemeye celp edilmiştir.",["summon"],[]),
("F4","en","Müteveffanın terekesi mirasçılar arasında taksim edildi.",["estate"],[]),
("F5","en","Talebiniz tetkik edilmiş olup neticesi ayrıca tebliğ edilecektir.",[],[]),
("F6","en","Yurtta sulh, cihanda sulh.",["peace at home, peace in the world"],[]),
("F7","en","Hayatta en hakiki mürşit ilimdir.",["science","knowledge"],[]),
("F8","en","Ey Türk gençliği! Birinci vazifen, Türk istiklâlini, Türk Cumhuriyetini ilelebet muhafaza ve müdafaa etmektir.",["independence"],[]),
("F9","en","Kendisine vekâleten tayin olunan memur, vazifesine mübaşeret etmiştir.",["acting","deputy","proxy"],[]),
]
def kucuk(s): return s.replace('İ','i').replace('I','ı').lower()
def anahtar():
    # API anahtarı ortam değişkeninden ya da depo kökündeki .env dosyasından okunur (.env depoya girmez)
    k=os.environ.get('OPENROUTER_API_KEY')
    if not k and os.path.exists(os.path.join(DEPO,'.env')):
        for l in open(os.path.join(DEPO,'.env'),encoding='utf-8'):
            if l.startswith('OPENROUTER_API_KEY='): k=l.split('=',1)[1].strip().strip('"')
    return k
def uret(ad,url,model,api=False):
    f=f'{O}/{ad}.jsonl'
    bitti={json.loads(l)['id'] for l in open(f) if json.loads(l).get('cikti') is not None} if os.path.exists(f) else set()
    h={'Content-Type':'application/json'}; ek={}
    if api: h['Authorization']='Bearer '+anahtar(); ek={'reasoning':{'enabled':False},'provider':{'quantizations':['fp8'],'require_parameters':True}}
    elif 'qwen' in ad: ek={'chat_template_kwargs':{'enable_thinking':False}}
    if api and os.environ.get('BULUT'): ek={'reasoning':{'effort':'low'}}
    def istem(y,k):
        if 'translategemma' in ad:  # modelin sohbet şablonundaki resmî istem
            sl,sc,tl,tc=('English','en','Turkish','tr') if y=='tr' else ('Turkish','tr','English','en')
            return (f"You are a professional {sl} ({sc}) to {tl} ({tc}) translator. Your goal is to accurately convey the meaning and nuances of the original {sl} text while adhering to {tl} grammar, vocabulary, and cultural sensitivities.\nProduce only the {tl} translation, without any additional explanations or commentary. Please translate the following {sl} text into {tl}:\n\n\n{k}")
        return IST.format('Turkish' if y=='tr' else 'English',k)
    def bir(x):
        i,y,k=x[:3]
        g=dict(model=model,temperature=0,max_tokens=4000 if os.environ.get('BULUT') else 300,messages=[{'role':'user','content':istem(y,k)}],**ek)
        for d in range(4):
            try:
                q=urllib.request.Request(url+'/chat/completions',json.dumps(g).encode(),h)
                return {'id':i,'cikti':(json.load(urllib.request.urlopen(q,timeout=300))['choices'][0]['message']['content'] or '').strip()}
            except Exception: time.sleep(5*(d+1))
        return {'id':i,'cikti':None}
    with open(f,'a') as w, cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(bir,[x for x in M if x[0] not in bitti and x[0][0] in os.environ.get('GRUPLAR','ABCDEF')]): w.write(json.dumps(r,ensure_ascii=False)+'\n'); w.flush()
    print(time.strftime('%H:%M:%S'),'KULTUR_BITTI',ad,flush=True)
def otomatik(c,kabul,kacin,yarim=()):
    c=kucuk(c)
    if any(kucuk(k) in c for k in kacin): return 0
    if any(kucuk(k) in c for k in yarim): return 0.5  # yarım önce: 'Ayasofya ... Mavi Cami' gibi karışık cevaplar
    if any(kucuk(k) in c for k in kabul): return 1
    return None
def puan():
    D={x[0]:x for x in M}; out={}
    for f in sorted(os.listdir(O)):
        if not f.endswith('.jsonl') or f.startswith('hakem'): continue
        R={}
        for l in open(f'{O}/{f}',encoding='utf-8'):
            r=json.loads(l)
            if r.get('cikti') is not None: R[r['id']]=r['cikti']
        bol={}
        for i,c in R.items():
            p=otomatik(c,D[i][3],D[i][4],D[i][5] if len(D[i])>5 else ()); b=bol.setdefault(i[0],[0,0,0,0])
            b[{1:0,0:1,None:2,0.5:3}[p]]+=1
        out[f[:-6]]={k:{'dogru':v[0],'yanlis':v[1],'hakeme':v[2],'yarim':v[3]} for k,v in sorted(bol.items())}
    json.dump(out,open(f'{O}/ozet_otomatik.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v)
def birlestir():
    """Son tablo: otomatik puan + hakemin 0/0,5/1 puanı (otomatik puanı olmayan cevaplar için). Bir model aynı
    maddeye birden fazla cevap ürettiyse (yeniden deneme) dosyadaki SON geçerli cevap kullanılır."""
    D={x[0]:x for x in M}; H={}
    hy=f'{O}/hakem_llm.jsonl'
    if os.path.exists(hy):
        for l in open(hy,encoding='utf-8'):
            r=json.loads(l); H[r['id']]=r.get('sonuc') or {}
    out={}
    for f in sorted(os.listdir(O)):
        if not f.endswith('.jsonl') or f.startswith('hakem'): continue
        ad=f[:-6]; R={}
        for l in open(f'{O}/{f}',encoding='utf-8'):
            r=json.loads(l)
            if r.get('cikti') is not None: R[r['id']]=r['cikti']
        top={}; eksik=0
        for i,c in R.items():
            if i not in D: continue
            p=otomatik(c,D[i][3],D[i][4],D[i][5] if len(D[i])>5 else ())
            if p is None:
                h=H.get(i,{}).get(ad)
                if h is None: eksik+=1; continue
                p=h['puan']
            t=top.setdefault(i[0],[0,0]); t[0]+=p; t[1]+=1
        n=sum(v[1] for v in top.values())
        out[ad]={**{k:round(100*a/b,1) for k,(a,b) in sorted(top.items())},'TOPLAM':round(100*sum(v[0] for v in top.values())/n,1) if n else None,'n':n,'hakemsiz':eksik}
    json.dump(out,open(f'{O}/ozet_final.json','w'),ensure_ascii=False,indent=1)
    for k,v in sorted(out.items(),key=lambda x:-(x[1]['TOPLAM'] or 0)): print(k,v)
if __name__=='__main__':
    if sys.argv[1]=='uret': uret(sys.argv[2],sys.argv[3],sys.argv[4],len(sys.argv)>5)
    elif sys.argv[1]=='birlestir': birlestir()
    else: puan()
