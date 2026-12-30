"""Build data/industry/industry.json and the Excel: countries, companies by vehicle type, news, associations and fairs."""
import json,re,collections,sys,os,datetime as D
HERE=os.path.dirname(os.path.abspath(__file__)); RAW=sys.argv[1]; OUT=os.path.join(HERE,'../../data/industry'); os.makedirs(OUT,exist_ok=True); sys.path.insert(0,HERE)
from summaries import S,DROP; from summaries_big import S2,X2; from extra import A,F,MI
M=json.load(open(RAW+'/m49.json')); L=json.load(open(RAW+'/all.json')); C={tuple(r['k']):r for f in('crawl_one','crawl_big') for r in json.load(open(f'{RAW}/{f}.json'))}; CAND2=json.load(open(RAW+'/cand2.json')); DEAD={tuple(o[0]) for o in json.load(open(RAW+'/dead.json')) if o[2]=='000' and any(z in o[3] for z in('resolve host','subject name','self-signed','unrecognized name','0A000','Bad hostname'))}; CAND=json.load(open(RAW+'/cand.json')); DIRS=json.load(open(RAW+'/dirs.json')); TODAY=str(D.date.today())
DONE=['ALA','ALB','AND','AUT','BLR','BEL','BIH','BGR','HRV','CYP','CZE','POL','GBR','NLD','ROU','HUN','SVK','SWE','TUR','USA','IND','ESP','DEU','ITA','FRA','PRT','CHN']; KNOWN={tuple(l.split('|')[:2]) for f in('iberia','china','first') for l in open(f'{HERE}/{f}.txt')}
CATS=[('car','Cars','M1','Vehicles for people, up to 8 seats and the driver'),('van','Vans and light commercial vehicles','N1','Vehicles for goods, up to 3.5 tonnes'),('truck','Trucks and heavy commercial vehicles','N2, N3','Vehicles for goods, more than 3.5 tonnes'),('bus','Buses and coaches','M2, M3','Vehicles for people, more than 8 seats and the driver'),('trailer','Trailers and semi-trailers','O1 to O4','Vehicles without engine, pulled by another vehicle'),('agri','Agricultural and forestry vehicles','T, R, S','Tractors, farm trailers and pulled farm machines'),('off','Off-highway and construction machines','Non-road mobile machinery','Machines with engine that are not made to carry people or goods on the road'),('moto','Motorcycles','L3, L4','More than 50 cm³ or 50 km/h, two wheels or with sidecar'),('moped','Mopeds and light scooters','L1, L2','Up to 50 cm³ and 50 km/h, two or three wheels'),('quad','Three-wheelers and quadricycles','L5 to L7','Vehicles with three equal wheels, and light four-wheel vehicles'),('bike','Bicycles','Cycle','Moved by the person. This word is in the Vienna Convention, not in the list of motor vehicles')]
CI={c[0]:i for i,c in enumerate(CATS)}; OFF={'Austrian Vehicle Industry Association','ANSEMAT','ANMOPYC','ASCABUS','ANESDOR','AMBE','ANFAC','VDIK','IVM','ZIV','FederUnacoma','ANCMA','AXEMA','Evolis','GVA','bbi','VDAT','ASA','CIVD'}
LEG=re.compile(r"[,\s]+(s\.?\s?r\.?\s?l\.?\s?u?\.?s?|s\.?\s?p\.?\s?a\.?|s\.?\s?n\.?\s?c\.?|s\.?\s?a\.?\s?s\.?|sasu|sarl|surl|ohg|kgaa|se( & co\.?( kg)?)?|gmbh.*|a socio unico|societa.? .*|unipersonale|inh\..*|e\.? ?k\.?|b\.?v\.?a?|n\.v\.|s\.l\.u\.|bvba|llc|ltd\.?|s\.?\s?a\.?\s?u?\.?|s\.?\s?l\.?\s?u?\.?|s\.?\s?a\.?\s?t\.?|sau|slu|spa|nv/sa|unipersonal|gmbh( & co\.?( kg| og)?)?|ges\.?\s?m\.?\s?b\.?\s?h\.?.*|gesellschaft m\.?\s?b\.?\s?h\.?|gesmbh|aktiengesellschaft|nfg\. gmbh.*|kg|ag|& co\.?)\.?$",re.I)
FIX={'Tornillos automoción':'CELO','Torniplasa: piezas de fijación para automoción':'Torniplasa','TSF proveedor global':'TSF','Union DE Industrias (unica)':'Unión de Industrias (Única)','Torrot Electric':'Torrot','VALEO':'Valeo (Spain)','Ingenieria y Montajes Monzon, S.L. (Tatoma)':'Tatoma','Agsun Europe, S.L. (Ag-Group)':'AG-Group','Arandelas automoción | DOISTUA fabricante europeo':'Doistua','Baterías automoción | Banner fabricante internacional':'Banner','Baterías automoción | JP Battery fabricante industrial en Hungría':'JP Battery','ElringKlinger España | Automoción y baterías':'ElringKlinger España','Fabricación sostenible automoción | TERREPOWER':'TERREPOWER','Fijaciones automoción | Industrias LOTU':'Industrias Lotu','Inyección plásticos automoción | Inplasor Galicia':'Inplasor Galicia','ITW Automotive | Global Fasteners':'ITW Automotive','Materiales reciclados automoción | Rexelian soluciones circulares':'Rexelian','No tejidos automoción | Pont Aurell y Armengol (PAA)':'Pont Aurell y Armengol','PowerCo: baterías para impulsar la movilidad eléctrica':'PowerCo','Remaches automoción | BRALO fabricante multinacional':'Bralo','Fae-francisco Albero':'FAE','FAE - Francisco Albero':'FAE','Global Steel Wire (gsw)':'Global Steel Wire','Knauf Industries (knauf Miret)':'Knauf Industries','S.a. Metalografica':'Metalográfica','Hjm':'HJM','MOL Trucks':'MOL CY','ITT International trucks tractors':'ITT','Maqunaria Agricola León':'Maquinaria Agrícola León','Iruña Recambios DE Frenos':'Iruña Recambios de Frenos','Ausa Center':'AUSA','CNH Belgium (New Holland)':'CNH Belgium (New Holland)'}
OVER={'Elektromodul':[],'Factor Bikes':['bike'],'Evans Cycles':['bike'],'Douglas Equipment':['off'],'Vauxhall':['car','van'],'David Brown Automotive':['car'],'Westfield Sportscars':['car'],'Lite-Trac':['agri'],'Raleigh Bicycle Company':['bike'],'Pronar':['agri','trailer','off'],'Wielton':['trailer','truck'],'Auto-Sleepers':['car','van'],'Martz':['trailer'],'Spyder':['car'],'Sturmey-Archer':['bike'],'BelAZ':['truck','off'],'Macbor':['moto'],'Jotagas':['moto'],'Beta Trueba':['moto'],'Scutum Logistic':['moto'],'Aixam (Spain)':['quad'],'Driveplanet (Ligier, Microcar)':['quad'],'Polaris (Spain)':['quad','agri'],'BRP Can-Am (Spain)':['quad'],'Segway-Ninebot (Spain)':['quad','moped'],'Honda Motorcycles (Spain)':['moto'],'Gas Gas':['moto'],'FN Herstal':None,'Samsung SDI Battery Systems':['car'],'Quazzartech':None,'Bridgestone Europe':['agri'],'JOTAGAS':['moto'],'Piaggio (Spain)':['moto','moped'],'Peugeot Motocycles (Spain)':['moto','moped'],'Human Mobility (Kymco, Yadea)':['moto','moped'],'NUUK':['moto','moped']}
KIND={**{x:4 for x in('Kobelco','Komatsu Kesa','Bomag','Liebherr Ibérica','Manitowoc','Sany','Hidromek','Putzmeister','Ascendum','Atlas Copco','Deutz','HJM')},'Palfinger':1,'Samsung SDI Battery Systems':2,'AUSA':0}
BIG={'DEU','ITA','FRA'}
NOT={'Miele','Ford Motor Credit Company','Association of International Motor Vehicle Manufacturers (VDIK)','Identica','Motorworld Region Stuttgart','BMW Startup Garage','Ionity','VGRDD','Flottweg','Boge Kompressoren','GEA Westfalia Separator','Everllence','Fiat India','Bologna Motor Show','Poltrona Frau','Atlante','TOM TOM Sales','A posto','BANQUE POPULAIRE Groupe BPCE','Smart Reuse','Itakashop','Total Energies Marketing France','Manufrance','Club-Auto','JCB Conseil Homologation','Maschinenfabrik Bernard Krone','AMAZONEN-WERKE H. Dreyer','KUBOTA Baumaschinen','Kubota Deutschland','AGCO Deutschland','Robert Bosch','TM Moto','Fiamm Energy Technology','Dayco Europe','Rolfo Evolution','Faurecia Emission Control Technologies Italy','Fresia Group','Volvo (Germany)','Mercedes-Benz Group','Electricfil Automotive','Haulotte France','AIR TOP Italia','Jetta','CMF Groupe','Wolfsburg','Dürr Technik','Seeburger Informatica','Luxoft Italy','CTS Fahrzeug-Dachsysteme X'}
FIX.update({'AGCO':'Fendt (AGCO)','Deutz Italy':'Deutz (Italy)','BENTELER Automobiltechnik Eisenach':'Benteler (Eisenach plant)','Iko Sportartikel Handels':'iko (Corratec)','Cannondale Europe A division of Pon.Bike Sports':'Cannondale Europe','Mann+hummel':'MANN+HUMMEL','Mann-filter':'MANN-FILTER','DSPACE':'dSPACE','ABG Allgemeine Baumaschinen-Ges mbH':'ABG Allgemeine Baumaschinen','CLAAS Vertriebsgesellschaft mbH':'Claas (sales, Germany)','Dipl.-Ing. Georg Kersten Maschinenfabrik':'Georg Kersten','C2g-engineering':'Schindelhauer','MDMA Solutions':'Super73 (MDMA Solutions)' if 0 else 'MDMA Solutions','Marwi Europe B. V':'Marwi Europe','Colnago Ernesto e C':'Colnago','De Rosa Ugo e Figli':'De Rosa','Harley- Davidson Italia':'Harley-Davidson Italia','Honda Motor Europe Ltd.italia':'Honda Motor Europe (Italy)','Kawasaki Motors Europe N.v. Filiale Italiana':'Kawasaki (Italy)','KUBOTA EUROPE Sas Filiale Italiana':'Kubota (Italy)','ATS - Automobili Italia S.r.l. (dm9 Automobili)':'ATS Automobili','FENDT (AGCO ITALIA Spa)':'Fendt (Italy)','MASSEY FERGUSON (AGCO ITALIA SpA)':'Massey Ferguson (Italy)','VALTRA (AGCO ITALIA Spa)':'Valtra (Italy)','PTx Trimble (AGCO Italia Spa)':'PTx Trimble (Italy)','AUTOTRASPORTI CAVALLO GIORDANO & VALLAURI SpA - Divisione Macchine Agricole':'Cavallo Giordano & Vallauri','DAMILANO GROUP Srl - Divisione Riberi/Terra implements':'Damilano Group','NOBILI SpA Costruzioni Macchine per l\'Agricoltura':'Nobili','PEZZOLATO SpA Off.Costruz.Meccaniche':'Pezzolato','LOMBARDINI Srl-REHLKO Engines':'Lombardini (Rehlko)','ZAPPETTIFICIO MUZZI Soc.Coop.arl':'Zappettificio Muzzi','GREENKAR INNOVATION SRL Omologazioni e Servizi':'Greenkar Innovation','FOLLOW ME RESEARCH TECHNOLOGY SRL Start Up Innovativa':'Follow Me Research Technology','Peugeot Motocycles Italia SAS Italian Branch':'Peugeot Motocycles Italia','Tyco Electronics France SAS (TE Connectivity Ltd)':'TE Connectivity (France)','CNH Industrial France Case IH France':'Case IH (France)','CNH Industrial France NEW Holland France':'New Holland (France)','CNH Industrial France New Holland France':'New Holland (France)',"SOCIETE D'EQUIPEMENTS POUR L'ENVIRONNEMENT Division SAELEN":'Saelen','Grupo Tatoma - Ingenieria y Montajes Monzon':'Tatoma (France)','VOIT Automative':'Voit Automotive','A Raymond Italiana':'A. Raymond Italiana','Tosi di Tosi Alessandro, Matteoni Sonia & C':'Tosi','Dell’orto':"Dell'Orto",'Usine EvoBus de Ligny':'EvoBus Ligny plant (Daimler Buses)'})
URL={('BLR','Belcard'):'https://www.belcard-grodno.by/',('BLR','Minsk Tractor Works'):'https://mtz.by/',('BLR','MZKT'):'https://www.volatdefence.com/',('BLR','BelGee'):'https://belgee.by/',('BLR','Unison'):'https://unison.by/',('BLR','Gomselmash'):'https://gomselmash.by/',('AUT','Rheinmetall MAN Military Vehicles Österreich'):'https://www.rheinmetall.com/en',('AUT','Traktorenwerk Lindner'):'https://www.lindner-traktoren.at/',('AUT','MAGNA Energy Storage Systems'):'https://www.magna.com/',('ALB','Yura Corporation Albania'):'https://www.yura.co.kr/',('FRA','Peugeot'):'https://www.peugeot.fr/',('FRA','Michelin'):'https://www.michelin.com/',('FRA','Citroën'):'https://www.citroen.fr/'}
def tidy(n):
    if '|' in n and n not in FIX: a,b=[z.strip() for z in n.split('|')[:2]]; n=b if re.search('automoci',a,re.I) else a
    return FIX.get(n,n)
def nice(n):
    for _ in range(3): n=LEG.sub('',n).strip(' ,.-&')
    if n.isupper() and len(n)>5: n=' '.join(w if len(w)<=3 and w not in('SAN','LOS','DEL','DI','DE','DAL','LA','LE','ET','DU','GRU','VAL','DR','AND','NEW','CAR','PRO','ONE','TWO','JIM','WAY','OFF','LTD','EN') else w.capitalize() for w in n.split())
    n=re.sub(r'\b(De|Del|Y|La|Los|E|Di|Du|Et|Dal|And|En|Le)(?=\s)',lambda m:m[1].lower(),n) if ' ' in n else n
    return n[:1].upper()+n[1:]
K=['Vehicle maker','Body and trailer maker','Parts and systems maker','Workshop tools and diagnostics','Importer or national branch','Other company of the industry','Distributor or dealer']
JUNKX={('USA',n) for n in ['Anteros Coachworks Inc.', 'Reflex Automotive', 'Promaster Electronic LLC', 'Aurica Motors', 'General Dynamics Land Systems', 'RVWR LLC', 'Terrafugia', 'Segway Inc.', 'SC Autosports, LLC', 'Strategic Consulting Services, Inc.', 'CareGard Warranty Services, Inc.', 'Copart', 'Findlay Automotive, Inc.', 'OEC x']}|{('IND','Cars24 Services'),('IND','CARS24'),('IND','Cars24 ')}|{('USA',n) for n in ['3M','Advanced Car Stereo Riverside','Aerocar International','All-Pro Auto Reconditioning','Ally Auto','American Automotive Policy Council','American Highway Users Alliance','Anteros Coachworks Inc','Automodello','Barrett-Jackson','BOBS Auto Services','Capital One Auto Navigator','CareGard Warranty Services, Inc','Carfax','Cars4.bid','Catalyst IQ','Cavco Industries','CloudMade',"Conte's Bike Shop",'Crawford Composites','Dynetics','Empire Auto Protect','EpicVIN Inc','EV.com','Findlay Automotive, Inc','Firestone Tire and Rubber Company','Gateway EV Advisor','GENIVI Alliance','GM Financial','HLN International','Hummer','Indi EV','Interbike','International Automotive Task Force','Jeep x','OneAuctionView','Otto','Overseas Automotive Council','Paice','Pdblowers, Inc','Polar Tint','Polaris Car Care','RareCars.com','RVWR','SC Autosports','Scout x','Special Vehicle Team',"Stop'N Go Auto Industries",'Strategic Consulting Services, Inc','Tesla Fremont Factory','Torque News','United States Rubber Company','VW Electronics Research Laboratory','Volvo (United States)','Villy Custom','West Coast Customs','Wikispeed','Wrenchli','Zero Hail Deductible','Total Performance','First Brands Group','NuTonomy','Buggies Unlimited','SAE International','SEMA','Carbir Race Cars','Volkswagen Chattanooga Assembly Plant','American Honda Motor Company x','Delco Trailers']}|{('IND',n) for n in ['AeriQ','Arunachal Pradesh State Transport Services','Cars24','Chandigarh Transport Undertaking','Haryana Roadways','Karnataka State Road Transport Corporation','Mallika Auto','Murugappa Group','Rohera Industries (OPC) Private Limited','Vehicle Factory Jabalpur x','General Motors India Private Limited','Bajaj Chetak','Almighty Agrotech x','Action Construction Equipment Limited','Escorts Group','Swaraj x']}|{('TUR',n) for n in ['Air Disc Brake Caliper & Fifth Wheel Manufacturer','Diardi','Oto E-Nabız','Arisar Automotive','BPLAS','EAE Electric','OMSA Line','Çıkma Parçacın','Özteknik']}|{('SWE',n) for n in ['Zeekr Technology Europe']}|{('HUN',n) for n in ['Alfa Busz','ARC buses in Hungary','Flooratto Kft','Flooratto Kft.','Vormair','Kravtex','Ikarus Egyedi Autóbusz Gyártó']}|{('SVK',n) for n in ['Bimission','Bratislavské automobilové závody',"Kelly's Bicycles",'Kia Motors Slovakia']}
JUNK={(c,n) for c in('GBR','POL') for n in ['12K Padel', 'AJ Auto - JLR Key Specialist', 'Awesome Wheels', 'Ben - Support for Life', 'Car Owl', 'Car Sloth', 'Chief Mechanic', 'Fletcher Boats', 'FlyWei Robotics', 'John Simmance Ltd Windmill Garage', 'MotifyMe', 'Olympus Mobile Tyre Fitting', 'PEAK', 'SkyParkSecure', 'Trevor Farrington', 'Grey Technology', 'Lightning Car Company', 'System.Aero', 'Transbud Nowa Huta', 'ZAMET Zabielski', 'Leaping Cats', 'Aston Martin', 'McLaren Technology Group', 'I.M. Nev Motor Distributors (UK)', 'Arrival', 'Tanfield Group', 'Broomstick Cars', 'Shawspeed Kit Cars', 'Abbey Panels', 'Mini', 'Chief Mechanic Limited', 'I.M. Nev Motor Distributors (UK) Limited', 'Wilsons of Epsom', 'Pol-Mot', 'Arrinera', 'DZT Tymińscy']}   # not of the vehicle industry, closed or repeated
R={}; url2=collections.defaultdict(list)
for x in L:
    cc=x['cc'] if x['cc'] in M else 'XXX' if x['cc'] in('TWN','XKX') else None
    if not cc or (not x['w'] and not {'NHTSA register','AutoSAP','Press list of importers'}&set(x['src'])): continue
    n=x['n']; w=x['w']; c=C.get((x['cc'],n)); n0=n
    if n.startswith('ia Laboreo') or (x['cc'],n) in JUNKX or (x['cc'],nice(n)) in JUNK or (x['cc'],n) in JUNK: continue
    if 'ANESDOR' in x['src'] and x['kind'].startswith('Imp'): n=next((v for a,v in MI.items() if a in w),n)
    n=tidy(nice(n)); cats=dict(x['cats']); ev='dir' if set(x['src'])&OFF else 'wd' if x['src']==['Wikidata'] else 'web'
    if c and c['st'].startswith('200') and x['kind'] in(K[2],K[3],K[5],K[6]) or (c and not cats):
        for k,h in (c or {}).get('hits',{}).items():
            if sum(h.values())>=(4 if k in('bike','quad','moped') else 2): cats.setdefault(k,'web')
    st=1 if c and c['st'].startswith('200') else 0 if c else None
    if n in OVER and OVER[n] is None or n in NOT and cc in BIG: continue
    if c and c['st']=='404' and cc in BIG: w='/'.join(w.split('/')[:3])+'/'   # the page of the list is gone: we link to the home page
    w=URL.get((cc,n),w); c=dict(c,eff='') if c and (cc,n) in URL else c
    if c and c['st'] in('000','404') and x['cc']!='BLR' and (x['cc'],n0) not in KNOWN and (x['src'] in(['Wikidata'],['Company website']) if x['cc'] not in('DEU','ITA','FRA') else (c['st']=='404' or c['st']=='000' and (x['cc'],n0) in DEAD) and x['src'] in(['Wikidata'],['Company website'])): continue   # its page does not open: we do not show it
    if n in OVER: cats=dict.fromkeys(OVER[n],'dir')
    k=(cc,re.sub(r'[^a-z0-9]','',n.lower())); r=R.get(k)
    if r: r['c']|=set(cats); r['s']|=set(x['src']); r['m']=list(dict.fromkeys(r['m']+x['what'])); continue
    R[k]=dict(cc=cc,n=n,k=K.index(x['kind']) if cc in BIG else KIND.get(n,K.index(x['kind'])),c=set(cats),m=list(x['what']),w=w if (cc,n) in URL else '' if (x['cc'],n0) in DEAD else (c or {}).get('eff') if c and c['st'].startswith('200') and len((c or {}).get('eff') or '')<len(w)+12 else w,s=set(x['src']),nu=(c or {}).get('nu') or '',cat=((c or {}).get('cat') or [''])[0],st=st,o=(x['cc'],x['n']))
import china; china.apply(R)
for r in R.values():
    if (r['cc'],r['n'])==('ALB','TIMAK'): r['k']=1; r['c']={'van','truck','car','trailer'}; r['m']=['ambulances','fire engines','municipal trucks']
TAKEN=('gmobb.ec','continentalautomotive.es','gtmcars.com','goldstoneir.com','bengineering.it','tscombustion.com')   # these addresses now belong to somebody else (casinos, domains on sale): company without link
for r in R.values():
    if any(t in r['w'] for t in TAKEN): r['w']=''; r['nu']=''
from nhtsa import core
for f in sorted(os.listdir(HERE)):   # makers in the register of the US road safety agency: only those that we do not have yet
    if not re.fullmatch(r'nhtsa_[A-Z]{3}\.json',f): continue
    cc=f[6:9]; H2={}; add=rep=0; same=core if cc=='CHN' else lambda n:re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',n.lower()))   # in the other countries only the same name
    for r in R.values():
        if r['cc']==cc: H2[same(r['n'])]=r
    for n,k,v,m,t in json.load(open(HERE+'/'+f,encoding='utf8')):
        r=H2.get(same(n))
        if r:
            rep+=1; r['s'].add('NHTSA register'); r['m']+=[x for x in m if x not in r['m'] and len(r['m'])<5]; r['c']|=set(v) if r['k'] in(0,1) else set(); continue
        kk=(cc,'n:'+re.sub(r'[^a-z0-9]','',n.lower()))
        if kk in R: continue
        R[kk]=dict(cc=cc,n=n,k=k,c=set(v),m=m+([t] if t and t.lower() not in n.lower() else []),w='',s={'NHTSA register'},nu='',cat='',st=None,o=(cc,'n:'+n)); add+=1
    print(f,'new',add,'already here',rep)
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
for i,t2 in S2.items():
    d,cc,n,t,u,_=CAND2[i]
    if (cc,n) not in idx: print('no company',i,cc,n); continue
    news=[z for z in news if z[2].lower()!=t.lower()[:200] and z[3]!=u]+[[d,idx[cc,n],t[:200],u,t2]]
for d,cc,n,t,u,t2 in X2: news.append([d,idx[cc,n],t,u,t2])
print('summaries without news',[i for i in S if i in DROP or (CAND[i][1],CAND[i][2]) not in idx])
iso2={m['iso2']:k for k,m in M.items()}; asc=[list(a) for a in A]
for x in DIRS['oica']:
    if 'oica.net' in x['w']: continue
    c=x['c'].replace('Learn more','').replace('Learn m','').strip().split(' ',1); cc=iso2.get(c[0]); 
    if cc: asc.append([cc,c[1][:110].strip(),'National association of the vehicle industry',x['w'].replace('%20','').strip()])
for z in asc: z[1]=re.sub(r'^(.+) \1$',r'\1',z[1])
have=set(); asc=[a for a in asc if not(a[3] in have or have.add(a[3]))]
cn=[[k,'China' if 0 else m['n'],m['reg'] or 'Other',m['sub'] or ''] for k,m in sorted(M.items(),key=lambda z:z[1]['n'].replace('Å','A'))]; n=collections.Counter(r['cc'] for r in rows)
GONE=HERE+'/../update/sites.json'; GONE={v['of']:u for u,v in json.load(open(GONE)).items() if v.get('out')} if os.path.exists(GONE) else {}   # websites that no longer exist
for c in co:
    if GONE.get(c[1]+'|'+c[0])==c[5]: c[5]=''
J=dict(u=TODAY,done=DONE,cn=cn,cats=CATS,k=K,s=SR,co=co,news=sorted(news,reverse=True),a=asc,f=[list(f) for f in F])
PR=json.load(open(HERE+'/products.json',encoding='utf8')); ix={(c[1],c[0]):i for i,c in enumerate(co)}; J['pr']={}
for k,v in PR.items():
    i=ix.get(tuple(k.split('|',1)))
    if i is None: print('products without company',k)
    else: J['pr'][i]=v
import add_news
if os.path.exists(add_news.KEEP): add_news.apply(J,json.load(open(add_news.KEEP,encoding='utf8')))
json.dump(J,open(OUT+'/industry.json','w'),ensure_ascii=False,separators=(',',':'))
print('countries',len(cn),'companies',len(co),{c:n[c] for c in DONE},'others',len(co)-sum(n[c] for c in DONE),'in',len([c for c in n if c not in DONE]),'news',len(news),'with summary',sum(bool(x[4]) for x in news),'associations',len(asc),'fairs',len(F),os.path.getsize(OUT+'/industry.json')//1024,'KB')
for cc in DONE:
    q=[r for r in rows if r['cc']==cc]; print(cc,collections.Counter(c for r in q for c in r['c']),'not stated',sum(not r['c'] for r in q),'catalogue',sum(bool(r['cat']) for r in q))
