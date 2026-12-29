"""Netherlands: companies recognised by the RDW for vehicle inspection (APK), tachographs, gas systems and taxi computers, and the truck workshops of the network TruckXL.
python3 registers_nl.py <folder with bed.csv, erk.csv, nets.json>   Run after registers_pl_gb.py"""
from reg_lib import *
import collections
RAW=sys.argv[1]
SM={'aan','den','de','der','van','het','ter','ten','bij','op','en','in','te','aan','onder','over',"'t",'d','la'}
ACR=set('BMW BP APK VW DAF MAN RDW ATS ABC ANWB KIA MG SEAT TIP CV BV VOF USA EU NL ACC AVIA SMT VDL PSA GTI LPG CNG'.split())
def cw(w,first):
    x=re.sub(r"[^A-Za-zÀ-ÿ]",'',w)
    if not x or w!=w.upper() or re.search(r'\d',w) or '.' in w[:-1] or x in ACR or len(x)==1: return w
    if w.lower() in SM and not first: return w.lower()
    if len(x)<=3 and not re.search('[AEIOUY]',x): return w
    w=w.lower(); m=re.match(r"([^a-zà-ÿ]*(?:'[a-z]-)?)(.*)",w); w=m[1]+m[2][:1].upper()+m[2][1:]; w=re.sub(r"([\-&/(])([a-z])",lambda m:m[1]+m[2].upper(),w); return re.sub(r'^IJ|^Ij','IJ',w)
cap=lambda s:re.sub(r"(^|\W)'S-",r"\1's-",' '.join(cw(w,i==0) for i,w in enumerate(re.sub(r'\s+',' ',s).split())))
LEG=re.compile(r"(?i)[\s,]*(\bb\.? ?v\.?(?=\W|$)|\bv\.? ?o\.? ?f\.?(?=\W|$)|\bc\.v\.|\bn\.v\.)")
TR=re.compile(r"(?i)auto|garage|car|truck|trailer|band|tyre|service|servic|motor|techni|bedrij|groep|group|mechan|camper|caravan|center|centr|onderhoud|verhuur|transport|occasion|classic|apk|keur|schade|diesel|van |& ?z|zn|zonen|gebr|import|trading|handel|bv|automo|bus|taxi|tract|land|repar|carros|elektr|euro|profile|kwik|volvo|scania|daf|ford|opel|renault|toyota|b\.?m\.?w|mercedes")
def nm(a,b,s):
    n=(b or a).strip(); n=LEG.sub(' ',n); n=re.sub(r'\s+',' ',n).strip(' ,.-&'); m=n.count('(')-n.count(')'); n+=')'*m if m>0 else ''
    if len(nz(n))<2: n=re.sub(r'\s+',' ',LEG.sub(' ',a)).strip(' ,.-')
    if re.match(r"^([A-Z][a-z]?\.? ?){1,4}(van |de |der |den |v\.? ?d\.? |ter |ten )*[A-Za-zÀ-ÿ'\-]{3,}( [A-Za-zÀ-ÿ'\-]{3,})?$",n) and '.' in n and not TR.search(n): return 'Inspection station, '+s
    return cap(n)[:80]
K=[('bosch car','Bosch Car Service',[0]),('vakgarage','Vakgarage',[0]),('kwikfit','Kwik Fit',[2]),('kwik fit','Kwik Fit',[2]),('kwik-fit','Kwik Fit',[2]),('euromaster','Euromaster',[2]),('profile','Profile',[2]),('autofirst','AutoFirst',[0]),('auto first','AutoFirst',[0]),('carprof','CarProf',[0]),('car prof','CarProf',[0]),('james','James Autoservice',[0]),('autocrew','AutoCrew',[0]),('auto crew','AutoCrew',[0]),('eurorepar','Eurorepar Car Service',[0]),('halfords','Halfords',[0]),('van mossel','Van Mossel',[1]),('wensink','Wensink',[1]),('truckland','Truckland',[1]),('nijwa','Nijwa',[1]),('scania','Scania',[1]),('volvo truck','Volvo Trucks',[1]),('broekhuis','Broekhuis',[1]),('louwman','Louwman',[1]),('stern','Stern',[1]),('autotaalglas','Autotaalglas',[4]),('carglass','Carglass',[4]),('tip trailer','TIP',[0]),('100% apk','100% APK',[]),('first stop','First Stop',[2]),('motrio','Motrio',[0]),('team relax','Team Relax',[2]),('tesla','Tesla',[1])]
C={r['volgnummer']:r for r in csv.DictReader(open(RAW+'/bed.csv',encoding='utf8'))}; E=collections.defaultdict(set)
for r in csv.DictReader(open(RAW+'/erk.csv',encoding='utf8')): E[r['volgnummer']].add(r['erkenning'])
B,dup=have('NLD'); R=[]
for k,e in E.items():
    l,z,g,t,q,x=('APK Lichte voertuigen' in e,'APK Zware voertuigen' in e,'APK Landbouw' in e,'Tachografen' in e,'Gasinstallaties' in e,'Boordcomputer Taxi' in e)
    if k not in C or not(l or z or g or t or q or x): continue
    r=C[k]; s=cap(r['straat'])+' '+(r['huisnummer']+' '+(r['huisnummer_toevoeging'] or '')).strip(); n=nm(r['naam_bedrijf'],r['gevelnaam'],s); w=n.lower(); h=next((y for y in K if re.search(r'\b'+re.escape(y[0])+r'\b',w)),None)
    v=([0] if l or q or x else [])+([1] if z or t else [])+([2,3] if z else [])+([5] if g else [])
    R.append((n,cap(r['plaats']),s+', '+r['postcode_numeriek']+' '+r['postcode_alfanumeriek'],v,sorted(set(([10] if l or z or g else [])+([5] if t or x else [])+([11] if q else [])+(h[2] if h else []))),h[1] if h else ''))
o1,r1=save('NLD','NLD-RD',R,'Companies recognised by the RDW (inspection, tachographs, gas)','Open data of the RDW, public domain','https://opendata.rdw.nl/Erkende-bedrijven/Open-Data-RDW-Erkende-Bedrijven/5k74-3jha','December 2026',B,dup)
BE={'Grobbendonk','Weelde','Houthalen','Melsele','Loppem','Peer','Saint-Mard','Kehlen','Putte'}   # Belgium and Luxembourg
R=[(cap(re.sub(r'\s*\(SP\)','',n)),cap(t),a,[1,3],[0],'TruckXL') for n,a,t in json.load(open(RAW+'/nets.json'))['TruckXL'] if t not in BE]
o2,r2=save('NLD','NLD-NE',R,'Page of the network TruckXL','Workshop finder of the network','https://truckxl.eu/vestigingen/','December 2026',B,dup)
base('NLD',B); json.dump(B,open(D+'NLD.json','w'),ensure_ascii=False,separators=(',',':')); total('NLD',[o1,o2])
I['r']['NLD']=[r1,r2]; json.dump(I,open(D+'index.json','w'),ensure_ascii=False,separators=(',',':'))
