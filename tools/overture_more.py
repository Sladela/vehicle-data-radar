"""More places of Overture Maps: workshops and dealers that have another category there or a lower confidence. Run last, after the builds of tools/industry and tools/workshops."""
import json,os,re,unicodedata
H=os.path.dirname(os.path.abspath(__file__)); D=H+'/../data/'; M=json.load(open(H+'/overture_more.json'))
rd=lambda f:json.load(open(D+f,encoding='utf8')); wr=lambda f,o:json.dump(o,open(D+f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
k=lambda s:re.sub(r'[\W_]','',unicodedata.normalize('NFKD',s.lower()))
I=rd('workshops/index.json'); n=0
for cc in sorted({x[0] for x in M['w']}):
    f=f'workshops/r/{cc}-OV.json'; q=rd(f) if os.path.exists(D+f) else {'p':[],'n':[],'w':[]}; have={k(o[0]) for g in [cc]+['r/'+r[0] for r in I['r'].get(cc,[])] if os.path.exists(D+f'workshops/{g}.json') for o in rd(f'workshops/{g}.json')['w']}; P={p:i for i,p in enumerate(q['p'])}
    for _,name,town,web,la,lo,v,t in (x for x in M['w'] if x[0]==cc):
        if k(name) in have: continue
        have.add(k(name)); n+=1
        if town not in P: P[town]=len(q['p']); q['p'].append(town)
        q['w'].append([name,P[town],0,v,t,-1,web,f'p{la},{lo}'])
    q['w'].sort(key=lambda o:o[0]); wr(f,q); R=I['r'].setdefault(cc,[])
    if cc+'-OV' not in {r[0] for r in R}: R.append([cc+'-OV','Overture Maps','CDLA-Permissive 2.0 and Apache 2.0','https://overturemaps.org/','December 2026'])
    A=[o for g in [cc]+['r/'+r[0] for r in R] if os.path.exists(D+f'workshops/{g}.json') for o in rd(f'workshops/{g}.json')['w']]; I['c'][cc]=[len(A),[sum(i in o[3] for o in A) for i in range(len(I['v']))],[sum(i in o[4] for o in A) for i in range(len(I['t']))]]
wr('workshops/index.json',I); J=rd('industry/industry.json'); m=0; main={(x[1],k(x[0])) for x in J['co']}
for cc in sorted({x[0] for x in M['c']}):
    f=f'industry/c/{cc}.json'; q=rd(f) if os.path.exists(D+f) else {'t':[],'c':[]}; have={k(o[0]) for o in q['c']}; x=J['x'].setdefault(cc,[0]*(7+len(J['xm'])))
    for _,name,cat,th,u in (y for y in M['c'] if y[0]==cc):
        if k(name) in have or (cc,k(name)) in main: continue
        have.add(k(name)); m+=1
        if th not in q['t']: q['t'].append(th)
        q['c'].append([name,6,[cat],q['t'].index(th),u]); x[6]+=1; x[7+cat]+=1; J['xm'][cat][6]+=1
    wr(f,q)
wr('industry/industry.json',J); print('workshops',n,'dealers',m)
