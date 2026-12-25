"""More of Germany: distributors, workshop equipment, caravans, tuning, construction machine dealers and regional networks."""
import json,re,sys; sys.path.insert(0,'/home/claude/vehicle-data-radar/tools/news'); from read_page import *; from concurrent.futures import ThreadPoolExecutor as TP; import urllib.parse as V
O={}; dom=lambda u:V.urlsplit(u).netloc.lower().replace('www.','')
b=get('https://www.gva.de/der-verband/firmenindex/',40)[1]; i=b.find('Handelsmitglieder'); O['gva_raw']=re.sub(r'<(script|style|svg).*?</\1>','',b[i:],flags=re.S)
b=get('https://www.bbi-online.org/der-bbi/mitgliederverzeichnis.html',40)[1]; O['bbi']=[]
for x in b.split('class="bbimvz-karte"')[1:]:
    n=re.search(r'class="name">(.*?)<',x); w=re.search(r'class="website">\s*<a href="([^"]+)"',x); g=re.findall(r'class="chip">(.*?)<',x)
    if n: O['bbi'].append(dict(n=clean(n[1]),w=w[1] if w else '',g=[clean(z) for z in g]))
b=get('https://www.vdat.de/de/mitglieder/mitgliederliste/',40)[1]; O['vdat']=[]
for x in b.split('class="vdat-member-card"')[1:]:
    n=re.search(r'card__title">(.*?)</h3>',x,re.S); g=re.search(r'card__brands">(.*?)</p>',x,re.S); w=re.search(r'contact__web"><a href="([^"]+)"',x); O['vdat'].append(dict(n=clean(n[1]),g=clean(g[1]) if g else '',w=w[1] if w else ''))
b=get('https://asa-verband.de/mitglieder/',40)[1]; O['asa']=[]
for h,d in re.findall(r'<a[^>]+href="(https?://[^"]+)"[^>]*>(?:(?!</a>).)*?<img(?:(?!</a>).)*?</a>\s*</div>\s*(.*?)</div>',b,re.S): 
    if 'asa-verband' not in h: O['asa'].append(dict(n='',w=h,g=clean(d)[:160]))
b=get('https://www.civd.de/artikel/deutsche-hersteller/',40)[1]; b=re.sub(r'data:image[^"\')]+','',b); O['civd']=[dict(n=clean(t),w=h) for h,t in re.findall(r'<a[^>]+href="(https?://[^"]+)"[^>]*>(.*?)</a>',b,re.S) if 'civd' not in h and 'karriere' not in h]
O['civd_txt']=clean(re.sub(r'<(script|style).*?</\1>','',b,flags=re.S))[-6000:]
b=get('https://www.atr.de/purpose-and-partners/',40)[1]; O['atr']=[dict(w=h,n=t) for h,t in re.findall(r'<a href="(https?://[^"]+)"[^>]*>\s*<img[^>]*title="([^"]*)"',b)]
b=get('https://automotive.nrw/hersteller/nutzfahrzeughersteller/',40)[1]; O['nrw']=[clean(x) for x in re.findall(r'<h3[^>]*>(.*?)</h3>',b,re.S)]
for u in('https://www.carat-automotive.de/haendlernetz/','https://www.coparts.de/unternehmen/gesellschafter'):
    b=get(u,40)[1]; O[dom(u)]=clean(re.sub(r'<(script|style).*?</\1>','',b,flags=re.S))[:5000]; O[dom(u)+'_img']=sorted(set(re.findall(r'(?:alt|title)="([^"]{4,60})"',b)))
json.dump(O,open('raw/de2.json','w'),ensure_ascii=False)
for k,v in O.items(): print('##',k,len(v),str(v)[:700])
# ---- GVA: all the pages of the index
def gv(n):
    b=get('https://www.gva.de/der-verband/firmenindex/'+(f'{n}/' if n>1 else ''),40)[1]; o=[]
    for x in b.split('class="uc_post_list_box"')[1:]:
        m=re.findall(r'meta-data-icon"><i[^>]*></i></span>\s*(.*?)</div>',x,re.S); w=re.search(r"href='(https?://[^']+)'",x)
        if m: o.append(dict(n=clean(m[0]),w=w[1] if w else ''))
    return o
O['gva']=list({x['n']:x for n in range(1,8) for x in gv(n)}.values()); O.pop('gva_raw')
b=get('https://asa-verband.de/mitglieder/',40)[1]; L={}
for h in re.findall(r'href="(https?://[^"]+)"',b):
    d=dom(h)
    if not re.search(r'asa-verband|asaverband|gmpg|messefrankfurt|cookiedatabase|computerraum|pfau-beratung|takcert|diq-zert|multari|dat\.de|digitalesauto|instavalo|uhl-info',d): L.setdefault(d,h)
def tt(h):
    c,b,e=get(h,20); t=clean((re.findall(r'property="og:site_name"[^>]*content="([^"]+)"',b)+re.findall(r'<title[^>]*>(.*?)</title>',b,re.S)+[''])[0]); return dict(w=h,t=t[:90])
with TP(8) as p: O['asa']=list(p.map(tt,L.values()))
json.dump(O,open('raw/de2.json','w'),ensure_ascii=False)
print('GVA',len(O['gva']),[(x['n'],dom(x['w'])) for x in O['gva']]); print('ASA',[(dom(x['w']),x['t'][:40]) for x in O['asa']])
print('VDAT',[(x['n'],x['g'][:40]) for x in O['vdat']]); import collections; print(collections.Counter(g for x in O['bbi'] for g in x['g'])); print([(x['n'],x['g'][:2]) for x in O['bbi']][:340]); print('ATR',[x['n'] for x in O['atr']]); print(O['nrw'][20:])
