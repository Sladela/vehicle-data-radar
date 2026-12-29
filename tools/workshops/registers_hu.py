"""Hungary: dealers and tyre workshops of the public partner list of Continental tyres.
python3 registers_hu.py <folder with conti.json: name, town, street, postcode>   Run after registers_sk.py. Names of persons and phones are left out."""
from reg_lib import *
RAW=sys.argv[1]
if any(r[0].startswith('HUN-') for r in I['r'].get('HUN',[])): sys.exit('Restore data/workshops/HUN.json and index.json first')
BR={'citroen':'Citroën','ford':'Ford','nissan':'Nissan','peugeot':'Peugeot','renault':'Renault','toyota':'Toyota','mercedes-benz':'Mercedes-Benz','porsche':'Volkswagen Group','porsche inter-auto kft':'Volkswagen Group'}
TW={'Hódmezõvásárhely':'Hódmezővásárhely','Bekescsaba':'Békéscsaba','Kecskemet':'Kecskemét','Szekesfehervar':'Székesfehérvár','Solymar':'Solymár','Győr-Likócs':'Győr','Esztergom-Kertváros':'Esztergom','Tatabánya-Vértesszőlős':'Vértesszőlős','Ajka-Bakonygyepes':'Ajka'}
MAN={'Bogár Zoltán','Csajbók Erik','Cserép Ferenc','Kirs János','Kőhegyi Györgyné','Kürnyek Árpád','Magyari Lajos','Mesterné Mehringer Nikolett','Mezősi János','Rubóczki-Kirs Jenifer','Szabó Attila','Szabó Attiláné','Varga Gyuláné','Vass Péter','Pásztor Tamás és Társa'}
LEG=re.compile(r'(?i)[\s,]*\b(kft|zrt|nyrt|bt|e\.?v)\b\.?')
TT={'Kft','Zrt'}
def word(w): return w if re.search(r'\d|\w\.\w',w) else w.capitalize() if w.isupper() and len(w)>4 and '-' not in w else '-'.join(z.capitalize() if z.isupper() and len(z)>3 else z for z in w.split('-'))
def nm(n,s,t):
    n=n.strip(); b=''; m=re.match(r'(?i)(citroen|ford|nissan|peugeot|renault|toyota|mercedes-benz|porsche inter-auto kft|porsche) ?/ ?(.*)',n)
    if m: b=BR[m[1].lower()]; n='Porsche Inter Auto' if 'inter' in m[1].lower() else m[2]
    elif n.startswith('Opel '): b='Opel'
    elif n=='MAZDA SZABÓ': b='Mazda'
    elif n.startswith('Marso'): b='Marso'
    p=re.search(r'\(([^)]*gumiszerviz)\)',n,re.I)
    if p: n=p[1]
    n=re.sub(r'\s*\([^)]*\)','',n); n=re.split(r'/| - ',n)[0]; n=re.sub(r"(?i)(\b(kft|zrt)\b\.?).*$",r'\1',n); n=LEG.sub('',n); n=re.sub(r'(?i)\s+(ker\. és szolg\.|autóker\. és szolg\.|autókereskedelmi|és ker|autó és ker\.)\s*$','',n).strip(' .,-')
    n=' '.join(map(word,n.split()))
    return (('Workshop, '+s) if n in MAN else n.replace('Mskolc','Miskolc')),b
B,dup=have('HUN'); G={}
for n,t,s,z in json.load(open(RAW+'/conti.json')):
    t=t.strip(' ,'); s=re.sub(r'\s+',' ',s).strip(' ,').replace('õ','ő').replace('út 34-40.ú','út 34-40.')
    if not t or not s or n.startswith('www'): continue
    t=TW.get(t,t); x,b=nm(n,s,t); k=(nz(re.sub(r'(?i)\b(utca|út|u|krt|körút)\b','',s)),t)
    if k in G and any(c.isdigit() for c in s):
        g=G[k]; g[5]=', '.join(dict.fromkeys(filter(None,g[5].split(', ')+[b]))); g[4]=sorted({*g[4],*([0,1] if b and b!='Marso' else [2])}); continue
    G[k]=[x,t,s+', '+z,[0],[0,1] if b and b!='Marso' else [2],b]
o1,r1=save('HUN','HUN-CO',list(G.values()),'Dealers and tyre workshops (partners of Continental tyres)','Public partner list of the campaign of winter 2026','https://www.continental-tires.com/hu/hu/campaign/winter-2026/partners/','December 2026',B,dup)
base('HUN',B); json.dump(B,open(D+'HUN.json','w'),ensure_ascii=False,separators=(',',':')); total('HUN',[o1])
I['r']['HUN']=[r1]; json.dump(I,open(D+'index.json','w'),ensure_ascii=False,separators=(',',':'))
