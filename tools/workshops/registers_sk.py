"""Slovakia: inspection stations (TESTEK), emission stations (S-EKA) tachograph workshops authorised by the ÚNMS SR and the network Q-Service.
python3 registers_sk.py <folder with stk.json, seka.json, tacho.json and qservice.json>   Run after registers_nl.py. Names of persons are left out."""
from reg_lib import *
RAW=sys.argv[1]
if any(r[0].startswith('SVK-') for r in I['r'].get('SVK',[])): sys.exit('Restore data/workshops/SVK.json and index.json first')
LEG=re.compile(r"(?i)[,\s.]*(\bspoločnosť s ručením obmedzeným|\bspol\.?,?\s*s\.?\s*r\.?\s*o\.?|\bs\.\s?r\.?\s?o\.?|\bs\s?r\.o\.?|\ba\.\s?s\.?)(?=\W|$)[,.\s]*")
CITY=re.compile(r'^(Bratislava|Košice)\b.*')
OWN={'Martin VANKA - AC car':'AC car','Autoservis Peter Novák':'Autoservis','Autoservis Gabriel Molnár':'Autoservis','AUTOSERVIS Ján Džubák':'Autoservis','Miroslav Horký':'','Ján Sabo MOTOFIT':'Motofit','Pavol Balasič - Autodielňa':'Autodielňa','Roman Kolenčík HQ AUTO TECH':'HQ Auto Tech','LS Servis Ľubomír Šarak':'LS Servis','Jozef Zuščák':'','Autoservis Peter Bochnovič':'Autoservis','Michal Konduliak - Autoslužby':'Autoslužby','Andrej Slivka':'','Mária Strážnická':'','Peter Koníček - PEKO servis':'PEKO servis','Juraj Molota - MBH':'MBH','Ján Kučerka - JAMES':'James','Autoservis Boris Tunega':'Autoservis','Alexander Badala AB Servis':'AB Servis','Miroslav Bambuch Autoservis':'Autoservis','Pavol Hradský-AUTOKOMPLET':'Autokomplet','Autoservis Martin Ondrisek':'Autoservis','JANA VITA STK':'Jana Vita STK','Stredná odborná škola polytechnická, Ul. SNP 2, Zlaté Moravce':'Stredná odborná škola polytechnická','Ing. Dušan Činčár':'','Helena Gulišová STK Partizánske':'STK Partizánske','František Merga - MOTOCENTRUM STK':'Motocentrum STK','Svetozár Slamka STK':'','Zoltán Héder - GOLDHÉD':'Goldhéd','AUTOŠKOLA Jaroslav Prekop':'Autoškola','PhDr. Janka Sekeráková - AUTOTEST':'Autotest','Ing. Zuzana Ščasná TK KONTROL':'TK Kontrol','Adam Novák - Adam':'','Ing. Zuzana ŠČASNÁ TK KONTROL':'TK Kontrol','Ing. Jozef Rihák - Garáže Astra':'Garáže Astra','Ing. Jozef Baran - BARTRANS':'Bartrans','MUDr. Milan Minarik STK':'','Rudolf Mravec - MRAVEC':'','Ing. Dezider Klempa - Autocentrum':'Autocentrum','Rudolf Bartalos - EK':'','Jozef BEŇO':'','Jozef Beňo':'','AUTODIELŇA JOZEF ŠTEFAŇÁK':'Autodielňa','Jozef KISS Autošport M a K':'Autošport M a K','Zoltán Héder- Goldhéd':'Goldhéd','JUKON František JURČO':'Jukon','Svetozár SLAMKA':'','PhDr. Janka Sekeráková - Autotest':'Autotest','Helena Gulišová - Impérium':'Impérium','Dana Strnisková':'','Ing. Alojz Majeský MV-STK':'MV-STK','Ing. Alojz Majeský MV - STK':'MV-STK','Ľubomír Lach':'','KAMIL BORKO PNEUSERVIS':'Pneuservis','Zoltán Kelemen - Mike':'Mike','Mikuláš ŠUST - SUMIK':'Sumik','Jozef Dohnálek - Autoopravovňa':'Autoopravovňa','F.Merga - Motocentrum STK':'Motocentrum STK','Ing. Milan Baláži':'','Viktor Kádár K & K - AUTOSERVIS':'K & K Autoservis','Autoškola Jaroslav Prekop':'Autoškola','AUTOŠKOLA - Jaroslav Prekop':'Autoškola','JÚLIUS CHROMKO - INKOM':'Inkom','Ing.Jaroslav Holub - STK Vranov/Topľou':'STK Vranov nad Topľou','Ing. Jaroslav Holub - STK VRANOV NAD TOPĽOU':'STK Vranov nad Topľou','Ing. Jaroslav Holub - STK VRANOV/TOPĽOU':'STK Vranov nad Topľou','Miroslav Prekop - AUTODIELŇA':'Autodielňa','Tibor Holčík AUTOKLINIKA':'Autoklinika'}
PER=re.compile(r'(?i)(^|\s)(Ing|Mgr|MUDr|Bc|PhDr|JUDr)\.|\b(Jozef|Ján|Peter|Milan|Štefan|Miroslav|Martin|Michal|Tomáš|Marek|Pavol|Ladislav|Juraj|Vladimír|Róbert|Igor|Ivan|Zoltán|Tibor|Rudolf|František|Jaroslav|Stanislav|Dušan|Ľubomír|Anton|Imrich|Karol|Viktor|Mikuláš|Alojz|Dana|Helena|Jana|Zuzana|Mária|Eva|Anna|Adam|Július|Kamil|Dezider|Svetozár|Emil|Marián|Roman|Rastislav|Slavomír|Branislav|Vojtech|Gabriel)\s+[A-ZÁČĎÉÍĽŇÓŠŤÚÝŽ]\w{2,}')
FIX={'Pasienková 5/C, Bratislava, 821 06':'Pasienková 5/C, Bratislava','Krásny Brod č. 204':'Krásny Brod 204, Krásny Brod','Čerešňová ulica 1642/8, Lužianky, okres Nitra':'Čerešňová 1642/8, Lužianky','Hlavná 60,Dunajská Streda':'Hlavná 60, Dunajská Streda','Novomestská 9049/49 Myjava':'Novomestská 9049/49, Myjava','Stožok 424 Stožok':'Stožok 424, Stožok','Považské Podhradie 467,Považská Bystrica':'Považské Podhradie 467, Považská Bystrica','Kacvinská 3340, Bardejov':'Kacvinského 33/40, Bardejov','Štefanová 149, Štefanová, okres Pezinok':'Štefanová 149, Štefanová'}
PV=set()
def cw(w): 
    x=re.sub(r'\W','',w); return w.lower() if x.lower() in('a','nad') and x.isupper()and len(x)>1 else '-'.join(z.capitalize() if len(re.sub(r'\W','',z))>4 and z.isupper() and '.' not in z else z for z in w.split('-')) if x not in('DEKRA',) else w
def nm(n,kind,where):
    s=re.sub(r'\s+',' ',LEG.sub(' ',re.sub(r'(?i)spol\.\s*s\.\s*r','spol. s r',n))).strip(' ,.-')
    if s in OWN: s=OWN[s]
    elif PER.search(s) and s!='JANA VITA STK': PV.add(s)
    s=re.sub(r'^S\.?t\.?Te\.? ?Ko\b\.?','St.Te.Ko.',s); s=re.sub(r'(?i)^mestav$','Mestav',s)
    return ' '.join(map(cw,s.split()))[:80] if len(nz(s))>1 else f'{kind}, {where}'
def town(t):
    t=re.sub(r'\s+',' ',t).strip(); t={'Zemplinske Hradište':'Zemplínske Hradište','Lehnice Masníkovo':'Lehnice','Šandal Roveň':'Šandal','Nitra - Janíkovce':'Nitra','Spišská N. Ves':'Spišská Nová Ves','Moldava n. Bodvou':'Moldava nad Bodvou','okres Pezinok':'Štefanová','Žiar n/ Hronom':'Žiar nad Hronom','Lúčenec':'Lučenec','Nitra - Krškany':'Nitra','Žilina - Zádubnie':'Žilina'}.get(t,t); t=' '.join(w.capitalize() if w.isupper() and len(w)>2 else w for w in t.split()); t=t.replace(' Nad ',' nad '); return CITY.sub(r'\1',t)
def key(a): return nz(re.sub(r'\(.*?\)|č\.|\bul(ica|\.)?\b|\bcesta\b|\d{3} ?\d\d','',a.lower()))
K=[('dekra','DEKRA'),('tüv süd','TÜV SÜD'),('scania','Scania'),('volvo group','Volvo Trucks')]
net=lambda n:next((b for a,b in K if a in n.lower()),'')
B,dup=have('SVK'); R=[];AT={}
for n,a,c,k in json.load(open(RAW+'/stk.json')):
    a=FIX.get(a.strip(),a); s,_,t=a.rpartition(', '); t=town(t); x=nm(n,'Inspection station',s); r=[x,t,s,[0,1,2,3,5,7] if 'NA' in k else [0,7],[10],net(x)]; R.append(r); AT.setdefault((key(s),nz(t)),r); AT.setdefault((nz(x),nz(t)),r)
E=[];m=0
for n,(s,pt),_ in json.load(open(RAW+'/seka.json')):
    p=re.match(r'(\d{3}) ?(\d\d) ?(.*)',pt); t=town(p[3] if p else pt); x=nm(n,'Inspection station',s); r=AT.get((key(s),nz(t))) or AT.get((nz(x),nz(t)))
    if r: m+=1; r[2]=r[2]+(f', {p[1]} {p[2]}' if p and p[1]+' ' not in r[2] else ''); continue   # the emission station stands in the inspection station
    r=[x,t,s+(f', {p[1]} {p[2]}' if p else ''),[0,1],[10],net(x)]; E.append(r); AT[key(s),nz(t)]=r
print('emission stations inside an inspection station',m)
T=[]
for n,s,z,t in json.load(open(RAW+'/tacho.json')):
    t=town(t); x=nm(n,'Tachograph work',s); r=AT.get((key(s),nz(t)))
    if r: r[4]=sorted({*r[4],5}); r[3]=sorted({*r[3],1,2}); continue
    r=[x,t,s+(', '+z if z else ''),[1,2],[5],net(x)]; T.append(r); AT[key(s),nz(t)]=r
print('tachograph workshops at an inspection station',len(json.load(open(RAW+'/tacho.json')))-len(T))
Q=[]
for n,s,z,t in json.load(open(RAW+'/qservice.json')):
    t=re.sub(r' (I{1,3}|IV|l{3})( - .*)?$','',t); t=town(t); x=nm(re.sub(r' \( Krivá \)','',n),'Workshop',s); tr=re.search('(?i)truck|kamion|camion',n); Q.append([x,t,re.sub(r'\s*\([^)]*\)','',s or '')+', '+re.sub(r'^(\d{3}) ?(\d\d)$',r'\1 \2',z),[1,3] if tr else [0],[0],'Q-Service'])
if PV: sys.exit('names of persons to check: '+str(PV))
o1,r1=save('SVK','SVK-ST',R,'Inspection stations (STK)','Public list of TESTEK, technical service of the Ministry of Transport','https://www.testek.sk/zoznam-stk','December 2026',B,dup)
o2,r2=save('SVK','SVK-EK',E,'Emission stations (EK)','Public list of S-EKA, technical service of emission control','https://www.seka.sk/verejnost/sluzby/pracoviska-emisnych-kontrol','December 2026',B,dup)
o3,r3=save('SVK','SVK-TA',T,'Authorised tachograph workshops','Public lists of the ÚNMS SR','https://www.normoff.gov.sk/stranka/432/tachografy/','December 2026',B,dup)
o4,r4=save('SVK','SVK-QS',Q,'Workshops of the network Q-Service','Workshop pages of the network','https://www.q-service.sk/autoservisy/','December 2026',B,dup)
base('SVK',B); json.dump(B,open(D+'SVK.json','w'),ensure_ascii=False,separators=(',',':')); total('SVK',[o1,o2,o3,o4])
I['r']['SVK']=[r1,r2,r3,r4]; json.dump(I,open(D+'index.json','w'),ensure_ascii=False,separators=(',',':'))
