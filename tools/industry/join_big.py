"""Germany, Italy and France: the member lists of the associations. Uses add() of join.py."""
import json,re
def lists(add):
    D=json.load(open('raw/dirs2.json')); R=json.load(open('raw/dirs3.json')); KD=dict(V='Vehicle maker',B='Body and trailer maker',P='Parts and systems maker',W='Workshop tools and diagnostics',I='Importer or national branch',O='Other company of the industry',D='Distributor or dealer')
    ok=lambda w:w and 'localhost' not in w and '@' not in w and '.' in w
    for l in open('big.txt'):
        cc,n,w,k,c,h=l.rstrip('\n').split('|'); add(cc,n,w,KD[k],c.split(','),'Company website',h.split(','))
    NO=re.compile(r'bank|assuranc|cr[eé]dit|mutuel|insurance|banca|ricambi in|unigrains|totalenergies|codinf|leasing',re.I)
    # Germany: importers, motorcycles, bicycles, car industry of Thuringia, VDMA
    B={'abarth':'Abarth','alfaromeo':'Alfa Romeo','alpinecars':'Alpine','byd':'BYD','cadillac':'Cadillac','changan':'Changan','chevrolet':'Chevrolet','citroen':'Citroën','dacia':'Dacia','dsauto':'DS','fiat.de/prof':'Fiat Professional','fiat.de':'Fiat','geely':'Geely','genesis':'Genesis','ora-motor':'GWM Ora','honda':'Honda','hyundai':'Hyundai','ineos':'Ineos Grenadier','isuzu':'Isuzu','jacmotors':'JAC','jaguar':'Jaguar','jeep':'Jeep','kgmauto':'KGM','kia.com':'Kia','lancia':'Lancia','landrover':'Land Rover','leapmotor':'Leapmotor','lexus':'Lexus','lynkco':'Lynk & Co','maserati':'Maserati','maxus':'Maxus','mazda':'Mazda','mgmotor':'MG','mitsubishi':'Mitsubishi Motors','nio.com':'NIO','nissan':'Nissan','omoda':'Omoda and Jaecoo','peugeot':'Peugeot','polestar':'Polestar','renault.de':'Renault','renault-trucks':'Renault Trucks','scania':'Scania','seat.de':'SEAT','cupra':'Cupra','skoda':'Škoda','subaru':'Subaru','suzuki':'Suzuki','togg':'Togg','toyota':'Toyota','vinfast':'VinFast','volvocars':'Volvo Cars','xpeng':'XPENG'}
    T={'Renault Trucks':['van','truck'],'Scania':['truck','bus'],'Fiat Professional':['van'],'Isuzu':['van'],'Maxus':['car','van'],**{b:['car','van'] for b in('Citroën','Nissan','Peugeot','Renault','Toyota')}}
    for x in D['vdik']:
        b=next((v for a,v in B.items() if a in x['w']),None)
        if b: add('DEU',b+' (Germany)',x['w'],KD['I'],T.get(b,['car']),'VDIK',['cars'] if 'car' in T.get(b,['car']) else [])
    MP='Derbi Gilera Kymco NIU Peugeot Piaggio SYM Vespa'.split(); MM='Aprilia,Benda,CFMOTO,Ducati,GasGas,Harley-Davidson,Honda,Husqvarna,Hyosung,Kawasaki,KTM,Moto Guzzi,Royal Enfield,Suzuki,Triumph,TVS Motor,VOGE,Yamaha,Zero Motorcycles Europe'.split(',')
    for x in D['ivm']:
        n=x['n']
        if n in('Belray','IPONE','Meneks','Louis','Norton Motorcyles','Mizu','Langenscheidt'): continue
        if n in MP+MM: add('DEU',n+(' motorcycles' if n in('Honda','Suzuki','Peugeot') else '')+' (Germany)',x['w'],KD['I'],['moto']+(['moped'] if n in MP else []),'IVM',['motorcycles','scooters'][:2 if n in MP else 1])
        elif n!='BMW Motorrad': add('DEU',n,x['w'],KD['P'],['moto'],'IVM',['motorcycle parts and equipment'])
    ZB='antric bbf canyon ca-go cip coboc coolmob diamant feldmeier fischer hase- hase. hpvel velotech kalkhoff kettler lion-bikes nicolai pfiff prophete puky radkutsche raymon rebike r-m.de rose rotwild schindelhauer standert stevens technibike utopia waldbike winora zweirad-union'.split(); ZS=re.compile(r'consax|dekra|dienstrad|recycling|alteos|legal|jobrad|muecon|digitale|qima|treo|t[üu]v|bico|zeg|bootcamp|hub|velotech\.de|traffic|coleo|bidex',re.I); FO=re.compile(r'B\.? ?V\.?$|BVBA|Sweden|\bAS$|LLC|S\.L\.U|Austria|woom|KTM|Scott|Pletscher|Netherlands|\bLtd|DT Swiss|Specialized|Cannondale|Shimano|Yamaha|Kenda|Bafang|Sram|Suntour|Alps Alpine|Panasonic',re.I)
    for x in D['ziv']:
        n=x['n']
        if not ok(x['w']) or ZS.search(n+x['w']): continue
        mk=D['ziv'].index(x)<51; add('DEU',n.replace('R Raymon','R Raymon'),x['w'],KD['I'] if FO.search(n) else KD['V'] if mk else KD['P'],['bike'],'ZIV',['bicycles'] if mk else ['bicycle parts and equipment'])
    for i,x in enumerate(D.get('thu2',[])):
        if i<57 and not re.search('ITS mobility|MAGNETWORLD',x['n']) or re.search('BELL Equ|BINZ|HAKO|LINDIG',x['n']): add('DEU',x['n'],x['w'],KD['P'],(),'automotive thüringen')
    try: V=json.load(open('raw/vdma.json'))
    except FileNotFoundError: V=[]
    SKV=re.compile(r'BOEHLERIT|CNC-Tech|CSP Int|Docufy|Durwen|EMAG|ESAB|Gates|IGEMA|Konvekta KKI|LACOS$|MWS|NACHI|NODE|Oceaneering|Outotec|PartSpace|Rinstrum|Rose Sys|SAV GmbH|Scheuch|Schwamborn|SHW Stor|Starrag|SYNAOS|TADUS|WIPOTEC|Kinexon|HEben|INTERKAT|Verzahn|MISCHT|Industriean|Industrial Dr|Monitoring|Kendrion|Jungheinrich (?!AG)|Liebherr-Int|KION|MAN SE|Daimler|Rolls-Royce Solutions Magd|HAWE (?:Micro|Alten)|CLAAS E|FAYAT|Freudenberg|Stauffenberg|SEKA|FireDos|EAW|Kröger|Berges|KIEKERT|VDMA|OZKAN|Air Filtration|Service \\& Par|Morath|abaut|talpa|Logistik',re.I)
    VV=re.compile(r'AGCO|AMAZONEN|Ankona|Atlas Wey|Bergmann|BOMAG|CLAAS V|Clark|Daimler|EMPL|Genkinger|GHH|Güttler|HORSCH|Hydrema|Jäkel|Kersten|Komatsu|Kotte|Krampe|Bernard Kr|KUBOTA|Liebherr|Linde M|Logisnext|Mecalac|Oehler|Paus|Pöttinger|Rauch|SANY|Schlingm|Schmitz F|Schmotzer|SENNEB|STILL|Tigges|Toyota|Treffler|Volvo Con|Weidemann|Jungheinrich|ABG',re.I)
    for x in V:
        if SKV.search(x['n']): continue
        h={k:v for k,v in x['h'].items() if v>=2}
        if x['st'].startswith('200') and x['c']=='Deutschland' and sum(x['h'].values())>=4 and max(x['h'].values())>=3 and set(h)&{'agri','off','truck'}: add('DEU',x['n'],x['w'],KD['V'] if VV.search(x['n']) else KD['P'],[k for k in h],'VDMA')
    # Italy
    VH=re.compile(r'LAMBORGHINI|PININFARINA GMBH|ATS -|DR AUTOM|FERRARI SPA|MENARINI|TECNOBUS|RAMPINI|PIAGGIO|DALLARA|LAIKA|CPS'); PT=re.compile(r'ASSALI|BPW|JOST|KNORR|SAF HOLL|ASPOECK|PASTORE & LOMB|PLASTOBLOK|DHOLLANDIA|ANTEO|INTERPUMP|GUIDOSIMPLEX|ORLANDI|ROYAL PLASTIC|ZANOTTI|OLEODINAMICA|FURGOKIT|ISOKIT|GENERAL SERVICE|COMAC'); GR=re.compile(r'\bGRU|FASSI|PALFINGER|HIAB|PM OIL|CORMACH|VICTOR|COMAC'); PL=re.compile(r'CTE|ISOLI|MULTITEL|PLATFORM|PALAZZANI|SOCAGE|HAULOTTE|HINOWA|GSR'); TR=re.compile(r'RIMORCHI|TRAILERS|MENCI|OMT|KOEGEL|KAESS|SCHMITZ|ROLFO|COMETTO|ALKOM|TMT|PEZZAIOLI|OFFICINE CRISTALLO|OFFICINE CARRA|ACERBI|OVID'); EC=re.compile(r'FARID|ECOLOGICA|AEBI|GILETTA|CAPPELLOTTO|MAZZOCCHIA|MORO|DULEVO|RAVO|TENAX|LADURNER|NORD ENG|KAERCHER|ORMET')
    for x in R['anfia']:
        w=x['w']; m=x['m'].lower()
        if not w and m and not re.search(r'pec|legalmail|gmail|libero|postatel|tiscali|aptiv',m): w='https://www.'+m
        if not ok(w) or NO.search(x['n']): continue
        if x['c'] and x['c'].lower() not in('it','italia'): continue
        n=x['n']; c=[];h=[]
        if x['k'].startswith('Costr'):
            if PT.search(n): k='P'; c=['truck','trailer'] if not re.search('GUIDO|FURGO|ISOKIT|GENERAL',n) else ['van']
            elif VH.search(n): k='V'; c=['bus'] if re.search('MENAR|TECNOB|RAMPI',n) else ['trailer','car'] if 'LAIKA' in n else ['car']
            elif GR.search(n): k='B'; c=['truck']; h=['loader cranes']
            elif PL.search(n): k='B'; c=['truck','off']; h=['access platforms']
            elif EC.search(n): k='B'; c=['truck','off']; h=['refuse trucks and sweepers']
            elif TR.search(n): k='B'; c=['trailer']; h=['trailers']
            else: k='B'; c=[]
        else: k='P' if x['k']=='Componenti' else 'O'; c=['car'] if k=='O' else []; h=['car design and engineering'] if k=='O' else []
        add('ITA',n,w,KD[k],c,'ANFIA',h)
    A=re.compile(r'trattor|trattric',re.I); FP=[('tractors',r'^trattor(?!.*port)|^trattric'),('farm trailers',r'^rimorchi|spandiliq|spandilet'),('tillage and sowing machines',r'aratr|erpic|zappatr|ripunt|coltivat|semin|fresatr|vangat|lavorazione del terreno|frangizoll|trapiant'),('crop sprayers',r'irror|atomizz|solforat|polverizz'),('harvesting machines',r'raccog|mietit|falcia|rotoimb|presse|vendemmi|scavaracc|ranghin|voltafien'),('mulchers and shredders',r'trinci|cippatr|biotritur'),('garden and forestry machines',r'rasaerb|decespug|motoseg|tosaerb|tagliaerb|forest|motozapp|motocolt'),('loaders and handling machines',r'caricator|elevator|sollevat|movimentat|escavator|terne'),('irrigation machines',r'irrigaz|irrigat'),('spreaders',r'spandiconc')]
    for x in R['feder']:
        w=x['w'] or ('https://www.'+x['m'] if x['m'] and not re.search('pec|gmail|libero|tiscali|legalmail',x['m']) else '')
        if not ok(w): continue
        s=[l for l,p in FP if any(re.search(p,y,re.I) for y in x['p'])]; co=x['a']==['COMACOMP'] or not s
        add('ITA',x['n'],w,KD['P'] if co else KD['V'],['agri']+(['off'] if 'loaders and handling machines' in s and not co else []),'FederUnacoma',s if s and not co else ['components for farm machines'])
    QC=re.compile(r'AIXAM|CASALINI|LIGIER|MICROLINO|ESTRIMA|TAZZARI|XEV|GREENKAR|SILENCE'); MC=re.compile(r'BENELLI|BETAMOTOR|DUCATI M|FANTIC|ITALJET|M\.B\.M|MBP|MOTO MORINI|MV AGUSTA|PIAGGIO|SWM|TM MOTO|VALENTINO|ASKOLL|WOTTAN|PEUGEOT MOTO|KTM|KAWASAKI|HARLEY|HONDA|BMW|SUZUKI|TRIUMPH|YAMAHA|ZERO|SANYANG|TVS|NIU|BOMBARDIER|ROYAL'); IM=re.compile(r'AIXAM|LIGIER|MICROLINO|SILENCE|WOTTAN|PEUGEOT|KTM|KAWASAKI|HARLEY|HONDA|BMW|SUZUKI|TRIUMPH|YAMAHA|ZERO MOTO|SANYANG|TVS|NIU |BOMBARDIER|CANYON|SCOTT|SPECIALIZED|LOOK|SCHWALBE|BOSCH|MBP')
    BC=re.compile(r'cicl|bici|bike|bottecchia|campagnolo|colnago|de rosa|wilier|canyon|scott|specialized|look|selle|fulcrum|miche|atala|vittoria|schwalbe|montana|lombardo|masciaghi|denver|decathlon|santini|joyson|alpina|zehus|oli ebike|five|velomarche|pelpi|vp italy',re.I); SKI=re.compile(r'BANCA|AGOS|FINDOM|EXPO|T[ÜU]V|HOMOLOG|REPOWER|RIDEMOVI|COOLTRA|COMMODIT|BEMATRIX|CONCRETE|GROUPE PSA|DR ITALIA|RABITTI|ENABLIA|AXD|PADANA|WORLD DIM|CETOC')
    for x in D['ancma']:
        n=x['n']; w=x['w']
        if not ok(w) or SKI.search(n): continue
        t=x['t'].split('Contattaci')[0]; b=bool(BC.search(n) or re.search(r'Prodotti:.*(bici|cicl)',t,re.I)); mo=bool(MC.search(n) or re.search(r'Prodotti:.*(moto|scooter)',t,re.I)); q=bool(QC.search(n)); mk=q or MC.search(n) or re.search(r'Prodotti:[^.]{0,60}\b(biciclette|e-?bikes?|velocipedi)\b',t,re.I)
        add('ITA',n,w,KD['I'] if IM.search(n) else KD['V'] if mk else KD['P'],['quad'] if q else (['moto'] if mo else [])+(['bike'] if b else []) or ['moto'],'ANCMA',['quadricycles'] if q else (['motorcycles'] if MC.search(n) else ['bicycles']) if mk else ['two-wheeler parts and equipment'])
    # France
    for x in D['fiev']:
        if ok(x['w']) and not re.search(r'capgemini|rockwell|proplaque|zifort|safe-demo|prooftag|interactions|segula',x['w']): add('FRA',re.sub(r' \((GROUPE|Pacific|SCHERD|NIPPON|KYB).*| - Fiev.*','',x['n']),x['w'],KD['W'] if re.search(r'CAPELEC|CLAS$|LAUNCH|MAHA|RAV |TEXA|FACOM|DECKER|ACTIA',x['n']) else KD['P'],(),'FIEV')
    FF=[('tractors','traction'),('farm trailers','transport'),('loaders and handling machines','manutention'),('tillage machines','travail du sol'),('sowing machines','semis'),('spreaders','fertilisation'),('crop sprayers','protection des cultures'),('harvesting machines','récolte'),('garden machines','jardins'),('forestry machines','forestiers'),('vineyard machines','viticoles'),('irrigation machines','irrigation'),('livestock equipment','zootech')]; FCP=re.compile(r'composants|roulants|cabines|transmissions|attelage|numériques|hydraul',re.I)
    for x in json.load(open('raw/axema.json')):
        if not ok(x['w']) or NO.search(x['n']+' '+x['w']): continue
        s=[l for l,k in FF if any(k in y for y in x['p'])]; co=not s and any(FCP.search(y) for y in x['p']) or re.search(r'TYRE|BKT|MICHELIN|JANTES|ESSIEUX|BPW|HYDAC|HIFI|ELOBAU|STARCO|YOKOHAMA|TITAN|POCLAIN|HYDROKIT|LECHLER|TEEJET|VERINS|GEARBOX|ACTIA|PNEUM',x['n'],re.I)
        im=re.search(r'\bFRANCE\b|DISTRIBUTION',x['n']) and not re.search('KUHN|JOHN',x['n']); add('FRA',re.sub(r'\s*\(.*|\s+Fournisseur.*|\s+Manufacturer.*|\s+Fabrication.*| Groupe STERENN| Constructions M.*','',x['n']).strip(' -'),x['w'],KD['P'] if co else KD['I'] if im else KD['V'] if s else KD['O'],['agri'],'AXEMA',['components for farm machines'] if co else s[:5])
    try: E=json.load(open('raw/evolis_h.json'))
    except FileNotFoundError: E=[]
    for x in E:
        if not re.search('DIAMANTES|EMAG|CDE E|HENNIG|COUP ECO|ELHYTE|POWERCHARGE|LIEBHERR|GH FRANCE|AMCS|LEMAN',x['n']): add('FRA',x['n'],x['w'],KD['V'] if x['v'] else KD['P'],['off'],'Evolis',['construction and handling machines'] if x['v'] else ['parts for construction machines'])

def germany2(add):
    """Distributors, dealers of machines, workshop equipment, caravans and tuning of Germany."""
    O=json.load(open('raw/de2.json')); D_='Distributor or dealer'; W_='Workshop tools and diagnostics'; P_='Parts and systems maker'
    TR=re.compile(r'winkler|besko|europart|hofmei|leven|lkw-teile|nart24|ntec|wpk|schirmbeck|heil-und|hattingen|pe\.de|profi-parts|federn-oss|brechmann|templin'); NM={'topran.de':'Topran (Hans Pries)','allianceautomotive.de':'Alliance Automotive Group Germany','weltderautoteile.de':'Wacker + Döbler','goehrum.de':'Göhrum Fahrzeugteile','emmy-klooss.de':'Emmy Klooss Fahrzeugteile','ft-hattingen.de':'Fahrzeugtechnik Hattingen','nart24.de':'Nart Nutzfahrzeugtechnik','mafi-kfz.de':'MAFI Kfz-Teile','dasis.de':'Dasis','wm.de':'WM SE'}
    for x in O['gva']:
        d=re.sub(r'^https?://(www\.)?','',x['w']).split('/')[0]
        if len(x['n'])<3 or 'carglass' in d or d in('hartje.de','matthies.de','winkler.de','europart.net','stahlgruber.de'): continue
        w='' if d.endswith(':') or not d else x['w']; t=['truck','trailer','bus'] if TR.search(d) else ['bus'] if 'hattingen' in d else ['car','van']
        mk=d in('topran.de','diederichs.com','pe.de','paul-schmidt.de','menbaa.de','heinzmann-autotechnik.de'); add('DEU',NM.get(d,x['n']),w,P_ if d in('diederichs.com','pe.de','topran.de') else D_,t,'GVA',['spare parts'] if mk else ['distributor of spare parts'])
    G={'Baumaschinen und Baugeräte':'construction machines','Arbeitsbühnen':'access platforms','Flurförderzeuge':'forklifts','Bauaufzüge':'building hoists'}; MK=re.compile(r'^(Bergmann Masch|BOMAG|Böcker|CLARK|GEDA|Haulotte|Kässbohrer Gel|PALFINGER PL|RUTHMANN|Wacker Neuson|SENNEBOGEN|Zeppelin R|MOOG|HEMATEC|Jungheinrich|STILL|Linde M|Atlas Masch|WEYCOR|Schäffer|Teupen|Paus|Hermann Paus)',re.I); NAT=re.compile(r'Ahern|Alimak|EP Equip|Epiroc|Infracore|Hyster|JCB|Jekko|JLG|LGMG|MANITOU D|Merlo|Loxam|Boels|KILOUTOU|C\.M\.C|Liebherr|Toyota|Volvo|Komatsu|Kubota|Yanmar|Takeuchi|Bobcat|Doosan|Genie|Terex|Dingli|Sinoboom|Zoomlion|XCMG|SANY|Logisnext|Mecalac|Combilift|Crown|Hangcha|Magni|Snorkel|Skyjack|Hinowa|Socage|Develon',re.I)
    for x in O['bbi']:
        g=[G[z] for z in x['g'] if z in G]
        if not g or re.search(r'Messe|Interim|Lotsen|Eternity|E/D/E|NORDWEST|Galabau|Akademie|Greener|MODULE|Elektro Seeger|Gebr\.? Driss',x['n']) or g==['building hoists'] and 'GEDA' not in x['n']: continue
        add('DEU',x['n'],x['w'],'Vehicle maker' if MK.search(x['n']) else 'Importer or national branch' if NAT.search(x['n']) else D_,['off'],'bbi',g if MK.search(x['n']) else ['sales and rental of '+' and '.join(g)])
    NO=re.compile(r'Verlag|Zeitung|Messe|Werbe|Assekur|Presse|Fachmedien|Media |Marketing GmbH|Marktplatz|Software|Kennzeichen|GoodYear Retail',re.I); MP=dict(Leichtmetall='wheels',Schmieder='wheels',Räder='wheels',Sportauspuff='exhaust systems',Sportschall='exhaust systems',Katalys='exhaust systems',Fahrwerk='suspension',Reifenherst='tyres',Bremsen='brakes',Brems='brakes',Zusatzsteuer='engine electronics',Chiptuning='engine electronics',Lichttechnik='lighting',Turbo='turbochargers',Carbon='body parts',Karosserie='body parts',Pflege='car care',Folie='films')
    for x in O['vdat']:
        if NO.search(x['n']+' '+x['g']): continue
        h=list(dict.fromkeys(v for k,v in MP.items() if k.lower() in x['g'].lower())); add('DEU',re.sub(r',? Inh\..*| – .*| NDL .*','',x['n']),x['w'],P_,['car'],'VDAT',h or ['tuning and accessories'])
    AN={'igema.com':'Igema','rsu.de':'RSU','werkstattservice.gmbh':'WS WerkstattService','eurodft.com':'EuroDFT','xn--ahs-prftechnik-lsb.de':'AHS Prüftechnik','woszidlo.com':'Woszidlo','ath-heinl.de':'ATH-Heinl','avlditest.com':'AVL DiTEST (Germany)','bartecautoid.de':'Bartec Auto ID','balzer-mm.de':'Balzer','autopstenhoj.com':'Autopstenhoj','betz-werkstatttechnik.de':'Betz Werkstatttechnik','bodi-data.de':'Bodi-Data','bmtest.dk':'BM Test Equipment','boxenteam.com':'Boxenteam','cartesy.de':'Cartesy','cemb.com':'Cemb (Germany)','consul-gmbh.com':'Consul','coonrapids.de':'Coon Rapids','cosber.de':'Cosber Europe','flaco.de':'Flaco','haweka.com':'Haweka','haweka-glauchau.de':'Haweka Glauchau','herrmann-lifts.com':'Herrmann lifts','heka-online.de':'Heka','hedson.com':'Hedson','hofmann-megaplan.com':'Hofmann Megaplan','hunter.com':'Hunter Engineering (Germany)','jab-becker.de':'J.A. Becker & Söhne','katec.de':'Katec','knestel.de':'Knestel','landerer-werkstatt-technik.de':'Landerer','longus.de':'Longus','omerlift.de':'Omer Deutschland','rapid-group.de':'Rapid Group','hebebuehne24.de':'Hebebuehne24','rotarylift.com':'Rotary','ryme.com':'Ryme (Germany)','saxon-junkalor.de':'Saxon Junkalor','tachocontrol.de':'Tachocontrol','s-tec-germany.de':'s.tec Germany','sensors-inc.com':'Sensors','saxon.de':'','sherpa.de':'Sherpa Autodiagnostik','sintron.net':'Sintron','snapon-totalshopsolutions.com':'Snap-on Total Shop Solutions','tauchnitz.de':'Tauchnitz','tecservice360.com':'TecService360','tecalliance.net':'TecAlliance','twinbusch.de':'Twin Busch','truckcon.de':'Truckcon','vsgdover.com':'Vehicle Service Group','waeco.com':'Waeco','wmswagner.de':'WMS Wagner','wow-portal.com':'WOW! Würth Online World','haynespro.com':'HaynesPro','herthundbuss.com':'Herth+Buss','heil-kfzteile.de':'Heil Kfz-Teile','infinitytechworks.com':'Infinity TechWorks'}
    TK={'igema.com','truckcon.de','heka-online.de','katec.de','consul-gmbh.com','herrmann-lifts.com','flaco.de','eurodft.com'}
    for x in O['asa']:
        d=re.sub(r'^https?://(www\.)?','',x['w']).split('/')[0].lower(); n=AN.get(d)
        if n: add('DEU',n,x['w'],P_ if d=='herthundbuss.com' else D_ if d=='heil-kfzteile.de' else W_,['car']+(['truck'] if d in TK else []),'ASA',['electrical parts'] if d=='herthundbuss.com' else ['workshop equipment and tools'])
    CN={'bimobil':'Bimobil','concorde':'Concorde','cs-reise':'CS Reisemobile','euramobil':'Eura Mobil','frankia':'Frankia','hobby':'Hobby','knaus':'Knaus','la-strada':'La Strada','lmc':'LMC','morelo':'Morelo','niesmann':'Niesmann+Bischoff','phoenix':'Phoenix Reisemobile','poessl':'Pössl','robeta':'Robeta','sunlight':'Sunlight','tabbert':'Tabbert','weinsberg':'Weinsberg','westfalia':'Westfalia','wingamm':'','woelcke':'Woelcke','hymer':'Hymer','reimo':'Reimo','forster':'Forster','carado':'Carado','laika':'','volkner':'Volkner Mobil','vario':'Variomobil'}
    for x in O['civd']:
        n=next((v for k,v in CN.items() if k in x['w'].lower()),None)
        if n: add('DEU',n,x['w'],'Vehicle maker',['car','trailer'] if n in('Hobby','Knaus','LMC','Hymer','Tabbert','Weinsberg') else ['car'],'CIVD',['motorhomes','caravans'] if n in('Hobby','Knaus','LMC','Hymer','Tabbert','Weinsberg') else ['motorhomes'])
    for l in open('de3.txt'):
        n,w,k,c,h=l.rstrip('\n').split('|'); add('DEU',n,w,dict(D=D_,P=P_,W=W_,V='Vehicle maker',B='Body and trailer maker',I='Importer or national branch')[k],c.split(','),'Company website',h.split(','))
