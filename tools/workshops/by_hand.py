"""Workshops seen on the page of a network or on their own page. Run after build_workshops.py and registers.py. It can run many times: nothing is added twice.
[country, name, town, vehicles, type of workshop, network, website, other names already in the list]"""
import json,os,re
H=os.path.dirname(os.path.abspath(__file__)); D=H+'/../../data/workshops/'
# vehicles: 0 cars and vans, 1 trucks, 2 buses, 3 trailers, 4 caravans, 5 farm, 6 construction, 7 motorcycles, 8 bicycles. Types: 0 general, 1 dealer, 2 tyres, 3 body, 4 glass, 5 electrical, 6 brakes, 7 engine, 8 air conditioning, 9 quick, 10 inspection
W=[['ALA','Bildoktorn','Jomala',[0],[0,8],'Mekonomen','https://www.mekonomen.fi/mekonomen-bilverkstader-i-finland/mariehamn/?lang=sv',['Bildoktorn']],
['ALA','Mekonomen Bilverkstad Hammarland','Hammarland',[0],[0,2,8],'Mekonomen','https://www.mekonomen.fi/mekonomen-bilverkstader-i-finland/mariehamn/?lang=sv',[]],
['ALA','Teknikpartner','Mariehamn',[1,3],[0,5,6],'','https://www.teknikpartner.ax/',[]],
['ALA','Bo Bil','Mariehamn',[0],[0],'','https://www.bobil.ax/',[]],
['ALA','Axbil','Mariehamn',[0],[0,3,4],'','https://www.axbil.fi/',[]],
['ALA','Vianor','Mariehamn',[0],[0,2,4],'Vianor','https://www.vianor.ax/',['Vianor']],
['ALA','Öhmans Bil Ab - Mariehamn','Mariehamn',[0],[0,1,3],'Toyota','https://www.ohmansbil.ax/',['Öhmans Bil Ab - Mariehamn']],
['ALA','Motorcompany','Mariehamn',[0],[0,1],'Ford','https://www.motorcompany.ax/',['Ford/Volvo/Renault service','Motorcompany']],
['ALB','RED Albania','Vorë',[1,2,3],[0,6],'','https://redalbania.al/service',[]],
['ALB','TOP Auto Servis','Tirana',[0],[0],'','https://topautoparts.al/',[]],
['ALB','Italia Diesel','Tirana',[0],[7],'','https://italiadiesel.al/',['Italia Diesel']],
['ALB','Autovizion','Tirana',[1,2],[0,1],'Iveco','https://www.iveco.com/albania',[]],
['ALB','Auto Master','Vorë',[0],[0,1],'Mazda','https://www.mazda.al/home',[]],
['ALB','Bushi Servis','Tirana',[0],[0,5],'Bosch Car Service','https://bushiservis.setmore.com/',['Bushi Servis']],
['ALB','Albascan Trucks & Buses sh.p.k.','Vorë',[1,2,3],[0,1],'Scania','https://albascan.al/en/',['Albascan Trucks & Buses sh.p.k.']]]
I=json.load(open(D+'index.json'))
for cc in sorted({w[0] for w in W}):
    J=json.load(open(D+cc+'.json')); P,N,L=J['p'],J['n'],J['w']; add=upd=0
    ix=lambda A,x:A.index(x) if x in A else (A.append(x) or len(A)-1)
    for _,nm,town,v,t,net,web,old in (w for w in W if w[0]==cc):
        o=next((o for o in L if o[0] in old+[nm]),None)
        if o: upd+=1
        else: o=[nm,ix(P,town),0,[],[],-1,'','h'+re.sub(r'[^a-z0-9]','',nm.lower())]; L.append(o); add+=1
        o[0]=nm; o[1]=ix(P,town); o[2]=0; o[3]=sorted(set(v)|(set(o[3]) if 0 in v else set())); o[4]=sorted(set(o[4])|set(t)); o[5]=ix(N,net) if net else o[5]; o[6]=web
    L.sort(key=lambda o:o[0].lower()); json.dump(J,open(D+cc+'.json','w'),ensure_ascii=False,separators=(',',':'))
    I['c'][cc]=[len(L),[sum(i in o[3] for o in L) for i in range(len(I['v']))],[sum(i in o[4] for o in L) for i in range(len(I['t']))]]; print(cc,len(L),'new',add,'completed',upd)
I['g']['Vianor']='Nokian Tyres'; I['g']['Mekonomen']='Meko'
json.dump(I,open(D+'index.json','w'),ensure_ascii=False,separators=(',',':'))
