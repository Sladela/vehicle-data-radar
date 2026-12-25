"""data/workshops/r/<file>.json from official registers with an open licence. Only companies: names of persons, tax numbers, phones and emails are left out."""
import csv,json,re,sys,os,collections as C
RAW=sys.argv[1]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); OUT=os.path.dirname(os.path.abspath(__file__))+'/../../data/workshops/r/'; os.makedirs(OUT,exist_ok=True)
WORK=re.compile(r"\b(tallers?|talleres|auto\w*|motor\w*|mec[aà]ni\w*|garat?ge|garaje|pneum\w*|neum\w*|planxi\w*|chapa|pintura|carrosser\w*|carrocer\w*|cars?|motos?|service|servei\w*|electr\w*|diesel|truck\w*|camion\w*|repar\w*|vehic\w*|ve[ií]cul\w*|wash|rodes|ruedas|tyre\w*|bike\w*|cycle\w*|recanvis|recambios)\b",re.I)
SUF=re.compile(r'[,\s.]+(s\.?\s?l\.?\s?u?\.?|s\.?\s?a\.?\s?u?\.?|s\.?\s?l\.?\s?l\.?|s\.?\s?a\.?\s?l\.?|s\.?\s?c\.?\s?p?\.?|c\.?\s?b\.?|s\.?\s?c\.?c\.?l\.?|s\.? ?coop\.?.*|sociedad limitada.*|sociedad anonima.*)[\s.]*$',re.I)
TR=re.compile(r'(camion|veh[ií]c\w* industrial|\bv\.?i\.?\b|\btrucks?\b|pesad|scania|iveco|\bman\b|\bdaf\b)',re.I); AG=re.compile(r'(agric|tractor|agr[ií]col|agro)',re.I); BU=re.compile(r'(autobus|autocar)',re.I); TL=re.compile(r'(remol[cq]|remolque)',re.I)
def nice(s):
    m=re.search(r'\(([^)]*)\)?$',s)
    if m and WORK.search(m[1]) and not SUF.search(s) and not re.match('antes',m[1],re.I): s=m[1]   # the trade name, not the person
    s=re.sub(r'\s*\(antes.*','',s,flags=re.I)
    s=re.sub(r'\s*\([^)]*\)?\s*$','',s) if len(s.split('(')[0])>3 else s; s=re.sub(r'\s*\d{1,2}/\d{1,2}/\d{4}$','',s)
    s=re.sub(r'\s+',' ',s).strip(' ,.-'); s=SUF.sub('',s).strip(' ,.-')
    if s.isupper(): s=' '.join(w if len(w)<=3 and w not in('SAN','LOS','LAS','DEL','DE','LA','EL','I','Y') else w.capitalize() for w in s.split())
    return re.sub(r"\b(De|Del|La|Les|Els|El|I|Y|D')\b(?=\s|\w)",lambda m:m[0].lower() if m.start() else m[0],s)[:80]
def town(s):
    s=s.strip(); m=re.match(r"(.*?)[,\s]*\(?\b(el|la|els|les|l'|los|las)\)?$",s,re.I)
    s=f"{m[2].capitalize()}{'' if m[2].endswith(chr(39)) else ' '}{m[1].strip(' ,(')}" if m and (',' in s or '(' in s) else s
    return ' '.join(w.capitalize() if w.isupper() else w for w in s.split())
def veh(n,base):
    v=set(base)
    if TR.search(n): v|={1}
    if BU.search(n): v|={2}
    if TL.search(n): v|={3}
    if AG.search(n): v|={5}
    return sorted(v)
from networks import net
IDX=json.load(open(OUT+'../index.json')); ESP=json.load(open(OUT+'../ESP.json')); nz=lambda t:re.sub(r'[^a-z0-9]','',''.join(c for c in __import__('unicodedata').normalize('NFD',t.lower()) if ord(c)<128))
HAVE={(nz(SUF.sub('',o[0])),nz(ESP['p'][o[1]])) for o in ESP['w']}; REG={}; same=0
def save(f,rows,label,lic,url,date):
    global same
    P={}; NN={}; O=[]; seen=set()
    for n,t,a,v,y,w in rows:
        k=(n.lower(),t.lower(),a.lower()[:12])
        if n.lower().startswith('antes') or len(n)<3 or k in seen or re.match(r'^[^,(]+, [^,]+$',n) and not WORK.search(n): continue
        if (nz(n),nz(t)) in HAVE: same+=1; continue
        seen.add(k); g=net(n); O.append([n,P.setdefault(t,len(P)),0,v,y,NN.setdefault(g,len(NN)) if g else -1,w,'a'+a])
    O.sort(key=lambda o:o[0].lower()); json.dump(dict(p=list(P),n=list(NN),w=O),open(OUT+f+'.json','w'),ensure_ascii=False,separators=(',',':')); print(f,len(O),os.path.getsize(OUT+f+'.json')//1024,'KB')
    REG[f]=[f,label,lic,url,date]; c=IDX['c']['ESP']; c[0]+=len(O); c[1]=[z+sum(i in o[3] for o in O) for i,z in enumerate(c[1])]; c[2]=[z+sum(i in o[4] for o in O) for i,z in enumerate(c[2])]; return O
R=[]
for r in csv.DictReader(open(RAW+'/cat.csv',encoding='utf8')):
    n=r['Nom titular actual'] or ''; d=(r["Número d'identificació del titular"] or ' ')[0]; w=r["Web de l'establiment"] or ''
    if not(d in 'ABFNWUVGCD' or d in 'EJ' and WORK.search(n)): continue
    S=lambda k:r[k]=='Sí'; y={0} if S('Mecànica') else set()
    y|=({3} if S('Carrosseria') or S('Pintura') else set())|({5} if S('Electricitat') else set())|({2} if S('Especialitat Reparació Pneumàtics') else set())|({7} if S("Especialitat equips d'injecció") else set())
    w='' if '@' in w or '.' not in w or ' ' in w or re.search('facebook|instagram',w) else w if w.startswith('http') else 'https://'+w
    R.append((nice(n),town(r['Municipi'] or r['Població'] or ''),re.sub(r'\s+',' ',r['Adreça'] or '').strip()[:70],veh(n,{0}|({7} if S('Especialitat Motos i Ciclomotors') else set())),sorted(y or {0}),w))
a=save('ESP-CT',R,'Official register of workshops of Catalonia','Open licence of the Government of Catalonia','https://analisi.transparenciacatalunya.cat/d/ebyt-8dme','December 2026'); R=[]
for r in csv.reader(open(RAW+'/cyl.csv',encoding='cp1252'),delimiter=';'):
    if len(r)<10 or r[0]=='PROVINCIA' or not r[8].startswith('45'): continue
    n=r[7].strip()
    if not n or 'BAJA' in n: continue
    suf=SUF.search(n); per=suf and re.search(r'c\.?\s?b|s\.?\s?c',suf[1],re.I) and not re.search('coop',suf[1],re.I)
    if (not suf or per) and not WORK.search(n): continue
    ad=' '.join(x for x in((r[3].split(',')[0].strip()+' ' if r[3] else '')+r[4].strip(),r[5].strip() if r[5].strip() not in('0','') else '') if x).strip()
    y={3} if re.search(r'chapa|pintura|carrocer',n,re.I) else {2} if re.search(r'neum',n,re.I) else {0}; R.append((nice(n),town(r[1]),' '.join(w.capitalize() for w in ad.split())[:70],veh(n,{7} if r[8].startswith('454') else {0}),sorted(y),''))
b=save('ESP-CL',R,'Official register of workshops of Castile and León','CC BY 4.0','https://datosabiertos.jcyl.es/web/jcyl/set/es/industria/talleres-reparacion-vehiculos/1284993284985','December 2026')
IDX['r']={'ESP':list(REG.values())}; json.dump(IDX,open(OUT+'../index.json','w'),ensure_ascii=False,separators=(',',':')); print('already in the open map',same,'Spain now',IDX['c']['ESP'])
