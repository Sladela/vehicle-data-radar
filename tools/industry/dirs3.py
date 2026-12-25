"""Second part: the page of each member (ANFIA, FederUnacoma, AXEMA) and the VDMA list."""
import json,re,sys; sys.path.insert(0,'/home/claude/vehicle-data-radar/tools/news'); from read_page import *; from concurrent.futures import ThreadPoolExecutor as TP; import urllib.parse as UP
O=json.load(open('raw/dirs2.json')); R={}
def an(d):
    b=get('https://www.anfia.it/templates/anfia/includes/modal-content.php?id='+d['id'],30)[1]; w=re.search(r'Sito web:.*?href="([^"]+)"',b,re.S); m=re.search(r'mailto:[^@"]+@([\w.-]+)',b); c=re.search(r'Nazione: </span>\s*<strong>(.*?)</strong>',b,re.S)
    return {**d,'w':w[1] if w else '','m':m[1] if m else '','c':clean(c[1]) if c else ''}
with TP(6) as p: R['anfia']=list(p.map(an,O['anfia']))
print('anfia',len(R['anfia']),sum(bool(x['w']) for x in R['anfia']),flush=True)
ids=sorted({x for a in O['feder'] for x in re.findall(r'aziende_dett\.php\?ID=(\d+)',' '.join(a['h']))})
# the letters with more than 30 companies were cut: read them again
for a in O['feder']:
    if len(a['h'])>=60: ids+=re.findall(r'aziende_dett\.php\?ID=(\d+)',get(f"https://www.federunacoma.it/it/chisiamo/aziende_search.php?DITTA={a['a']}&DITTA_TXT=&REGIONE=&PROV=&ASSOCIAZIONE=&PRODUZIONE=",40)[1])
ids=sorted(set(ids)); print('feder',len(ids),flush=True)
def fe(i):
    b=get('https://www.federunacoma.it/it/chisiamo/aziende_dett.php?ID='+i,30)[1]; n=re.search(r'<h1>Aziende associate</h1>\s*<h2>(.*?)</h2>',b,re.S); w=re.search(r'<th>Web</th>\s*<td><a href="([^"]+)"',b); m=re.search(r'mailto:[^@"]+@([\w.-]+)',b)
    return dict(n=clean(n[1]) if n else '',w=w[1] if w else '',m=m[1] if m else '',p=[clean(x) for x in re.findall(r'aziende_search\.php\?PRODUZIONE=[^"]+">(.*?)</a>',b)],a=re.findall(r'aziende_search\.php\?ASSOCIAZIONE=(\w+)">',b))
with TP(6) as p: R['feder']=[x for x in p.map(fe,ids) if x['n']]
print('feder',len(R['feder']),R['feder'][:2],flush=True)
b=get('https://www.axema.fr/companies',40)[1]; FAM={k:v for k,v in re.findall(r'"key":"(36\d{5})","labels":\{"fr":"([^"]+)"',b)}
s=re.findall(r'https://[^<]*axema[^<]*?/companies/[^<]+',get('https://www.axema.fr/child-sitemap-companydetail.xml',40)[1])+['https://www.axema.fr'+x for x in re.findall(r'href="(/companies/[\w-]{36}/[^"]+)"',b)]; s=sorted({x.split('/companies/')[1].split('/')[0]:x for x in s}.values()); print('axema',len(s),flush=True)
def ax(u):
    b=get(u,40)[1]; m=re.search(r'"name":"([^"]+)","status":"Published"[^{}]*?"website":"([^"]*)"',b); f=re.search(r'"familles-de-produits--comptes":\[("36[^\]]*)\]',b)
    return dict(n=m[1] if m else UP.unquote(u.rstrip('/').split('/')[-1]).replace('-',' '),w=m[2] if m else '',p=[FAM.get(x,x) for x in re.findall(r'\d+',f[1])] if f else [])
with TP(5) as p: R['axema']=list(p.map(ax,s))
print(R['axema'][:3],flush=True); json.dump(R,open('raw/dirs3.json','w'),ensure_ascii=False)
P='_org_vdma_publicusers_portlet_PublicUsersPortlet_INSTANCE_H0VO3QljCiRM_'; Q='https://www.vdma.eu/de/mitglieder?p_p_id=org_vdma_publicusers_portlet_PublicUsersPortlet_INSTANCE_H0VO3QljCiRM&p_p_lifecycle=2&p_p_state=normal&p_p_mode=view&p_p_resource_id=getPage&p_p_cacheability=cacheLevelPage'
def vd(n):
    for _ in range(2):
        try: return json.loads(json.loads(get(f'{Q}&{P}query=&{P}s=&{P}page={n}',40)[1])['publicUserList'])
        except Exception as e: er=e
    return dict(content=[],err=str(er)[:80])
x=vd(1); print({k:v for k,v in x.items() if k!='content'},x['content'][:1],flush=True); t=int(x.get('totalPages') or 0)
with TP(4) as p: V=list(p.map(vd,range(0,t+1)))
R['vdma']=list({c['id']:c for v in V for c in v['content']}.values()); print('vdma',len(R['vdma']),sum('err' in v for v in V)); json.dump(R,open('raw/dirs3.json','w'),ensure_ascii=False)
