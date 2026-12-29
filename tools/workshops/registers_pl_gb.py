"""Poland and the United Kingdom, official lists: tachograph workshops of Poland (GUM), MOT test stations of Great Britain (DVSA) and tachograph centres of Northern Ireland (DVA),
and the workshops that four Polish networks show on their own pages. Names of persons, phones and emails are left out.
python3 registers_pl_gb.py <folder with gum_places.json, mot.csv, ni.json, nets.json>   Run after by_hand.py"""
from reg_lib import *
RAW=sys.argv[1]
# ---- Poland
B,dup=have('POL'); R=[]
for n,a,t in json.load(open(RAW+'/gum_places.json')):
    a=re.sub(r'\s+',' ',a); a=re.sub(r'\s*\d\d-\d{3}\s*$','',a); a=re.sub(r'\d\d-\d{3} \S+','',a); t=(t or '').strip()
    if t and a.startswith(t): a=a[len(t):].strip()
    if t and t in a and len(a)>len(t)+4: a=a.replace(t,' ').strip()
    a=re.sub(r'\s+',' ',re.sub(r'\bul\.\s*(?=al\.|os\.|pl\.|ul\.)','',a)).strip(' ,'); a=' '.join(dict.fromkeys(a.split(', '))) ; net='Scania' if n.upper().startswith('SCANIA') else 'Volvo Trucks' if 'VOLVO POLSKA' in n.upper() else 'DAF' if re.search(r'\bDBK\b|WANICKI|ESA TRUCKS|TB TRUCK',n.upper()) else ''
    R.append((pl(n,'Tachograph workshop',a or t),t,a[:70],[1,2],[1,5] if net else [5],net))
o1,r1=save('POL','POL-TA',R,'Official register of tachograph workshops','Public register of GUM','https://www.trans-tacho.gum.gov.pl/rejestr-podmiotow-posiadajacych-zezwolenie','December 2026',B,dup)
R=[]; TY=dict()
for net,L in json.load(open(RAW+'/nets.json')).items():
    for n,a,u in L:
        m=re.search(r'(.*?),?\s*(\d\d-\d{3}),?\s*([^,]+)$',re.sub(r'\s+',' ',a))
        if not m: continue
        s=re.sub(r'^(ul\.\s*)+','ul. ',m[1].strip(' ,')); s=re.sub(r'\s*\S+\.(eu|pl|com)/?$','',re.sub(r',\s*[^,]+,\s*Polska$','',s)); t=re.sub(r'\s*[-–]\s*(Warszawa|Kraków|Łódź).*','',m[3].strip()); t=re.sub(r'\s*\(.*','',t).strip(); t=t.title() if t.isupper() else t
        n=re.sub(r'(?i)^(pas|profiauto serwis|profiauto|nexus ?auto|eurowarsztat|maxserwis)\s*[-–:]?\s+(?=\w{2})','',n); x=n.lower(); y=[0]+([2] if re.search('opon|wulk|ogumi',x) else [])+([3] if re.search('blach|lakier',x) else [])+([5] if re.search('elektr',x) else [])+([8] if 'klima' in x else [])+([10] if re.search('stacja kontroli|skp',x) else [])
        R.append((pl(n,'Workshop',s or t),t[:40],s[:70],[0]+([1] if re.search('truck|ciężar',x) else []),y,net))
o2,r2=save('POL','POL-NE',R,'Pages of the networks ProfiAuto Serwis, MaXserwis, Nexus Auto and EuroWarsztat','Workshop finder of each network','https://profiauto.pl/warsztaty-samochodowe','December 2026',B,dup)
base('POL',B); json.dump(B,open(D+'POL.json','w'),ensure_ascii=False,separators=(',',':')); total('POL',[o1,o2]); POL=[r1,r2]
# ---- United Kingdom
B,dup=have('GBR'); R=[]
for r in csv.DictReader(open(RAW+'/mot.csv',encoding='utf-8-sig',errors='replace')):
    t=cap(r['Town'].split(',')[0].strip(' .')) or 'Not stated'; a=cap(', '.join(x for x in (r['Address1'].strip(),r['Address2'].strip()) if x))[:62]; pc=r['Postcode'].strip(); v=([0] if 'Y' in (r['Class_3'],r['Class_4'],r['Class_7']) else [])+([2] if r['Class_5']=='Y' else [])+([7] if 'Y' in (r['Class_1'],r['Class_2']) else [])
    if not v: continue
    n=uk(r['Trading_Name'],a); x=n.lower(); k=next((z for z in KWN if z[0] in x),None)
    R.append((n,t,f'{a}, {pc}',v,sorted(set([10]+(k[2] if k else []))),k[1] if k else ''))
o1,r1=save('GBR','GBR-MO',R,'Official list of MOT test stations','Open Government Licence v3.0, DVSA','https://www.gov.uk/government/publications/active-mot-test-stations','September 2026',B,dup)
R=[]
for x in json.load(open(RAW+'/ni.json'))[1:]:
    a=[z.strip() for z in re.sub(r'\s+',' ',x[2]).split(',') if z.strip()]; pc=a.pop() if re.match(r'BT\d',a[-1]) else ''; t=a.pop() if len(a)>1 else a[-1]
    R.append((uk(x[1],', '.join(a)),re.sub(r'^Co\.? ','',t),(', '.join(a+[pc]))[:90],[1,2],[5],''))
o2,r2=save('GBR','GBR-TA',R,'Official list of tachograph centres of Northern Ireland','nidirect, Department for Infrastructure','https://www.nidirect.gov.uk/articles/approved-tachograph-centres','December 2026',B,dup)
base('GBR',B); json.dump(B,open(D+'GBR.json','w'),ensure_ascii=False,separators=(',',':')); total('GBR',[o1,o2])
I.setdefault('r',{}).update(POL=POL,GBR=[r1,r2])
json.dump(I,open(D+'index.json','w'),ensure_ascii=False,separators=(',',':'))
