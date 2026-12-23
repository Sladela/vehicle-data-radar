import pickle,re,json,os,collections,sys
from brands import B
N,P,CG=pickle.load(open('auto.pkl','rb')); OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
J=lambda n,o:json.dump(o,open(f'{OUT}/{n}.json','w'),separators=(',',':'),ensure_ascii=False)
GR={'2510':'Cab, body and frame','2520':'Gearbox, clutch and driveline','2530':'Brakes, steering, axles and wheels','2540':'Cab equipment and accessories','2590':'Other vehicle parts','2610':'Tyres and tubes','2805':'Petrol engine parts','2815':'Diesel engine parts','2910':'Fuel system','2920':'Engine electrics','2930':'Cooling','2940':'Air and oil filters','2950':'Turbochargers','2990':'Other engine parts','3030':'Belts','3110':'Bearings','6140':'Batteries','6220':'Lights'}
GK=list(GR); norm=lambda s:re.sub(r'[^A-Z0-9]','',s.upper())
LOW=lambda s:' '.join(w if re.search(r'\d',w) or len(w)<=2 and w not in('OF','IN','TO','AT','BY') else w.capitalize() for w in s.split())
def firm(c):
    n=CG.get(c,('','','',''))[0]
    if not n: return None
    for i,(b,rx,_,_) in enumerate(B):
        if rx.search(n): return b
    n=re.sub(r'\s+(PROMULGATED|AMSTA|MANAGED ORIGINAL|DIRECTOR GENERAL).*','',n)
    n=re.sub(r'\s+(DBA|DIV|DIVISION|SUB|AFFIL|FACILITY|PLANT)\b.*','',n); n=re.sub(r'[,.]?\s+(INC|LLC|L\.?L\.?C|LTD|LIMITED|CORP|CORPORATION|CO|COMPANY|GMBH|AG|S\.?A|S\.?P\.?A|PTY LTD|L\.?P|AB|AS|BV|B\.V|KG|GMBH & CO\.? KG|THE)\.?,?$','',n); n=re.sub(r'[,.]?\s+(INC|LLC|LTD|CORP|CO|GMBH|PTY)\.?,?$','',n); return LOW(n)
GOV=re.compile(r'ARMY|NAVY|NAVAL|NAVAIR|AIR FORCE|MILITARY|COMBAT|COMMAND|FEDERAL (COMMERCIAL|SPEC|STANDARD)|DEFENSE LOG|DEFENCE|MINISTRY|DEPARTMENT|GOVERNMENT|BUNDESWEHR|BUNDESAMT|COMMERCIAL ITEM DESC|SAE INT|SOCIETY OF|ORDNANCE|DLA |NATO|WEHRTECH')
F={}; 
for c in CG: F[c]=(firm(c),1 if GOV.search(CG[c][0]) and not any(rx.search(CG[c][0]) for _,rx,_,_ in B) else 0)
# ---- sizes and features
SK=re.compile(r'END ITEM|SPECIAL FEATURES|PART NAME|DOCUMENT|TOLERANCE|FINISH|SPEC/STD|CRITICALITY|CONTROL ACTIVITY|FSC APPL|NONDEFIN|SUPPLY|STANDARD|FURNISHED|SOURCE|SECURITY|PRECIOUS|FEATURES PROVIDED|SURFACE|CORNER RADIUS|FABRICATION|GENERAL CHARACT|RELATIONSHIP|COMPONENT|LUBRIC')
def feat(v):
    v=re.sub(r'\s+',' ',v.lower()); m=re.match(r'(.*?)\b(inches|millimeters|centimeters|feet) (nominal |minimum |maximum )?([\d.]+)(.*)$',v)
    if m: v=f"{m[1]}{m[4]} {dict(inches='in',millimeters='mm',centimeters='cm',feet='ft')[m[2]]}{' '+m[3].strip() if m[3] and 'nom' not in m[3] else ''}{m[5]}"
    v=re.sub(r'([\d.]+) (in|mm|cm|ft) minimum and \w+ maximum ([\d.]+)',r'\1 to \3 \2',v)
    v=re.sub(r'^([\d.]+)( to ([\d.]+))? in\b',lambda m:(lambda a,b:f"{a:.4g}{f' to {b:.4g}' if b else ''} mm ({m[0]})")(float(m[1])*25.4,float(m[3])*25.4 if m[3] else None) if re.fullmatch(r'\d*\.?\d+',m[1]) and (not m[3] or re.fullmatch(r'\d*\.?\d+',m[3])) else m[0],v)
    return re.sub(r' (inner|outer|ball) ',r' \1 ',v).strip()
MIL=re.compile(r'TRACK SHOE|ARMOR|BALLISTIC|\bGUN|TURRET|COMBAT|MINE\b|WEAPON|RIFLE|AMMUNITION|GRENADE|PERISCOPE')
CH=collections.defaultdict(list); PRI=re.compile(r'DIAMETER|WIDTH|LENGTH|HEIGHT|VOLT|THREAD|THICK|SIZE|TEETH|MATERIAL|TYPE|COLOR')
with open('raw/out/char.txt',encoding='latin1') as h:
    next(h)
    for l in h:
        f=l.rstrip('\r\n').split('|')
        if len(f)<4 or SK.search(f[2]): continue
        v=f[3].strip()
        if 0<len(v)<70: CH[f[0]].append((f[2].capitalize(),feat(v)))
# ---- items
def name(n):
    if not n or n=='UNKNOWN': return 'Name not given'
    n=re.sub(r'CLEANE$','CLEANER',re.sub(r'PRESSUR$','PRESSURE',re.sub(r'ASSEMBL$','ASSEMBLY',re.sub(r'VEHICULA?$','VEHICULAR',n)))).replace(',',', '); return re.sub(r'\s+',' ',n).capitalize()
FI={}; FL=[]
def fi(x):
    if x not in FI: FI[x]=len(FL); FL.append(x)
    return FI[x]
LITE=os.environ.get('LITE'); IT=[]; IX=[]; stat=collections.Counter(); BR=collections.defaultdict(list)
order=sorted((k for k in P if not MIL.search(N[k][2] or '')),key=lambda k:(N[k][0],N[k][2],k))
for k in order:
    seen={}; 
    for pn,c,cs,a,b in P[k]:
        f=F.get(c)
        if not f or not f[0]: continue
        q=0 if b=='2' and a in'12358' else 2 if b=='9' else 1   # 0 same part, 1 check first, 2 old number
        key=(norm(pn),f[0])
        if not key[0]: continue
        if key not in seen or q<seen[key][2]: seen[key]=[pn.strip(),f,q]
    if not seen: continue
    if LITE and (N[k][0] in('3110','2540','2590','2510','2805','2815','2990','2520','6140') or len({f[0] for _,f,q in seen.values() if q==0})<2): continue
    if LITE: seen={a:b for a,b in seen.items() if b[2]==0}
    R=sorted(([p,fi(f),q] for p,f,q in seen.values()),key=lambda r:(r[2],FL[r[1]][1],FL[r[1]][0]))
    ex={r[1] for r in R if r[2]==0}; ch=[] if LITE else sorted(CH.get(k,[]),key=lambda x:0 if PRI.search(x[0].upper()) else 1)[:8]
    i=len(IT); IT.append([k,GK.index(N[k][0]),name(N[k][2]),R,ch]); stat['refs']+=len(R); stat['same']+=len(ex)>=2; stat['multi']+=len({r[1] for r in R})>=2
    for z in {norm(r[0]) for r in R}: IX.append((z,i))
    for r in R:
        if r[2]<2: BR[FL[r[1]][0]].append((r[0],i,len(ex)))
LITE=os.environ.get('LITE'); S=int(os.environ.get('S',800)); XN=int(os.environ.get('X',12000)); MP=int(os.environ.get('M',1)); MB={}
for a in range(0,len(IT),S): J(f'i{a//S}',IT[a:a+S])
# ---- index by first characters, about the same size each
IX=sorted(set(IX)); files=[]; a=0
while a<len(IX):
    b=min(a+XN,len(IX))
    while b<len(IX) and IX[b][0]==IX[b-1][0]: b+=1
    g=collections.OrderedDict()
    for z,i in IX[a:b]: g.setdefault(z,[]).append(i)
    files.append(IX[a][0]); J(f'x{len(files)-1}',g); a=b
# ---- known makers
mk=[]
for n,(b,rx,what,site) in enumerate(B):
    L=BR.get(b,[]); u={}
    for p,i,e in L: u.setdefault((norm(p)),(p,i,e))
    L=sorted(u.values(),key=lambda x:(-min(x[2],2),x[0]))
    if L: MB.setdefault(n//MP,{})[n]=([[p,i,IT[i][2],IT[i][1],e] for p,i,e in L[:4000]])
    if MP==1 and L: J(f'm{n}',MB[n][n])
    mk.append([b,what,site,len(L),sum(e>1 for _,_,e in L)])
if MP>1:
    for a,o in MB.items(): J(f'mp{a}',o)
J('meta',dict(mpack=MP,groups=[GR[g] for g in GK],firms=[[a,b] for a,b in FL],size=S,index=files,makers=mk,items=len(IT),refs=stat['refs'],same=stat['same'],multi=stat['multi'],date='November 2026',count=[sum(1 for x in IT if x[1]==g) for g in range(len(GK))]))
print(dict(stat),len(IT),'firms',len(FL),'files',len(os.listdir(OUT)),sum(os.path.getsize(f'{OUT}/{f}') for f in os.listdir(OUT))/1e6)
print(sorted([(m[3],m[4],m[0]) for m in mk],reverse=True)[:40]); print([m[0] for m in mk if m[3]<5])
