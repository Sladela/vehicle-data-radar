"""Keeps the workshops up to date.
python3 refresh.py osm <how many countries> <folder with cities500.zip>    the countries that were read longest ago, from OpenStreetMap
python3 refresh.py osm TUR,SWE <folder>                                    these countries
python3 refresh.py registers <folder>                                      official registers that have a file to download
What was corrected by hand stays: only new workshops come in, and workshops deleted from the map go out."""
import json,os,re,sys,subprocess,time,math,datetime,collections as C
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); D=H+'/../../data/workshops/'; UA='VehicleDataRadar/1.0 (+https://sladela.github.io/vehicle-data-radar/)'; TODAY=str(datetime.date.today())
BR={'petlas':'Petlas','good-year':'Goodyear','michlen':'Michelin','continental ag':'Continental','bmw (cars & motorbikes)':'BMW','eurorepar':'Eurorepar Car Service','bosch':'Bosch'}; BAD=re.compile(r'(?i)her marka|\boto\b|otomotiv|royal mail|garage kast|ikinci|vizyon|makina|bisiklet|^tüv$|dora glass')
nz=lambda t:re.sub(r'\W','',t.lower()); rd=lambda f:json.load(open(f,encoding='utf8')); wr=lambda f,x:json.dump(x,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
def recount(I,cc):
    """Numbers of the country: the map and its registers together"""
    L=rd(D+cc+'.json')['w']+[o for r in I.get('r',{}).get(cc,[]) for o in rd(D+'r/'+r[0]+'.json')['w']]
    I['c'][cc]=[len(L),[sum(i in o[3] for o in L) for i in range(len(I['v']))],[sum(i in o[4] for o in L) for i in range(len(I['t']))]]
def ask(cc,iso):
    """All the workshops of a country, in five small questions"""
    S=['https://overpass-api.de','https://overpass.private.coffee','https://maps.mail.ru/osm/tools/overpass','https://overpass.kumi.systems']; R={}
    Q=['nwr["shop"~"^(car_repair|truck_repair|motorcycle_repair|tyres)$"]','nwr["shop"~"^(car|truck|motorcycle|trailer|caravan|agrarian|tractor)$"][~"^service(:vehicle)?(:.*)?$"~"repair|yes"]','nwr["shop"="motorcycle"]["motorcycle:repair"="yes"]','nwr["shop"="bicycle"]["service:bicycle:repair"="yes"]','nwr["craft"="agricultural_engines"]','nwr["amenity"="vehicle_inspection"]']
    for g in ('['+'timeout:90]',):   # first all together: a small country answers in one go
        for u in S[:3]:
            r=subprocess.run(['curl','-s','-m','100','-A',UA,u+'/api/interpreter','--data-urlencode',f'data=[out:json]{g};area["ISO3166-1"="{iso}"]->.a;('+''.join(q+'(area.a);' for q in Q)+');out tags center;'],capture_output=True).stdout
            try:
                j=json.loads(r); assert 'error' not in str(j.get('remark')); return {e['type'][0]+str(e['id']):e for e in j['elements']}
            except Exception: time.sleep(8)
    for q in Q:
        for t in range(6):
            r=subprocess.run(['curl','-s','-m','200','-A',UA,S[t%4]+'/api/interpreter','--data-urlencode',f'data=[out:json][timeout:190];area["ISO3166-1"="{iso}"]->.a;{q}(area.a);out tags center;'],capture_output=True).stdout
            try:
                j=json.loads(r); assert 'error' not in str(j.get('remark')); R.update({e['type'][0]+str(e['id']):e for e in j['elements']}); break
            except Exception: time.sleep(10+5*t)
        else: print(cc,'no answer:',q[:60],r[:200],flush=True); return None
        time.sleep(2)
    return R
def osm(which,raw):
    os.makedirs(raw+'/raw',exist_ok=True); wr(raw+'/raw/m49.json',rd(H+'/m49.json')); G={'__file__':H+'/build_workshops.py'}; a=sys.argv; sys.argv=['x',raw]
    exec(open(H+'/build_workshops.py',encoding='utf8').read().split('# ---- networks with an open licence')[0],G); sys.argv=a; one,near,net,same,M=(G[k] for k in('one','near','net','same','M'))
    known=rd(H+'/osm_left_out.json'); I=rd(D+'index.json'); T=I.setdefault('o',{})
    Z=sorted(I['c'],key=lambda c:(T.get(c,''),c)); k=int(which) if which.isdigit() else 0; day=datetime.date.today().toordinal()
    L=which.split(',') if not k else list(dict.fromkeys(Z[:k-k//2]+[sorted(Z)[(day*(k//2)+i)%len(Z)] for i in range(k//2)]))   # half: the oldest ones; half: in turn, so that one that never answers does not stop the rest
    again=which.startswith('again:'); L=L if not again else which[6:].split(',')   # again: read the country as if it were new
    for cc in L:
        R=ask(cc,M[cc]['iso2'])
        if R is None: print(cc,'the map did not answer: nothing changes'); continue
        B=rd(D+cc+'.json') if os.path.exists(D+cc+'.json') else dict(p=[],n=[],w=[])
        if again: B['w']=[o for o in B['w'] if not re.match(r'[nwr]\d+$',o[7])]
        old={o[7]:o for o in B['w'] if re.match(r'[nwr]\d+$',o[7])}; gone=[k for k in old if k not in R]
        if len(gone)>max(8,.12*len(old)): print(cc,'too many are missing, nothing changes',len(gone),'of',len(old)); continue
        B['w']=[o for o in B['w'] if o[7] not in gone]; P={x:i for i,x in enumerate(B['p'])}; N={x:i for i,x in enumerate(B['n'])}; ix=lambda A,x:A.setdefault(x,len(A))
        pl=lambda o,B:nz(B['p'][o[1]]) if 0<=o[1]<len(B['p']) else ''; HAVE={(nz(o[0]),pl(o,B)) for o in B['w'] if o[7] not in old}
        for r in I.get('r',{}).get(cc,[]): J=rd(D+'r/'+r[0]+'.json'); HAVE|={(nz(o[0]),pl(o,J)) for o in J['w']}
        skip=set(known.get(cc,())); XY={(round(float(z[0]),3),round(float(z[1]),3)) for o in B['w'] if o[7][0]=='p' for z in [o[7][1:].split(',')]}; new=0; seen=set()
        for k,e in R.items():
            if k in old or k in skip: continue
            x=one(e,cc)
            if not x: continue
            nm,v,y,br=x; nm=re.sub(r'\+?\d[\d ()/.-]{8,}\d','',nm).strip(' -/,|') or br or 'Workshop'; br=BR.get(br.lower(),br); br='' if BAD.search(br) else br; v={0 if i<2 else i-1 for i in v}; t=e['tags']; c=e.get('center') or e; a_,b_=c.get('lat'),c.get('lon'); town=(t.get('addr:city') or '').strip(); nr=0
            if not town and a_ is not None: town=near(cc,a_,b_); nr=1 if town else 0
            q=(nm.lower(),round(a_ or 0,3),round(b_ or 0,3))
            if q in seen or (nz(nm),nz(town)) in HAVE or q[1:] in XY: continue
            seen.add(q); w=(t.get('website') or t.get('contact:website') or '').split(';')[0].strip(); w=w if w.startswith('http') else 'https://'+w if '.' in w and ' ' not in w else ''; w='' if len(w)>140 or re.search(r'facebook|instagram',w) else w
            br='' if br.lower() in('all','taller','multimarca','itv','yes','no','various','autoservis') else br; g=net(nm,cc); br=same(br) if br else g
            B['w'].append([nm[:80],ix(P,town),nr,sorted(v),sorted(y),ix(N,br) if br else -1,w,k]+([[g]] if g and br!=g else [])); new+=1
        B['p'],B['n']=list(P),list(N); B['w'].sort(key=lambda o:o[0].lower())
        if not B['w']: continue
        wr(D+cc+'.json',B); recount(I,cc); T[cc]=TODAY; print(cc,'new',new,'deleted',len(gone),'now',I['c'][cc][0],flush=True); I['u']=TODAY; wr(D+'index.json',I)
def registers(raw):
    os.makedirs(raw,exist_ok=True); get=lambda u,f:subprocess.run(['curl','-sL','--fail','-m','280','-A',UA,'-o',f'{raw}/{f}',u],check=True)
    page=subprocess.run(['curl','-sL','-m','60','-A',UA,'https://www.gov.uk/government/publications/active-mot-test-stations'],capture_output=True,text=True).stdout
    JOB=[('registers_pl_gb.py',lambda:get(re.search(r'https://assets\.publishing\.service\.gov\.uk/[^"]+\.csv',page)[0],'mot.csv')),('registers_nl.py',lambda:(get('https://opendata.rdw.nl/resource/5k74-3jha.csv?$limit=200000','bed.csv'),get('https://opendata.rdw.nl/resource/nmwb-dqkz.csv?$limit=500000','erk.csv'))),('registers_se.py',lambda:se(get))]
    def se(get):
        p=subprocess.run(['curl','-sL','-m','60','-A',UA,'https://www.transportstyrelsen.se/sv/vagtrafik/yrkestrafik/fardskrivare/ackrediterade-verkstader/'],capture_output=True,text=True).stdout; get('https://www.transportstyrelsen.se'+re.search(r'href="(/globalassets/[^"]+\.xlsx)"',p)[1],'se.xlsx')
    for f,down in JOB:
        try: down(); print(f,subprocess.run([sys.executable,H+'/'+f,raw],capture_output=True,text=True,check=True,env={**os.environ,'REFRESH':'1'}).stdout)
        except Exception as e: print(f,'not updated:',str(e)[:200],getattr(e,'stderr','') and str(e.stderr)[-300:])
if __name__=='__main__': osm(sys.argv[2],sys.argv[3]) if sys.argv[1]=='osm' else registers(sys.argv[2])
