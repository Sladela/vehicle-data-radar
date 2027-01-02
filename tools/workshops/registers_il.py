"""Israel: licensed garages and inspection stations of the Ministry of Transport (data.gov.il, CC BY). python3 registers_il.py <file>
Phones and the name of the manager are not read."""
import sys,json,re,collections as C,os
H=os.path.dirname(os.path.abspath(__file__)); D=H+'/../../data/workshops/'; I=json.load(open(D+'index.json')); V=I['v']; T=I['t']; print(list(enumerate(V)),list(enumerate(T)))
R=json.load(open(sys.argv[1])); G={}
for r in R: o=G.setdefault(r['mispar_mosah'],[r['shem_mosah'],r['yishuv'],set()]); o[2]|={r['miktzoa'],r['sug_mosah']}
v=lambda *x:[next(i for i,a in enumerate(V) if a.lower().startswith(y)) for y in x]; t=lambda *x:[next(i for i,a in enumerate(T) if y in a.lower()) for y in x]
if len(sys.argv)<3: sys.exit()
K=json.loads(sys.argv[2])
P={};W=[]
for n,y,(k) in G.values():
    n=re.sub(r'\s+',' ',(n or '').replace('"','״')).strip(' .-'); y=re.sub(r'\s+',' ',y or '').strip()
    if len(n)<2: continue
    a=set();b=set()
    for m in k:
        for key,(vv,tt) in K.items():
            if key in (m or ''): a|=set(vv); b|=set(tt)
    W.append([n,P.setdefault(y,len(P)),0,sorted(a or {0}),sorted(b or {0}),-1,'','a'+y])
W.sort(key=lambda o:o[0]); json.dump({'p':list(P),'n':[],'w':W},open(D+'r/ISR-RG.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
I['r']['ISR']=[['ISR-RG','Licensed garages and inspection stations','Creative Commons Attribution','https://data.gov.il/dataset/35c791ca-8db2-4657-8c6f-eb092147a6bb','January 2027']]+[r for r in I['r'].get('ISR',[]) if r[0]!='ISR-RG']
A=json.load(open(D+'ISR.json'))['w']+[o for r in I['r']['ISR'] for o in json.load(open(D+'r/'+r[0]+'.json'))['w']]
I['c']['ISR']=[len(A),[sum(i in o[3] for o in A) for i in range(len(V))],[sum(i in o[4] for o in A) for i in range(len(T))]]
json.dump(I,open(D+'index.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':')); print(len(W),I['c']['ISR'])
