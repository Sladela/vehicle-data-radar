"""Keep the trade of data/countries/countries.json on the newest year that each country has given to UN Comtrade. Runs by itself, see .github/workflows/trade.yml.
Few calls in each run, because the open service has a limit by hour: first the totals (13 countries for each call), then the main partners, the largest traders first."""
import json,os,re,subprocess,sys,time,datetime,collections
H=os.path.dirname(os.path.abspath(__file__)); F=H+'/../../data/countries/countries.json'; SF=H+'/trade_state.json'; UA='VehicleDataRadar/1.0 (+https://sladela.github.io/vehicle-data-radar/)'
API='https://comtradeapi.un.org/public/v1/'; J=lambda f:json.load(open(f,encoding='utf8'))
W='870110 870121 870122 870123 870124 870129 870130 870191 870192 870193 870194 870195'.split(); X='8702 8703 8704 8706 8707 8708 8711 8716 4011 4012 8409 8511 8512 840731 840732 840733 840734 840820 850710 700711 700721 842123 842131 842132 841330'.split()
pre=[(z,re.compile(v)) for z,v in {'cars':r'8703','trucks':r'8704|87012','buses':r'8702','trailers':r'8716','farm':r'8701','moto':r'8711','parts':r'870[678]','tyres':r'401[12]','engine':r'.'}.items()]; grp=lambda h:next(z for z,q in pre if q.match(h))
class Stop(Exception): pass
def get(u):
    for n in range(5):
        b=subprocess.run(['curl','-s','-m','120','-A',UA,API+u],capture_output=True,text=True).stdout
        try:
            d=json.loads(b)
            if isinstance(d.get('data'),list) and not d.get('error'): time.sleep(2); return d['data']
        except ValueError: pass
        if 'quota' in b: raise Stop(b[:120])
        time.sleep(6+6*n)
    raise Stop(b[:120])
D=J(F); C=D['c']; G=D['g']; S=J(SF) if os.path.exists(SF) else {}; P=J(H+'/partners.json'); CODE=P['code']; ISO={v:k for k,v in CODE.items()}; ISO.update({int(a):b for a,b in P['other'].items()})
size=lambda k:sum(g[2] for f in 'xm' for g in C[k].get('t',{}).get(f,{}).get('g',[]))
U='preview/C/A/HS?customsCode=C00&motCode=0&partner2Code=0&'
def totals(ks,y):
    N=collections.defaultdict(float)
    for f in 'XM':
        for yy in(y-2,y-1,y):
            for r in get(U+f'reporterCode={",".join(str(CODE[k]) for k in ks)}&period={yy}&partnerCode=0&flowCode={f}&cmdCode='+','.join(W+X)): N[f.lower(),ISO.get(r['reporterCode']),grp(r['cmdCode']),yy]+=(r['primaryValue'] or 0)/1e6
    for k in ks:
        if not all(sum(N[f,k,z,y] for z in G)>0 for f in 'xm'): continue
        t=C[k].setdefault('t',{}); t['py']=t.get('py') or (t.get('y') or [0,0,y-1])[2]; t['y']=[y-2,y-1,y]
        for f in 'xm': t.setdefault(f,{'r':[0,0],'p':[[],[]]})['g']=[[(lambda v:round(v,1) if v<100 else round(v))(N[f,k,z,yy]) for yy in t['y']] for z in G]
def partners(k,y):
    out={}
    for f in 'xm':
        A,B=collections.Counter(),collections.Counter(); q=P['p'][f].get(k)
        if not q: return
        for r in get(U+f'reporterCode={CODE[k]}&period={y}&partnerCode={",".join(map(str,q))}&flowCode={f.upper()}&cmdCode='+','.join(['8701']+X)):
            o=ISO.get(r['partnerCode']); v=(r['primaryValue'] or 0)/1e6
            if o in C and o!=k:
                A[o]+=v
                if grp(r['cmdCode']) in('parts','engine','tyres'): B[o]+=v
        out[f]=[[[o,round(v,1)] for o,v in c.most_common(6) if v>=.05] for c in(A,B)]
        if not out[f][0]: return
    for f in 'xm': C[k]['t'][f]['p']=out[f]
    C[k]['t']['py']=y
def rank():
    for f in 'xm':
        for i,I in enumerate((range(len(G)),[G.index(z) for z in('parts','engine','tyres')])):
            o=sorted((k for k in C if f in C[k].get('t',{})),key=lambda k:-sum(C[k]['t'][f]['g'][j][2] for j in I))
            for n,k in enumerate(o): C[k]['t'][f]['r'][i]=n+1
def main():
    Y=datetime.date.today().year; new={}
    for y in(Y-2,Y-1):
        for x in get(f'getDA/C/A/HS?period={y}'):
            if x['reporterISO'] in C and x['reporterISO'] in CODE and y>=2025: new[x['reporterISO']]=(y,x['lastReleased'][:10])
    # totals: a new year, or numbers corrected by the country (not more than once a month)
    todo=collections.defaultdict(list)
    for k,(y,r) in new.items():
        s=S.get(k,{}); 
        if s.get('y')!=y or (s.get('r')!=r and s.get('on','')<str(datetime.date.today()-datetime.timedelta(30))): todo[y].append(k)
    for y,L in todo.items():
        L.sort(key=lambda k:-size(k))
        for i in range(0,len(L),13):
            totals(L[i:i+13],y)
            for k in L[i:i+13]: S[k]={'y':y,'r':new[k][1],'on':str(datetime.date.today())}
    for k in sorted((k for k in S if C[k].get('t',{}).get('y',[0,0,0])[2]==S[k]['y'] and S[k].get('p')!=S[k]['r']),key=lambda k:-size(k)):
        partners(k,S[k]['y']); S[k]['p']=S[k]['r']
def lists():
    I=J(H+'/../../data/industry/industry.json'); V=J(H+'/../../data/workshops/index.json')['c']; n=len(I['cats'])
    for k in C: C[k]['s']=[[0]*len(I['k']),[0]*(n+1),(V.get(k) or [0,[]])[:2],sum(x[0]==k for x in I['f']),sum(x[0]==k for x in I['a'])]
    for x in I['co']:
        if x[1] in C:
            C[x[1]]['s'][0][x[2]]+=1
            for j in set(x[3]) or {n}: C[x[1]]['s'][1][j]+=1
    for k,x in I.get('x',{}).items():
        if k in C:
            for i in range(7): C[k]['s'][0][i]+=x[i]
            for j in range(n+1): C[k]['s'][1][j]+=x[7+j]
if __name__=='__main__':
    try: main(); print('all is on the newest year')
    except Stop as e: print('the limit of this hour, it goes on in the next run:',e)
    rank(); lists(); D['u']=str(datetime.date.today()); D['y']=[max(c['t']['y'][i] for c in C.values() if 't' in c) for i in range(3)]
    json.dump(D,open(F,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':')); json.dump(S,open(SF,'w'),separators=(',',':'),sort_keys=True)
    print('countries on',D['y'][2],':',sum(c.get('t',{}).get('y',[0])[-1]==D['y'][2] for c in C.values()),'| partners on it:',sum(c.get('t',{}).get('py')==D['y'][2] for c in C.values()))
