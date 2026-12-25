import json,re,sys,time; sys.path.insert(0,'/home/claude/vehicle-data-radar/tools/news'); from read_page import *; from wd import q
# 1. countries: United Nations, standard M49
c,b,_=get('https://unstats.un.org/unsd/methodology/m49/overview/',60); T=H.fromstring(b); best=[]
for t in T.xpath('//table'):
    R=[[clean(' '.join(x.itertext())) for x in r.xpath('./td|./th')] for r in t.xpath('.//tr')]
    if len(R)>200 and any('Afghanistan' in r for r in R[:8]): best=R; break
print('m49',len(best),best[:3]); json.dump(best,open('raw/m49.json','w'),ensure_ascii=False)
# 2. companies in Wikidata
PROD={'car':'Q1420','truck':'Q43193','bus':'Q5638','motorcycle':'Q34493','moped':'Q201783','scooter':'Q193234','bicycle':'Q11442','ebike':'Q924724','tractor':'Q39495','agri':'Q16000047','agri2':'Q1579513','combine':'Q26886','heavy':'Q874311','excavator':'Q182661','forklift':'Q41577','trailer':'Q216146','trailer2':'Q622550','semi':'Q944315','van':'Q193468','lcv':'Q2666883','minibus':'Q946479','trolleybus':'Q5639','fire':'Q208281','rv':'Q746448','caravan':'Q203494','tire':'Q169545','cv':'Q580939','atv':'Q210988','loader':'Q217416','crane':'Q178692','mcrane':'Q782664','microcar':'Q360369','quad':'Q1250113','part':'Q1364774','ev':'Q13629441','mv':'Q752870','coach':'Q178048','ambulance':'Q180481'}
R=q('SELECT ?c ?p WHERE { VALUES ?p {'+' '.join('wd:'+v for v in PROD.values())+'} ?c wdt:P1056 ?p . ?c wdt:P31 ?x . }'); inv={v:k for k,v in PROD.items()}; W={}
for r in R: W.setdefault(r['c'],set()).add(inv[r['p']])
print('by product',len(W))
IND={'Q190117':'i:auto','Q3477381':'i:supplier','Q13747706':'i:agri','Q17018236':'i:bicycle'}
for i,k in IND.items():
    for r in q(f'SELECT DISTINCT ?c WHERE {{ ?c wdt:P452 wd:{i} . ?c wdt:P31 ?x }}'): W.setdefault(r['c'],set()).add(k)
CL={'Q786820':'k:car','Q3477381':'k:supplier','Q1734300':'k:coachbuilder'}
for i,k in CL.items():
    for r in q(f'SELECT DISTINCT ?c WHERE {{ ?c wdt:P31/wdt:P279* wd:{i} }}'): W.setdefault(r['c'],set()).add(k)
# other kinds of company: classes that are a kind of business and whose label speaks of vehicles
K=q('SELECT ?k ?l WHERE { ?k wdt:P279 ?u . ?k rdfs:label ?l FILTER(lang(?l)="en") FILTER(REGEX(?l,"(motorcycle|bicycle|truck|bus|tractor|agricultural machin|trailer|tyre|tire|vehicle|engine) (manufactur|compan|maker|produc|brand|marque)","i")) }',90); print(K)
for r in K:
    if re.search('manufactur|compan|maker|produc',r['l']):
        for x in q(f"SELECT DISTINCT ?c WHERE {{ ?c wdt:P31 wd:{r['k']} }}"): W.setdefault(x['c'],set()).add('k:'+r['l'])
print('all',len(W)); ids=list(W); D={}
for i in range(0,len(ids),250):
    v=' '.join('wd:'+x for x in ids[i:i+250])
    for r in q(f'''SELECT ?c ?iso ?w ?l ?d ?end ?n ?ty WHERE {{ VALUES ?c {{{v}}} OPTIONAL {{?c wdt:P17 ?k . ?k wdt:P298 ?iso}} OPTIONAL {{?c wdt:P856 ?w}} OPTIONAL {{?c rdfs:label ?l FILTER(lang(?l)="en")}} OPTIONAL {{?c schema:description ?d FILTER(lang(?d)="en")}} OPTIONAL {{?c wdt:P576 ?end}} ?c wikibase:sitelinks ?n . }}''',90):
        o=D.setdefault(r['c'],dict(iso=set(),w=set(),end=0,n=0))
        if 'iso' in r: o['iso'].add(r['iso'])
        if 'w' in r: o['w'].add(r['w'])
        o['l']=r.get('l') or o.get('l'); o['d']=r.get('d') or o.get('d'); o['end']|='end' in r; o['n']=int(r['n'])
    time.sleep(1)
O=[dict(id=k,t=sorted(W[k]),l=o.get('l'),d=o.get('d'),iso=sorted(o['iso']),w=sorted(o['w'])[:2],end=bool(o['end']),n=o['n']) for k,o in D.items()]
json.dump(O,open('raw/wd.json','w'),ensure_ascii=False); A=[o for o in O if not o['end'] and o['w'] and o['iso'] and o['l']]
print('details',len(O),'alive with site',len(A)); import collections; print(collections.Counter(i for o in A for i in o['iso']).most_common(60))
for i in('ALA','ALB','AND','AUT','BLR','BEL','ESP'): print(i,[(o['l'],o['t']) for o in A if i in o['iso']])
