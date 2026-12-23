import pickle,re,json,collections,random
from brands import B
N,P,CG=pickle.load(open('auto.pkl','rb')); norm=lambda s:re.sub(r'[^A-Z0-9]','',s.upper())
b={c:next((i for i,x in enumerate(B) if x[1].search(CG[c][0])),-1) for c in CG}
S=set()
for v in P.values():
    for pn,c,cs,a,q in v:
        z=norm(pn)
        if c in b and len(z)>=4: S.add((z,b[c]))
def keys(z):
    m=re.match(r'([A-Z]*)(.*)$',z); pre,rest=m[1],m[2]; sh=re.sub(r'[A-Z]','A',re.sub(r'\d','9',rest)); k=[]
    if pre and rest: k=[pre+'|'+sh+'|'+rest[:1],pre+'|'+sh,pre+'|']
    elif rest: k=[z[:3]+'|'+sh,z[:2]+'|'+sh]
    return k
def learn(S):
    T=collections.defaultdict(collections.Counter)
    for z,m in S:
        for k in keys(z): T[k][m]+=1
    G={}
    for k,c in T.items():
        n=sum(c.values()); t=[(m,round(x/n*100)) for m,x in c.most_common(2) if m>=0 and x/n>=.6]
        if n>=12 and t: G[k]=t[0]
    return G
def guess(G,z):
    for k in keys(z):
        if k in G: return G[k]
L=sorted(S); random.seed(1); random.shuffle(L); te,tr=L[:len(L)//10],L[len(L)//10:]; G=learn(tr); r=[(guess(G,z),m) for z,m in te if m>=0]; h=[(g,m) for g,m in r if g]
al=[(guess(G,z),m) for z,m in te]; al=[(g,m) for g,m in al if g]
print('known-maker numbers',len(r),'answered',len(h),'right',sum(g[0]==m for g,m in h)/len(h),'all numbers right',sum(g[0]==m for g,m in al)/len(al))
G=learn(S); print(len(G),len(json.dumps(G))); json.dump(G,open('guess.json','w'),separators=(',',':'))
for z in 'RE574121 RE504836 P550000 AF25139 W962 K142142N04 II34185 WK842 0445120123 1457434154'.split(): g=guess(G,z); print(z,g and (B[g[0]][0],g[1]))
