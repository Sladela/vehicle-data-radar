"""Join all the lists: one record for each company and country, with the reason of each vehicle type."""
import json,re,html,sys,collections; sys.path.insert(0,'/home/claude/vehicle-data-radar/tools/news'); from read_page import clean
D=json.load(open('raw/dirs.json')); W=json.load(open('raw/wd.json')); O={}
def dom(u): return u if re.search('tapasfair.com|treder.org.tr|tietopalvelu.ytj.fi|registar-|data.gov.hr|dzm.gov.hr|paapam.com/members|slacma.lk/members|scmta.org.sg/members|akab.kz/members|kazautoprom.kz/ru/members|uzavtosanoat.uz/companies|favenpa.org/images|cadam.com.py/institucional|aidva.org/miembros|asalve.org/socios|aseicar.org/asociados|ahdiva.org/socios|aivemacr.com/quienes|adap.com.pa/sobre|autozum.at/de|lammashow.com/exhibitors|cvshow.com/exhibitors|hubj2c.com/equipauto|feriazaragoza.es/(?:en/)?fima-agricola/|catalogo.eicma.it/Espositore|ausstellerverzeichnis.nufam.de/vis|exhibitors.iaa-mobility.com/exhibitordirectory|automechanikaistanbulplus.com/participants|catalogo.fieragricola.it/it/companies|ifema.es/fiaa/expositores/catalogo|foiredelibramont.com/exposants|johannesburg/en/Exhibitors/2026|frankfurt.com/frankfurt|dubai/en/exhibitor-list.detail|birmingham/en/exhibitors-products1.detail|kualalumpur/en/exhibitor-search.detail|shanghai/en/exhibitor-search.detail|ifema.es/en/motortec/exhibitor-catalogue|autopromotec.com/en/catalogo|feriazaragoza.es/smopyc/expositores|eima.it/en/catalogo.php|iaa-transportation/exhibitor-directory|figa.gesferia.com/catalogos|autocar-expo.com/fr/visiter|expomecanica.pt/pt/lista|feriavalladolid.com/agraria/expositores|compusystems.com/servlet|hdaw2027.smallworldlabs.com/co|cubatramite.com/|sime.cu/gesime|bgs.is/is/um-bgs',u) else re.sub(r'^(www\d?|es|en)\.','',re.sub(r'^https?://','',u.strip().lower()).split('/')[0].split('?')[0])
def add(cc,n,w,kind=None,cats=(),src='',what='',ev=''):
    w=(w or '').strip().replace('%20',''); w=w if not w or w.lower().startswith('http') else 'http://'+w
    n=re.sub(r'\s+',' ',n).strip(' ,'); k=(cc,dom(w) or n.lower()); o=O.setdefault(k,dict(cc=cc,n=n,w=w,kind=kind,cats={},src=[],what=[]))
    o['kind']=o['kind'] or kind
    for c in cats: o['cats'].setdefault(c,ev or src)
    if src and src not in o['src']: o['src'].append(src)
    for x in ([what] if isinstance(what,str) else what):
        if x and x not in o['what']: o['what'].append(x)
# ---- Austria
def at(c):
    if c[:2]=='01' or c[:5]=='09.01' or c[:5]=='16.09' or c[:8]=='19.01.03': return['agri']
    if c[:8] in('02.01.01','02.01.02','02.02.01','02.02.02'): return['van']
    if c[:2] in('02','03','04','08') and c[:5]!='08.35': return['truck']
    if c[:5]=='08.35': return['trailer']
    if c[:2] in('05','06') or c[:5]=='16.01' or c[:8]=='19.01.01': return['car']
    if c[:2]=='07': return['bus']
    if c[:2]=='09' or c[:8]=='19.01.04': return['trailer']
    if c[:2] in('10','12') or c[:5] in('16.08','16.10'): return['off']
    if c[:5]=='13.01' or c[:5]=='16.03': return['moto']
    if c[:5] in('13.02','13.03','16.04','16.05','16.06'): return['moped']
    if c[:5]=='16.02' or c[:8]=='19.01.02': return['truck','bus']
    if c[:2]=='17': return['bike']
    return[]
AW={'01':'tractors','02':'trucks','03':'trucks','04':'trucks','05':'cars','06':'racing cars and prototypes','07':'buses','08':'bodies for trucks','09':'trailers','10':'forklifts and transport carts','12':'tracked vehicles','13':'motorcycles','16':'engines','17':'bicycles'}
AP={'19.01':'axles','19.02':'all-wheel-drive units','19.03':'exhaust systems','19.04':'brakes','19.05':'injection pumps','19.07':'drive shafts','19.08':'gearbox parts','19.09':'bearings','19.10':'pistons','19.11':'clutches','19.12':'radiators','19.13':'tail lifts','19.14':'sintered parts','19.17':'cylinders'}
b=open('raw/at_Firmen.aspx.html').read(); n=0
for x in re.findall(r'<div class="suchergebnis">(.*?)</div>',b,re.S):
    nm=clean((re.findall(r'class="ueberschrift">(.*?)</span>',x,re.S) or [''])[0]); w=(re.findall(r'Homepage: <a href="([^"]+)"',x) or [''])[0]; C=[c for c in re.findall(r'(\d\d\.\d\d\.\d\d\.\d\d)\. ',x) if c[:2] not in('00','20','21')]
    if not C: continue
    veh=any(c[:2] in('01','02','03','04','05','07','10','12','13','17') for c in C); body=any(c[:2] in('08','09') for c in C)
    add('AUT',nm,w,'Vehicle maker' if veh else 'Body and trailer maker' if body else 'Parts and systems maker',sorted({z for c in C for z in at(c)}),'Austrian Vehicle Industry Association',list(dict.fromkeys([AW[c[:2]] for c in C if c[:2] in AW]+[AP[c[:5]] for c in C if c[:5] in AP]))[:5]); n+=1
print('Austria',n)
# ---- Spain
G={'Forja, fundición, embutición y estampación':'forged, cast and stamped parts','Chasis, dirección, suspensión y frenado':'chassis, steering, suspension and brakes','Motor y sus elementos':'engine parts','Transmisión y sus elementos':'transmission parts','Carrocería':'body parts','Equipo eléctrico':'electrical equipment','Componentes electrónicos':'electronics','Componentes mecánicos':'mechanical parts','Interior del automóvil':'interior parts','Piezas de caucho y plástico':'rubber and plastic parts','Productos químicos':'chemicals','Iluminación':'lighting','Equipos de taller y herramientas':'workshop equipment and tools','Servicios para':'services'}
un=collections.Counter()
for x in D['sernauto']:
    g=[y.strip() for y in re.split(r' , ',x['g'] or '')]; wh=[]
    for y in g:
        k=next((v for a,v in G.items() if y.startswith(a[:22])),None)
        if k: wh.append(k)
        elif y: un[y]+=1
    add('ESP',x['n'],x['w'],'Workshop tools and diagnostics' if wh==['workshop equipment and tools'] else 'Parts and systems maker',(),'SERNAUTO',wh[:5])
print(un.most_common(20))
AG={'Tractores':'tractors','Remolques':'trailers','Recolección':'harvesting machines','Laboreo':'tillage, fertilising and sowing machines','Protección':'crop sprayers','Manipulación':'handling and loading machines','Jardinería':'garden and forestry machines','Componentes':'components and technology'}
for x in D['ansemat']:
    if 'Fabricante' not in x['k'] and 'Importador' not in x['k']: continue
    wh=[v for a,v in AG.items() if a in x['g']]; add('ESP',x['n'].title() if x['n'].isupper() else x['n'],x['w'],('Vehicle maker' if set(wh)-{'components and technology'} else 'Parts and systems maker') if 'Fabricante' in x['k'] else 'Importer or national branch',['agri'],'ANSEMAT',wh[:5])
A=json.load(open('raw/anmopyc.json')); MA=re.compile('carretillas|dumper|cargador|excavador|manipulador|compactador|fresadora|barredora|plataformas-elevadoras-mov|grua|retro|motonivel|tractor|carros-perf|vehicul|camion|apilador|transpalet|zanjador|hormigoneras|autohormi'); PA=re.compile('motor|bater|filtro|asiento|cilindros-hid|bombas-hid|ejes|rueda|neumat|dientes|cabina|rodamiento|hidraulic|engranaje|remolque|cadenas|reduct|cojinete|espejo|tomas-de|distribuidores')
for x in A:
    v=[p for p in x['p'] if MA.search(p)]; p2=[p for p in x['p'] if PA.search(p)]
    if x['w'] and 'maps.' not in x['w'] and (v or p2): add('ESP',x['n'][:1].upper()+x['n'][1:],x['w'],'Vehicle maker' if v else 'Parts and systems maker',['off'],'ANMOPYC',['construction machines'] if v else ['parts for construction machines'])
for n_,w in(('Ayats','https://www.ayats.com'),('Beulas','https://www.beulas.com'),('Burillo','https://www.carroceriasburillo.com'),('Castrosua','https://www.castrosua.com'),('Ferqui','https://www.ferqui.com'),('Indcar','https://www.indcar.es'),('Integralia','https://www.integralia.es'),('Irizar','https://www.irizar.com'),('Unvi','https://www.unvibus.com')): add('ESP',n_,w,'Vehicle maker',['bus'],'ASCABUS',['buses and coaches'])
SPM={'rieju':'Rieju','wottanmotor':'Wottan Motor','vertigomotors':'Vertigo','betatrueba':'Beta Trueba','corvus-utv':'Corvus','torrot':'Torrot','velcamotor':'Velca','starkfuture':'Stark Future','invictaelectric':'Invicta Electric','liux.eco':'Liux','mittmotors':'Mitt','zaironmotor':'Zairon'}
SPP={'galfer.es':'Galfer','jjuan':'J.Juan','shad.es':'SHAD','ls2helmets':'LS2 Helmets','mthelmets':'MT Helmets','nzi':'NZI Helmets','puig.tv':'Puig','hebo':'Hebo','shirohelmet':'Shiro','yasuni':'Yasuni','ngbrakes':'NG Brakes','lavel':'Lavel','ixil':'IXIL','tecnigas':'Tecnigas','motoairbag':'','zyonhelmets':'Zyon'}
for x in D['anesdor']:
    c=x['c'].replace('Ver página web','').strip()
    m=next((v for a,v in SPM.items() if a in x['w']),None); p=next((v for a,v in SPP.items() if a in x['w'] and v),None)
    if m: add('ESP',m,x['w'],'Vehicle maker',['off'] if 'Corvus' in m else ['car'] if m=='Liux' else ['moto'],'ANESDOR',['motorcycles'] if m not in('Corvus','Liux') else [])
    elif p: add('ESP',p,x['w'],'Parts and systems maker',['moto'],'ANESDOR',['motorcycle parts and equipment'])
    elif D['anesdor'].index(x)<44 and c: add('ESP',re.sub(r'\s+',' ',c)[:60],x['w'],'Importer or national branch',['moto'],'ANESDOR')
BK={'berriabikes':'Berria','bhbikes':'BH Bikes','aurumbikes':'Aurum','bkl.eco':'BKL','cjmsport':'CJM Sport','cometbike':'Comet','flebi':'Flebi','galfer.com/bike':'Galfer Bike','gurpil':'Gurpil','massi.bike':'Massi','mendiz':'Mendiz','mmrbikes':'MMR','momabikes':'Moma Bikes','montybikes':'Monty','mondraker':'Mondraker','mothium':'Mothium','orbea':'Orbea','shad-bikes':'SHAD Bikes','spiuk':'Spiuk','urbanbiker':'Urbanbiker','manufacturasges':'GES','luma.es':'Luma','beeq':'BEEQ'}
for x in D['ambe']:
    m=next((v for a,v in BK.items() if a in x['w']),None)
    if m: add('ESP',m,x['w'],'Parts and systems maker' if m in('Comet','Galfer Bike','Gurpil','SHAD Bikes','Spiuk','GES','Luma','Mothium','CJM Sport') else 'Vehicle maker',['bike'],'AMBE',['bicycles'] if m not in('Comet','Galfer Bike','Gurpil','SHAD Bikes','Spiuk','GES','Luma','Mothium','CJM Sport') else ['bicycle parts and equipment'])
AB={'abarth':'Abarth','alfaromeo':'Alfa Romeo','alpinecars':'Alpine','audi':'Audi','bmw.es':'BMW','byd':'BYD','citroen':'Citroën','cupra':'Cupra','dsauto':'DS','dacia':'Dacia','daf.es':'DAF','dfsk':'DFSK','ebroauto':'Ebro','www.fiat.es':'Fiat','fiatprof':'Fiat Professional','www.ford.es':'Ford','fordtrucks':'Ford Trucks','hispanosuiza':'Hispano Suiza','honda.es':'Honda','hyundai':'Hyundai','ineos':'Ineos Grenadier','iveco':'Iveco','isuzu':'Isuzu','jaecoo':'Jaecoo','jaguar':'Jaguar','jeep':'Jeep','kgm':'KGM','kia.com':'Kia','kinglong':'King Long','lancia':'Lancia','landrover':'Land Rover','leapmotor':'Leapmotor','lexus':'Lexus','mantruck':'MAN','maxus':'Maxus','mazda':'Mazda','mercedes-benz.es':'Mercedes-Benz','mgmotor':'MG','mini.es':'MINI','mitsubishi':'Mitsubishi Motors','nissan':'Nissan','opel':'Opel','omoda':'Omoda','peugeot':'Peugeot','polestar':'Polestar','porsche':'Porsche','renault.es':'Renault','renault-trucks':'Renault Trucks','scania':'Scania','seat.es':'SEAT','skoda':'Škoda','subaru':'Subaru','suzuki':'Suzuki','toyota':'Toyota','vdlbus':'VDL Bus & Coach','volkswagen.es':'Volkswagen','volvocars':'Volvo Cars','xpeng':'XPENG'}
T_={'DAF':['truck'],'Ford Trucks':['truck'],'Iveco':['van','truck','bus'],'Isuzu':['truck','van'],'MAN':['van','truck','bus'],'Renault Trucks':['van','truck'],'Scania':['truck','bus'],'VDL Bus & Coach':['bus'],'King Long':['bus'],'Fiat Professional':['van'],'Maxus':['car','van','truck'],'DFSK':['car','van'],'Ford':['car','van'],'Renault':['car','van'],'Peugeot':['car','van'],'Citroën':['car','van'],'Opel':['car','van'],'Mercedes-Benz':['car','van'],'Volkswagen':['car','van'],'Nissan':['car','van'],'Toyota':['car','van']}
for x in D['anfac']:
    m=next((v for a,v in AB.items() if a in x['w']),None)
    if m: add('ESP',m+('' if m in('SEAT','Cupra','Ebro','Hispano Suiza') else ' (Spain)'),x['w'],'Vehicle maker' if m in('SEAT','Cupra','Ebro','Hispano Suiza') else 'Importer or national branch',T_.get(m,['car']),'ANFAC')
add('ESP','Volvo Trucks (Spain)','https://www.volvotrucks.es','Importer or national branch',['truck'],'ANFAC')
# ---- Germany, Italy, France
from join_big import lists,germany2; lists(add); germany2(add)
# ---- Wikidata, all countries
WC=dict(car=['car'],truck=['truck'],bus=['bus'],coach=['bus'],minibus=['bus'],trolleybus=['bus'],motorcycle=['moto'],moped=['moped'],scooter=['moped'],bicycle=['bike'],ebike=['bike'],tractor=['agri'],agri=['agri'],agri2=['agri'],combine=['agri'],heavy=['off'],excavator=['off'],forklift=['off'],loader=['off'],crane=['off'],mcrane=['off'],trailer=['trailer'],trailer2=['trailer'],semi=['trailer'],caravan=['trailer'],van=['van'],lcv=['van'],fire=['truck'],cv=['truck'],microcar=['quad'],quad=['quad'],atv=['quad'],rv=['car'],ambulance=['van'],**{'i:agri':['agri'],'i:bicycle':['bike']})
SK=re.compile(r'transport company|dealer|rental|racing team|museum|insurance|car wash|elefante|taxi|sharing|ammunition|motorsport|formula|operator|retailer|magazine|driving school|bank|leasing|person|racing',re.I)
for x in W:
    if x['end'] or not x['w'] or not x['l'] or len(x['iso'])!=1 or re.match(r'Q\d+$',x['l']) or SK.search((x['d'] or '')+' '+x['l']): continue
    c=sorted({z for t in x['t'] for z in WC.get(t,[])}); ln=x['l'].lower(); d=(x['d'] or '').lower()
    if 'motorcycle' in ln+d: c=sorted(set(c)|{'moto'})
    if re.search(r'\bbus|coach',d): c=sorted(set(c)|{'bus'})
    if re.search(r'truck',d): c=sorted(set(c)|{'truck'})
    if 'k:car' in x['t'] and not c: c=['car']
    kd='Parts and systems maker' if {'k:supplier','i:supplier','tire','part'}&set(x['t']) and not(set(x['t'])&{'car','truck','bus','k:car'}) else 'Vehicle maker' if c else 'Other company of the industry'
    add(x['iso'][0],re.sub(r' (vehicles|motorcycles)$','',x['l']),x['w'][0],kd,c,'Wikidata',['tyres'] if 'tire' in x['t'] else [])
# ---- by hand, checked on their own pages
M=json.load(open('manual.json')) if __import__('os').path.exists('manual.json') else []
for m in M: add(*m)
# Spain, Portugal and China: distributors, dealers, body makers, makers of parts and workshop equipment, each page opened
KI=dict(D='Distributor or dealer',P='Parts and systems maker',W='Workshop tools and diagnostics',V='Vehicle maker',B='Body and trailer maker',I='Importer or national branch',O='Other company of the industry')
hst=lambda u:u if re.search('tapasfair.com|treder.org.tr|tietopalvelu.ytj.fi|registar-|data.gov.hr|dzm.gov.hr|paapam.com/members|slacma.lk/members|scmta.org.sg/members|akab.kz/members|kazautoprom.kz/ru/members|uzavtosanoat.uz/companies|favenpa.org/images|cadam.com.py/institucional|aidva.org/miembros|asalve.org/socios|aseicar.org/asociados|ahdiva.org/socios|aivemacr.com/quienes|adap.com.pa/sobre|autozum.at/de|lammashow.com/exhibitors|cvshow.com/exhibitors|hubj2c.com/equipauto|feriazaragoza.es/(?:en/)?fima-agricola/|catalogo.eicma.it/Espositore|ausstellerverzeichnis.nufam.de/vis|exhibitors.iaa-mobility.com/exhibitordirectory|automechanikaistanbulplus.com/participants|catalogo.fieragricola.it/it/companies|ifema.es/fiaa/expositores/catalogo|foiredelibramont.com/exposants|johannesburg/en/Exhibitors/2026|frankfurt.com/frankfurt|dubai/en/exhibitor-list.detail|birmingham/en/exhibitors-products1.detail|kualalumpur/en/exhibitor-search.detail|shanghai/en/exhibitor-search.detail|ifema.es/en/motortec/exhibitor-catalogue|autopromotec.com/en/catalogo|feriazaragoza.es/smopyc/expositores|eima.it/en/catalogo.php|iaa-transportation/exhibitor-directory|figa.gesferia.com/catalogos|autocar-expo.com/fr/visiter|expomecanica.pt/pt/lista|feriavalladolid.com/agraria/expositores|compusystems.com/servlet|hdaw2027.smallworldlabs.com/co|cubatramite.com/|sime.cu/gesime|bgs.is/is/um-bgs',u or '') else re.sub(r'^www\.','',re.sub(r'^https?://','',u or '').split('/')[0].lower())
HV={(x['cc'],hst(x['w'])):x for x in O.values() if x['w']}; same=0
for l in [*open('iberia.txt'),*open('china.txt'),*open('first.txt')]:
    cc,n,w,k,c,h=l.rstrip('\n').split('|'); q=HV.get((cc,hst(w))) if w else None
    if q:   # already in the list of an association: only the missing vehicles are added
        same+=1
        for z in filter(None,c.split(',')): q['cats'].setdefault(z,'Company website') if isinstance(q['cats'],dict) else None
        if k in 'DBW' or cc in('CZE','CYP','POL','GBR','NLD','ROU','HUN','SVK','SWE','TUR','IND','USA','JPN','KOR','BRA','MEX','ZAF','MAR','AUS','CAN','ARG','CHE','FIN','NOR','DNK','GRC','IRL','CHL','COL','PER','ECU','URY','UKR','SRB','SVN','EST','LVA','LTU','THA','IDN','MYS','VNM','PHL','SAU','ARE','ISR','EGY','TUN','DZA','NZL','RUS','PAK','BGD','LKA','SGP','KAZ','UZB','AZE','GEO','VEN','BOL','PRY','GTM','BLZ','SLV','HND','NIC','CRI','PAN','DOM','CUB','ISL','LUX','MLT','MDA','MKD','MNE','ARM') and k!='O': q['kind']=KI[k]
        if cc in('CZE','CYP','POL','GBR','NLD','ROU','HUN','SVK','SWE','TUR','IND','USA','JPN','KOR','BRA','MEX','ZAF','MAR','AUS','CAN','ARG','CHE','FIN','NOR','DNK','GRC','IRL','CHL','COL','PER','ECU','URY','UKR','SRB','SVN','EST','LVA','LTU','THA','IDN','MYS','VNM','PHL','SAU','ARE','ISR','EGY','TUN','DZA','NZL','RUS','PAK','BGD','LKA','SGP','KAZ','UZB','AZE','GEO','VEN','BOL','PRY','GTM','BLZ','SLV','HND','NIC','CRI','PAN','DOM','CUB','ISL','LUX','MLT','MDA','MKD','MNE','ARM') and h and not q['what']: q['what']=h.split(',')
        continue
    add(cc,n,w,KI[k],[z for z in c.split(',') if z],'Finnish business register' if 'ytj.fi' in w else 'PAAPAM' if 'paapam.com/members' in w else 'SLACMA' if 'slacma.lk/members' in w else 'SCMTA' if 'scmta.org.sg/members' in w else 'AKAB' if 'akab.kz/members' in w else 'KazAutoProm' if 'kazautoprom.kz/ru/members' in w else 'Uzavtosanoat' if 'uzavtosanoat.uz/companies' in w else 'FAVENPA' if 'favenpa.org/images' in w else 'CADAM' if 'cadam.com.py/institucional' in w else 'AIDVA' if 'aidva.org/miembros' in w else 'ASALVE' if 'asalve.org/socios' in w else 'ASEICAR' if 'aseicar.org/asociados' in w else 'AHDIVA' if 'ahdiva.org/socios' in w else 'AIVEMA' if 'aivemacr.com/quienes' in w else 'ADAP' if 'adap.com.pa/sobre' in w else 'BGS' if 'bgs.is/is/um-bgs' in w else 'AutoZum' if 'autozum.at/de' in w else 'LAMMA' if 'lammashow.com/exhibitors' in w else 'Commercial Vehicle Show' if 'cvshow.com/exhibitors' in w else 'Automechanika Frankfurt 2026' if 'frankfurt.com/frankfurt' in w else 'Automechanika Dubai' if 'dubai/en/exhibitor-list.detail' in w else 'Automechanika Birmingham' if 'birmingham/en/exhibitors-products1.detail' in w else 'Automechanika Kuala Lumpur' if 'kualalumpur/en/exhibitor-search.detail' in w else 'Automechanika Shanghai 2026' if 'shanghai/en/exhibitor-search.detail' in w else 'Motortec' if 'ifema.es/en/motortec/exhibitor-catalogue' in w else 'Autopromotec 2025' if 'autopromotec.com/en/catalogo' in w else 'SMOPYC' if 'feriazaragoza.es/smopyc/expositores' in w else 'EIMA 2026' if 'eima.it/en/catalogo.php' in w else 'IAA Transportation 2026' if 'iaa-transportation/exhibitor-directory' in w else 'ExpoBus Iberia 2025' if 'figa.gesferia.com/catalogos' in w else 'Autocar Expo' if 'autocar-expo.com/fr/visiter' in w else 'expoMecânica' if 'expomecanica.pt/pt/lista' in w else 'Agraria 2025' if 'feriavalladolid.com/agraria/expositores' in w else 'EICMA 2026' if 'catalogo.eicma.it/Espositore' in w else 'NUFAM 2025' if 'ausstellerverzeichnis.nufam.de/vis' in w else 'IAA Mobility 2025' if 'exhibitors.iaa-mobility.com/exhibitordirectory' in w else 'Automechanika Istanbul 2026' if 'automechanikaistanbulplus.com/participants' in w else 'Fieragricola 2026' if 'catalogo.fieragricola.it/it/companies' in w else 'FIAA 2026' if 'ifema.es/fiaa/expositores/catalogo' in w else 'Foire de Libramont 2026' if 'foiredelibramont.com/exposants' in w else 'Automechanika Johannesburg 2026' if 'johannesburg/en/Exhibitors/2026' in w else 'FIMA 2026' if 'fima-agricola/' in w else 'Equip Auto Maroc-MAT' if 'equipauto-maroc' in w else 'Equip Auto Paris 2025' if 'hubj2c' in w else 'Heavy Duty Aftermarket Week' if 'compusystems.com/servlet' in w or 'hdaw2027.small' in w else 'Foreign Trade Chamber of Bosnia and Herzegovina' if 'registar-kompanija' in w else 'Institute for Standardization of Bosnia and Herzegovina' if 'isbih.gov' in w else 'Croatian Standards Institute' if 'data.gov.hr' in w else 'State Office for Metrology of Croatia' if 'dzm.gov.hr' in w else 'Company website' if w else 'Press list of importers' if cc=='CYP' else 'AutoSAP' if cc=='CZE' else 'NHTSA register',h.split(','))
print('By hand, already in the list',same)
L=list(O.values()); json.dump(L,open('raw/all.json','w'),ensure_ascii=False,indent=0)
c=collections.Counter(x['cc'] for x in L); print(len(L),c.most_common(25)); print([ (k,c[k]) for k in('ALA','ALB','AND','AUT','BLR','BEL','ESP')]); print(collections.Counter(x['kind'] for x in L if x['cc'] in('ESP','AUT')))
