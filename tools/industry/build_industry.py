"""Build data/industry/industry.json and the Excel: countries, companies by vehicle type, news, associations and fairs."""
import json,re,collections,sys,os,datetime as D
HERE=os.path.dirname(os.path.abspath(__file__)); RAW=sys.argv[1]; OUT=os.path.join(HERE,'../../data/industry'); os.makedirs(OUT,exist_ok=True); sys.path.insert(0,HERE)
from summaries import S,DROP; from extra import A,F,MI
M=json.load(open(RAW+'/m49.json')); L=json.load(open(RAW+'/all.json')); C={tuple(r['k']):r for r in json.load(open(RAW+'/crawl_one.json'))}; CAND=json.load(open(RAW+'/cand.json')); DIRS=json.load(open(RAW+'/dirs.json')); TODAY=str(D.date.today())
DONE=['ALA','ALB','AND','AUT','BLR','BEL','ESP']
CATS=[('car','Cars','M1','Vehicles for people, up to 8 seats and the driver'),('van','Vans and light commercial vehicles','N1','Vehicles for goods, up to 3.5 tonnes'),('truck','Trucks and heavy commercial vehicles','N2, N3','Vehicles for goods, more than 3.5 tonnes'),('bus','Buses and coaches','M2, M3','Vehicles for people, more than 8 seats and the driver'),('trailer','Trailers and semi-trailers','O1 to O4','Vehicles without engine, pulled by another vehicle'),('agri','Agricultural and forestry vehicles','T, R, S','Tractors, farm trailers and pulled farm machines'),('off','Off-highway and construction machines','Non-road mobile machinery','Machines with engine that are not made to carry people or goods on the road'),('moto','Motorcycles','L3, L4','More than 50 cm³ or 50 km/h, two wheels or with sidecar'),('moped','Mopeds and light scooters','L1, L2','Up to 50 cm³ and 50 km/h, two or three wheels'),('quad','Three-wheelers and quadricycles','L5 to L7','Vehicles with three equal wheels, and light four-wheel vehicles'),('bike','Bicycles','Cycle','Moved by the person. This word is in the Vienna Convention, not in the list of motor vehicles')]
CI={c[0]:i for i,c in enumerate(CATS)}; OFF={'Austrian Vehicle Industry Association','ANSEMAT','ANMOPYC','ASCABUS','ANESDOR','AMBE','ANFAC'}
LEG=re.compile(r"[,\s]+(s\.?\s?a\.?\s?u?\.?|s\.?\s?l\.?\s?u?\.?|s\.?\s?a\.?\s?t\.?|sau|slu|spa|nv/sa|unipersonal|gmbh( & co\.?( kg| og)?)?|ges\.?\s?m\.?\s?b\.?\s?h\.?.*|gesellschaft m\.?\s?b\.?\s?h\.?|gesmbh|aktiengesellschaft|nfg\. gmbh.*|kg|ag|& co\.?)\.?$",re.I)
FIX={'Tornillos automoción':'CELO','Torniplasa: piezas de fijación para automoción':'Torniplasa','TSF proveedor global':'TSF','Union DE Industrias (unica)':'Unión de Industrias (Única)','Torrot Electric':'Torrot','VALEO':'Valeo (Spain)','Ingenieria y Montajes Monzon, S.L. (Tatoma)':'Tatoma','Agsun Europe, S.L. (Ag-Group)':'AG-Group','Arandelas automoción | DOISTUA fabricante europeo':'Doistua','Baterías automoción | Banner fabricante internacional':'Banner','Baterías automoción | JP Battery fabricante industrial en Hungría':'JP Battery','ElringKlinger España | Automoción y baterías':'ElringKlinger España','Fabricación sostenible automoción | TERREPOWER':'TERREPOWER','Fijaciones automoción | Industrias LOTU':'Industrias Lotu','Inyección plásticos automoción | Inplasor Galicia':'Inplasor Galicia','ITW Automotive | Global Fasteners':'ITW Automotive','Materiales reciclados automoción | Rexelian soluciones circulares':'Rexelian','No tejidos automoción | Pont Aurell y Armengol (PAA)':'Pont Aurell y Armengol','PowerCo: baterías para impulsar la movilidad eléctrica':'PowerCo','Remaches automoción | BRALO fabricante multinacional':'Bralo','Fae-francisco Albero':'FAE','FAE - Francisco Albero':'FAE','Global Steel Wire (gsw)':'Global Steel Wire','Knauf Industries (knauf Miret)':'Knauf Industries','S.a. Metalografica':'Metalográfica','Hjm':'HJM','MOL Trucks':'MOL CY','ITT International trucks tractors':'ITT','Maqunaria Agricola León':'Maquinaria Agrícola León','Iruña Recambios DE Frenos':'Iruña Recambios de Frenos','Ausa Center':'AUSA','CNH Belgium (New Holland)':'CNH Belgium (New Holland)'}
OVER={'Elektromodul':[],'BelAZ':['truck','off'],'Macbor':['moto'],'Jotagas':['moto'],'Beta Trueba':['moto'],'Scutum Logistic':['moto'],'Aixam (Spain)':['quad'],'Driveplanet (Ligier, Microcar)':['quad'],'Polaris (Spain)':['quad','agri'],'BRP Can-Am (Spain)':['quad'],'Segway-Ninebot (Spain)':['quad','moped'],'Honda Motorcycles (Spain)':['moto'],'Gas Gas':['moto'],'FN Herstal':None,'Samsung SDI Battery Systems':['car'],'Quazzartech':None,'Bridgestone Europe':['agri'],'JOTAGAS':['moto'],'Piaggio (Spain)':['moto','moped'],'Peugeot Motocycles (Spain)':['moto','moped'],'Human Mobility (Kymco, Yadea)':['moto','moped'],'NUUK':['moto','moped']}
KIND={**{x:4 for x in('Kobelco','Komatsu Kesa','Bomag','Liebherr Ibérica','Manitowoc','Sany','Hidromek','Putzmeister','Ascendum','Atlas Copco','Deutz','HJM')},'Palfinger':1,'Samsung SDI Battery Systems':2,'AUSA':0}
def tidy(n):
    if '|' in n and n not in FIX: a,b=[z.strip() for z in n.split('|')[:2]]; n=b if re.search('automoci',a,re.I) else a
    return FIX.get(n,n)
def nice(n):
    for _ in range(3): n=LEG.sub('',n).strip(' ,.-&')
    if n.isupper() and len(n)>5: n=' '.join(w if len(w)<=3 and w not in('SAN','LOS','DEL') else w.capitalize() for w in n.split())
    n=re.sub(r'\b(De|Del|Y|La|Los|E)\b',lambda m:m[1].lower(),n) if ' ' in n else n
    return n[:1].upper()+n[1:]
K=['Vehicle maker','Body and trailer maker','Parts and systems maker','Workshop tools and diagnostics','Importer or national branch','Other company of the industry']
R={}; url2=collections.defaultdict(list)
for x in L:
    cc=x['cc'] if x['cc'] in M else 'XXX' if x['cc'] in('TWN','XKX') else None
    if not cc or not x['w']: continue
    n=x['n']; w=x['w']; c=C.get((x['cc'],n)); key=None
    if n.startswith('ia Laboreo'): continue
    if 'ANESDOR' in x['src'] and x['kind'].startswith('Imp'): n=next((v for a,v in MI.items() if a in w),n)
    n=tidy(nice(n)); cats=dict(x['cats']); ev='dir' if set(x['src'])&OFF else 'wd' if x['src']==['Wikidata'] else 'web'
    if c and c['st'].startswith('200') and x['kind'] in(K[2],K[3],K[5]) or (c and not cats):
        for k,h in (c or {}).get('hits',{}).items():
            if sum(h.values())>=(4 if k in('bike','quad','moped') else 2): cats.setdefault(k,'web')
    st=1 if c and c['st'].startswith('200') else 0 if c else None
    if n in OVER and OVER[n] is None: continue
    if c and c['st'] in('000','404') and x['cc']!='BLR' and x['src'] in(['Wikidata'],['Company website']) : continue   # its page does not open: we do not show it
    if n in OVER: cats=dict.fromkeys(OVER[n],'dir')
    k=(cc,re.sub(r'[^a-z0-9]','',n.lower())); r=R.get(k)
    if r: r['c']|=set(cats); r['s']|=set(x['src']); r['m']=list(dict.fromkeys(r['m']+x['what'])); continue
    R[k]=dict(cc=cc,n=n,k=KIND.get(n,K.index(x['kind'])),c=set(cats),m=list(x['what']),w=(c or {}).get('eff') if c and c['st'].startswith('200') and len((c or {}).get('eff') or '')<len(w)+12 else w,s=set(x['src']),nu=(c or {}).get('nu') or '',cat=((c or {}).get('cat') or [''])[0],st=st,o=(x['cc'],x['n']))
rows=sorted(R.values(),key=lambda r:(r['cc'],r['n'].lower())); idx={}
SR=[]; 
for i,r in enumerate(rows): idx[r['o']]=i
def si(s):
    if s not in SR: SR.append(s)
    return SR.index(s)
co=[[r['n'],r['cc'],r['k'],sorted(CI[c] for c in r['c']),r['m'][:5],r['w'],[si(s) for s in sorted(r['s'])],r['nu'],r['cat']] for r in rows]
news=[]
for i,(d,cc,n,t,u) in enumerate(CAND):
    if i in DROP or i not in S or (cc,n) not in idx: continue   # only news with a summary
    news.append([d,idx[cc,n],re.sub(r'^Nota de prensa ','',t)[:200],u,S.get(i,'')])
print('summaries without news',[i for i in S if i in DROP or (CAND[i][1],CAND[i][2]) not in idx])
iso2={m['iso2']:k for k,m in M.items()}; asc=[list(a) for a in A]
for x in DIRS['oica']:
    if 'oica.net' in x['w']: continue
    c=x['c'].replace('Learn more','').replace('Learn m','').strip().split(' ',1); cc=iso2.get(c[0]); 
    if cc: asc.append([cc,c[1][:110].strip(),'National association of the vehicle industry',x['w'].replace('%20','').strip()])
have=set(); asc=[a for a in asc if not(a[3] in have or have.add(a[3]))]
cn=[[k,'China' if 0 else m['n'],m['reg'] or 'Other',m['sub'] or ''] for k,m in sorted(M.items(),key=lambda z:z[1]['n'].replace('Å','A'))]; n=collections.Counter(r['cc'] for r in rows)
J=dict(u=TODAY,done=DONE,cn=cn,cats=CATS,k=K,s=SR,co=co,news=sorted(news,reverse=True),a=asc,f=[list(f) for f in F])
json.dump(J,open(OUT+'/industry.json','w'),ensure_ascii=False,separators=(',',':'))
print('countries',len(cn),'companies',len(co),{c:n[c] for c in DONE},'others',len(co)-sum(n[c] for c in DONE),'in',len([c for c in n if c not in DONE]),'news',len(news),'with summary',sum(bool(x[4]) for x in news),'associations',len(asc),'fairs',len(F),os.path.getsize(OUT+'/industry.json')//1024,'KB')
for cc in DONE:
    q=[r for r in rows if r['cc']==cc]; print(cc,collections.Counter(c for r in q for c in r['c']),'not stated',sum(not r['c'] for r in q),'catalogue',sum(bool(r['cat']) for r in q))
