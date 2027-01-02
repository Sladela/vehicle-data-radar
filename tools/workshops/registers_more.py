"""Workshops of Argentina (National Register of Companies), Dominican Republic (DGII) and Ukraine (stations of the mandatory technical inspection).
python3 registers_more.py <ws.json> <sotk.xls>   Only companies: no sole traders, phones or people."""
import sys,json,re,os,pandas as pd,unicodedata
H=os.path.dirname(os.path.abspath(__file__)); D=H+'/../../data/workshops/'; I=json.load(open(D+'index.json'))
asc=lambda s:re.sub(r'[\W_]','',unicodedata.normalize('NFKD',s.lower()))
TC=lambda s:' '.join(w if len(w)<2 or re.search(r'\d|&|\.\w',w) else w.lower() if w in('DE','DEL','LA','LAS','LOS','Y','EL') and i else w.capitalize() for i,w in enumerate(s.upper().split()))
END=r'(?i)[,.\s]+(S\.? ?A\.? ?C\.? ?I\.? ?[A-Z.]{0,8}|S\.? ?A\.? ?S\.?|S\.? ?A\.?|S\.? ?R\.? ?L\.?|SOCIEDAD (ANONIMA|DE RESPONSABILIDAD LIMITADA).*|E\.? ?I\.? ?R\.? ?L\.?)\.?\s*$'
def cut(n):
    for _ in range(3): n=re.sub(END,'',n).strip(' ,.-')
    return re.sub(r'\s+',' ',n)
AR,DO=json.load(open(sys.argv[1]))
AT={'452210':2,'452220':6,'452300':4,'452401':5,'452500':3,'452600':3,'452700':6,'452800':6,'452910':11,'452990':0,'454020':0}
def save(cc,code,rows,label,lic,url,date):
    H_=set()
    for f in [cc]+['r/'+r[0] for r in I['r'].get(cc,[]) if r[0]!=code]:
        if os.path.exists(D+f+'.json'): H_|={asc(o[0]) for o in json.load(open(D+f+'.json'))['w']}
    P={};W=[];S=set()
    for n,town,v,t in rows:
        k=asc(n)
        if len(k)<3 or k in H_ or (k,town) in S: continue
        S.add((k,town)); W.append([n,P.setdefault(town,len(P)),0,sorted(set(v)),sorted(set(t)),-1,'','a'+town if town else ''])
    W.sort(key=lambda o:o[0]); json.dump({'p':list(P),'n':[],'w':W},open(D+f'r/{code}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    I['r'][cc]=[[code,label,lic,url,date]]+[r for r in I['r'].get(cc,[]) if r[0]!=code]
    A=[o for f in [cc]+['r/'+r[0] for r in I['r'][cc]] for o in json.load(open(D+f+'.json'))['w']]
    I['c'][cc]=[len(A),[sum(i in o[3] for o in A) for i in range(len(I['v']))],[sum(i in o[4] for o in A) for i in range(len(I['t']))]]; print(cc,len(rows),len(W),I['c'][cc][0])
save('ARG','ARG-RG',[(TC(cut(n)),TC(loc) if loc!='CAPITAL FEDERAL' else 'Buenos Aires',[7] if c==['454020'] else [0],[AT[x] for x in c]) for n,loc,prov,c,_ in AR if not re.search(r'(?i)alarma|segurid|secur|vigilan|investigacion',n)],'National Register of Companies','Creative Commons Attribution 4.0','https://datos.jus.gob.ar/dataset/registro-nacional-de-sociedades','December 2026')
save('DOM','DOM-RG',[(TC(n),'',[0],t) for n,t in DO],'Taxpayer register (DGII)','Open data','https://dgii.gov.do/','December 2026')
U=[]; X=pd.read_excel(sys.argv[2],header=None,sheet_name=None)
for s,z in X.items():
    for r in z.iloc[2:].values.tolist():
        town,n,cat=str(r[1]),str(r[2]),str(r[5])
        if 'nan' in(town,n) or re.search(r'ФОП|Фізична|підприємець|Назва',n,re.I) or not re.search(r'[MNOМО]\s*\d',cat): continue
        n=re.sub(r'\s+',' ',n.replace('"','').replace('«','').replace('»','')).strip(' .-'); town=re.sub(r'^(м|с|смт|сел|с-ще)\.?\s*(?=[А-ЯІЇЄҐ])','',re.sub(r'\s+',' ',town).strip())
        n=re.sub(r'(?i)^(Випробувальна лабораторія\s+)?(ТОВ|ПП|ПРАТ|ПАТ|ТзОВ|ДП|ПрАТ|АТ|МПП|ТДВ|ВАТ|Товариство з обмеженою відповідальністю|Приватне підприємство|Приватне акціонерне товариство)\s+','',n)
        c=cat.upper().replace('М','M').replace('О','O'); v=[0] if re.search('M1|N1',c) else []
        v+=[1] if re.search('N2|N3',c) else []; v+=[2] if re.search('M2|M3',c) else []; v+=[3] if re.search('O[1-4]',c) else []
        if len(n)<100: U.append((n,town,v or [0],[10]))
save('UKR','UKR-RG',U,'Stations of the mandatory technical inspection','Creative Commons Attribution','https://data.gov.ua/dataset/6483da5b-3139-4262-a682-2d137f0c60fa','May 2026')
import networks_official as NO; NO.apply(I)
json.dump(I,open(D+'index.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
