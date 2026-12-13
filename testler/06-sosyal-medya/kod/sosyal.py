# Sosyal medya çeviri testi: 48 kurgusal İngilizce paylaşım (oyuncu adları uydurma; kulüp/lig/film adları gerçek).
# Gruplar: K kulüp/kupa/transfer, P film ve dizi adları, D argo/deyim, Y yemek ve günlük kültür. Yön hep İngilizceden Türkçeye.
# Kullanım: python sosyal.py uret <ad> <url> <model> [api] | puan   (hakem: hakem.py)
# Otomatik puan: kaçın listesi 0; kabul listesi 1; yarım listesi 0,5; hiçbiri yoksa None.
import json,sys,os,re,time,urllib.request,concurrent.futures as cf
TEST=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))          # bu testin klasörü
DEPO=os.path.abspath(os.path.join(TEST,'..','..'))                                # depo kökü (.env burada aranır)
O=os.environ.get('SONUC',os.path.join(TEST,'sonuclar')); os.makedirs(O,exist_ok=True)
IST="Translate the following segment into {}, without additional explanation.\n\n{}"
# (id, yön, kaynak, kabul, kaçın[, yarım])
M=[
# K: kulüp, kupa ve transfer dili
("K1","tr","BREAKING: Bayern Munich are closing in on a deal for winger Marco Vitale. Medical scheduled for Monday.",["bayern münih"],[],["bayern munich"]),
("K2","tr","Inter Milan and AC Milan both want the young striker, but he prefers the Premier League.",["inter","milan"],[]),
("K3","tr","Full time: Atletico Madrid 2-1 Real Madrid. What a derby!",["atletico madrid","atlético madrid"],[]),
("K4","tr","They're through to the Champions League quarter-finals for the first time in 20 years!",["şampiyonlar ligi"],[]),
("K5","tr","The Europa League final will be played in Istanbul next season.",["avrupa ligi"],[],["europa ligi"]),
("K6","tr","He joins on a free transfer after his contract expired in June.",["bonservis"],[]),
("K7","tr","The 19-year-old will spend the season on loan at a Serie A club.",["kiralık"],[]),
("K8","tr","Two goals, one assist and a clean sheet. Perfect night for the Gunners.",["gol yemeden","kalesini gole kapat","gol yemedi"],["temiz sayfa","temiz çarşaf"]),
("K9","tr","The transfer window closes at midnight. Any last-minute deals?",["transfer dönemi","transfer penceresi"],[]),
("K10","tr","Relegation battle is heating up: only three points separate the bottom five.",["küme düşme","düşme hattı"],[]),
("K11","tr","Stoppage time winner! The stadium is going absolutely crazy.",["uzatma"],["durma zamanı"]),
("K12","tr","Wow, he nutmegged the defender and chipped the keeper.",["bacak arası","tünel"],["muskat"]),
("K13","tr","An overhead kick in a World Cup qualifier. Unreal.",["rövaşata","makas"],[]),
("K14","tr","Hit the woodwork twice in the first half. Not our night.",["direk"],["ahşap","odun"]),
("K15","tr","Scenes in the dressing room after the win!",["soyunma odası"],[]),
("K16","tr","Offside! The VAR check rules out the equaliser.",["ofsayt"],[]),
# P: film ve dizi adları (yerleşik Türkçe adları olanlar)
("P1","tr","Rewatching The Lord of the Rings trilogy this weekend. Who's in?",["yüzüklerin efendisi"],[]),
("P2","tr","The Godfather is still the greatest film ever made. Change my mind.",["baba"],["vaftiz baba"]),
("P3","tr","Hot take: Interstellar is better than Inception.",["yıldızlararası"],[]),
("P4","tr","Finding Nemo made me cry again at 30 years old.",["kayıp balık nemo"],["nemo'yu bulmak","nemo'yu ararken"]),
("P5","tr","My niece has watched Frozen 47 times this month.",["karlar ülkesi"],[]),
("P6","tr","The Silence of the Lambs still gives me chills.",["kuzuların sessizliği"],[]),
("P7","tr","Back to the Future is turning 40 and I feel old.",["geleceğe dönüş"],[]),
("P8","tr","Pirates of the Caribbean soundtrack goes hard at the gym.",["karayip korsanları"],[]),
("P9","tr","The Dark Knight's villain is still unmatched.",["kara şövalye"],[]),
("P10","tr","Toy Story 3 ending destroyed an entire generation.",["oyuncak hikayesi","oyuncak hikâyesi"],[]),
("P11","tr","Gone with the Wind is almost four hours long?!",["rüzgar gibi geçti","rüzgâr gibi geçti"],[]),
("P12","tr","Beauty and the Beast live-action was better than expected.",["güzel ve çirkin"],[]),
# D: sosyal medya dili, argo ve deyimler (çoğu hakeme kalır)
("D1","tr","He's the GOAT. No debate.",["tüm zamanların en iyisi","gelmiş geçmiş en iyi","en büyüğü","efsane"],["keçi"]),
("D2","tr","What a screamer from 30 yards!",["füze","müthiş gol","harika gol","enfes gol","bomba gibi"],["çığlık"]),
("D3","tr","They were 3-0 up and bottled it. Unbelievable.",["kaçırdı","elinden kaçır","çöktü","yıkıldı"],["şişe"]),
("D4","tr","This new album absolutely slaps.",[],["tokat"]),
("D5","tr","Go touch some grass, mate.",[],["çimlere dokun","çime dokun"]),
("D6","tr","Okay, spill the tea. What happened at the party?",[],["çayı dök","çay dök"]),
("D7","tr","Lowkey the best episode of the season.",[],[]),
("D8","tr","Big W for the fans today, the club finally listened.",[],[]),
("D9","tr","He's been on fire since January: 15 goals in 12 games.",[],["yanıyor","ateşte"]),
("D10","tr","That referee had a shocker tonight.",[],["şok"]),
("D11","tr","The vibes at the stadium were immaculate.",[],["kusursuz titreşim"]),
("D12","tr","It's raining goals in this match!",["gol yağmuru","gol yağıyor"],[]),
("D13","tr","Don't count your chickens before they hatch, the season isn't over.",["dereyi görmeden","paçaları sıva"],["civciv","tavuk"]),
("D14","tr","That penalty miss? Main character energy.",[],[]),
# Y: yemek ve günlük kültür (global hesapların Türk takipçiye yazdığı)
("Y1","tr","Rose hip tea and a good book: perfect Sunday.",["kuşburnu"],["gül kalçası"]),
("Y2","tr","Our chef's rice pudding is back on the menu!",["sütlaç"],["pirinç lapası","pirinç pudingi"]),
("Y3","tr","Nothing beats a chickpea and rice combo after training.",["nohut"],[]),
("Y4","tr","Happy Eid to all our fans celebrating!",["bayram"],[]),
("Y5","tr","Thank you, Istanbul! You were incredible tonight.",["istanbul","i̇stanbul"],[]),
("Y6","tr","Turkish fans, you are unbelievable. See you next season!",["türk taraftar"],[]),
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
        for r in ex.map(bir,[x for x in M if x[0] not in bitti and x[0][0] in os.environ.get('GRUPLAR','KPDY')]): w.write(json.dumps(r,ensure_ascii=False)+'\n'); w.flush()
    print(time.strftime('%H:%M:%S'),'SOSYAL_BITTI',ad,flush=True)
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
if __name__=='__main__':
    if sys.argv[1]=='uret': uret(sys.argv[2],sys.argv[3],sys.argv[4],len(sys.argv)>5)
    else: puan()
