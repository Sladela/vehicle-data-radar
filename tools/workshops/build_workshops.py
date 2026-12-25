"""data/workshops/<country>.json from OpenStreetMap: name, town, vehicles, type of workshop, network, website."""
import json,re,sys,os,zipfile,math,collections as C
RAW=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../../data/workshops/'; os.makedirs(OUT,exist_ok=True); M=json.load(open(RAW+'/raw/m49.json'))
VEH=['Cars and vans','Vans','Trucks','Buses and coaches','Trailers','Caravans and motorhomes','Agricultural vehicles','Construction machines and forklifts','Motorcycles and mopeds','Bicycles']
TYP=['General repair','Official dealer','Tyres and wheels','Body and paint','Glass','Electrical and diagnostics','Brakes, exhaust and suspension','Engine and gearbox','Air conditioning','Oil and quick service','Vehicle inspection','Gas, electric and hybrid','Bicycle repair']
r=lambda p:re.compile(p,re.I); W=r'(?<![a-zà-ž])'
NV=[(2,r(W+r'(lkw|nutzfahrzeug|nfz|trucks?|poids.?lourds?|camion|vehicul\w* industrial|veicoli industriali|vrachtwagen|vrachtauto|tir\b|ci[eę]żar|грузов|nákladn|lastbil|kamion)')),(3,r(W+r'(omnibus|autobus|autocar(?:es)?\b|busreparatur|busservice|автобус)')),(4,r(W+r'(anh[äa]nger|trailer|remolque|rimorchi|remorque|aanhang|przyczep|прицеп)')),(5,r(W+r'(wohnmobil|wohnwagen|caravan|camper|reisemobil|autocaravan|camping-?car)')),(6,r(W+r'(landtechnik|landmasch|agrar|agr[ií]col|tractor|trattor|traktor|tracteur|landbouw|rolnicz|сельхоз|трактор|motoculture|john deere|new holland|claas|fendt|raiffeisen)')),(7,r(W+r'(baumasch|stapler|carretilla|excavador|carrelli|chariot|earthmov|obras p|maquinaria|машин строит)')),(8,r(W+r'(motorrad|zweirad|motorbike|motorcycle|motocicl|motociclet|motos?\b|scooter|roller|vespa|ciclomotor|harley|yamaha|ducati|мото)')),(9,r(W+r'(fahrrad|bicicl|bike|bicycle|v[ée]lo|cycles?\b|cicli|fiets|rower|велосип|sykkel|cykel)'))]
NT=[(2,r(W+r'(reifen|neum[aá]tic|pneu|gomm|tyre|tire|banden|opon|шин|gume|dekk|däck|pneus?ervis|premio|vergölst|euromaster|first stop|kwik.?fit|point.?s\b|vulco|confortauto|rodi)')),(3,r(W+r'(karosserie|lackier|unfall|carrocer|chapa|pintura|carrozz|carross|body ?(shop|work)|schade|blachar|lakier|кузов|покрас|limarija|smash|beulen|dent)')),(4,r(W+r'(autoglas|glas\b|carglass|glassdrive|vetri|cristal|lunas|pare.?brise|windscreen|szyb|стекл|junited|wintec|belron)')),(5,r(W+r'(elektr|elettr|electric|[ée]lectr|diagnos|bosch|автоэлектр)')),(6,r(W+r'(brems|freno|frein|brake|auspuff|escape|marmitt|echappement|exhaust|amortiguad|suspensi|speedy|midas)')),(7,r(W+r'(motoren|getriebe|cambio automatic|cajas? de cambio|gearbox|transmission|turbo|inyecci|inject|diesel|dieselservice|rettific|rectific|motorinstand)')),(8,r(W+r'(klima|aire acond|clima\b|climatis|air.?con)')),(9,r(W+r'(ölwechsel|oil change|lubric|cambio de aceite|vidange|a\.?t\.?u\b|pitstop|pit-stop|norauto|feu vert|quick)')),(10,r(W+r'(t[üu]v|dekra|gt[üu]|küs|itv\b|contr[ôo]le technique|revisioni|apk|inspecci[óo]n t|техосмотр|technical inspection|mot (test|centre)|stk\b)')),(11,r(W+r'(autogas|gnc|glp|gpl|lpg|metano|elektroauto|hybrid|tesla)'))]
SV={'tyres':2,'tyre':2,'wheels':2,'tyres_repair':2,'alignment':2,'wheel_repair':2,'body_repair':3,'painting':3,'body':3,'paint':3,'bodywork':3,'glass':4,'glass_repair':4,'windscreen':4,'electrical':5,'electronics':5,'diagnostics':5,'batteries':5,'brakes':6,'muffler':6,'suspension':6,'exhaust':6,'motor':7,'engine':7,'transmission':7,'transmission_repair':7,'air_conditioning':8,'oil_change':9,'oil':9,'inspection':10,'revision':10,'lpg':11,'cng':11,'electric':11,'repair':0,'repairs':0,'car_repair':0,'truck_repair':0,'service':0}
TRB=r(r'^(man|scania|daf|iveco|volvo trucks|renault trucks|mercedes-benz trucks|isuzu trucks|ford trucks|setra|neoplan|schmitz cargobull|krone|thermo king|knorr|wabco|bpw)\b'); MOB=r(r'^(honda|yamaha|kawasaki|ktm|ducati|piaggio|vespa|harley|triumph|aprilia|bmw motorrad|husqvarna|kymco|sym|peugeot moto|suzuki moto|royal enfield|moto guzzi)'); AGB=r(r'^(john deere|claas|fendt|new holland|case ih|massey|deutz|kubota|same|valtra|landini|steyr|stihl|husqvarna constr)')
CARB=r(r'^(volkswagen|vw\b|ford|mercedes|opel|vauxhall|toyota|bmw|renault|audi|škoda|skoda|mazda|peugeot|hyundai|suzuki|honda|citro|mitsubishi|fiat|subaru|seat|cupra|volvo|nissan|kia|dacia|porsche|mini|jeep|alfa|lancia|lexus|land rover|jaguar|tesla|smart|ds\b|mg\b|byd|lada|chevrolet|dfsk|isuzu|ssangyong|kgm|polestar|abarth)')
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
def one(e,k):
    t=e['tags']; nm=(t.get('name') or t.get('operator') or t.get('brand') or '').strip(); sh=t.get('shop','')
    if not nm or len(nm)<2 or 'disused:shop' in t or t.get('access')=='private': return None
    if sh=='craft' or t.get('amenity')=='fuel' and 'repair' not in str(t.get('service','')): return None
    S={x.strip().lower() for x in re.split(r'[;,]',t.get('service',''))}|{a.split(':')[-1] for a,v in t.items() if a.startswith('service:vehicle:') and OK(v)}|{a.split(':')[-1] for a,v in t.items() if a.startswith('service:tyres') and OK(v)}
    v=set(); y={SV[x] for x in S if x in SV}; br=(t.get('brand') or '').split(';')[0].strip(); nb=nm+' '+br
    if sh=='bicycle': return nm,{9},{12},br
    for i,p in NV:
        if p.search(nm): v.add(i)
    if k in('GBR','IRL','MLT') and re.search('autocar',nm,re.I): v.discard(3)
    if 6 in v and not re.search('baumasch|stapler|carretilla|excavador',nm,re.I): v.discard(7)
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
    if sh in('car','truck','motorcycle') and (S&{'dealer','new_car_sales'} or CARB.search(br) or TRB.search(br) or MOB.search(br)) or sh=='car_repair' and (CARB.search(br) or TRB.search(br)): y.add(1)
    if 9 in v and not v-{9}: y={12}
    if not y or (sh in('car_repair','truck_repair','motorcycle_repair') and not y-{1}) or y=={1}: y.add(0)
    if not v: v={0}
    return nm,v,y,br
TOT={}; VEH=[x for x in VEH if x!='Vans']; mv=lambda S:{0 if i<2 else i-1 for i in S}
for k in sorted(M):
    f=f'{RAW}/ws2/{k}.json'
    if not os.path.exists(f): continue
    P={};N={};O=[];seen=set()
    for e in json.load(open(f)):
        x=one(e,k)
        if not x: continue
        nm,v,y,br=x; v=mv(v); t=e['tags']; c=e.get('center') or e; a,b=c.get('lat'),c.get('lon'); town=(t.get('addr:city') or '').strip(); nr=0
        if not town and a is not None: town=near(k,a,b); nr=1 if town else 0
        q=(nm.lower(),round(a or 0,3),round(b or 0,3))
        if q in seen: continue
        seen.add(q); w=(t.get('website') or t.get('contact:website') or '').split(';')[0].strip(); w=w if w.startswith('http') else 'https://'+w if '.' in w and ' ' not in w else ''; w='' if len(w)>140 or re.search(r'facebook|instagram',w) else w
        br='' if br.lower() in('all','taller','multimarca','itv','yes','no','various','autoservis') else br
        O.append([nm[:80],P.setdefault(town,len(P)),nr,sorted(v),sorted(y),N.setdefault(br,len(N)) if br else -1,w,e['type'][0]+str(e['id'])])
    O.sort(key=lambda o:(o[0].lower())); json.dump(dict(p=list(P),n=list(N),w=O),open(OUT+k+'.json','w'),ensure_ascii=False,separators=(',',':'))
    if not O: os.remove(OUT+k+'.json'); continue
    TOT[k]=[len(O),[sum(i in o[3] for o in O) for i in range(len(VEH))],[sum(i in o[4] for o in O) for i in range(len(TYP))]]
    print(k,len(O),'town',sum(bool(o[1] or 1) and list(P)[o[1]]!='' for o in O),'web',sum(bool(o[6]) for o in O),os.path.getsize(OUT+k+'.json')//1024,'KB',dict(zip(VEH,TOT[k][1])),dict(zip(TYP,TOT[k][2])))
import datetime
CN=[[k,m['n'],m['reg'] or 'Other'] for k,m in sorted(M.items(),key=lambda z:z[1]['n'].replace('Å','A'))]
json.dump(dict(cn=CN,u=str(datetime.date.today()),v=VEH,t=TYP,c=TOT),open(OUT+'index.json','w'),ensure_ascii=False,separators=(',',':'))
print(sum(x[0] for x in TOT.values()),'in',len(TOT))
