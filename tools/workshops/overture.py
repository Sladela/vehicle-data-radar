"""More workshops, from Overture Maps (places theme, CDLA-Permissive 2.0 and Apache 2.0).
python3 overture.py <folder with the filtered parquet files> <folder with raw/cities500.zip>
Writes data/workshops/r/<country>-OV.json and puts the networks of networks_world.py on every list. No phones, no e-mails."""
import sys,os,re,json,glob,collections as C,unicodedata
import duckdb
SRC,RAW=sys.argv[1:3]; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); D=H+'/../../data/workshops/'; from networks_world import world,GR,D as HOSTS,host
SAME={'Eurorepar':'Eurorepar Car Service','Rodi':'Rodi Motor Services','Bosch Service':'Bosch Car Service','AD Talleres':'AD Garage','AD':'AD Garage','Tyreplus':'TYREPLUS','Mr Tyre':'Mr Tyre','Premio':'Premio Reifen + Autoservice','HiQ':'HiQ','Hi-Q':'HiQ','Kwik-Fit':'Kwik Fit'}
rd=lambda f:json.load(open(f,encoding='utf8')); wr=lambda f,x:json.dump(x,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
G={'__file__':H+'/build_workshops.py'}; a=sys.argv; sys.argv=['x',RAW]; exec(open(H+'/build_workshops.py',encoding='utf8').read().split('# ---- networks with an open licence')[0],G); sys.argv=a
mv=lambda S:sorted({0 if i<2 else i-1 for i in S})
one,near,M=G['one'],G['near'],G['M']; net0=G['net']; I2={v['iso2']:k for k,v in M.items() if v.get('iso2')}
SH={'tire_dealer_and_repair':('tyres',''),'tire_shop':('tyres',''),'wheel_and_rim_repair':('tyres',''),'truck_repair':('truck_repair',''),'motorcycle_repair':('motorcycle_repair',''),'auto_body_shop':('car_repair','body_repair'),'oil_change_station':('car_repair','oil_change'),'auto_glass_service':('car_repair','glass'),'windshield_installation_and_repair':('car_repair','glass'),'brake_service_and_repair':('car_repair','brakes'),'transmission_repair':('car_repair','transmission'),'engine_repair_service':('car_repair','engine'),'auto_electrical_repair':('car_repair','electrical'),'recreation_vehicle_repair':('caravan',''),'car_inspection':('','i'),'emissions_inspection':('','i'),'automotive_repair':('car_repair','')}
CAP=50000; LABEL='Overture Maps'
c=duckdb.connect(); c.execute("set memory_limit='2GB'"); K=','.join(f"'{k}'" for k in SH)
nz=lambda s:re.sub(r'[\W_]','',unicodedata.normalize('NFKD',s.lower())); BADW=re.compile(r'wa\.me|whatsapp|wa\.link|wasap|g\.page|goo\.gl|google\.|maps\.|mailto|tel:|t\.me|line\.me|lin\.ee|zalo|yelp\.|bit\.ly|//g\.co',re.I); JUNK=re.compile(r'@|https?:|\d{7,}|^\W*$|^(car wash|garage|workshop|auto repair|taller|mechanic|bengkel)$',re.I); WASH=re.compile(r'car ?wash|lavado|autolavado|lava ?jato|parking|estacionamiento|lavage|waschanlage|autowasch',re.I)
I=rd(D+'index.json'); I['r']={k:[x for x in v if not x[0].endswith('-OV')] for k,v in I['r'].items()}; I['r']={k:v for k,v in I['r'].items() if v}; I['g'].update(GR); os.makedirs(D+'r',exist_ok=True); TOT=C.Counter(); NETS=C.defaultdict(C.Counter); hv=[x for x in c.execute(f"select cc,count(*) from '{SRC}/p*.parquet' where k in ({K}) and cf>=.6 and (os is null or os='open') and cc is not null group by 1").fetchall()]; hv=dict(hv)
allc=[x[0] for x in c.execute(f"select distinct cc from '{SRC}/p*.parquet' where k in ({K}) and cc is not null").fetchall()]
only=set(sys.argv[3].split(',')) if len(sys.argv)>3 else None
# chains of one country or a few, known by the name on the sign
NMS=[[*x,re.compile(x[0],re.I)] for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'networks_names.json'),encoding='utf8'))]; LOC=set()
for i2 in sorted(allc):
    k=I2.get(i2)
    if not k or only and k not in only: continue
    base=rd(D+k+'.json') if os.path.exists(D+k+'.json') else {'p':[],'n':[],'w':[]}
    def put_net(j):   # networks on the lists that were there
        P={n:i for i,n in enumerate(j['n'])}
        for o in j['w']:
            if o[5]<0 and not o[8:9]:
                n=HOSTS.get(host(o[6])) or ''
                if n:
                    if n not in P: P[n]=len(j['n']); j['n'].append(n)
                    o[5]=P[n]
        j['n']=[SAME.get(x,x) for x in j['n']]; return j
    if base['w']: put_net(base); wr(D+k+'.json',base)
    HAVE={(nz(o[0]),base['p'][o[1]] if 0<=o[1]<len(base['p']) else '') for o in base['w']}; NW=C.Counter(nz(o[0]) for o in base['w'])
    for r in I['r'].get(k,[]):
        q=put_net(rd(D+'r/'+r[0]+'.json')); wr(D+'r/'+r[0]+'.json',q); HAVE|={(nz(o[0]),q['p'][o[1]] if 0<=o[1]<len(q['p']) else '') for o in q['w']}
    lim=.6 if hv.get(i2,0)>=800 else .4
    L=[]; 
    for n,en,cf,w,cat,b,la,lo in c.execute(f"select n,en,cf,w,k,b,la,lo from '{SRC}/p*.parquet' where cc=? and k in ({K}) and cf>={lim} and (os is null or os='open') and n is not null",[i2]).fetchall():
        n=re.sub(r'\s+',' ',n).strip(' "\'|*-.'); w=w if w and re.match(r'https?://',w) and not BADW.search(w) else ''
        if len(n)<3 or len(n)>90 or JUNK.search(n) or WASH.search(n): continue
        sh,sv=SH[cat]; t={'name':n,'shop':sh} if sh else {'name':n,'amenity':'vehicle_inspection'}
        if sv and sv!='i': t['service']=sv
        if en: t['name:en']=en
        loc=next((x[1] for x in NMS if k in x[2] and x[3].search(n)),''); nw=loc or world(n,w); nw='' if 'New Zealand' in nw and k!='NZL' else nw; loc and LOC.add((k,nw)); L.append(((1 if nw else 0)*2+(1 if w else 0)+cf,n,w,t,nw,la,lo))
    few=C.Counter(x[4] for x in L if x[4]); sure={x[4] for x in L if x[4] and HOSTS.get(host(x[2]))==x[4]}; ok=lambda x:x if x and (few[x]>=3 or x in sure or (k,x) in LOC) else ''
    L.sort(key=lambda x:-x[0]); W=[];P={};N={}
    for s,n,w,t,nw,la,lo in L:
        if len(W)>=CAP: break
        r=one({'tags':t},k)
        if not r: continue
        nm,v,y,br=r; town=near(k,la,lo); key=(nz(nm),town)
        if not key[0] or key in HAVE: continue
        HAVE.add(key); nt=ok(nw) or net0(nm,k) or br; nt=SAME.get(nt,nt)
        if nt: NETS[k][nt]+=1
        W.append([nm,P.setdefault(town,len(P)),0,mv(v),sorted(y),N.setdefault(nt,len(N)) if nt else -1,w,f'p{la:.5f},{lo:.5f}'])
    for o in base['w']:
        if o[5]>=0: NETS[k][base['n'][o[5]]]+=1
    if W:
        VM=I['v']; W2=W
        wr(D+f'r/{k}-OV.json',{'p':list(P),'n':list(N),'w':W2}); I['r'].setdefault(k,[]).append([k+'-OV',LABEL,'CDLA-Permissive 2.0 and Apache 2.0','https://overturemaps.org/','December 2026'])
    if not os.path.exists(D+k+'.json'): wr(D+k+'.json',base)
    A=base['w']+[o for r in I['r'].get(k,[]) for o in rd(D+'r/'+r[0]+'.json')['w']]
    if A: I['c'][k]=[len(A),[sum(i in o[3] for o in A) for i in range(len(I['v']))],[sum(i in o[4] for o in A) for i in range(len(I['t']))]]
    TOT[k]=len(W); print(k,len(base['w']),'+',len(W),flush=True)
import networks as NN
ISNET={x[1] for x in NMS}|set(HOSTS.values())|{x[0] for x in __import__('networks_world').X}|set(I['g'])|{x[0] for x in NN.N}
NETS=C.defaultdict(C.Counter)
for k in I['c']:
    for f in [k]+['r/'+r[0] for r in I['r'].get(k,[])]:
        q=rd(D+f+'.json')
        for o in q['w']:
            if o[5]>=0: NETS[k][q['n'][o[5]]]+=1
            for x in o[8] if len(o)>8 and o[8] else []: NETS[k][x]+=1
I['nw']={k:[[n,v] for n,v in NETS[k].most_common() if n in ISNET and (v>1 or (k,n) in LOC)] for k in NETS}; I['nw']={k:v for k,v in I['nw'].items() if v}
import networks_official as NO; NO.apply(I)
I['cn']=sorted(I['cn']+[r for r in(['TWN','Taiwan','Asia','Eastern Asia'],['XKX','Kosovo','Europe','Southern Europe']) if r[0] not in {x[0] for x in I['cn']}],key=lambda x:x[1].replace('Å','A'))
wr(D+'index.json',I); print(len(I['nw']),'countries with networks',sum(len(v) for v in I['nw'].values()),len({n for v in I['nw'].values() for n,_ in v})); print(sum(TOT.values()),sum(v[0] for v in I['c'].values()),len(I['c'])); json.dump({k:v.most_common(400) for k,v in NETS.items()},open(SRC+'/nets_found.json','w'),ensure_ascii=False)
