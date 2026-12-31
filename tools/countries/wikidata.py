import subprocess,json
from urllib.parse import quote
def q(s): return json.loads(subprocess.run(['curl','-sG','-m','90','-H','Accept: application/sparql-results+json','-A','VehicleDataRadar/1.0 (https://github.com/Sladela/vehicle-data-radar)','--data-urlencode','query='+s,'https://query.wikidata.org/sparql'],capture_output=True).stdout)['results']['bindings']
D={}
for r in q('SELECT ?iso ?l WHERE{?c wdt:P298 ?iso; wdt:P1622 ?s. BIND(IF(?s=wd:Q14565199,"right",IF(?s=wd:Q13196750,"left","")) AS ?l)}'): D.setdefault(r['iso']['value'],{})['side']=r['l']['value']
for r in q('SELECT ?iso ?n WHERE{?c wdt:P298 ?iso; wdt:P36 ?k. ?k rdfs:label ?n. FILTER(LANG(?n)="en")}'): D.setdefault(r['iso']['value'],{}).setdefault('cap',[]).append(r['n']['value'])
for r in q('SELECT ?iso ?n ?code WHERE{?c wdt:P298 ?iso; wdt:P38 ?k. ?k rdfs:label ?n; wdt:P498 ?code. FILTER(LANG(?n)="en")}'): D.setdefault(r['iso']['value'],{}).setdefault('cur',[]).append([r['n']['value'],r['code']['value']])
for r in q('SELECT ?iso ?n WHERE{?c wdt:P298 ?iso; wdt:P37 ?k. ?k rdfs:label ?n. FILTER(LANG(?n)="en")}'): D.setdefault(r['iso']['value'],{}).setdefault('lang',[]).append(r['n']['value'])
json.dump(D,open('wd.json','w'),ensure_ascii=False); print(len(D),D.get('ESP'),D.get('IND'),D.get('GBR'),D.get('TUR'),D.get('MAR'))
