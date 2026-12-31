"""data/countries/countries.json: one sheet for each country: people, economy, trade in vehicles and parts, import duties, trade agreements, vehicle approval and barriers.
Sources: World Bank (CC BY 4.0), CEPII BACI (Etalab 2.0), WTO World Tariff Profiles and RTA database, UN Treaty Collection, European Commission Access2Markets (CC BY 4.0), Wikidata (CC0).
Use: build_countries.py <folder with the downloads> (see fetch notes in README of this folder)."""
import sys,os,re,json,glob,html,collections,openpyxl
RAW=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); D=HERE+'/../../data/'; J=lambda f:json.load(open(f,encoding='utf8'))
IND=J(D+'industry/industry.json'); WS=J(D+'workshops/index.json'); NAME={c[0]:c[1] for c in IND['cn']}; REG={c[0]:(c[2],c[3]) for c in IND['cn']}
norm=lambda s:re.sub(r'[^a-z]+',' ',html.unescape(s).lower().replace('ü','u').replace('ô','o').replace('ã','a').replace('é','e').replace('í','i').replace('ç','c')).strip()
AL={norm(n):k for k,n in NAME.items()}
for a,b in {'south korea':'KOR','korea republic of':'KOR','vietnam':'VNM','turkey':'TUR','turkiye':'TUR','hong kong':'HKG','hong kong china':'HKG','macao china':'MAC','chinese taipei':'TWN','taiwan':'TWN','separate customs territory of taiwan penghu kinmen and matsu':'TWN','united states':'USA','russia':'RUS','czech republic':'CZE','united kingdom':'GBR','bolivia':'BOL','bolivia plurinational state of':'BOL','venezuela':'VEN','venezuela bolivarian republic of':'VEN','iran':'IRN','moldova republic of':'MDA','moldova':'MDA','tanzania':'TZA','kingdom of the netherlands':'NLD','netherlands':'NLD','cape verde':'CPV','ivory coast':'CIV','swaziland':'SWZ','saudi arabia kingdom of':'SAU','bahrain kingdom of':'BHR','kuwait the state of':'KWT','lao pdr':'LAO','brunei':'BRN','syria':'SYR','palestine':'PSE','west bank and gaza strip':'PSE','congo democratic republic of the':'COD','democratic republic of congo':'COD','gambia the':'GMB','the gambia':'GMB','faeroe islands':'FRO','kosovo':'XKX','north macedonia republic of':'MKD','former yugoslav republic of macedonia':'MKD','korea democratic people s republic of':'PRK','micronesia federated states of':'FSM','bahamas the':'BHS','dominican rep':'DOM','kyrgyz republic':'KGZ','slovak republic':'SVK','lebanese republic':'LBN','falkland islands islas malvinas':'FLK'}.items(): AL[a]=b
EU='AUT BEL BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LVA LTU LUX MLT NLD POL PRT ROU SVK SVN ESP SWE'.split(); miss=collections.Counter()
GR={'AFTA':'BRN KHM IDN LAO MYS MMR PHL SGP THA VNM','MERCOSUR':'ARG BRA PRY URY','EAEU':'ARM BLR KAZ KGZ RUS','SACU':'BWA LSO NAM ZAF SWZ','GCC':'BHR KWT OMN QAT SAU ARE','Andean Community':'BOL COL ECU PER'}
def iso(n):
    k=AL.get(norm(n)) or AL.get(norm(re.sub(r'\(.*?\)','',n)))
    if not k: miss[n]+=1
    return k
wb,wd=J(RAW+'/wb.json'),J(RAW+'/wd.json'); C={}
num=lambda v:None if v in(None,'','-') or str(v).strip() in('-','') else (lambda q:float(q[0]) if q else None)(re.findall(r'-?[\d.]+',str(v)))
# people and economy
for k in NAME:
    c={}; w=wd.get(k,{})
    for f in('pop','gdp','gpc','gr','urb','man','lpi','inf'):
        x=wb[f].get(k)
        if x and int(x[1])>=2015: c[f]=[float('%.4g'%x[0]) if f!='pop' else round(x[0]),int(x[1])]
    if w.get('cap'): c['cap']=sorted(set(w['cap']))[:3]
    if w.get('cur'): c['cur']=[x for i,x in enumerate(w['cur']) if x not in w['cur'][:i]][:2]
    if w.get('lang'): c['lang']=sorted(set(w['lang']))[:4]
    if 'side' in w: c['side']=w['side'] or 'left'
    C[k]=c
# trade in vehicles and parts, thousand US$
B=J(RAW+'/baci.json'); cc={k:v[0] for k,v in B['cc'].items()}; cc['490']='TWN'; G=['cars','trucks','buses','trailers','farm','moto','parts','engine','tyres']; YR=[2022,2023,2024]; T=collections.defaultdict(lambda:collections.defaultdict(float)); P=collections.defaultdict(lambda:collections.Counter())
for f,i,z,y,v in B['E']: T[f,cc.get(i,i)][z,y]+=v
for f,i,j,z,v in B['B']:
    a,b=cc.get(i,i),cc.get(j,j); P[f,a,'all'][b]+=v
    if z in('parts','engine','tyres'): P[f,a,'parts'][b]+=v
rank={}
for f in 'xm':
    for grp,S in(('all',G),('parts',['parts','engine','tyres'])):
        o=sorted(NAME,key=lambda k:-sum(T[f,k][z,2024] for z in S)); rank[f,grp]={k:i+1 for i,k in enumerate(o)}
for k in NAME:
    t={}
    for f in 'xm':
        if any(T[f,k].values()):
            t[f]={'g':[[round(T[f,k][z,y]/1000,1 if T[f,k][z,y]<1e5 else 0) for y in YR] for z in G],'r':[rank[f,'all'][k],rank[f,'parts'][k]],'p':[[[b,round(v/1000,1)] for b,v in P[f,k,q].most_common(6) if b in NAME] for q in('all','parts')]}
    if t: C[k]['t']=t
# duties: WTO profiles
TG={'Transport equipment':'veh','Rubber, leather and footwear':'rub','Rubber, leather and footwear and travel goods':'rub','Electrical machinery and electronic equipment':'ele','Mechanical, office and computing machinery':'mec'}
for f in glob.glob(RAW+'/tp/*.xlsx'):
    code=f[-8:-5]; ws=openpyxl.load_workbook(f,data_only=True)['English']; d={}; R=[[x for x in r] for r in ws.iter_rows(values_only=True)]
    if code=='CHT': code='TWN'
    for r in R:
        l=str(r[0] or '').strip()
        for t,g in TG.items():
            if l.startswith(t[:26]) and (r[2] is not None or r[6] is not None): d[g]=[num(r[6]),num(r[8]),num(r[7]),num(r[2]),num(r[4])]   # applied average, applied maximum, duty-free %, limit average, limit maximum
        if l=='Simple average' and r[2]: d['all']=num(r[3]); d['y']=int(r[2])
        if 'WTO member since' in str(r[6]): d['wto']=int(num(r[10])) if num(r[10]) else 0
    for k in (EU if code in('EUN','EEC','E27','EU_') or 'EU' in code and code not in NAME else [code]):
        if k in C: C[k]['d']=d
        else: miss['duty '+code]+=1
# trade agreements in force
ws=openpyxl.load_workbook(RAW+'/rta.xlsx').active; R=list(ws.iter_rows(values_only=True)); h=list(R[0]); A=[]; seen=set()
for r in R[1:]:
    x=dict(zip(h,r))
    if x['Status']!='In Force' or x['RTA ID'] in seen or re.search('Enlargement|Accession',x['RTA Name']): continue
    seen.add(x['RTA ID']); S={iso(s.strip()) for s in re.split(r';',x['Current signatories'] or '') if s.strip() and 'European Union' not in s and 'European Free Trade' not in s}
    if 'European Union' in (x['Current signatories'] or '') or re.match(r'EU\b|EC\b',x['RTA Name']): S|=set(EU)
    for q,m in GR.items():
        if q in (x['Current signatories'] or ''): S|=set(m.split())
    dt=x['Date of Entry into Force (G)'] or x['Date of Entry into Force (S)']; A.append([re.sub(r'\s+',' ',x['RTA Name']).strip(),int(str(dt)[:4]) if dt and str(dt)[:4].isdigit() else (dt.year if hasattr(dt,'year') else 0),sorted(s for s in S if s)])
for i,a in enumerate(A):
    for k in a[2]:
        if k in C: C[k].setdefault('a',[]).append(i)
# very new agreements of the European Union that the WTO list does not have yet. Checked on 31 December 2026: review with each update
PT='https://policy.trade.ec.europa.eu/'; NEW={'IND':[0,'Signed on 16 December 2026. It is not in force yet.',PT+'eu-trade-relationships-country-and-region/negotiations-and-agreements_en'],'IDN':[0,'Signed on 21 November 2026. It is not in force yet: the start is expected in 2027.','https://www.europarl.europa.eu/legislative-train/theme-a-stronger-europe-in-the-world/file-eu-indonesia-fta'],'AUS':[0,'The negotiations ended in March 2026. It is not in force yet.',PT+'eu-trade-relationships-country-and-region/negotiations-and-agreements_en']}
for k in('ARG','BRA','PRY','URY'): NEW[k]=[1,'EU - Mercosur interim trade agreement, applied since 1 May 2026.','https://trade.ec.europa.eu/access-to-markets/en/content/eu-mercosur-partnership-agreement-and-interim-trade-agreement']
for k,v in NEW.items(): C[k]['e']=v
# UN vehicle approval (1958 agreement)
t=open(RAW+'/un58.txt',encoding='utf8').read().split('Close Window')[0].split(' / ')
for i,x in enumerate(t):
    if re.match(r'[A-Z][a-z]+',x) and not re.search('Signature|Ratification|Participant',x) and x.strip()!='European Union':
        k=iso(x.strip()); y=None
        for z in t[i+1:i+7]:
            if re.match(r'[A-Z][a-z]',z): break
            m=re.search(r'\b(19|20)\d\d\b',z)
            if m: y=int(m[0])
        if k: C[k]['un']=y or 0
# barriers reported by exporters of the European Union
tx=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
KEY=re.compile(r'\bdut(y|ies)\b|tariff|prohibit|\bban|licen[cs]|certif|homologat|requir|quota|fee\b|levy|tax|mandatory|subsid|restrict|discriminat|local content',re.I)
def short(s,n=360):
    o=''; Q=re.split(r'(?<=[.!?])\s+(?=[A-Z“"])',s); i=next((i for i,q in enumerate(Q) if KEY.search(q)),0)   # begin where the measure is explained
    for q in Q[i:]:
        if o and len(o)+len(q)>n: break
        o+=(' ' if o else '')+q
        if len(o)>n: break
    return o if len(o)<=n+120 else o[:n].rsplit(' ',1)[0]+'…'
nb=0
for b in J(RAW+'/bar.json'):
    k=iso(b['country']); s=[x['name'] for x in b['sectors']]; au='Automotive' in s or any(p['code'][:2]=='87' or p['code'][:4] in('4011','4012') for p in b['products'])
    if not k or not(au or 'Horizontal' in s): continue
    y=b['lastUpdateDate'][-4:]; ms=[m['name'].strip() for m in b['measures']]; nb+=au
    C[k].setdefault('b',[]).append([int(au),b['title'].strip(),short(tx(b['description'])) if au else '',re.sub(r', including TRQ| \(TRIMs\)|, including LCR','',ms[0]) if ms else '',b['barrierId'],int(y)])
for k in C: 
    if 'b' in C[k]: C[k]['b'].sort(key=lambda z:(-z[0],-z[5]))
# what this site knows
co=collections.defaultdict(lambda:[0]*len(IND['k'])); hd=collections.Counter()
for x in IND['co']:
    if x[1] in C: co[x[1]][x[2]]+=1; hd[x[1]]+=2 in x[3]
fa=collections.Counter(x[0] for x in IND['f']); aso=collections.Counter(x[0] for x in IND['a'])
for k in C: C[k]['s']=[co[k],hd[k],(WS['c'].get(k) or [0])[0],fa[k],aso[k]]
os.makedirs(D+'countries',exist_ok=True); out=dict(u=IND['u'],cn=[[k,NAME[k],REG[k][0],REG[k][1]] for k in NAME],k=IND['k'],g=G,y=YR,a=A,eu=EU,c=C)
json.dump(out,open(D+'countries/countries.json','w'),ensure_ascii=False,separators=(',',':'))
print('size KB',os.path.getsize(D+'countries/countries.json')//1024,'trade',sum('t' in c for c in C.values()),'duties',sum('d' in c for c in C.values()),'agreements',len(A),'un58',sum('un' in c for c in C.values()),'vehicle barriers',nb); print('not matched',miss.most_common(60))
