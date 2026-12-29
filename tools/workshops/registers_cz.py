"""Czechia, official open data: inspection and emission stations (Ministry of Transport) and workshops approved for tachographs (ÚNMZ).
Names of persons, tax numbers, phones and emails are left out.   python3 registers_cz.py <folder with st.xml and tacho.json>   Run after by_hand.py"""
import gzip,json,re,sys,os
RAW=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__)); D=H+'/../../data/workshops/'; I=json.load(open(D+'index.json')); BASE=json.load(open(D+'CZE.json'))
LEG=re.compile(r"[,\s]*(spol\.?\s*s\.?\s*r\.?\s*o\.?|společnost s ručením omezeným|s\.?\s?r\.?\s?o\.?|a\.?\s?s\.?|v\.?\s?o\.?\s?s\.?|k\.?\s?s\.?|akciová společnost|družstvo|příspěvková organizace|p\.?\s?o\.?|s\.p\.|z\.\s?s\.)\s*$",re.I)
def nice(n):
    n=re.sub(r'\s+',' ',n).strip(' "'); m=LEG.search(n)
    if not m and not re.search(r'\b(střední|škola|technick|autoservis|servis|STK|městsk|dopravní podnik|armáda|policie|ministerstvo|a\.s|s\.r\.o)',n,re.I): return ''
    while LEG.search(n): n=LEG.sub('',n).strip(' ,-"„“')
    if len(n.split())<4 and FIRST.search(n): return ''   # a company with the name of a person
    return ' '.join(w.capitalize() if w.isupper() and len(w)>4 and 'STK' not in w and '.' not in w else w for w in n.split())
city=lambda t:re.sub(r'^(Praha|Brno|Ostrava|Plzeň|Karviná|Liberec|Olomouc)[ -].*',r'\1',re.sub(r' \d+$','',t))
FIRST=re.compile(r'(^|\s)(Ing\.|Bc\.|Mgr\.|Jan|Jana|Jiří|Josef|Petr|Pavel|Martin|Tomáš|Jaroslav|Miroslav|Zdeněk|Václav|Michal|František|Milan|Karel|Lukáš|David|Vladimír|Ladislav|Stanislav|Roman|Marek|Radek|Antonín|Daniel|Vojtěch|Filip|Aleš|Miloslav|Rostislav|Libor|Jindřich|Bohumil|Luboš|Lubomír|Oldřich|Vlastimil|Vít|Ivan|Ivo|Dušan|Robert|Richard|Rudolf|Bohuslav|Jakub|Ondřej|Adam|Matěj|Patrik|Viktor|Viliam|Eduard|Alois|Otakar|Otto|René|Radim|Radovan|Kamil|Igor|Dalibor|Marcel|Leoš|Bořivoj|Břetislav|Čestmír|Květoslav|Vratislav|Zbyněk|Hynek|Eva|Marie|Hana|Lenka|Věra|Alena|Jitka|Ivana)(\s|$)')
VE=[(0,('M1','N1')),(1,('N2','N3')),(2,('M2','M3')),(3,('O1','O2','O3','O4')),(5,('T','C','R','S')),(7,('L',))]
nz=lambda t:re.sub(r'\W','',t.lower()); HAVE={(nz(o[0]),nz(BASE['p'][o[1]])) for o in BASE['w']}
def save(f,rows,label,lic,url,date):
    P={};O=[];seen=set()
    for n,t,a,v,y in rows:
        t=city(t)
        k=(n,t,a)
        if k in seen or (nz(n),nz(t)) in HAVE: continue
        seen.add(k); O.append([n,P.setdefault(t,len(P)),0,v,y,-1,'','a'+a])
    O.sort(key=lambda o:o[0].lower()); json.dump(dict(p=list(P),n=[],w=O),open(D+'r/'+f+'.json','w'),ensure_ascii=False,separators=(',',':')); print(f,len(O))
    c=I['c']['CZE']; c[0]+=len(O); c[1]=[z+sum(i in o[3] for o in O) for i,z in enumerate(c[1])]; c[2]=[z+sum(i in o[4] for o in O) for i,z in enumerate(c[2])]; return [f,label,lic,url,date]
g=lambda x,k:(re.search(rf'<{k} ?>(.*?)</{k}>',x,re.S) or ['',''])[1].replace('&amp;','&').replace('&quot;','"').strip()
s=gzip.open(RAW+'/st.xml','rt',encoding='utf8').read(); L=I['c']['CZE']; I['c']['CZE']=[len(BASE['w']),[sum(i in o[3] for o in BASE['w']) for i in range(len(I['v']))],[sum(i in o[4] for o in BASE['w']) for i in range(len(I['t']))]]
R=[];hid=0
for x in re.findall(r'<Stanice>(.*?)</Stanice>',s,re.S):
    ad=x.split('<Kontakt>')[0]; pr=re.search(r'<Provozovatel>(.*?)</Provozovatel>',x,re.S)[1]; n=nice(g(pr,'Nazev')); st='KontrolniStanice' in x; kind='Inspection station' if st else 'Emission station'
    K=set(re.findall(r'<Kategorie ?>(\w+)<',x)); v=[i for i,c in VE if K&set(c)] or [0]; t=g(ad,'Obec'); a=re.sub(r'\s+',' ',g(ad,'Ulice'))
    if not n: hid+=1; n=f'{kind}, {a or t}'
    R.append((n[:80],t,a[:70],v,[10]))
r1=save('CZE-IN',R,'Official list of inspection and emission stations','Open data of the Ministry of Transport','https://istp.data.md.gov.cz/','December 2026')
T=json.load(open(RAW+'/tacho.json')); r2=save('CZE-TA',[((nice(n) or f'Tachograph workshop, {a or t}')[:80],t,(a or '')[:70],[1,2],[5]) for n,a,t in T],'Official register of tachograph workshops','Public register of ÚNMZ','https://unmz.gov.cz/','December 2026')
I.setdefault('r',{})['CZE']=[r1,r2]; json.dump(I,open(D+'index.json','w'),ensure_ascii=False,separators=(',',':')); print('operators that are persons, name left out',hid,I['c']['CZE'])
