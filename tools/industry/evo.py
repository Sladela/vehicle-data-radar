"""Evolis and Thuringia: read the homepage or the list to know who makes machines for construction and handling."""
import json,re; from crawl import *
D=json.load(open('raw/dirs2.json')); M=re.compile(r'(?<![\w-])(pelles?|mini-?pelles?|excavat\w+|chargeuses?|chariots? (?:élévateurs?|embarqués?)|engins? de chantier|engins? (?:de )?TP|nacelles?|grues?|compacteurs?|dumpers?|tombereaux?|travaux publics|construction machin\w+|forklifts?|finisseurs?|niveleuses?|télescopiques?|tracteurs?|gerbeurs?|transpalettes?)(?![\w-])',re.I); Q=re.compile(r'(?<![\w-])(pelles?|mini-?pelles?|chargeuses?|chariots? élévateurs?|nacelles?|grues? (?:à tour|mobiles?|auxiliaires?)|compacteurs?|dumpers?|tombereaux?|finisseurs?|niveleuses?|gerbeurs?)(?![\w-])',re.I)
def go(x):
    if not x['w']: return
    try:
        if not allowed(x['w']): return
        c,b,e=get(x['w'],18); t=strip(b); return dict(n=x['n'],w=x['w'],h=len(M.findall(t)),q=len(Q.findall(t)),d=t[:120],st=c)
    except Exception: return
with ThreadPoolExecutor(20) as p: R=[r for r in p.map(go,D['evolis']) if r]
K=[dict(r,v=r['q']>=3) for r in R if r['h']>=3]; json.dump(K,open('raw/evolis_h.json','w'),ensure_ascii=False); print(len(R),len(K),[(x['n'],x['h'],x['q']) for x in K])
b=get('https://www.automotive-thueringen.de/mitglieder/mitgliedsunternehmen/',40)[1]; T=[]
for p in re.split(r'partner-item__body',b)[1:]:
    h=re.search(r'<h5[^>]*>(.*?)</h5>',p,re.S); w=re.search(r'href="(https?://[^"]+)"',p)
    if h and w and 'automotive-thueringen' not in w[1]: T.append(dict(n=clean(h[1]),w=w[1]))
D['thu2']=T; json.dump(D,open('raw/dirs2.json','w'),ensure_ascii=False); print(len(T),[x['n'] for x in T])
