"""Makers of trucks, buses, vehicle bodies and heavier trailers of the United States and India in the register of the US road safety agency (NHTSA, vPIC): public data.
python3 tools/industry/nhtsa_us.py <folder with det.json> -> nhtsa_USA.json, nhtsa_IND.json (name, kind, vehicles, products, town). No persons, phones or e-mails are kept."""
import json,re,sys,os,collections
from nhtsa import tidy as tidy0,LEG,yr,H,PR
def tidy(n):
    n=re.sub(r'(?i)^.*\bd/?b/?a:?\s+','',n); n=tidy0(n)
    for _ in range(3): n=re.sub(r'(?i)[\s,.(]*\b(private|pvt|p|llp|\(i\)|incorporated|l\.?l\.?c|l\.?p)\b[\s.)]*$','',n).strip(' .,;(')
    return re.sub(r'\bPVT\b|\bPrivate\b','',n).replace('  ',' ').strip()
BIZ=re.compile(r'(?i)\b(truck|trailer|bus|coach|body|bodies|fire|equipment|mfg|manufactur|industr|service|sales|customs?|fabricat|weld|vehicle|motor|auto|fleet|works|system|products|supply|solutions|group|company|enterprise|welding|metal|steel|iron|machine|repair|tank|hydraul|upfit|van|rv|conversion|engineering|design|tech|international|usa|america|farm|ranch|hauler|crane|emergency|rescue|transport|leasing|rental|electric|energy|power|environmental|municipal|specialt|garage|shop|depot|center|parts)')
ST=dict(zip('ALABAMA ALASKA ARIZONA ARKANSAS CALIFORNIA COLORADO CONNECTICUT DELAWARE FLORIDA GEORGIA HAWAII IDAHO ILLINOIS INDIANA IOWA KANSAS KENTUCKY LOUISIANA MAINE MARYLAND MASSACHUSETTS MICHIGAN MINNESOTA MISSISSIPPI MISSOURI MONTANA NEBRASKA NEVADA NEW_HAMPSHIRE NEW_JERSEY NEW_MEXICO NEW_YORK NORTH_CAROLINA NORTH_DAKOTA OHIO OKLAHOMA OREGON PENNSYLVANIA RHODE_ISLAND SOUTH_CAROLINA SOUTH_DAKOTA TENNESSEE TEXAS UTAH VERMONT VIRGINIA WASHINGTON WEST_VIRGINIA WISCONSIN WYOMING'.split(),'AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY'.split()))
cls=lambda s:int(re.search(r'Class (\d)',s or 'Class 0')[1])
D=[r[0] for r in json.load(open(sys.argv[1]+'/det.json')).values() if r]
for cc,land in(('USA','UNITED STATES (USA)'),('IND','INDIA')):
    O={}
    for r in D:
        if r['Country']!=land or max(yr(r['LastUpdated']),yr(r['SubmittedOn']))<(2022 if cc=='USA' else 2015): continue
        ty={t['Name'] for t in r['ManufacturerTypes']}; v=set(); full=r['Mfr_Name']
        if cc=='USA' and (ty<={'Vehicle Alterer','Importer of Motor Vehicle Equipment'} or not LEG.search(full.strip(' .')) and not BIZ.search(full)): continue
        for t in r['VehicleTypes']:
            n,c=t['Name'],cls(t['GVWRTo'])
            if n in('Truck','Incomplete Vehicle'): v.add('truck' if c>=4 else 'van')
            elif n=='Bus': v.add('bus')
            elif n=='Trailer' and (c>=5 or cc=='IND'): v.add('trailer')
            elif cc=='IND' and n=='Motorcycle': v.add('moto')
        if cc=='USA' and not v&{'truck','bus','trailer'}: continue
        n=tidy(full); a=re.sub(r'\W','',n.lower())
        if len(a)<3 or a in O: continue
        k=0 if cc=='IND' and v and v!={'trailer'} else 2 if not v else 0 if v&{'truck','bus'} and 'Completed Vehicle Manufacturer' in ty and 'trailer' not in v and 'Final-Stage Vehicle Manufacturer' not in ty else 1
        c=(r['City'] or '').strip().title(); s=ST.get((r['StateProvince'] or '').upper().replace(' ','_'),'') if cc=='USA' else ''
        O[a]=[n,k,sorted(v),list(dict.fromkeys(PR[e['Name']] for e in r['EquipmentItems'] if PR.get(e['Name'])))[:4] if cc=='IND' else [],(c+(', '+s if s else ''))[:30]]
    if cc=='IND':
        for t,what in(('1','tyres'),('3','brake hoses'),('13','glass')):
            for e in json.load(open(sys.argv[1]+'/eq.json'))[t]:
                if (e['Country'] or '').upper()!='INDIA' or e['Status']!='Active': continue
                n=tidy(e['Name']); a=re.sub(r'\W','',n.lower()); o=O.setdefault(a,[n,2,[],[],(e['City'] or '').title()[:24]])
                if what not in o[3]: o[3].append(what)
    L=sorted(O.values(),key=lambda x:x[0].lower()); json.dump(L,open(f'{H}/nhtsa_{cc}.json','w'),ensure_ascii=False,indent=0); print(cc,len(L),collections.Counter(x for r in L for x in r[2]),collections.Counter(r[1] for r in L))
