"""More companies of every country, from Overture Maps (places theme, CDLA-Permissive 2.0 and Apache 2.0).
python3 overture.py <folder with the filtered parquet files>
Writes data/industry/c/<country>.json and the counts x and xm of industry.json. One row for each company, not for each shop. No phones, no e-mails."""
import sys,os,re,json,collections as C,unicodedata,urllib.parse
import duckdb
SRC=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__)); OUT=H+'/../../data/industry/'; os.makedirs(OUT+'c',exist_ok=True)
J=json.load(open(OUT+'industry.json',encoding='utf8')); M=json.load(open(H+'/../workshops/m49.json')); I2={v['iso2']:k for k,v in M.items() if v.get('iso2')}; CT={c[0]:i for i,c in enumerate(J['cats'])}
V,B,P,W,I,O,D=range(7); CAP=40000
SH={'auto_parts_store':(['car'],'parts'),'vehicle_parts_store':(['car'],'parts'),'motorsports_store':(['car'],'racing parts'),'truck_parts_and_accessories':(['truck'],'parts'),'motorcycle_parts_store':(['moto'],'parts'),'rv_parts_store':(['trailer'],'caravan parts'),
 'truck_dealer':(['truck'],'trucks'),'commercial_vehicle_dealer':(['van','truck'],'commercial vehicles'),'truck_and_industrial_vehicle_services':(['truck'],'truck services'),'trailer_dealer':(['trailer'],'trailers'),'recreational_vehicle_dealer':(['trailer'],'caravans and motorhomes'),
 'tractor_dealer':(['agri'],'tractors'),'farm_equipment_and_supply':(['agri'],'farm machines'),'forklift_dealer':(['off'],'forklifts'),'golf_cart_dealer':(['quad'],'golf carts'),'motorsport_vehicle_dealer':(['moto','quad'],'motorcycles and quads'),
 'motorcycle_dealer':(['moto'],'motorcycles'),'auto_dealer':(['car'],'cars'),'used_auto_dealer':(['car'],'used cars'),'vehicle_dealer':(['car'],'vehicles')}
MK={'vehicle_parts_manufacturer','tires_manufacturer','auto_manufacturer','vehicle_manufacturer','motorcycle_manufacturer'}; IN={'industrial_equipment_manufacturer','machinery_and_tool_manufacturer','machine_shop','auto_company'}
BR=re.compile(r'\b(toyota|honda|nissan|mazda|suzuki|hyundai|kia|ford|renault|peugeot|citro[eë]n|opel|volkswagen|vw|skoda|škoda|seat|audi|bmw|mercedes|fiat|volvo|tesla|mitsubishi|subaru|porsche|lexus|jeep|mg|byd|chevrolet|yamaha|ktm|dacia|jaguar|land ?rover|vauxhall|isuzu|hino|scania|man|iveco|daf|geely|chery|haval|proton|perodua|daihatsu|tata|mahindra|ashok|hero|bajaj|tvs|italika|harley|ducati|kawasaki|piaggio|vespa|royal enfield|can-am|husqvarna|akt|benelli|gwm|jac|foton|great wall|cupra|alfa romeo|infiniti|acura|cadillac|dodge|chrysler|chevy|gmc|ram|lincoln|genesis|lucid|rivian|maserati|ferrari|lamborghini|bentley|rolls|mclaren|aston|lotus|mini|smart)\b',re.I)
PLANT=re.compile(r'plant\b|planta|werk\b|factory|assembly|f[aá]brica|usine|stabilimento|завод|manufactur|工場|工厂|工廠|공장|fabryka|tovarna|závod|fabrika|gyár|headquarters|head office|corporation|corporate',re.I)
NOMK=re.compile(r'agencia|seminuev|dealer|concesion|junk|cash for|showroom|body shop|collision|paint|repair|service cent|taller|servicio|garage|sales?\b|distribuid|wash|detail|betriebskrank|bkk|club|museum|maaco|rental|rent a|credi|finance|store|shop|lackier|werkstatt|used|custom|tuning|stop\b|tyres? (centre|center|shop)|exclusive|tattoo|towing|reposs|yonke|desmanch|transport|logistic|cargo|parking',re.I)
TR=re.compile(r'truck|cami[oóõ]|camiones|lkw|nutzfahr|commercial vehicle|poids lourd|veicoli industriali|industrial vehicle|heavy|diesel|грузов|ciężarow|nákladn|vrachtwagen|lastbil|kamyon|トラック|트럭|卡车|貨車|truk|caminh|kuorma|شاحن|tir\b',re.I); AG=re.compile(r'tractor|trakt[oö]r|трактор|agri|agr[ií]c|agro|landmasch|farm|tarım|trator|rolnicz|zemědel|harvest|農機|농기계|农机|lantbruk|landbrug|landbouw|maatalous|جرار',re.I); MO=re.compile(r'\bmotos?\b|motorcycl|motocicl|motorrad|scooter|xe máy|xe may|sepeda motor|мото|オートバイ|バイク|오토바이|機車|摩托|motosiklet|motocykl|\bbikes?\b',re.I); BU=re.compile(r'\bbus(es)?\b|autobus|omnibus|coach(es)?\b|автобус',re.I); TL=re.compile(r'trailer|remolq|remorq|rimorchi|anhänger|przyczep|naczep|reboque|прицеп|dorse|přívěs|släpvagn|aanhang',re.I); CV=re.compile(r'caravan|motorhome|camper|wohnmobil|autocaravan|camping.?car|\brv\b',re.I); EX=re.compile(r'excavat|construction machin|maquinaria|baumasch|earthmov|forklift|carretill|montacarg|stapler|экскават|спецтехник|crane|loader|heavy equipment|iş makin',re.I); EV=re.compile(r'e-?rickshaw|tuk ?tuk|three.?wheel|quad|atv',re.I)
BODY=re.compile(r'fahrzeugbau|semi.?remolq|semi.?trailer|trailers? (manufact|mfg|factory)|truck bod(y|ies)|coach ?builder|bus bod|body ?build(er|ing)|anhängerbau|nadwozia|naczepy|karoser sanayi|\bdorse\b|damper sanayi|implementos rodovi|полуприцеп|carrosserie industrielle|carrocer[ií]as? industrial|aufbauten|f[aá]brica de (remolques|carrocer)|remolques|carretas|reboques|carrocer[ií]as',re.I)
PART=re.compile(r'(auto|automotive|vehicle|truck|car).{0,12}(components?|industr|manufactur|mfg)|auto components?|otomotiv san|yedek parça san|f[aá]brica.{0,16}(autopartes|repuestos|auto ?peças|radiador|amortig|embrag|freno)|brake (lining|pad)s? (manu|ind|mfg)|gaskets? (manu|ind|mfg)|radiators? (manu|ind|mfg)|leaf spring|automotive parts manu|汽车零部件|汽車零件|汽配.{0,6}(制造|厂)|自動車部品|자동차부품|autódíly výrob',re.I)
FARM=re.compile(r'tractor|agricultural (machin|equip|implement)|agro ?(machin|implement)|landmaschinen|maquinaria agr|tarım (makin|alet)|harvester|implementos agr|macchine agricole|machines agricoles|sprayer',re.I); VEH=re.compile(r'(vehicle|bus|truck|trailer|motorcycle|motor ?bike|scooter|car|automobile|e-?rickshaw)s? (manufactur|factory|assembl)|motor (corporation|company|manufactur)|automobile (co|corp)|汽车(制造|集团|有限)|摩托车',re.I)
SOC=re.compile(r'wa\.me|whatsapp|wa\.link|wasap|g\.page|goo\.gl|google\.|maps\.|mailto|tel:|t\.me|line\.me|lin\.ee|zalo|yelp\.|bit\.ly|tiktok|youtube|twitter|//x\.com|linktr|taplink|amazon\.|ebay\.|paginas?amarillas|gelbeseiten|yellowpages|pagesjaunes|paginegialle|vk\.com|telegram|facebook\.com/(groups|profile|people|share|pages/category|watch|p/)|instagram\.com/(p|reel)/|msha\.ke|beacons\.|apple\.com|/maps',re.I)
SHARED=re.compile(r'facebook\.com|instagram\.com|wixsite|blogspot|wordpress\.com|business\.site|negocio\.site|webnode|weebly|odoo\.com|shopee|tokopedia|mercadoli|olx\.|autoscout|mobile\.de|leboncoin|sites\.|github|jimdo|webs\.com|square\.site|godaddysites|canva|trustpilot|lazada|made-in-china|alibaba|indiamart|justdial|carsales|autotrader|cars\.com|facebook|encar|otomoto|sahibinden|yola',re.I)
JUNK=re.compile(r'@|https?:|\d{7,}|^\W*$|car ?wash|lavado|autolavado|parking|driving school|insurance|seguros|junk ?car|cash for car|scrap car|we buy|compro auto|compramos|parkplatz|test drive|permanently closed|cerrado|pest control|pratiche auto|flete|mudanza',re.I); GEN=re.compile(r'^(auto parts?|car dealer|cars?|showroom|repuestos|refaccionaria|motos?|used cars?|motorcycles?|garage|shop|dealer|spare parts?|auto|trucks?)$',re.I)
nz=lambda s:re.sub(r'[\W_]','',unicodedata.normalize('NFKD',s.lower())); STOP=re.compile(r'\b(ltd|limited|llc|inc|gmbh|co|corp|sa de cv|s\.?a\.?|s\.?l\.?u?|srl|s\.?r\.?l\.?|pvt|private|ag|kg|sas|bv|b\.v\.|oy|ab|as|a/s|sp z o ?o|s\.?r\.?o\.?|d\.?o\.?o\.?|kft|plc|company|sarl|eurl|lda|ltda|pty|sdn|bhd|tbk|pt)\b\.?',re.I)
MADE=re.compile(r'manufact|mfg|f[aá]bric|factory|sanayi|industr|maschinenbau|bau\b|plant\b|usine|fabryka|gyár|výrob|завод|制造|工業|공업|assembl|üretim|imalat',re.I)
TECH=re.compile(r'gmbh|indus|system|technolog|tecnolog|manufact|manufat|mfg|metal|pl[aá]st|rubber|hules|caucho|steel|acero|powertrain|cast(ing|amp)|fundici|component|sanayi|product|spring|muelles|exhaust|seat(s|ing)|wheel|glass|polymer|alumin|clutch|brake|radiat|filter|filtro|gear|axle|bearing|forg|stamp|piston|hydraul|electronic|engineering|precision|interior|suspension|batter|cable|harness|moulding|molding|sealing|gasket|global|international|corporation|\bcorp\b|america\b|europe\b|mfr|werk|plant|planta|f[aá]brica|factory|usine|завод|制造|工業',re.I)
key=lambda n:nz(STOP.sub(' ',n)) or nz(n)
def host(w):
    h=urllib.parse.urlsplit(w if '//' in w else '//'+w).netloc.lower().split(':')[0]; h=re.sub(r'^www\d?\.','',h)
    return h
c=duckdb.connect(); c.execute("set memory_limit='2GB'"); K=sorted(set(SH)|MK|IN); KS=','.join(f"'{k}'" for k in K)
HAVE=C.defaultdict(set)
for x in J['co']:
    HAVE[x[1]].add(key(x[0])); h=host(x[5]) if x[5] else ''
    if h and not SHARED.search(h): HAVE[x[1]].add('/'+h)
TOT={k:C.Counter() for k in M}; XM=C.Counter(); SM={}
def kind(n,k,w,hosts):
    """kind, types of vehicle, what it does; or None"""
    if k in MK or k in IN:
        nm=NOMK.search(n); br=BR.search(n) and not PLANT.search(n); dealer=nm or br or hosts>6
        if k in MK and dealer and not PLANT.search(n):
            if nm and not br: return
            if br: return D,['moto'] if k=='motorcycle_manufacturer' else ['car'],['vehicles']
            if nm or not w: return
        if nm and not PLANT.search(n): return
        if BODY.search(n): return B,(['trailer'] if TL.search(n) else ['bus'] if BU.search(n) else ['truck']),['bodies and trailers']
        if FARM.search(n): return (V if MADE.search(n) else D),['agri'],['farm machines']
        if k in MK and BR.search(n) and PLANT.search(n): return V,tags(n,['moto'] if k=='motorcycle_manufacturer' else ['car']),['vehicles']
        if PART.search(n): return P,tags(n,[]),['vehicle parts']
        if k in IN:
            if k=='auto_company' and w and not br and re.search(r'parts|repuest|recamb|autopart|spare|запчаст|ersatzteil|ricambi|pièces|peças|yedek',n,re.I): return D,tags(n,['car']),['parts']
            return (V,tags(n,[]),['vehicles']) if VEH.search(n) else None
        if not w: return
        if VEH.search(n): return V,tags(n,['moto'] if k=='motorcycle_manufacturer' else ['car']),['vehicles']
        if k=='vehicle_parts_manufacturer': return P,tags(n,['car']),['vehicle parts']
        if k=='tires_manufacturer': return (P,['car','truck'],['tyres']) if re.search('tyre|tire|rubber|pneu|lastik|llant|reifen|neum',n,re.I) else None
        if TECH.search(n) and not re.search(r'\bmotors\b|\bautos\b',n,re.I): return P,tags(n,['moto'] if k=='motorcycle_manufacturer' else ['car']),['vehicle parts']
        return O,tags(n,['moto'] if k=='motorcycle_manufacturer' else ['car']),['']
    if k=='trailer_dealer' and BODY.search(n) and re.search('bau|manufact|mfg|f[aá]brica|sanayi|industr',n,re.I): return B,['trailer'],['bodies and trailers']
    if k=='auto_parts_store' and PART.search(n) and not NOMK.search(n): return P,tags(n,['car']),['vehicle parts']
    a,t=SH[k]; return D,tags(n,a),[t]
def tags(n,a):
    s=[t for r,t in((TR,'truck'),(AG,'agri'),(MO,'moto'),(BU,'bus'),(TL,'trailer'),(CV,'trailer'),(EX,'off'),(EV,'quad')) if r.search(n)]
    if s and a==['car']: return sorted(set(s)|({'car'} if re.search(r'\bcars?\b|\bautos?\b|automo',n,re.I) else set()))
    return sorted(set(a)|set(s))
hv=dict(c.execute(f"select cc,count(*) from '{SRC}/p*.parquet' where k in ({KS}) and cf>=.6 and (os is null or os='open') group by 1").fetchall())
for i2 in sorted(x for x in hv if x in I2):
    k=I2[i2]; weak=hv[i2]<6000; L=c.execute(f"select n,en,cf,w,k,la,lo from '{SRC}/p*.parquet' where cc=? and k in ({KS}) and cf>={.4 if weak else .6} and (os is null or os='open') and n is not null",[i2]).fetchall()
    Q=[]; HN=C.Counter()
    for n,en,cf,w,ct,la,lo in L:
        w=w.strip() if w and re.match(r'https?://',w.strip(),re.I) and not SOC.search(w) else ''
        if len(w)>110: w=re.sub(r'[?#].*','',w)
        if len(w)>110 or ' ' in w: w=''
        if w: HN[host(w)]+=1
        Q.append([n,en,cf,w,ct,la,lo])
    R=[]
    for n,en,cf,w,ct,la,lo in Q:
        n=re.sub(r'\s+',' ',n).strip(' "\'|*-.,')
        if en and not re.search('[A-Za-z]{3}',n): n=f'{en} ({n})'[:90]
        if len(n)<3 or len(n)>90 or JUNK.search(n) or GEN.match(n): continue
        h=host(w) if w else ''; r=kind(n,ct,w,HN[h] if h else 0)
        if not r: continue
        kd,cs,th=r
        if kd==D and not weak:      # the cars of every street corner only when they have their own website
            if ct in('auto_dealer','used_auto_dealer','vehicle_dealer') and not(w and cf>=.7 or cf>=.85): continue
            if ct in('motorcycle_dealer','auto_parts_store','motorsports_store') and not w and cf<.75: continue
        pr=(4 if kd!=D else 3 if set(cs)&{'truck','agri','trailer','off','bus'} else 2 if 'parts' in th else 1)+(1 if w else 0)+cf/2
        R.append((pr,n,kd,cs,th[0],w,h,la,lo))
    R.sort(key=lambda x:(-x[0],len(x[1]),x[1])); S=HAVE[k]; out=[]; T={}
    for pr,n,kd,cs,th,w,h,la,lo in R:
        if len(out)>=CAP: break
        a=key(n); dm='/'+h if h and not SHARED.search(h) else ''
        if not a or a in S or dm and dm in S: continue
        S.add(a); dm and S.add(dm)
        ids=sorted(CT[z] for z in cs); out.append([n,kd,ids,T.setdefault(th,len(T)) if th else -1,w or f'p{la:.4f},{lo:.4f}'])
        TOT[k][kd]+=1
        for j in ids or[len(CT)]: XM[j,kd]+=1; SM.setdefault(k,C.Counter())[j]+=1
    if out: json.dump({'t':list(T),'c':out},open(OUT+f'c/{k}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    print(k,len(out),dict(TOT[k]),flush=True)
J['x']={k:[v[i] for i in range(7)]+[SM[k][j] for j in range(len(CT)+1)] for k,v in TOT.items() if v}
J['xm']=[[XM[j,i] for i in range(7)] for j in range(len(CT)+1)]
json.dump(J,open(OUT+'industry.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('TOTAL',sum(sum(v[:7]) for v in J['x'].values()),[sum(v[i] for v in J['x'].values()) for i in range(7)],len(J['x']))
