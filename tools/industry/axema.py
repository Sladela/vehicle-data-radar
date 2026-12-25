import json,re,sys; sys.path.insert(0,'/home/claude/vehicle-data-radar/tools/news'); from read_page import *; from concurrent.futures import ThreadPoolExecutor as TP; import urllib.parse as UP
FAM={};S={}
for n in range(1,16):
    b=get(f'https://www.axema.fr/companies?page={n}',40)[1]; FAM.update(re.findall(r'"key":"(36\d{5})","labels":\{"fr":"([^"]+)"',b)); k=len(S)
    for x in re.findall(r'href="(/companies/[\w-]{36}/[^"]+)"',b): S[x.split('/')[2]]='https://www.axema.fr'+x
    if n>2 and len(S)==k: break
print(len(S),n)
def ax(u):
    b=get(u,40)[1]; m=re.search(r'"name":"([^"]+)","status":"Published"[^{}]*?"website":"([^"]*)"',b); w=m[2] if m else (re.findall(r'"website":"([^"]*)"',b) or [''])[0]; f=re.search(r'"familles-de-produits--comptes":\[("36[^\]]*)\]',b)
    return dict(n=m[1] if m else UP.unquote(u.split('/')[-1]).replace('-',' '),w=w,p=[FAM.get(x,x) for x in re.findall(r'\d+',f[1])] if f else [])
with TP(5) as p: R=list(p.map(ax,S.values()))
json.dump(R,open('raw/axema.json','w'),ensure_ascii=False); print(len(R),sum(bool(x['w']) for x in R),sum(bool(x['p']) for x in R),[x['n'] for x in R][:300])
