"""Companies of the vehicle industry in Wikidata (CC0), by product, industry or kind of company."""
import json,subprocess,time,urllib.parse as U
UA='VehicleDataRadar/1.0 (https://sladela.github.io/vehicle-data-radar/)'
def q(s,t=70):
    for k in range(5):
        r=subprocess.run(['curl','-s','-m',str(t),'-A',UA,'-H','Accept: application/sparql-results+json','--data-urlencode','query='+s,'https://query.wikidata.org/sparql'],capture_output=True).stdout.decode('utf8','ignore')
        try: return [{a:b['value'].replace('http://www.wikidata.org/entity/','') for a,b in x.items()} for x in json.loads(r)['results']['bindings']]
        except Exception: e=r[:150]; time.sleep(12*(k+1))
    print('FAIL',e); return []
if __name__=='__main__':
    # find the right identifiers by their label
    L=['automobile manufacturer','motor vehicle manufacturer','motorcycle manufacturer','bicycle manufacturer','bus manufacturer','truck manufacturer','coachbuilder','agricultural machinery manufacturer','automotive supplier','tire manufacturer','tractor manufacturer','trailer manufacturer','automotive industry','bicycle industry','motorcycle industry','agricultural machinery industry','automotive parts industry','motor car','car','truck','bus','motorcycle','bicycle','electric bicycle','moped','scooter','motor scooter','tractor','agricultural machine','agricultural machinery','combine harvester','construction equipment','heavy equipment','excavator','forklift truck','forklift','trailer','semi-trailer','van','light commercial vehicle','minibus','trolleybus','fire engine','recreational vehicle','caravan','auto part','tire','trade association','industry association','trade fair','motor show','auto show','commercial vehicle','off-road vehicle','microcar','quadricycle','all-terrain vehicle','loader','crane','mobile crane','electric vehicle','motor vehicle','vehicle','auto rickshaw','automotive lighting','car battery','tram','ambulance','snowmobile','diagnostic tool']
    R=q('SELECT ?l ?i ?n WHERE { VALUES ?l {'+' '.join(f'"{x}"@en' for x in L)+'} ?i rdfs:label ?l; wikibase:sitelinks ?n . FILTER(?n>1) } ORDER BY ?l DESC(?n)')
    for r in R: print(r['l'],r['i'],r['n'])
