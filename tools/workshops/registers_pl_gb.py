"""Poland and the United Kingdom, official lists: tachograph workshops of Poland (GUM), MOT test stations of Great Britain (DVSA) and tachograph centres of Northern Ireland (DVA),
and the workshops that four Polish networks show on their own pages. Names of persons, phones and emails are left out.
python3 registers_pl_gb.py <folder with gum_places.json, mot.csv, ni.json, nets.json>   Run after by_hand.py"""
import csv,json,re,sys,os
RAW=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__)); D=H+'/../../data/workshops/'; I=json.load(open(D+'index.json'))
nz=lambda t:re.sub(r'\W','',t.lower())
# ---- names of persons
PF='Adam|Adrian|Agata|Agnieszka|Albert|Aleksander|Aleksandra|Alfred|Alicja|Alina|Alojzy|Ambroży|Anatol|Andrzej|Aneta|Angelika|Anita|Anna|Antoni|Ariel|Arkadiusz|Arnold|Artur|August|Augustyn|Barbara|Bartłomiej|Bartosz|Beata|Benedykt|Bernard|Błażej|Bogdan|Bogumił|Bogusław|Bogusława|Bolesław|Bożena|Bronisław|Brunon|Cezary|Cyprian|Czesław|Damian|Daniel|Danuta|Dariusz|Dawid|Denis|Dominik|Dorota|Edmund|Edward|Edyta|Elżbieta|Emil|Emilia|Eryk|Eugeniusz|Ewa|Ewelina|Fabian|Feliks|Filip|Franciszek|Fryderyk|Gabriel|Genowefa|Gerard|Gracjan|Grażyna|Grzegorz|Gustaw|Halina|Hanna|Helena|Henryk|Hieronim|Hubert|Ignacy|Igor|Ireneusz|Irena|Iwona|Iwo|Izabela|Jacek|Jadwiga|Jakub|Jan|Janina|Janusz|Jarosław|Jerzy|Joachim|Joanna|Jolanta|Józef|Judyta|Julian|Julia|Juliusz|Justyna|Kacper|Kajetan|Kamil|Kamila|Karol|Karolina|Katarzyna|Kazimierz|Klaudia|Konrad|Krystian|Krystyna|Krzysztof|Leon|Leonard|Leopold|Lesław|Leszek|Lech|Lidia|Lucjan|Lucyna|Ludwik|Łukasz|Maciej|Magdalena|Maksymilian|Małgorzata|Marceli|Marcel|Marcin|Marek|Maria|Marian|Marianna|Mariola|Mariusz|Marlena|Marta|Marzena|Mateusz|Michał|Mieczysław|Mikołaj|Milena|Miron|Mirosław|Mirosława|Monika|Natalia|Nikodem|Norbert|Olaf|Olga|Oliwier|Oskar|Patrycja|Patryk|Paulina|Paweł|Piotr|Przemysław|Radosław|Rafał|Remigiusz|Renata|Robert|Roland|Roman|Ryszard|Sabina|Sebastian|Seweryn|Sławomir|Stanisław|Stefan|Sylwester|Sylwia|Szymon|Szczepan|Tadeusz|Teodor|Teresa|Tomasz|Urszula|Wacław|Waldemar|Walenty|Walerian|Wanda|Wiesław|Wiesława|Wiktor|Wiktoria|Wilhelm|Witold|Władysław|Włodzimierz|Wojciech|Zbigniew|Zdzisław|Zenon|Ziemowit|Zofia|Zygfryd|Zygmunt|Żaneta|Aliaksandr|Oleksandr|Viktor|Ihor|Serhii|Vitalii|Yurii|Rajmund|Rudolf|Ryszarda|Roch|Romuald|Romualda|Dionizy|Donat|Eligiusz|Florian|Gniewko|Heronim|Jeremi|Jędrzej|Kordian|Lubomir|Longin|Marzanna|Natan|Tobiasz|Tymon|Tymoteusz|Wincenty|Wit|Witosław|Zdzisława|Zenona|Jagoda|Kinga|Daria|Dagmara|Bogumiła|Celina|Ilona|Iga|Malwina|Mirella|Regina|Stanisława|Violetta|Wioletta|Weronika'
W1=r"[A-ZĄĆĘŁŃÓŚŹŻ][\w’'\-]+"; SEP=r'(\s*[&,]\s*|\s+[iI]\s+|\s+)'
PER=re.compile(rf"\b(?:{PF})(?:\s+(?:{PF}))?\s+(?!Auto|AUTO|Serwis|SERWIS|Car\b|CAR\b|Truck|TRUCK|Trans|TRANS|Moto|Sp\b|Sp\.){W1}(?:\s*-\s*{W1})?",re.I)
PER2=re.compile(rf"\b{W1}(?:-{W1})?\s+(?:{PF})\b",re.I)
KEEP=re.compile(r'(?i)auto|serwis|service|moto|car\b|cars|truck|trans|mechan|warszt|napraw|blach|lakier|elektr|diesel|opon|wulk|stacja|centrum|garage|tacho|pojazd|usług|handl|firma|zakład|hurt|mobil|bosch|f\.?h\.?u|p\.?h\.?u|przeds|skoda|ford|hydro|klima|turbo|kontrol|diagn|spółka|sp\.')
LEG=re.compile(r"(?i)[,\s\-–]*\b(spółka z ograniczoną odpowiedzialnością|sp\.?\s*z\.?\s*o\.?\s*o\.?|spółka (jawna|cywilna|akcyjna|komandytowa)|spółka|sp\.?\s*[jk]\b\.?|s\.\s?c\.?|s\.\s?a\.|s\.?j\.|w spadku|z o\.?o\.?)(?!\w)")
def pl(n,kind,where):
    n=re.sub(r'\s+',' ',n.replace('„','"').replace('”','"').replace("''",'"').replace('“','"')); 
    for _ in range(3): n=LEG.sub(' ',n)
    for r in (PER,PER2):
        n=r.sub(lambda m:m[0] if len(re.findall(r'\w+',m[0]))<2 else ' ',n)
    n=re.sub(r'"\s*"','',n); n=re.sub(r'\s+',' ',n).replace('" ','" ').strip(' ,.-–&"\'|/();:'); n=re.sub(r'(?i)(\s+(i|&|oraz|-|,|–))+$','',n); n=re.sub(r'\(\s*\)|\s+([,.])',r'\1',n).strip(' ,-–"')
    if n.count('"')%2: n=n.replace('"','')
    g=nz(n)
    if len(g)<3 or re.fullmatch(r'(?i)(firma|zakład|przedsiębiorstwo|p\.?p?\.?h\.?u?\.?|f\.?h?\.?u?\.?|usługi|handel|handlowo|usługowa?|usługowo|handlowa|produkcyjno|wielobranżow[ae]|warsztat|samochodow[ay]|mechanika|pojazdowa|pojazdów|naprawa|samochodów|auto|serwis|nr|\d+|i|w|pas|sc|s|c|\W)(\W+(firma|zakład|przedsiębiorstwo|usługi|handel|handlowo|usługow[ao]|usługowe|handlowa|handlowe|produkcyjno|wielobranżow[ae]|i|\W))*',n) and re.sub(r'\W','',n).lower() not in ('autoserwis',): return f'{kind}, {where}'
    if re.search(rf'(?i)(^|\W)({PF})(\W|$)',n) and not KEEP.search(n) : return f'{kind}, {where}'
    return ' '.join('-'.join(z.capitalize() if z.isupper() and (len(re.sub(r'\W','',z))>4 or re.sub(r'\W','',z) in('AUTO','CAR','CARS','BENZ','MOTO','TIR')) and '.' not in z else z for z in w.split('-')) for w in n.split())[:80]
GF='John|James|David|Paul|Peter|Mark|Stephen|Steven|Steve|Andrew|Michael|Mike|Robert|Bob|William|Bill|Richard|Thomas|Tom|Tony|Anthony|Christopher|Chris|Colin|Alan|Allan|Brian|Kevin|Keith|Graham|Ian|Neil|Martin|Simon|Philip|Phil|Stuart|Stewart|Barry|Gary|Garry|Derek|Dennis|Geoffrey|Geoff|George|Gordon|Harry|Jack|Jason|Jonathan|Kenneth|Ken|Lee|Malcolm|Matthew|Nigel|Patrick|Raymond|Ray|Roger|Ronald|Roy|Russell|Sean|Shaun|Terence|Terry|Trevor|Wayne|Darren|Daniel|Adam|Craig|Dean|Edward|Eric|Frank|Fred|Gareth|Glenn?|Howard|Hugh|Jeremy|Julian|Justin|Leslie|Les|Mohammed|Mohammad|Muhammad|Nicholas|Nick|Norman|Oliver|Ross|Ryan|Samuel|Sam|Scott|Timothy|Tim|Victor|Alexander|Alastair|Alistair|Duncan|Euan|Fraser|Hamish|Angus|Donald|Douglas|Susan|Margaret|Mary|Linda|Karen|Carl|Clive|Desmond|Gerald|Gerard|Gavin|Karl|Marcus|Maurice|Mervyn|Ralph|Rodney|Stanley|Sydney|Walter'
UKW=re.compile(r"(?i)\b(mots?|motors?|garages?|autos?|cars?|services?|servicing|centre|center|tyres?|testing|test|vehicles?|station|repairs?|engineer\w*|ltd|limited|plc|llp|exhausts?|commercials?|bikes?|motorcycles?|cycles?|automotive|transport|works|workshop|sons?|bros|brothers|trading|sales|group|company|co|council|mechanics?|coaches|bodyshop|body|clutch|trucks?|vans?|racing|performance|specialists?|solutions|supplies|parts|hire|4x4|mechanical|filling|electrical|diesel|autocare|carcare|uk)\b|&| and ")
KWN=[('kwik fit','Kwik Fit',[2,9]),('kwikfit','Kwik Fit',[2,9]),('halfords','Halfords Autocentre',[0]),('ats euromaster','ATS Euromaster',[2]),('national tyre','National Tyres and Autocare',[2]),('protyre','Protyre',[2]),('formula one autocentre','Formula One Autocentres',[0]),('arnold clark','Arnold Clark',[1]),('mr clutch','Mr Clutch',[7]),('sts tyre','STS Tyre Pros',[2]),('hiq','HiQ',[2]),('merityre','Merityre',[2]),("in 'n' out",'In n Out Autocentres',[0]),('in n out','In n Out Autocentres',[0]),('evans halshaw','Evans Halshaw',[1]),('bristol street motors','Bristol Street Motors',[1]),('lookers','Lookers',[1]),('stoneacre','Stoneacre',[1]),('setyres','Setyres',[2]),('point s','Point S',[2]),('bosch car','Bosch Car Service',[0])]
ACR=set('MOT ATS UK USA ATF AVA IMI AMG UAE ASM ABS AEC AES'.split()); LOW=set('of the and for in at on le en by under upon'.split())
def cw(w,first):
    x=re.sub(r"[^A-Za-z]","",w).upper()
    if not x or re.search(r'\d',w) or w!=w.upper() or x in ACR: return w
    if len(x)<=3 and not re.search('[AEIOU]',x) and x not in('ST','MR','DR','RD','MY','BY','TRY','SKY','FLY','MRS','LTD','SHY','WRY','WYE'): return w
    if len(x)==1: return w
    return x.lower() if not first and x.lower() in LOW and len(x)==len(w) else re.sub(r"[A-Z][A-Z'’]*",lambda m:m[0].capitalize(),w)
def cap(s):
    s=re.sub(r'\s*,\s*',', ',s); return ' '.join(cw(w,i==0) for i,w in enumerate(s.split()))
def uk(n,a):
    n=re.sub(r'\s+',' ',n).strip(' .,'); n=re.sub(r'(?i)[,\s]+(ltd|limited|plc|llp)\.?(?=\s*(\(|$))','',n).strip(' ,')
    m=re.match(rf"(?i)(mrs?\.? .*|([a-z]\.? ){{1,3}}[a-z'\-]{{4,}}|({GF})( [a-z]\.?)*( [a-z'\-]+){{1,2}})$",n)
    if m and not UKW.search(n) and not re.search(r'(?i)\w(auto|mot|tyre|garage|motor|car|tech|fit|serv)|auto\w|tech|tyre|garage|motor',n) or len(nz(n))<2: return 'MOT test station, '+a
    m=re.match(r"(?i)(.{2,60}?)\s*(\bt/?a\b|\btrading as\b)\s*(.+)$",n)
    if m: n=m[3].strip(' .:-')
    n=re.sub(r'\s*\([^)]*\b(mr|mrs)\b[^)]*\)','',n,flags=re.I)
    return cap(n)[:80]
def have(cc):
    B=json.load(open(D+cc+'.json')); d={}
    for i,o in enumerate(B['w']): d.setdefault((nz(o[0]),nz(B['p'][o[1]]) if 0<=o[1]<len(B['p']) else ''),[]).append(i)
    return B,d
def base(cc,B): I['c'][cc]=[len(B['w']),[sum(i in o[3] for o in B['w']) for i in range(len(I['v']))],[sum(i in o[4] for o in B['w']) for i in range(len(I['t']))]]
def save(cc,f,rows,label,lic,url,date,B,dup):
    """rows: name, town, address, vehicles, types, network. A workshop that the map already has gets the new kinds of work and is not repeated."""
    P={};N={};O=[];seen=set();same=0
    for n,t,a,v,y,net in rows:
        k=(nz(n),nz(t))
        if k in dup and not n.startswith(('MOT test','Tachograph work','Workshop,')):
            for i in dup[k][:1]:
                o=B['w'][i]; o[3]=sorted(set(o[3])|set(v)); o[4]=sorted(set(o[4])|set(y))
                if net and o[5]<0:
                    if net not in B['n']: B['n'].append(net)
                    o[5]=B['n'].index(net)
            same+=1; continue
        k=(nz(n),nz(t),nz(a))
        if k in seen: continue
        seen.add(k); O.append([n,P.setdefault(t,len(P)),0,v,y,N.setdefault(net,len(N)) if net else -1,'','a'+a])
    O.sort(key=lambda o:o[0].lower()); json.dump(dict(p=list(P),n=list(N),w=O),open(D+'r/'+f+'.json','w'),ensure_ascii=False,separators=(',',':')); print(f,'new',len(O),'already on the map',same,'without name',sum(o[0].startswith(('MOT test','Tachograph work','Workshop,')) for o in O))
    return O,[f,label,lic,url,date]
def total(cc,L):
    c=I['c'][cc]
    for O in L: c[0]+=len(O); c[1]=[z+sum(i in o[3] for o in O) for i,z in enumerate(c[1])]; c[2]=[z+sum(i in o[4] for o in O) for i,z in enumerate(c[2])]
    print(cc,c)
# ---- Poland
B,dup=have('POL'); R=[]
for n,a,t in json.load(open(RAW+'/gum_places.json')):
    a=re.sub(r'\s+',' ',a); a=re.sub(r'\s*\d\d-\d{3}\s*$','',a); a=re.sub(r'\d\d-\d{3} \S+','',a); t=(t or '').strip()
    if t and a.startswith(t): a=a[len(t):].strip()
    if t and t in a and len(a)>len(t)+4: a=a.replace(t,' ').strip()
    a=re.sub(r'\s+',' ',re.sub(r'\bul\.\s*(?=al\.|os\.|pl\.|ul\.)','',a)).strip(' ,'); a=' '.join(dict.fromkeys(a.split(', '))) ; net='Scania' if n.upper().startswith('SCANIA') else 'Volvo Trucks' if 'VOLVO POLSKA' in n.upper() else 'DAF' if re.search(r'\bDBK\b|WANICKI|ESA TRUCKS|TB TRUCK',n.upper()) else ''
    R.append((pl(n,'Tachograph workshop',a or t),t,a[:70],[1,2],[1,5] if net else [5],net))
o1,r1=save('POL','POL-TA',R,'Official register of tachograph workshops','Public register of GUM','https://www.trans-tacho.gum.gov.pl/rejestr-podmiotow-posiadajacych-zezwolenie','December 2026',B,dup)
R=[]; TY=dict()
for net,L in json.load(open(RAW+'/nets.json')).items():
    for n,a,u in L:
        m=re.search(r'(.*?),?\s*(\d\d-\d{3}),?\s*([^,]+)$',re.sub(r'\s+',' ',a))
        if not m: continue
        s=re.sub(r'^(ul\.\s*)+','ul. ',m[1].strip(' ,')); s=re.sub(r'\s*\S+\.(eu|pl|com)/?$','',re.sub(r',\s*[^,]+,\s*Polska$','',s)); t=re.sub(r'\s*[-–]\s*(Warszawa|Kraków|Łódź).*','',m[3].strip()); t=re.sub(r'\s*\(.*','',t).strip(); t=t.title() if t.isupper() else t
        n=re.sub(r'(?i)^(pas|profiauto serwis|profiauto|nexus ?auto|eurowarsztat|maxserwis)\s*[-–:]?\s+(?=\w{2})','',n); x=n.lower(); y=[0]+([2] if re.search('opon|wulk|ogumi',x) else [])+([3] if re.search('blach|lakier',x) else [])+([5] if re.search('elektr',x) else [])+([8] if 'klima' in x else [])+([10] if re.search('stacja kontroli|skp',x) else [])
        R.append((pl(n,'Workshop',s or t),t[:40],s[:70],[0]+([1] if re.search('truck|ciężar',x) else []),y,net))
o2,r2=save('POL','POL-NE',R,'Pages of the networks ProfiAuto Serwis, MaXserwis, Nexus Auto and EuroWarsztat','Workshop finder of each network','https://profiauto.pl/warsztaty-samochodowe','December 2026',B,dup)
base('POL',B); json.dump(B,open(D+'POL.json','w'),ensure_ascii=False,separators=(',',':')); total('POL',[o1,o2]); POL=[r1,r2]
# ---- United Kingdom
B,dup=have('GBR'); R=[]
for r in csv.DictReader(open(RAW+'/mot.csv',encoding='utf-8-sig',errors='replace')):
    t=cap(r['Town'].split(',')[0].strip(' .')) or 'Not stated'; a=cap(', '.join(x for x in (r['Address1'].strip(),r['Address2'].strip()) if x))[:62]; pc=r['Postcode'].strip(); v=([0] if 'Y' in (r['Class_3'],r['Class_4'],r['Class_7']) else [])+([2] if r['Class_5']=='Y' else [])+([7] if 'Y' in (r['Class_1'],r['Class_2']) else [])
    if not v: continue
    n=uk(r['Trading_Name'],a); x=n.lower(); k=next((z for z in KWN if z[0] in x),None)
    R.append((n,t,f'{a}, {pc}',v,sorted(set([10]+(k[2] if k else []))),k[1] if k else ''))
o1,r1=save('GBR','GBR-MO',R,'Official list of MOT test stations','Open Government Licence v3.0, DVSA','https://www.gov.uk/government/publications/active-mot-test-stations','September 2026',B,dup)
R=[]
for x in json.load(open(RAW+'/ni.json'))[1:]:
    a=[z.strip() for z in re.sub(r'\s+',' ',x[2]).split(',') if z.strip()]; pc=a.pop() if re.match(r'BT\d',a[-1]) else ''; t=a.pop() if len(a)>1 else a[-1]
    R.append((uk(x[1],', '.join(a)),re.sub(r'^Co\.? ','',t),(', '.join(a+[pc]))[:90],[1,2],[5],''))
o2,r2=save('GBR','GBR-TA',R,'Official list of tachograph centres of Northern Ireland','nidirect, Department for Infrastructure','https://www.nidirect.gov.uk/articles/approved-tachograph-centres','December 2026',B,dup)
base('GBR',B); json.dump(B,open(D+'GBR.json','w'),ensure_ascii=False,separators=(',',':')); total('GBR',[o1,o2])
I.setdefault('r',{}).update(POL=POL,GBR=[r1,r2])
json.dump(I,open(D+'index.json','w'),ensure_ascii=False,separators=(',',':'))
