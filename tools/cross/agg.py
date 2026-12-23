import collections,re,pickle
N={}
for l in open('out/auto_nsn.txt',encoding='latin1'):
    f=l.rstrip('\r\n').split('|'); N[f[1]]=(f[0],f[2],f[3],f[4])
last='011660781'; P=collections.defaultdict(list); nr=0
for fn in('out/part.txt','out/part_a.txt','out/part_b.txt'):
    with open(fn,encoding='latin1') as h:
        next(h)
        for l in h:
            f=l.rstrip('\r\n').split('|')
            if len(f)!=6 or f[0] not in N or (fn=='out/part.txt' and f[0]>=last): continue
            P[f[0]].append(tuple(f[1:])); nr+=1
need={r[1] for v in P.values() for r in v}; CG={}
for l in open('out/cage.txt',encoding='latin1'):
    f=l.rstrip('\r\n').split('|')
    if f[0] in need: CG[f[0]]=(re.sub(r'\s+',' ',f[2]).strip(),f[1],f[3],f[4])
pickle.dump((N,dict(P),CG),open('../auto.pkl','wb'))
print('items',len(N),'with refs',len(P),'refs',nr,'makers',len(need),'named',len(CG))
print(collections.Counter((r[3],r[4]) for v in P.values() for r in v).most_common(20))
ok=lambda r:r[4]=='2' and r[3] in'12358'
E={k:[r for r in v if ok(r)] for k,v in P.items()}; X={k:v for k,v in E.items() if len({r[1] for r in v})>=2}
print('items with 2+ exact makers',len(X),'refs in them',sum(len(v) for v in X.values()))
print(collections.Counter(N[k][0] for k in X).most_common())
c=collections.Counter(r[1] for v in E.values() for r in v); print([(CG.get(k,('?',))[0][:32],k,n) for k,n in c.most_common(60)])
for w in('BOSCH','WABCO','KNORR','BALDWIN','DONALDSON','FLEETGUARD','MANN','WIX','ZF ','VALEO','SKF','HELLA','MAHLE','BENDIX','HALDEX','VOLVO','SCANIA','MERCEDES','DAIMLER','IVECO','DENSO','GATES','MAN ','RENAULT','CUMMINS','CATERPILLAR','DEERE','CHAMPION','NGK','CONTINENTAL','DAYCO','BREMBO','SACHS','TIMKEN','PERKINS','DEUTZ'):
    m=collections.Counter({k:n for k,n in c.items() if CG.get(k,('',))[0].startswith(w)}); print(w,sum(m.values()),[CG[k][0][:30]+'/'+CG[k][3] for k,_ in m.most_common(3)])
