"""Open some of the links and look for the same headline and the same date in the page.   python3 check_news.py [how many]"""
import sys,json,random,re,html,datetime as D
from concurrent.futures import ThreadPoolExecutor
from read_page import get,dates,clean,allowed
d=json.load(open('../../data/news/news.json')); n=int(sys.argv[1]) if len(sys.argv)>1 else 60; by={}
for r in d['r']:
    if r[1]==0: by.setdefault(r[4],[]).append(r)
R=random.Random(5); S=[x for L in by.values() for x in R.sample(L,min(len(L),max(1,n//len(by)+1)))]
nz=lambda t:re.sub(r'[^a-z0-9]+','',t.lower())
def f(r):
    if not allowed(r[3]): return r,'rules',0,0
    c,b,_=get(r[3]); b=html.unescape(b); t=nz(clean(b)+b); D0=D.date.fromisoformat(r[0]); ds=dates(clean(b)+' '+b,True)+dates(clean(b),False)+[D.date.fromisoformat(x) for x in re.findall(r'\b20[12]\d-[01]\d-[0-3]\d',b) if '00'<x[5:7]<'13' and '00'<x[8:10]<='28']
    return r,c,nz(r[2])[:45] in t,any(abs((x-D0).days)<=1 for x in ds)
with ThreadPoolExecutor(8) as p: Z=list(p.map(f,S))
print('opened',sum(z[1]=='200' for z in Z),'of',len(Z)); print('headline found',sum(bool(z[2]) for z in Z),'date found',sum(bool(z[3]) for z in Z))
for r,c,a,b in Z:
    if c!='200' or not a or not b: print(c,int(a),int(b),r[0],r[4],'|',r[2][:70],'|',r[3][:110])
