"""Truck and trailer workshops in the published lists of Knorr-Bremse, Schmitz Cargobull and TOP TRUCK: name, town, country and network.
Run after overture.py and registers_more.py. A workshop already in the list only gets the name of its network; the others are added."""
import json,re,os,unicodedata,collections as C
H=os.path.dirname(os.path.abspath(__file__)); D=H+'/../../data/workshops/'; I=json.load(open(D+'index.json')); J={}
LEG=r'\b(gmbh|co|kg|ohg|ag|srls?|spa|sas|sasu|sarl|sa|snc|s ?r ?l ?s?|s ?p ?a|s ?a ?s|s ?n ?c|s ?l ?u?|ltd|limited|plc|bv|b v|nv|n v|bvba|oy|ab|as|a s|aps|sp z ?o ?o|spzoo|doo|d o o|ood|eood|kft|zrt|sro|s r o|lda|sti|ltd sti|san|tic|ve|e|y|und|i|uab|sia|llc)\b'
fold=lambda s:unicodedata.normalize('NFKD',str(s).lower().replace('ß','ss').replace('ı','i').replace('ł','l').replace('ø','o').replace('đ','d')).encode('ascii','ignore').decode() or str(s).lower()
nm=lambda s:re.sub(r'[\W_]','',re.sub(LEG,' ',re.sub(r'[\W_]+',' ',fold(s)))) or re.sub(r'[\W_]','',fold(s))
tw=lambda s:re.sub(r'[\W_]','',fold(s))
G={'Knorr-Bremse Expert Network':'Knorr-Bremse','Schmitz Cargobull service partner':'Schmitz Cargobull','TOP TRUCK':'Groupauto International'}; I['g'].update(G)
B=C.defaultdict(list)
for o in json.load(open(H+'/networks_truck.json')): B[o[0]].append(o)
rd=lambda f:json.load(open(D+f+'.json')); wr=lambda f,o:json.dump(o,open(D+f+'.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
new=tag=0; CT=C.defaultdict(C.Counter)
for cc,L in sorted(B.items()):
    code=cc+'-TN'; I['r'][cc]=[r for r in I['r'].get(cc,[]) if r[0]!=code]; F={f:rd(f) for f in [cc]+['r/'+r[0] for r in I['r'][cc]] if os.path.exists(D+f+'.json')}; N=C.defaultdict(list); dirty=set()
    for f,q in F.items():
        for o in q['w']:
            N[nm(o[0])].append((f,o,tw(q['p'][o[1]]) if q['p'] and isinstance(o[1],int) and 0<=o[1]<len(q['p']) else ''))
    P={};W={}
    for _,n,town,net,v,t in L:
        k,z=nm(n),tw(town); hit=[x for x in N.get(k,[]) if len(k)>2 and (not x[2] or x[2]==z or len(z)>3 and len(x[2])>3 and (z in x[2] or x[2] in z))]
        if hit:
            tag+=1; f,o,_z=hit[0]
            if net and not(o[5]>=0 and F[f]['n'][o[5]]==net):
                while len(o)<9: o.append([])
                if not o[8]: o[8]=[]
                if net not in o[8]: o[8].append(net); dirty.add(f); CT[cc][net]+=1
            continue
        if (k,z) in W:
            w=W[k,z]; w[3]=sorted({*w[3],*v}); w[4]=sorted({*w[4],*t})
            if net and net not in w[8]: w[8].append(net); CT[cc][net]+=1
            continue
        W[k,z]=[n,P.setdefault(town,len(P)),0,v,t,-1,'','a'+town,[net] if net else []]; net and CT[cc].update([net])
    for f in dirty: wr(f,F[f])
    if W: wr('r/'+code,{'p':list(P),'n':[],'w':sorted(W.values(),key=lambda o:o[0])}); I['r'][cc].append([code,'Networks of Knorr-Bremse, Schmitz Cargobull and TOP TRUCK','Workshop finder of each network','https://groupautointernational.com/networks','November 2026']); new+=len(W)
    Q=[rd(f) for f in [cc]+['r/'+r[0] for r in I['r'][cc]]]; A=[o for q in Q for o in q['w']]; I['c'][cc]=[len(A),[sum(i in o[3] for o in A) for i in range(len(I['v']))],[sum(i in o[4] for o in A) for i in range(len(I['t']))]]
    CT[cc]=C.Counter(x for q in Q for o in q['w'] for x in {*(o[8] if len(o)>8 and o[8] else []),*([q['n'][o[5]]] if o[5]>=0 else [])} if x in G)
    I['nw'][cc]=sorted([x for x in I['nw'].get(cc,[]) if x[0] not in G]+[[a,b] for a,b in CT[cc].items()],key=lambda x:-x[1]); I['nw'][cc] or I['nw'].pop(cc)
wr('index',I); print('added',new,'already there',tag,'countries',len(B),sum((CT[c] for c in CT),C.Counter()))
