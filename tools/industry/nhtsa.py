"""Makers of a country in the register of the US road safety agency (NHTSA, vPIC): public data, free to use.
python3 tools/industry/nhtsa.py <folder with cn_det.json and eq.json> CHN CHINA  -> nhtsa_CHN.json (name, kind, vehicles, products, town). No persons, phones or e-mails are kept."""
import json,re,sys,os,collections
H=os.path.dirname(os.path.abspath(__file__))
PR={'Lamps, Reflectors and Assoc. Equipment':'lights and reflectors','Other (Motor vehicle equipment not covered by FMVSS)':'','Rims':'wheels','Tires':'tyres','Brake Hoses':'brake hoses','Glazing':'glass','Motorcycle Helmets':'motorcycle helmets','Seat Belts':'seat belts','Child Restraint Systems':'child seats','Triangular Warning Devices':'warning triangles','Rear Impact Guards':'rear guards for trailers','Brake Fluid':'brake fluid','Retread':'retreaded tyres','CNG Containers':'gas tanks','Platform Lifts':'platform lifts'}
VT={'Motorcycle':'moto','Trailer':'trailer','Low Speed Vehicle (LSV)':'quad','Off-Road Vehicle':'quad','Truck':'truck','Bus':'bus','Passenger Car':'car','Multipurpose Passenger Vehicle (MPV)':'car','Incomplete Vehicle':'truck'}
LEG=re.compile(r"[,.\s]*\b(co\.? ?,?\.? ?,? ?(ltd|limited|lt)\.?|company,? (ltd|limited)\.?|corp(oration)?\.?|inc\.?|ltd\.?|limited|l\.?t\.?d\.?|llc|company|co)\b[\s.,]*(\(.*\))?[\s.,]*$",re.I)
SM={'and':'and','of':'of','for':'for','the':'the'}
def tidy(n):
    n=re.sub(r'\s+',' ',re.sub(r"['’`]AN\b","'AN",n)).strip(' .,;'); n=n.replace(' , ',', ')
    for _ in range(3): n=LEG.sub('',n).strip(' .,;')
    if n.isupper() or n.islower(): n=' '.join(w if re.search(r'\d',w) else SM.get(w.lower(),w) if i and w.lower() in SM else w if len(w)<=3 and w.isupper() and w.lower() not in('new','car','xin','wei','lin','sun','san','gao','tai','jin','fei','bao','hua','ltd','an','li','yi','xi','da','de','ma','yu','wu','bus','van','led','key','top','sea','air','oil') else '-'.join(p[:1].upper()+p[1:].lower() for p in w.split('-')) for i,w in enumerate(n.split()))
    n=re.sub(r'\bLed\b','LED',n); n=re.sub(r'\s*\((\w)',lambda m:' ('+m[1].upper(),n); return re.sub(r"^(\W*)([a-z])",lambda m:m[1]+m[2].upper(),n)[:80]
GEN=set('''auto automobile automotive autoparts parts part vehicle vehicles accessories accessory industry industrial industries technology technologies tech science group holding holdings machinery machine manufacture manufacturing manufacturer mfg equipment trading trade import export imp exp international electric electrical electronic electronics electronical motor motors motorcycle motorcycles tire tyre tires tyres rubber wheel wheels lighting light lamp lamps glass hose brake product products factory plastic plastics metal hardware works and of the new material materials intelligent system systems china special city district town county province limited company corp co ltd inc optoelectronic optoelectronics safety mould development general safe fittings component components spare supplies power energy brakes pipe trailer trailers'''.split())
PLACE=set('''zhejiang shandong jiangsu guangdong hebei henan hubei hunan fujian anhui jiangxi sichuan shaanxi shanxi liaoning jilin heilongjiang guangxi guizhou yunnan gansu hainan qinghai ningxia xinjiang beijing shanghai tianjin chongqing hong kong hongkong qingdao ningbo guangzhou shenzhen wenzhou ruian taizhou hangzhou changzhou danyang dongguan foshan xiamen jinan yantai weifang wuxi suzhou nanjing yuyao cixi jinhua yongkang yuhuan yueqing shaoxing jiaxing huzhou zhenjiang zhongshan zhuhai jiangmen heshan wuhan shiyan dongying guangrao shouguang laizhou longkou weihai linyi rizhao zibo heze liaocheng jining liangshan dezhou shenyang dalian changchun zhengzhou jiaozuo luoyang hefei wuhu nanchang fuzhou quanzhou jinjiang putian chengdu xian baoding cangzhou hengshui xingtai langfang tangshan shijiazhuang jizhou wuyi luqiao huangyan linhai tiantai xinchang zhuji haining pinghu tongxiang yangzhou nantong yancheng xuzhou lianyungang taian laiwu zhaoqing nanhai kunshan taicang changshu jiangyin'''.split())
def core(n):
    w=[x for x in re.findall(r'[a-z0-9]+',n.lower().replace("'",''))]; c=[x for x in w if x not in GEN and x not in PLACE]; return ' '.join(c) or ' '.join(x for x in w if x not in GEN)
yr=lambda s:1970+int(re.search(r'\((-?\d+)',s)[1])/31557600000 if s else 0
if __name__=='__main__':
    raw,cc,land=sys.argv[1:4]; D=[r[0] for r in json.load(open(raw+'/cn_det.json')).values() if r and (r[0]['Country'] or '').upper()==land]; O={}; old=0
    def put(n,k,v,p,t):
        n=tidy(n); c=core(n)
        if len(n)<3 or not c: return
        o=O.setdefault((c,'t' if 'tyres' in p else ''),dict(n=n,k=k,v=set(),p=[],t=t)); o['v']|=set(v); o['k']=min(o['k'],k); o['p']+=[x for x in p if x and x not in o['p']]
    for r in D:
        if yr(r['LastUpdated'])<2019 and yr(r['SubmittedOn'])<2018: old+=1; continue
        v=[VT[x['Name']] for x in r['VehicleTypes'] if x['Name'] in VT]; p=[PR[e['Name']] for e in r['EquipmentItems'] if e['Name'] in PR]
        ty=[t['Name'] for t in r['ManufacturerTypes']]
        if not v and not p and not ty: continue
        if not v and not any(p) and ty and all('Importer' in t for t in ty): continue
        put(r['Mfr_Name'],1 if v==['trailer'] else 0 if v else 2,v,p,(r['City'] or '').strip())
    for t,what in(('1','tyres'),('3','brake hoses'),('13','glass')):
        for e in json.load(open(raw+'/eq.json'))[t]:
            if (e['Country'] or '').upper()==land and e['Status']=='Active': put(e['Name'],2,[],[what],(e['City'] or '').strip())
    town=lambda t:re.sub(r'\s+',' ',re.sub(r'[,(].*| CITY$','',t.upper())).strip().title()[:24] if t and not re.search(r'\d|road|street|industr|zone|district|town|village|floor|no\.',t,re.I) else ''
    L=sorted(([o['n'],o['k'],sorted(o['v']),o['p'][:4],town(o['t'])] for o in O.values()),key=lambda x:x[0].lower()); json.dump(L,open(f'{H}/nhtsa_{cc}.json','w'),ensure_ascii=False,indent=0)
    print(cc,len(D),'records, too old',old,'kept',len(L),collections.Counter(x for r in L for x in r[3]).most_common(16),collections.Counter(x for r in L for x in r[2]),collections.Counter(r[1] for r in L))
