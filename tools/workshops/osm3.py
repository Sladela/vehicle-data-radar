"""Large countries: the same question in five parts."""
import osm_q as o,json,os,subprocess,time,re
S=['https://overpass.private.coffee','https://maps.mail.ru/osm/tools/overpass']
for cc in('LVA','SVN','GIB','SMR'):
    if os.path.exists(f'ws2/{cc}.json'): continue
    q=o.q(cc); head,rest=q.split('->.a;(',1); parts=re.findall(r'nwr\[.*?\(area\.a\);',rest); R={}; ok=True
    for p in parts:
        for t in range(8):
            r=subprocess.run(['curl','-s','-m','290','-A','VehicleDataRadar/1.0 (+https://sladela.github.io/vehicle-data-radar/)',S[t%2]+'/api/interpreter','--data-urlencode',f'data={head}->.a;{p[:-1]};out tags center;'],capture_output=True).stdout
            try: j=json.loads(r); assert 'error' not in str(j.get('remark')); [R.__setitem__((e['type'],e['id']),e) for e in j['elements']]; print(cc,p[:40],len(j['elements']),flush=True); break
            except Exception: time.sleep(12)
        else: ok=False; print(cc,'failed',p[:40],flush=True); break
    if ok: json.dump(list(R.values()),open(f'ws2/{cc}.json','w'),ensure_ascii=False); print(cc,'done',len(R),flush=True)
