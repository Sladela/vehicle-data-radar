"""data/workshops/<country>.json from OpenStreetMap: name, town, vehicles, type of workshop, network, website."""
import json,re,sys,os,zipfile,math,collections as C
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from networks import net,same,GROUP,PLAIN
RAW=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../../data/workshops/'; os.makedirs(OUT,exist_ok=True); M=json.load(open(RAW+'/raw/m49.json'))
VEH=['Cars and vans','Vans','Trucks','Buses and coaches','Trailers','Caravans and motorhomes','Agricultural vehicles','Construction machines and forklifts','Motorcycles and mopeds','Bicycles']
TYP=['General repair','Official dealer','Tyres and wheels','Body and paint','Glass','Electrical and diagnostics','Brakes, exhaust and suspension','Engine and gearbox','Air conditioning','Oil and quick service','Vehicle inspection','Gas, electric and hybrid','Bicycle repair']
r=lambda p:re.compile(p,re.I); W=r'(?<![a-zà-ž])'
NV=[(2,r(W+r'(lkw|nutzfahrzeug|nfz|trucks?|poids.?lourds?|camion(?!et)|vehicul\w* industrial|veicoli industriali|vrachtwagen|vrachtauto|tir\b|ci[eę]żar|грузов|nákladn|lastbil|kamion)')),(3,r(W+r'(omnibus|autobus|autocar(?:es)?\b|busreparatur|busservice|автобус)')),(4,r(W+r'(anh[äa]nger|trailer|remolque|rimorchi|remorque|aanhang|przyczep|прицеп)')),(5,r(W+r'(wohnmobil|wohnwagen|caravan|camper|reisemobil|autocaravan|camping-?car)')),(6,r(W+r'(landtechnik|landmasch|agrar|agr[ií]col|tractor|trattor|traktor|tracteur|landbouw|rolnicz|сельхоз|трактор|motoculture|john deere|new holland|claas|fendt|raiffeisen)')),(7,r(W+r'(baumasch|stapler|carretilla|excavador|carrelli|chariot|earthmov|obras p|maquinaria|машин строит)')),(8,r(W+r'(motorrad|zweirad|motorbike|motorcycle|motocicl|motociclet|motos?\b|scooter|roller|vespa|ciclomotor|harley|yamaha|ducati|мото)')),(9,r(W+r'(fahrrad|bicicl|bike|bicycle|v[ée]lo|cycles?\b|cicli|fiets|rower|велосип|sykkel|cykel)'))]
NT=[(2,r(W+r'(reifen|neum[aá]tic|pneu|gomm|tyre|tire|banden|opon|шин|gume|dekk|däck|pneus?ervis|premio|vergölst|euromaster|first stop|kwik.?fit|point.?s\b|vulco|confortauto|rodi)')),(3,r(W+r'(karosserie|lackier|unfall|carrocer|chapa|pintura|carrozz|carross|body ?(shop|work)|schade|blachar|lakier|кузов|покрас|limarija|smash|beulen|dent)')),(4,r(W+r'(autoglas|glas\b|carglass|glassdrive|vetri|cristal|lunas|pare.?brise|windscreen|szyb|стекл|junited|wintec|belron)')),(5,r(W+r'(elektr|elettr|electric|[ée]lectr|diagnos|bosch|автоэлектр)')),(6,r(W+r'(brems|freno|frein|brake|auspuff|escape|marmitt|echappement|exhaust|amortiguad|suspensi|speedy|midas)')),(7,r(W+r'(motoren|getriebe|cambio automatic|cajas? de cambio|gearbox|transmission|turbo|inyecci|inject|diesel|dieselservice|rettific|rectific|motorinstand)')),(8,r(W+r'(klima|aire acond|clima\b|climatis|air.?con)')),(9,r(W+r'(ölwechsel|oil change|lubric|cambio de aceite|vidange|a\.?t\.?u\b|pitstop|pit-stop|norauto|feu vert|quick)')),(10,r(W+r'(t[üu]v|dekra|gt[üu]|küs|itv\b|contr[ôo]le technique|revisioni|apk|inspecci[óo]n t|техосмотр|technical inspection|mot (test|centre)|stk\b)')),(11,r(W+r'(autogas|gnc|glp|gpl|lpg|metano|elektroauto|hybrid|tesla)'))]
TRV=[(2,r(r'(kamyon|\btır\b|ağ[ıi]r vas[ıi]ta)')),(3,r(r'(otob[üu]s)')),(4,r(r'(dorse|treyler|römork)')),(6,r(r'(trakt[öo]r|tar[ıi]m|ziraat)')),(7,r(r'([iİ]ş mak[iı]n|forklift|hidrolik)')),(8,r(r'(moto(r)?siklet)'))]   # Turkish words
TRT=[(2,r(r'(lasti[kğ]|rot.?balans|jant)')),(3,r(r'(kaporta|boya|g[öo]çük)')),(4,r(r'(oto ?cam|\bcam\b)')),(5,r(r'(elektri|akü|beyin)')),(6,r(r'(fren|balata|egzo[zs]|amortisör|makas)')),(7,r(r'(rekt[iı]f[iı]ye|motor yenile|şanz[ıi]man|turbo|enjekt[öo]r|dizel)')),(8,r(r'klima')),(9,r(r'(yağ(cı|lama)?\b)')),(10,r(r'(muayene|ekspertiz)')),(11,r(r'\blpg\b'))]
USV=[(2,r(r'(\bdiesel\b|heavy.?duty|\bfleet|freightliner|kenworth|peterbilt|\bmack\b|navistar|speedco|semi.?truck|big.?rig|\bhgv\b)')),(5,r(r'(\brvs?\b|motorhome|camping world)')),(3,r(r'\bbus(es)? (repair|service|sales|garage)'))]   # words of North America and other countries that speak English
USB=r(r'^(gmc|chrysler|dodge|ram|buick|cadillac|lincoln|acura|infiniti|genesis|chevy|scion|holden|mahindra|tata|maruti|proton|perodua|daihatsu|chery|geely|haval|changan|jac|foton|gac|great wall|jetour|omoda|baic|saic|wuling)\b'); UTB=r(r'^(freightliner|kenworth|peterbilt|mack|international|western star|hino|fuso|ud trucks|isuzu|tata motors commercial|ashok leyland|eicher|bharatbenz|sinotruk|howo|shacman|faw|dongfeng|cummins|thermo king|carrier)\b')
ENG={'USA','CAN','IND','AUS','NZL','ZAF','KEN','NGA','GHA','UGA','TZA','ZMB','ZWE','BWA','NAM','PHL','SGP','MYS','PAK','BGD','LKA','JAM','TTO','PRI','HKG','ARE'}; NLAT=re.compile(r'[^\u0000-\u024F\u1E00-\u1EFF\u2000-\u206F]')
SV={'tyres':2,'tyre':2,'wheels':2,'tyres_repair':2,'alignment':2,'wheel_repair':2,'body_repair':3,'painting':3,'body':3,'paint':3,'bodywork':3,'glass':4,'glass_repair':4,'windscreen':4,'electrical':5,'electronics':5,'diagnostics':5,'batteries':5,'brakes':6,'muffler':6,'suspension':6,'exhaust':6,'motor':7,'engine':7,'transmission':7,'transmission_repair':7,'air_conditioning':8,'oil_change':9,'oil':9,'inspection':10,'revision':10,'lpg':11,'cng':11,'electric':11,'repair':0,'repairs':0,'car_repair':0,'truck_repair':0,'service':0}
TRB=r(r'^(man|scania|daf|iveco|volvo trucks|renault trucks|mercedes-benz trucks|isuzu trucks|ford trucks|setra|neoplan|schmitz cargobull|krone|thermo king|knorr|wabco|bpw)\b'); MOB=r(r'^(honda|yamaha|kawasaki|ktm|ducati|piaggio|vespa|harley|triumph|aprilia|bmw motorrad|husqvarna|kymco|sym|peugeot moto|suzuki moto|royal enfield|moto guzzi)'); AGB=r(r'^(john deere|claas|fendt|new holland|case ih|massey|deutz|kubota|same|valtra|landini|steyr|stihl|husqvarna constr)')
CARB=r(r'^(volkswagen|vw\b|ford|mercedes|opel|vauxhall|toyota|bmw|renault|audi|škoda|skoda|mazda|peugeot|hyundai|suzuki|honda|citro|mitsubishi|fiat|subaru|seat|cupra|volvo|nissan|kia|dacia|porsche|mini|jeep|alfa|lancia|lexus|land rover|jaguar|tesla|smart|ds\b|mg\b|byd|lada|chevrolet|dfsk|isuzu|ssangyong|kgm|polestar|abarth)')
# words of Latin America (Portuguese, Spanish), Japan, Korea, the Arab countries and China, for every country outside Europe
OTV=[(2,r(r'(caminh[ãaõo]|\bcarretas?\b|linha pesada|\bmolas\b|\bdiesel\b|tracto.?(cami|part|servi)|tráiler|(?<!オー)トラック|大型車|いすゞ|日野自動車|ふそう|UDトラックス|트럭|화물|대형차|شاحنات|卡车|货车)')),(3,r(r'(ônibus|바스|観光バス|حافلات|客车)')),(4,r(r'(トレーラ|트레일러|مقطورات)')),(6,r(r'(農機|ヤンマー|クボタ|농기계|트랙터|جرارات|农机)')),(7,r(r'(建機|フォークリフト|중장비|지게차|معدات ثقيلة|叉车)')),(8,r(r'(バイク|오토바이|이륜|دراجات نارية|摩托|motopeças|italika)')),(9,r(r'(自転車|サイクル|자전거|bicicletaria|bicipartes|自行车)'))]
OTT=[(2,r(r'(borrachar|borracheir|\brodas\b|geometria|llanter|llantas|vulcaniz|vulka|talacha|gomer[ií]a|alineaci|タイヤ|타이어|티스테이션|إطارات|اطارات|بنشر|كاوتش|轮胎)')),(3,r(r'(funilari|lanternage|chapea[çc]|martelin|hojalat|enderezad|desabollad|laminado|chaper[ií]a|\bt[oô]l(ier|erie)|板金|塗装|鈑金|ボデ|\bbankin|\btos[oō]\b|판금|도색|도장|سمكرة|钣金|喷漆)')),(4,r(r'(\bvidros?\b|parabrisa|ガラス|자동차유리|زجاج)')),(5,r(r'(autoel[eé]tric|el[eé]trica|eletr[ôo]nic|\beletro|\bbaterias?\b|batter(y|ies)|電装|バッテリ|배터리|밧데리|كهرباء|بطاريات|电瓶)')),(6,r(r'(\bfreios?\b|escapament|\bmolas\b|amortecedor|\bfrenos\b|mofles|muelles|suspensi|ブレーキ|브레이크|머플러|فرامل)')),(7,r(r'(ret[ií]fica|\bc[aâ]mbio autom|inje[çc][aã]o|transmision|\bclutch|embrea|embrague|미션|엔진|محركات|发动机)')),(8,r(r'(ar.?condicionado|auto ?climas?\b|\bclimas\b|エアコン|에어컨|مكيفات|تكييف)')),(9,r(r'(troca de [óo]leo|\b[óo]leos?\b|lubri[cf]|\baceites\b|オイル|오일|زيوت|润滑)')),(10,r(r'(vistoria|verificentro|verificaci[oó]n vehic|visite technique|contr[ôo]le technique|車検|자동차검사|교통안전공단|الفحص|检测站)')),(11,r(r'(\bgnv\b|충전소|غاز السيارات)'))]
OK=lambda v:v not in('no','none','',None)
# ---- towns
T=C.defaultdict(lambda:C.defaultdict(list)); I2={m['iso2']:k for k,m in M.items()}
for l in zipfile.ZipFile(RAW+'/raw/cities500.zip').open('cities500.txt'):
    c=l.decode().split('\t')
    if c[7]=='PPLX' or c[7] in('PPLH','PPLQ','PPLW'): continue
    k=I2.get(c[8])
    if k: T[k][int(float(c[4])*5),int(float(c[5])*5)].append((float(c[4]),float(c[5]),c[1],int(c[14] or 0)))
def near(k,a,b):
    best=None
    for i in range(-1,2):
        for j in range(-1,2):
            for t in T[k].get((int(a*5)+i,int(b*5)+j),()):
                d=math.hypot((t[0]-a)*111,(t[1]-b)*111*math.cos(math.radians(a)))-min(4,math.log10(t[3]+10)*.8)
                if best is None or d<best[0]: best=(d,t[2])
    return best[1] if best and best[0]<18 else ''
BRN={'トヨタ':'Toyota','トヨペット':'Toyota','日産':'Nissan','ニッサン':'Nissan','ホンダ':'Honda','本田':'Honda','ダイハツ':'Daihatsu','スズキ':'Suzuki','マツダ':'Mazda','三菱ふそう':'Mitsubishi Fuso','三菱':'Mitsubishi','スバル':'Subaru','いすゞ':'Isuzu','日野':'Hino','ヨコハマ':'Yokohama','ブリヂストン':'Bridgestone','ダンロップ':'Dunlop','ミシュラン':'Michelin','あさひ':'Cycle Base Asahi','イオンバイク':'Aeon Bike','サイクルスポット':'Cycle Spot','ヤマハ':'Yamaha','カワサキ':'Kawasaki','현대':'Hyundai','기아':'Kia','쌍용':'KG Mobility','르노':'Renault','쉐보레':'Chevrolet','한국타이어':'Hankook','금호타이어':'Kumho','넥센':'Nexen','미쉐린':'Michelin','丰田':'Toyota','本田汽车':'Honda','大众':'Volkswagen','比亚迪':'BYD','奔驰':'Mercedes-Benz','宝马':'BMW','奥迪':'Audi','途虎':'Tuhu','تويوتا':'Toyota','هيونداي':'Hyundai','نيسان':'Nissan','بترومين':'Petromin'}
def brand(b,t,k):
    if not NLAT.search(b): return b
    if t.get('brand:en') and not NLAT.search(t['brand:en']): return t['brand:en'].split(';')[0].strip()
    return net(b,k) or next((v for a,v in BRN.items() if a in b),b)
def one(e,k):
    t=e['tags']; nm=(t.get('name') or t.get('operator') or t.get('brand') or '').strip(); sh=t.get('shop','')
    if re.fullmatch(r'[+()\d\s./-]{7,}',nm): nm=''   # only a phone number
    if M[k]['reg']!='Europe' and NLAT.search(nm) and t.get('name:en') and not NLAT.search(t['name:en']): nm=t['name:en'].strip()
    if not nm or len(nm)<2 or 'disused:shop' in t or t.get('access')=='private': return None
    if sh=='craft' or t.get('amenity')=='fuel' and 'repair' not in str(t.get('service','')): return None
    S={x.strip().lower() for x in re.split(r'[;,]',t.get('service',''))}|{a.split(':')[-1] for a,v in t.items() if a.startswith('service:vehicle:') and OK(v)}|{a.split(':')[-1] for a,v in t.items() if a.startswith('service:tyres') and OK(v)}
    v=set(); y={SV[x] for x in S if x in SV}; br=brand((t.get('brand') or '').split(';')[0].strip(),t,k); nb=nm+' '+br
    if sh=='bicycle': return nm,{9},{12},br
    for i,p in NV:
        if p.search(nm): v.add(i)
    if k in ENG: v|={i for i,p in USV if p.search(nm)}
    if M[k]['reg']!='Europe' and UTB.search(br or nm) and (sh.startswith('truck') or not re.search('isuzu|international|carrier',(br or nm).lower())): v.add(2)
    if M[k]['reg']!='Europe' and k!='TUR': v|={i for i,p in OTV if p.search(nm)}; y|={i for i,p in OTT if p.search(nb)}
    if k in('TUR','CYP'): v|={i for i,p in TRV if p.search(nm)}; y|={i for i,p in TRT if p.search(nm)}
    if k in('GBR','IRL','MLT','BRA') and re.search('autocar',nm,re.I): v.discard(3)
    if 6 in v and not re.search('baumasch|stapler|carretilla|excavador|mak[iı]n',nm,re.I): v.discard(7)
    for i,p in NT:
        if p.search(nb): y.add(i)
    if sh=='truck_repair' or 'truck_repair' in S or t.get('hgv') in('yes','designated','only') or sh=='truck' or TRB.search(br or nm): v.add(2)
    if sh in('motorcycle','motorcycle_repair') or 'motorcycle_repair' in S or t.get('motorcycle:repair')=='yes' or MOB.search(br) and sh.startswith('motor'): v.add(8)
    if t.get('craft')=='agricultural_engines' or sh in('agrarian','tractor') or AGB.search(br): v.add(6)
    if sh=='trailer': v.add(4)
    if sh=='caravan': v.add(5)
    if 'van' in S or 'vans' in S: v.add(1)
    if 'bus' in S or 'bus_repair' in S: v.add(3)
    if t.get('car_repair') in('yes','car') or 'car_repair' in S and sh!='truck_repair' or sh=='car' or sh in('car_repair','tyres') and not v&{2,3,4,5,6,7,8,9} or t.get('amenity')=='vehicle_inspection' and not v: v.add(0)
    if t.get('amenity')=='vehicle_inspection': y.add(10)
    if sh=='tyres': y.add(2)
    if M[k]['reg']!='Europe' and USB.search(br) and sh in('car','car_repair'): y.add(1)
    if sh in('car','truck','motorcycle') and (S&{'dealer','new_car_sales'} or CARB.search(br) or TRB.search(br) or MOB.search(br)) or sh=='car_repair' and (CARB.search(br) or TRB.search(br)): y.add(1)
    if 9 in v and not v-{9}: y={12}
    if not y or (sh in('car_repair','truck_repair','motorcycle_repair') and not y-{1}) or y=={1}: y.add(0)
    if not v: v={0}
    return nm,v,y,br
# ---- networks with an open licence (All the Places, CC0). Cars and vans 0, trucks 1
NW={'scania':([1],[0,1],'Scania'),'man_truck_and_bus':([1],[0,1],'MAN'),'tructyre_gb':([1],[2],'Tructyre'),'ford':([0],[0,1],'Ford'),'renault':([0],[0,1],''),'mercedes_benz_group':([0],[0,1],''),'volvo':([0],[0,1],'Volvo'),
'motrio':([0],[0],'Motrio'),'ad_fr':([0],[0],'AD'),'top_garage_fr':([0],[0],'Top Garage'),'midas':([0],[0,6,9],'Midas'),'speedy_fr_ma':([0],[6,9],'Speedy'),'norauto_fr':([0],[0,2,9],'Norauto'),'feu_vert_fr':([0],[0,2,9],'Feu Vert'),
'euromaster_es':([0],[2],'Euromaster'),'euromaster_fr':([0],[2],'Euromaster'),'euromaster_nl':([0],[2],'Euromaster'),'first_stop':([0],[2],'First Stop'),'kwik_fit_gb':([0],[2],'Kwik Fit'),'kwik_fit_nl':([0],[2],'Kwik Fit'),'protyre_gb':([0],[2],'Protyre'),'national_tyres_and_autocare_gb':([0],[2],'National Tyres and Autocare'),
'glassdrive_es':([0],[4],'Glassdrive'),'carglass_fr':([0],[4],'Carglass'),'carglass_be':([0],[4],'Carglass'),'a_plus_glass_fr':([0],[4],'A+Glass'),'tuev_nord_de':([0],[10],'TÜV Nord'),'dekra_fr':([0],[10],'DEKRA'),'dekra_automotive_fr':([0],[10],'')}
AT=C.defaultdict(list)
for sp,(v_,y_,n_) in NW.items():
    f=f'{RAW}/atp/{sp}.geojson'
    if not os.path.exists(f): continue
    for l in open(f,encoding='utf8'):
        l=l.strip().rstrip(',')
        if not l.startswith('{"type": "Feature"'): continue
        try: x=json.loads(l)
        except ValueError: continue
        q=x['properties']; g=(x.get('geometry') or {}).get('coordinates'); k=I2.get(q.get('addr:country') or '')
        if not k or M[k]['reg']!='Europe' or not g or q.get('shop') not in('car_repair','truck_repair','tyres',None) or not isinstance(g[0],(int,float)): continue
        nm=(q.get('name') or q.get('branch') or '').strip(); br=n_ or q.get('brand') or ''; nm=nm if nm and nm!=br else (br+' '+(q.get('branch') or '')).strip()
        if len(nm)<2 or '\u200b' in nm: continue
        y=set(y_)|({2} if q.get('service:vehicle:tyres_repair')=='yes' else set()); c=(q.get('addr:city') or '').strip(); up=lambda z:z.title() if z.isupper() and len(z)>4 else z
        w=q.get('website') or ''; AT[k].append((up(nm)[:80],up(c),g[1],g[0],set(v_),y,br,w if w.startswith('http') and len(w)<140 and 'facebook' not in w else ''))
def toks(z): return {t for t in re.findall(r'[a-zà-ž0-9]{3,}',z.lower())}-{'gmbh','auto','autohaus','garage','service','talleres','taller','srl','spa','ltd','limited','sarl','the','car','cars','motors','und','centre'}
def merge(k,O,P,N,XY):
    G=C.defaultdict(list)
    for i,(a,b) in enumerate(XY):
        if a is not None: G[int(a*200),int(b*200)].append(i)
    add=mer=0
    for nm,c,a,b,v,y,br,w in AT.get(k,()):
        best=None; t=toks(nm); lb=br.lower()
        for i_ in(-1,0,1):
            for j_ in(-1,0,1):
                for i in G.get((int(a*200)+i_,int(b*200)+j_),()):
                    o=O[i]; d=math.hypot((XY[i][0]-a)*111000,(XY[i][1]-b)*111000*math.cos(math.radians(a)))
                    ob=(NI(N,o[5]) if o[5]>=0 else '').lower(); same=lb and (ob==lb or lb in o[0].lower()) or t&toks(o[0])
                    if d<(300 if same and t&toks(o[0]) else 150 if same else 0) and (not br or not ob or ob==lb or t&toks(o[0])) and (best is None or d<best[0]): best=(d,i)
        if best:
            o=O[best[1]]; o[3]=sorted(v if o[3]==[0] and v=={1} else set(o[3])|v) if 8 not in o[3] else o[3]; o[4]=sorted(set(o[4])|y) if 12 not in o[4] else o[4]
            if o[5]<0 and br: o[5]=N.setdefault(br,len(N))
            o[6]=o[6] or w; mer+=1; continue
        nr=0
        if not c: c=near(k,a,b); nr=1 if c else 0
        G[int(a*200),int(b*200)].append(len(O)); XY.append((a,b)); O.append([nm,P.setdefault(c,len(P)),nr,sorted(v),sorted(y),N.setdefault(br,len(N)) if br else -1,w,f'p{a:.5f},{b:.5f}']); add+=1
    return add,mer
NI=lambda N,i:next(z for z,j in N.items() if j==i) if len(N)<1 else NL(N)[i]
_nl={}
def NL(N):
    if _nl.get('id')!=id(N) or len(_nl['l'])!=len(N): _nl.update(id=id(N),l=list(N))
    return _nl['l']
TOT={}; VEH=[x for x in VEH if x!='Vans']; mv=lambda S:{0 if i<2 else i-1 for i in S}
for k in sorted(M):
    f=f'{RAW}/ws2/{k}.json'
    if not os.path.exists(f): continue
    P={};N={};O=[];seen=set();XY=[]
    for e in json.load(open(f)):
        x=one(e,k)
        if not x: continue
        nm,v,y,br=x; v=mv(v); t=e['tags']; c=e.get('center') or e; a,b=c.get('lat'),c.get('lon'); town=(t.get('addr:city') or '').strip(); nr=0
        if not town and a is not None: town=near(k,a,b); nr=1 if town else 0
        q=(nm.lower(),round(a or 0,3),round(b or 0,3))
        if q in seen: continue
        seen.add(q); w=(t.get('website') or t.get('contact:website') or '').split(';')[0].strip(); w=w if w.startswith('http') else 'https://'+w if '.' in w and ' ' not in w else ''; w='' if len(w)>140 or re.search(r'facebook|instagram',w) else w
        br='' if br.lower() in('all','taller','multimarca','itv','yes','no','various','autoservis') else br
        g=net(nm,k); br=same(br) if br else g; ex=[g] if g and br!=g else []
        XY.append((a,b)); O.append([nm[:80],P.setdefault(town,len(P)),nr,sorted(v),sorted(y),N.setdefault(br,len(N)) if br else -1,w,e['type'][0]+str(e['id'])]+([ex] if ex else []))
    am=merge(k,O,P,N,XY)
    O.sort(key=lambda o:(o[0].lower())); json.dump(dict(p=list(P),n=list(N),w=O),open(OUT+k+'.json','w'),ensure_ascii=False,separators=(',',':'))
    if not O: os.remove(OUT+k+'.json'); continue
    TOT[k]=[len(O),[sum(i in o[3] for o in O) for i in range(len(VEH))],[sum(i in o[4] for o in O) for i in range(len(TYP))]]
    print(k,len(O),'new, joined',am,'town',sum(bool(o[1] or 1) and list(P)[o[1]]!='' for o in O),'web',sum(bool(o[6]) for o in O),os.path.getsize(OUT+k+'.json')//1024,'KB',dict(zip(VEH,TOT[k][1])),dict(zip(TYP,TOT[k][2])))
import datetime
CN=[[k,m['n'],m['reg'] or 'Other'] for k,m in sorted(M.items(),key=lambda z:z[1]['n'].replace('Å','A'))]
json.dump(dict(cn=CN,u=str(datetime.date.today()),v=VEH,t=TYP,g=GROUP,c=TOT),open(OUT+'index.json','w'),ensure_ascii=False,separators=(',',':'))
print('run registers.py now');print(sum(x[0] for x in TOT.values()),'in',len(TOT))
