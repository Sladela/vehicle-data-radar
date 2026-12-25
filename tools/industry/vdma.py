"""VDMA has about 3,575 members of all kinds of machines. Open each homepage once and count the vehicle words."""
import json,re,collections as C; from crawl import *
V=json.load(open('raw/dirs3.json'))['vdma']; P={'agri':r'landtechnik|landmaschinen\w*|traktor(?:en)?|agricultural machin\w+|tractors?|m[äa]hdrescher|forsttechnik|forstmaschinen|agrartechnik|landwirtschaftliche\w* (?:maschinen|fahrzeuge)','off':r'baumaschinen\w*|construction (?:machin\w+|equipment)|earth-?moving|excavators?|bagger|radlader|gabelstapler|flurf[öo]rderzeuge?|forklifts?|(?:mobil|fahrzeug|raupen)kr[aä]ne?|mobile (?:arbeits)?maschinen|mobile machin\w+|off-?highway|muldenkipper|stra(?:ß|ss)enfertiger|hubarbeitsb[üu]hnen','truck':r'nutzfahrzeuge?n?|lkw|commercial vehicles?|trucks?|kommunalfahrzeuge|feuerwehrfahrzeuge','trailer':r'anh[äa]nger|auflieger|trailers?','bus':r'omnibuss?e?|busse|buses'}
P={k:re.compile(r'(?<![\w-])(?:'+v+r')(?![\w-])',re.I) for k,v in P.items()}
def go(v):
    w=(v['webAddr'] or '').strip()
    if not w: return
    w=w if w.startswith('http') else 'http://'+w
    try:
        if not allowed(w): return
        c,b,e=get(w,18); t=strip(b)+' '+' '.join(re.findall(r'content=["\']([^"\']{20,300})',b)); return dict(n=(v['name1'] or v['companyName']).strip(),w=w,eff=e,c=v['country'],st=c,h={k:len(p.findall(t)) for k,p in P.items() if p.search(t)},d=t[:200])
    except Exception: return
with ThreadPoolExecutor(40) as p: R=[x for x in p.map(go,V) if x]
json.dump(R,open('raw/vdma.json','w'),ensure_ascii=False); print(len(R),C.Counter(x['st'] for x in R).most_common(4),sum(bool(x['h']) for x in R),sum(sum(x['h'].values())>=2 for x in R),sum(sum(x['h'].values())>=3 for x in R))
