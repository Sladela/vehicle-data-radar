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
['ALB','Autovision','Tirana',[1,2],[0,1],'Iveco','https://autovision.com.al/en/',['Autovizion']],
['ALB','Auto Master','Vorë',[0],[0,1],'Mazda','https://www.mazda.al/home',[]],
['ALB','Bushi Servis','Tirana',[0],[0,5],'Bosch Car Service','https://bushiservis.setmore.com/',['Bushi Servis']],
['ALB','Albascan Trucks & Buses sh.p.k.','Vorë',[1,2,3],[0,1],'Scania','https://albascan.al/en/',['Albascan Trucks & Buses sh.p.k.']]]
W+=[['ALA', 'Bilservice Åland', 'Mariehamn', [0], [0, 5], 'Bosch Car Service', 'https://www.bilservice.ax/', []],
['ALA', 'Sigges Verkstad', 'Mariehamn', [1, 3, 5, 6], [0], '', 'https://sigges.ax/', []],
['ALA', 'Håwe-Bil', 'Jomala', [0], [0, 1], '', 'https://hawe.ax/', []],
['ALA', 'J-S Däck', 'Mariehamn', [0, 1, 5, 6], [2, 0], '', 'https://jsdack.ax/', []],
['ALA', 'Rollic', 'Mariehamn', [0], [2, 0], 'Point S', 'https://www.rollic.ax/', []],
['ALA', 'Bil o Delar', 'Jomala', [0, 4], [0, 3, 4], '', 'https://bilodelar.ax/', []],
['ALA', 'Primabil Åland', 'Jomala', [0], [0], '', 'https://www.primabil.ax/', []],
['ALA', 'Ålands Bil & Plåt', 'Mariehamn', [0], [0, 3], '', 'https://tietopalvelu.ytj.fi/yritys/0205092-5', []],
['ALA', 'Ålands Bil & Maskin', 'Mariehamn', [0], [0], '', 'https://tietopalvelu.ytj.fi/yritys/0686477-4', []],
['ALA', 'Bilverkstan i Mariehamn', 'Mariehamn', [0], [0], '', 'https://tietopalvelu.ytj.fi/yritys/2759513-9', []],
['ALA', 'AE Bilverkstad', 'Mariehamn', [0], [0], '', 'https://tietopalvelu.ytj.fi/yritys/2877529-7', []],
['ALA', 'Motax', 'Mariehamn', [0], [0], '', 'https://tietopalvelu.ytj.fi/yritys/3149293-3', []],
['ALA', 'NiXTec', 'Jomala', [0], [0], '', 'https://tietopalvelu.ytj.fi/yritys/3573579-5', []],
['ALA', 'Ålands Billack', 'Jomala', [0], [3], '', 'https://tietopalvelu.ytj.fi/yritys/0529950-7', []],
['ALA', 'Ålands Fordonsskadecenter', 'Jomala', [0], [3], '', 'https://tietopalvelu.ytj.fi/yritys/3088047-5', []],
['ALA', 'Ronnys-Mek', 'Saltvik', [0], [0], '', 'https://tietopalvelu.ytj.fi/yritys/2768065-9', []],
['ALA', 'Jomala Bil & Lackservice', 'Hammarland', [0], [0, 3], '', 'https://tietopalvelu.ytj.fi/yritys/2510957-1', []],
['ALA', 'Dieselfabriken Eckerö', 'Eckerö', [0], [0], '', 'https://tietopalvelu.ytj.fi/yritys/2659987-5', []],
['ALA', 'Anderssons Bil och Service', 'Eckerö', [0], [0], '', 'https://tietopalvelu.ytj.fi/yritys/3508405-6', []],
['ALA', 'WL - Åland', 'Mariehamn', [0], [0], '', 'https://tietopalvelu.ytj.fi/yritys/2905515-2', []],
['ALA', 'GrundTech', 'Vårdö', [5], [0], '', 'https://tietopalvelu.ytj.fi/yritys/3628609-8', []],
['ALA', 'Auto-Service AX', 'Mariehamn', [0], [0], '', 'https://tietopalvelu.ytj.fi/yritys/3671354-7', ['Auto-Service']],
['ALB', 'Auto Mera', 'Durrës', [0, 1, 2, 3, 6], [0, 6], '', 'https://automera.al/', []],
['ALB', 'Grand Auto Center', 'Durrës', [0], [0], '', 'https://grandautocenter.al/sq/', []],
['ALB', 'Mektrin Motors', 'Durrës', [0, 1], [0, 1], '', 'https://mektrin.al/al', []],
['ALB', 'Toyota Albania', 'Kashar', [0], [0, 1], 'Toyota', 'https://toyotaalbania.al/', []],
['ALB', 'Tyremaster', 'Kashar', [0], [2], '', 'https://tyremaster.al/', []]]
W+=[['ALA','Fordonsmyndigheten','Mariehamn',[0,1],[10],'','https://www.fma.ax/',['Fordons myndigheten']]]
W+=[['AND', 'Pyrénées Motors', 'Sant Julià de Lòria', [0, 7], [0, 1], '', 'https://pyreneesmotors.ad/', []],
['AND', 'Becier Vehicles', 'Santa Coloma', [0], [0, 1], 'Renault', 'https://www.beciervehicles.ad/', []],
['AND', 'Garatge Nogreda', 'Andorra la Vella', [0], [0, 1], 'Nissan', 'https://nissan.garatgenogreda.ad/', ['Garatge Nogreda']],
['AND', 'Motors Andorra (Toyota, Lexus, Subaru)', 'les Escaldes', [0], [0, 1], 'Toyota', 'https://motorsandorra.com/', ['TOYOTA MOTORS']],
['AND', 'SEAT Andorra', 'les Escaldes', [0], [0, 1], 'Seat', 'https://www.seat.ad/', ['SEAT']],
['AND', 'Auto Muntatges KM0', 'les Escaldes', [0], [2, 5], '', 'https://www.automuntatgeskm0.com/', ['Auto Muntatges KM0']],
['AUT', 'Truck-Center Katzinger', 'Altenfelden', [1, 2], [0], '', 'https://www.truckcenter.at/de/', []],
['AUT', 'Gratz Fahrzeugbau', 'Gössendorf', [1, 6], [0, 3], '', 'https://www.gratz-fahrzeugbau.at/', []],
['AUT', 'Tachodienst', 'Linz', [1, 2], [5], '', 'https://www.tachodienst.at/home', []]]
# Lucky Car: the places on the page of the chain, each one with its own page
W+=[['AUT', 'Lucky Car, Untere Viaduktgasse 6', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1030-wien-untere-viaduktgasse-6/', []],
['AUT', 'Lucky Car, Davidgasse 50', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1100-wien-davidgasse-50/', []],
['AUT', 'Lucky Car, Oberlaa, Leopoldsdorfer Straße 1', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1100-wien-oberlaa-leopoldsdorfer-str-1/', []],
['AUT', 'Lucky Car, Altmannsdorfer Straße 30', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1120-wien-altmannsdorferstr-30/', []],
['AUT', 'Lucky Car, Breitenfurter Straße 143-147', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1120-wien-breitenfurterstr-143-147/', []],
['AUT', 'Lucky Car, Holzhausenplatz 1', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1140-wien-holzhausenplatz-1/', []],
['AUT', 'Lucky Car, Huglgasse 9', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1150-wien-huglgasse-9/', []],
['AUT', 'Lucky Car, Hernalser Hauptstraße 23', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1170-wien-hernalserstr-23/', []],
['AUT', 'Lucky Car, Heiligenstädter Lände 11', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1190-wien-heiligenstaedter-laende-11/', []],
['AUT', 'Lucky Car, Leopoldauerstraße 40', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1210-wien-leopoldauerstr-40/', []],
['AUT', 'Lucky Car, Pragerstraße 272', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1210-wien-pragerstr-272/', []],
['AUT', 'Lucky Car, Hirschstettnerstraße 44', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1220-wien-hirschstettnerstr-44/', []],
['AUT', 'Lucky Car, Percostraße 3', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1220-wien-percostr-3/', []],
['AUT', 'Lucky Car, Zwerchäckerweg 10', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1220-wien-zwerchaeckerweg-10/', []],
['AUT', 'Lucky Car, Laxenburger Straße 248a', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1230-wien-laxenburger-strasse-248a/', []],
['AUT', 'Lucky Car, Rudolf-Hirsch-Straße 3', 'Stockerau', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/stockerau/', []],
['AUT', 'Lucky Car, Industriestraße 1', 'Hagenbrunn', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/2201-hagenbrunn/', []],
['AUT', 'Lucky Car, Hauptstraße 4', 'Strasshof', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/2231-strasshof/', []],
['AUT', 'Lucky Car, Bruck-Hainburgerstraße 17', 'Schwechat', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/2320-schwechat/', []],
['AUT', 'Lucky Car, Konsumstraße 23', 'Vösendorf', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/2331-voesendorf/', ['Lucky Car 2331 Vösendorf']],
['AUT', 'Lucky Car, Enzersdorferstraße 7A', 'Brunn am Gebirge', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/2345-brunn-am-gebirge/', []],
['AUT', 'Lucky Car, Triesterstraße 11', 'Wiener Neudorf', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/2351-wr-neudorf/', []],
['AUT', 'Lucky Car, Tattendorfergasse 5-15', 'Baden bei Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/2500-baden-bei-wien/', []],
['AUT', 'Lucky Car, Fischauer Gasse 160', 'Wiener Neustadt', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/2700-wiener-neustadt-fischauer-gasse-160/', []],
['AUT', 'Lucky Car, Grazer Straße 31', 'Wiener Neustadt', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/2700-wr-neustadt/', []],
['AUT', 'Lucky Car, Mariazellerstraße 122+124', 'St. Pölten', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/3100-st-poelten/', []],
['AUT', 'Lucky Car, Aufeldgasse 64', 'Klosterneuburg', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/3400-klosterneuburg/', []],
['AUT', 'Lucky Car, Josef Reitherstraße 16', 'Tulln an der Donau', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/3430-tulln-an-der-donau/', []],
['AUT', 'Lucky Car, Wachaustraße 11', 'Krems an der Donau', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/3500-krems-wachaustrasse-11/', []],
['AUT', 'Lucky Car, Mattersburger Straße 9', 'Eisenstadt', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/7000-eisenstadt/', []],
['AUT', 'Lucky Car, Südring 310', 'Klagenfurt', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/9020-klagenfurt/', []],
['AUT', 'Lucky Car, Völkermarkterstraße 148', 'Klagenfurt', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/9020-klagenfurt-voelkermarkterstrasse-148/', []],
['AUT', 'Lucky Car, Maria-Gailer-Straße/Gw. Z2b', 'Villach', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/9500-villach-maria-gailer-strasse-2b/', []],
['AUT', 'Lucky Car, Wegscheider Straße 17', 'Leonding', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/4060-linz-leonding/', []],
['AUT', 'Lucky Car, Ennser Straße 18', 'Steyr', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/4400-steyr-ennser-strasse-18/', []],
['AUT', 'Lucky Car, Handelsring 5', 'Asten', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/4481-asten-handelsring-5/', []],
['AUT', 'Lucky Car, Linzer Straße 228', 'Wels', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/4600-wels-linzer-strasse-228/', []],
['AUT', 'Lucky Car, Alpenstraße 137', 'Salzburg', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/5020-salzburg-alpenstrasse-137/', []],
['AUT', 'Lucky Car, Bergerbräuhofstraße 45', 'Salzburg', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/5020-salzburg-bergerbraeuhofstrasse-45/', []],
['AUT', 'Lucky Car, Vogelweiderstraße 83', 'Salzburg', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/5020-salzburg/', []],
['AUT', 'Lucky Car, Kärntner Straße 329', 'Graz', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/8054-graz/', []],
['AUT', 'Lucky Car, Teslastraße 3', 'Grambach', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/8074-grambach-teslastrasse-3/', []],
['AUT', 'Lucky Car, Kärntner Straße 87', 'Leoben', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/8700-leoben-kaertner-strasse-87/', []],
['AUT', 'Lucky Car, Bundesstraße 47', 'Rum', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/6063-innsbruck-rum-bundesstrasse-47/', []],
['AUT', 'Lucky Car, Königshofstraße 48', 'Feldkirch', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/6800-feldkirch-koenigshofstrasse-48/', []],
['AUT', 'Lucky Car, Schwefel 47 und 49', 'Dornbirn', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/6850-dornbirn-schwefel-47-und-49/', []],
['AUT', 'Lucky Car, Dampfschiffstraße 16', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1030-wien-dampfschiffstr-16/', []],
['AUT', 'Lucky Car, Gürtellinie 135', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1090-wien-stadtbahnbogen-135-140/', []],
['AUT', 'Lucky Car, Favoritenstraße 218', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1100-wien-favoritenstr-218/', []],
['AUT', 'Lucky Car, Simmeringer Hauptstraße 178', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1110-wien-simmeringer-hauptstrasse-178/', []],
['AUT', 'Lucky Car, Schönbrunner Schlossstraße 9', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1120-wien-schoenbrunner-schlossstr-9/', []],
['AUT', 'Lucky Car, Linzer Straße 167', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1140-wien-linzer-strasse-167/', []],
['AUT', 'Lucky Car, Wattgasse 19', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1160-wien-wattgasse-19/', []],
['AUT', 'Lucky Car, Schumanngasse 95', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1170-wien-schumanngasse-95/', []],
['AUT', 'Lucky Car, Adalbert-Stifter-Straße 80', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1200-wien-adalbert-stifter-str-80/', []],
['AUT', 'Lucky Car, Leopoldauerstraße 42', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1210-wien-leopoldauerstr-42/', []],
['AUT', 'Lucky Car, Prager Straße 264 – 268', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1210-wien-prager-strasse-264-268/', []],
['AUT', 'Lucky Car, Altmannsdorfer Straße 146', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1230-wien-altmannsdorfer-strasse-146/', []],
['AUT', 'Lucky Car, Anton-Baumgartnerstraße 1', 'Wien', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/1230-wien-anton-baumgartnerstr-1/', []],
['AUT', 'Lucky Car, Franz Jonas Straße 4', 'St. Pölten', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/3100-st-poelten-franz-jonas-strasse-4/', []],
['AUT', 'Lucky Car, Reitherstraße 12', 'Tulln an der Donau', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/3430-tulln-reither-strasse-12/', []],
['AUT', 'Lucky Car, Wiener Straße 310/312', 'Graz', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/8051-graz-wiener-strasse-310-312/', []],
['AUT', 'Lucky Car, Puntigamer Straße 123', 'Graz', [0], [0, 3, 4], 'Lucky Car', 'https://www.lucky-car.at/standort/8055-graz-puntigamer-strasse-123/', []]]
TOWN={'ALB':{'Tiranë':'Tirana','Tirane':'Tirana','Kamez':'Kamëz','Gjirokaster':'Gjirokastër','Vore-Tirana':'Vorë'}}   # the same town written in two ways
I=json.load(open(D+'index.json'))
for cc in sorted({w[0] for w in W}):
    J=json.load(open(D+cc+'.json')); P,N,L=J['p'],J['n'],J['w']; add=upd=0
    L[:]=[o for o in L if (cc,o[0]) not in {('AND','local'),('AND','tires'),('AND','Serralleria Puy'),('AUT','Lucky Car'),('AUT','Lucky car'),('AUT','Lucky car - Lack & Karosserie, Kfz-Service, Autoglas'),('AUT','Lucky Car Innsbruck-Rum')}]   # not the name of a workshop
    P[:]=[TOWN.get(cc,{}).get(x,x) for x in P]
    for o in L: o[1]=P.index(P[o[1]]) if 0<=o[1]<len(P) else o[1]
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
