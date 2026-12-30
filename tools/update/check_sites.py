"""Checks once a week that the websites in the directory still exist.   python3 check_sites.py
Only two answers count as "gone": the name no longer exists, or the page is not found (404 or 410).
After four weeks in a row the link is taken away and the company stays. If the site comes back, so does the link."""
import collections,concurrent.futures as F,json,os,subprocess
H=os.path.dirname(os.path.abspath(__file__)); Q=H+'/../../data/industry/industry.json'; S=H+'/sites.json'; J=json.load(open(Q,encoding='utf8')); D=json.load(open(S)) if os.path.exists(S) else {}
UA='Mozilla/5.0 (compatible; VehicleDataRadar/1.0; +https://sladela.github.io/vehicle-data-radar/)'
def look(u):
    for t in range(2):
        r=subprocess.run(['curl','-sL','-m','25','--max-redirs','8','-A',UA,'-o','/dev/null','-w','%{http_code}',u],capture_output=True,text=True)
        if not(r.returncode==6 or r.stdout in('404','410')): return u,False
    return u,True
back={v['of']:u for u,v in D.items() if v.get('out')}; key=lambda c:c[1]+'|'+c[0]
U=sorted({c[5] for c in J['co'] if c[5] and isinstance(c[5],str)}|set(back.values()))
with F.ThreadPoolExecutor(40) as p: R=dict(p.map(look,U))
bad=sum(R.values()); print('websites',len(U),'not found',bad)
if bad>.15*len(U): raise SystemExit('Too many do not answer: the problem is the connection of this machine, nothing changes')
for u,b in R.items():
    if b: D.setdefault(u,dict(n=0))['n']+=1
    elif not D.get(u,{}).get('out'): D.pop(u,None)
out=0
for c in J['co']:
    u=c[5]
    if u and D.get(u,{}).get('n',0)>=4: D[u].update(out=1,of=key(c)); c[5]=''; out+=1
    elif not u and key(c) in back and not R[back[key(c)]]: c[5]=back[key(c)]; D.pop(back[key(c)],None)
json.dump(D,open(S,'w'),ensure_ascii=False,indent=0,sort_keys=True)
if out: json.dump(J,open(Q,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('links taken away',out,'being watched',len(D))
