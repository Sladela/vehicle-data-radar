import csv,collections,json,re
G={'cars':r'8703','trucks':r'8704|87012','buses':r'8702','trailers':r'8716','farm':r'87011|87019|87013','moto':r'8711','parts':r'870[678]','tyres':r'401[12]','engine':r'84073|840820|8409|8511|8512|850710|7007[12]1|842123|842131|842132|841330'}
P=[(k,re.compile(v)) for k,v in G.items()]; C={}
def g(h):
    if h not in C: C[h]=next((k for k,p in P if p.match(h)),None)
    return C[h]
cc={r['country_code']:(r['country_iso3'],r['country_name']) for r in csv.DictReader(open('country_codes_V202601.csv'))}
E=collections.defaultdict(float); B=collections.defaultdict(float)
for y in (2022,2023,2024):
    for t,i,j,k,v,q in csv.reader(open(f'BACI_HS22_Y{y}_V202601.csv')):
        if t=='t': continue
        z=g(k.zfill(6))
        if z:
            v=float(v); E['x',i,z,y]+=v; E['m',j,z,y]+=v
            if y==2024: B['x',i,j,z]+=v; B['m',j,i,z]+=v
json.dump(dict(cc=cc,E=[[*k,round(v)] for k,v in E.items()],B=[[*k,round(v)] for k,v in B.items() if v>=1]),open('baci.json','w')); print(len(E),len(B),len(cc))
for z in G: print(z,'ESP exp',round(E['x','724',z,2024]/1000),'imp',round(E['m','724',z,2024]/1000))
