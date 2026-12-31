"""Newest duty of each product from UNCTAD TRAINS in WITS, one file for each country in the folder t2."""
import json,subprocess,os,time,re,pycountry
from concurrent.futures import ThreadPoolExecutor
C=json.load(open('data/countries/countries.json')); EU=set(C['eu'])
cc={k:pycountry.countries.get(alpha_3=k).numeric for k in C['c'] if k not in EU and pycountry.countries.get(alpha_3=k)}; cc['EUN']='918'; cc['TWN']='158'
os.makedirs('t2',exist_ok=True)
def f(k):
    for y in range(2025,2015,-1):
        o=f't2/{k}_{y}.xml'
        if os.path.exists(o): return
        b=b''
        for n in range(3):
            b=subprocess.run(['curl','-sL','-m','200','--compressed',f'https://wits.worldbank.org/API/V1/SDMX/V21/datasource/TRN/reporter/{cc[k]}/partner/000/product/all/year/{y}/datatype/reported'],capture_output=True).stdout
            if b'<Series' in b: open(o,'wb').write(b); return
            if b'NoRecords' in b: break
            time.sleep(4)
        else: print('fail',k,y,b[:80],flush=True)
    print('none',k,flush=True)
t=time.time()
with ThreadPoolExecutor(5) as p: list(p.map(f,cc))
print('done',round(time.time()-t),len(os.listdir('t2')))
