"""Sweden: workshops accredited for tachographs, public list of the Transport Agency.   python3 registers_se.py <folder with se.xlsx>
The numbers of the companies and of the cards are left out."""
from reg_lib import *
import openpyxl
RAW=sys.argv[1]; LEG=re.compile(r'(?i)[\s,]*\b(aktiebolag(et)?|ab|hb|kb)\b(\s*\(publ\))?')
ACR={'MAN','DAF','BMS','AB','LBC','BRF','OK','BIL','LBK','VTAB'}
def cw(w): return w if w in ACR or re.search(r'\d',w) or len(w)<3 and w not in('ÅS','ÖN') or '.' in w[:-1] else '-'.join(z if len(z)<2 else z.capitalize() for z in w.split('-'))
cap=lambda s:' '.join(('i' if w=='I' and k else 'och' if w=='OCH' else cw(w)) for k,w in enumerate(re.sub(r'\s+',' ',str(s or '')).strip().split()))
NET=[('scania','Scania'),('volvo','Volvo Trucks'),('bilmånsson','Mercedes-Benz'),('din bil','')]
B,dup=have('SWE'); R=[]
for r in openpyxl.load_workbook(RAW+'/se.xlsx',data_only=True).worksheets[0].iter_rows(min_row=2,values_only=True):
    if not r[1] or not r[4]: continue
    n=cap(re.sub(r'\s+',' ',LEG.sub(' ',str(r[1]))).strip(' ,.-&')); s=cap(r[2]); t=cap(r[4]); x=n.lower(); z=re.sub(r'\D','',str(r[3] or '')); net=next((b for a,b in NET if a in x),'')
    R.append((n[:80],t,s+(f', {z[:3]} {z[3:]}' if len(z)==5 else ''),[1,2],[0,1,5] if net else [0,5],net))
o,r1=save('SWE','SWE-TA',R,'Workshops accredited for tachographs','Public list of the Swedish Transport Agency (Transportstyrelsen)','https://www.transportstyrelsen.se/sv/vagtrafik/yrkestrafik/fardskrivare/ackrediterade-verkstader/','December 2026',B,dup)
finish('SWE',B,[r1])
if __name__=='__main__' and '-v' in sys.argv: print([(o_[0],R and o_[7][1:]) for o_ in o][::3])
