"""Workshop networks of the world: name | website(s) | group | other ways to write the name (regex). A workshop belongs to one when its website or its name says so."""
import re
T='''NAPA AutoCare|napaonline.com,napaautocare.com,napaautopro.com,napacanada.com|Genuine Parts|napa auto ?(care|pro)
Jiffy Lube|jiffylube.com|Shell
Firestone Complete Auto Care|firestonecompleteautocare.com|Bridgestone|firestone complete
Tires Plus|tiresplus.com|Bridgestone
Caliber Collision|caliber.com|Caliber
Gerber Collision & Glass|gerbercollision.com|Boyd Group|gerber collision
Crash Champions|crashchampions.com|
Classic Collision|classiccollision.com|
CARSTAR|carstar.com,carstar.ca|Driven Brands
ABRA|abraauto.com|Driven Brands|\\babra auto
Fix Auto|fixauto.com,fixautousa.com|
Maaco|maaco.com|Driven Brands
Meineke|meineke.com,meineke.ca,meineke.mx,meinekepr.com|Driven Brands
Take 5 Oil Change|take5.com|Driven Brands|take 5 oil
Valvoline Instant Oil Change|vioc.com,expresscare.com|Valvoline|valvoline (instant|express)
Mavis|mavis.com|Mavis|mavis (tire|discount)
Express Oil Change|expressoil.com|Mavis
Tire Kingdom|tirekingdom.com|Mavis
NTB|ntb.com|Mavis|national tire (& |and )?battery
Discount Tire|discounttire.com|Discount Tire
Big O Tires|bigotires.com|
Les Schwab|lesschwab.com|
Pep Boys|pepboys.com|
Monro|monro.com,mrtire.com,thetirechoice.com|Monro|monro (auto|muffler)|mr\\.? tire auto
Midas|midas.com,midas.ca,midas.com.au,midasnz.co.nz,midas.co.za,midas.com.mx,midas.fr,midas.es,midas.it,midas.be,midas.pt,midaskenya.com,midas.sn,midas.ci,midas.re,midastunisie.tn,midas-antilles.fr||
Safelite AutoGlass|safelite.com,safl.it|Belron|safelite
Glass Doctor|glassdoctor.com|Neighborly
Auto Glass Now|autoglassnow.com|Driven Brands
Novus Glass|novusglass.com,novus.co.nz||novus (auto ?)?glass
Christian Brothers Automotive|cbac.com|
Strickland Brothers|sboilchange.com|
Precision Tune Auto Care|precisiontune.com,precisiontunegcc.com||precision tune
Grease Monkey|greasemonkey.com,greasemonkeymexico.com|
Quick Lane|quicklane.com|Ford
Motorcraft Omnicraft Service||Ford|omnicraft
AAMCO|aamco.com||aamco
Speedco|speedco.com,loves.com|Love's|\\bspeedco\\b
FleetPride|fleetpride.com|
TA Truck Service|ta-petro.com|TravelCenters of America|\\bta truck service
RNR Tire Express|rnrtires.com|
Auto Value|autovalue.com,autovaluestores.com,myautovaluestore.com|Aftermarket Auto Parts Alliance|auto value (certified|service)
Bumper to Bumper|bumpertobumper.com,bumpertobumper.ca,btbautoparts.com|Aftermarket Auto Parts Alliance
TECHNET|technetprofessional.com|Advance Auto Parts|\\btechnet (auto|professional)
ACDelco Service|acdelco.com|General Motors|ac ?delco
OK Tire|oktire.com|
Kal Tire|kaltire.com|
Fountain Tire|fountaintire.com|
Tirecraft|tirecraft.com|
Integra Tire|integratire.com|
Mr. Lube|mrlube.com||mr\\.? lube
Speedy Glass|speedyglass.ca|Belron
Great Canadian Oil Change|gcoc.ca|
Uniglass|uniglassplus.com|
VitrXpert|vitrxpert.com|
Mister Transmission|mistertransmission.com|
Certified Auto Service|certifieautoservice.ca|Uni-Select
Auto Mécano|automecano.ca|
Carrossier ProColor|procolor.com||procolor
Krown|krown.com||krown rust
Active Green + Ross|activegreenross.com||active green
Canadian Tire Auto Service|canadiantire.ca||canadian tire auto
SpeeDee|speedee.com.mx|
Tersa Llantas|tersallantas.com|
Jasman|jasman.com.mx|
Radial Llantas|radialllantas.com|
Servimax Llantas|servimax.com.mx|
Vitrocar|vitrocar.com.mx|
Super Service Bridgestone|bridgestone.com.mx|Bridgestone|^bridgestone llantera
Marpa Llantas|marpallantas.com|
Astrollantas|astrollantas.com|
Avante Llantas|avantellantas.com|
Repuestos Gomera|gomeraspr.com|
DPaschoal|dpaschoal.com.br|DPaschoal
Pirelli dealers|pirelli.com|Pirelli|^pirelli (pneu|reven|truck)
Muniz Auto Center|munizautocenter.com.br|
Bono Pneus|bonopneus.com.br|
Della Via Pneus|dellavia.com.br|
HC Pneus|hcpneus.com.br|
Impacto Prime|impactoprime.com.br|
Super Visão Vistorias|supervisao.com|
Porto Seguro Auto Center|portoseguro.com.br||centro automotivo porto
Autoglass (Brazil)|autoglassonline.com.br,autoglass.com.br|
Renault Minuto|||renault minuto
Servitecas Goodyear||Goodyear|serviteca
Energiteca|energiteca.com||energiteca
Autolab|autolab.com.co|
Mansuera|mansuera.com|
Autoplanet|autoplanet.cl|
Rosen Brakes|||frenos rosen
Super Baterías|superbaterias.com|
Vifrio|vifrio.com|
ARA Car Glass|||
Kwik Fit|kwik-fit.com,kwik-fit.nl|ITOCHU
Halfords Autocentre|halfordsautocentres.com|Halfords
National Tyres and Autocare|national.co.uk|Halfords
ATS Euromaster|atseuromaster.co.uk|Michelin
ChipsAway|chipsaway.co.uk,chipsaway.at|
HiQ|hiqonline.co.uk,hiq.co.za|Goodyear|\\bhi-?q (tyre|auto)
F1 Autocentres|f1autocentres.co.uk||formula one autocentre|f1 autocentre
Protyre|protyre.co.uk|
National Windscreens|nationalwindscreens.co.uk|
Autoglass|autoglass.co.uk|Belron|^autoglass\\b(?!.*(brasil|ltda))
Auto Windscreens|autowindscreens.co.uk,rac.co.uk|Markerstudy
Nationwide Vehicle Repairs|nationwiderepairs.co.uk|
Tyre Pros|tyrepros.co.uk|
Tructyre|tructyre.co.uk|
Mr Clutch|mrclutch.com|
Mr Tyre|mrtyre.com|
Merityre|merityre.co.uk|
Just Tyres|justtyres.co.uk|
etyres|etyres.co.uk|
In'n'Out Autocentres|inoautocentres.co.uk||in.?n.?out autocent
Revive!|revive-uk.com|
Servicesure|servicesure.co.uk|The Parts Alliance|servicesure
Approved Garages|approvedgarages.co.uk|Euro Car Parts
UNIPART Car Care Centre||Unipart|unipart car care
Tyrestop|tyrestop.ie,tyrestop.com|
Advance Pitstop|advancepitstop.com|
Atlas Autoservice|atlasautoservice.ie|
ATU|atu.de,atu.at|Mobivia|\\ba\\.?t\\.?u\\.? (auto|fil)
Pitstop|pitstop.de,pit-stop.de||pitstop.de
Premio Reifen + Autoservice|premio.de,premio.ch,premio.nl|Goodyear|premio reifen
Vergölst|vergoelst.de|Continental
Euromaster|euromaster.de,euromaster-neumaticos.es,euromaster.fr,euromaster-pneumatici.it,euromaster.nl,euromaster.pl,euromaster.com.tr,euromaster.fi,euromaster.dk,euromaster.se,euromaster.at,euromaster.ch,euromaster.ro,euromaster.cz,euromaster.lt,euromaster.pt|Michelin
First Stop|firststop.de,firststop.es,firststop.fr,firststop.be,firststop.ie|Bridgestone
Driver Center|drivercenter.eu|Pirelli
Pneuhage|pneuhage.de|
Reifen1+|reifen1plus.de||reifen1\\+
Quick Reifendiscount|quick.de|Goodyear
Point S|points.fr,point-s.de,point-s.be,point-s.ca,point-s.co.za,point-s.ma|Point S|point[ -]?s\\b
Autofit|autofitpartner.de,autofit.gr|
1a autoservice|go1a.de,go1a.ch|Coparts|1a ?auto ?service
Auto Plus||Carat|\\bad-?autodienst
AD AutoDienst|ad-autodienst.de|ADI
Meisterhaft|meisterhaft.com|ATR|meisterhaft
Profi Service Werkstatt|profi-service-werkstatt.de|
KS Autoglas|ksautoglas.com||ks autoglas
Wintec Autoglas|wintec-autoglas.de|
junited Autoglas|junited-autoglas.de|
Carglass|carglass.de,carglass.fr,carglass.es,carglass.it,carglass.nl,carglass.be,carglass.pt,carglass.at,carglass.ch,carglass.se,carglass.no,carglass.dk,carglass.fi,carglass.hu,carglass.gr,carglass.ee|Belron
Bosch Car Service|boschcarservice.com,boschcarservice.es,boschcarservice.fr,bosch-service.pl,boschcarsa.co.za|Bosch|bosch (car )?service|bosch[- ]dienst|бош (авто|кар) ?сервис
Identica|identica.de||\\bidentica\\b
Five Star|five-star.fr|Axalta|carrosserie five ?star
Lucky Car|lucky-car.at|
Forstinger|forstinger.com|
Profi Reifen|profi-reifen.at|
BestDrive|bestdrive.dk,bestdrive.at,bestdrive.ch,bestdrive.cz,bestdrive.pl,bestdrive.no,bestdrive.fr,bestdrive.co.za|Continental
Reifen John|reifen-john.com|
Fastbox|fastbox.at|Bridgestone
Stop+go|stopgo.ch|AMAG|stop ?\\+ ?go
Garage Plus|garageplus.ch||garage plus\\b
Adam Touring|adam-touring.ch|
AD Garage|ad.fr,ad-auto.fr,adgarage.ro,adparts.com|ADI|garage ad\\b|\\bad (garage|expert|carrosserie)|talleres? ad\\b
Top Garage|top-garage.fr|Alliance Automotive Group
Precisium|precisium.fr|Alliance Automotive Group
Garage Premier|garage-premier.fr|
Proximeca|proximeca.fr|
Mon Auto Conseil|myautoconseil.com|
Motrio|motrio.fr|Renault Group
Eurorepar Car Service|eurorepar.fr,eurorepar.es,eurorepar.be|Stellantis|euro ?repar
Speedy|speedy.fr|Bridgestone|^speedy\\b(?! ?glass)
Norauto|norauto.fr,norauto.es,norauto.it,norauto.pt|Mobivia
Feu Vert|feuvert.fr,feuvert.es,feuvert.pt|Feu Vert
Roady|roady.fr,roady.pt|Les Mousquetaires
Carter-Cash|carter-cash.com|Mobivia
L'Auto E.Leclerc|e.leclerc|E.Leclerc|leclerc.{0,4}auto|auto e\\.? ?leclerc
Delko|delko.com|
Vulco|vulco.fr,vulco.es|Goodyear
Siligom|siligom.fr|
Profil Plus|profilplus.fr|
Eurotyre|eurotyre.fr|
France Pare-Brise|franceparebrise.fr|
Mondial Pare-Brise|mondialparebrise.fr|
A+Glass|aplusglass.com||a\\+ ?glass
Glass Auto Service|glassauto.fr|
123 Pare-Brise|123parebrise.fr|
Autosur|autosur.fr,autosur.com|
Dekra|dekra-norisko.fr,dekra.de,dekra.fr,dekra-pl.com,dekra.dk,dekra.com.br,dekra-bilbesiktning.se,dekra-katsastus.fi|DEKRA
Autovision|autovision.fr|
Sécuritest|securitest.fr|SGS
Auto Sécurité|autosecurite.com|SGS
TÜV SÜD|tuvsud.com,autopartner-portal.de|TÜV SÜD
TÜV NORD|tuev-nord.de|TÜV NORD
TÜV Rheinland|tuv.com|TÜV Rheinland
TÜV Hessen|tuev-hessen.de|
Applus+|applusbilsyn.dk,bilsyn.dk,applusiteuve.com|Applus+|applus
Glassdrive|glassdrive.es,glassdrive.it,glassdrive.pt,glassdrive.no,glassdrive.fi,glassdrive.gr|Saint-Gobain
Confortauto|confortauto.com,confortauto.pt,neumaticossoledad.com|Grupo Soledad
Ralarsa|ralarsa.com|
Cristalbox|cristalbox.es|
Eurotaller|eurotaller.com|Alliance Automotive Group
Rodi Motor Services|rodi.es|
Aurgi|aurgi.com|
Detailcar|detailcar.es|
SPG Talleres|spgtalleres.com|Grupo Serca
Revisa Tus Neumáticos|revisatusneumaticos.es|
Vetrocar|vetrocar.it|
Doctor Glass|doctorglass.com|
Punto Pro|puntopro.it||punto pro\\b
a posto|aposto.it|Autodis Italia
Point Service|pointservice.net|
MyAdj|myadj.it|
Checkstar|magnetimarelli-checkstar.it|Marelli|check ?star
Car Clinic|carclinic.it|
UnipolGlass|unipolglass.it|Unipol
Pneusmarket|pneusmarket.it|
MyForce|myforce.pt|
Controlauto|controlauto.pt|
TopCar|topcar.com.pt|
Auto Check Center|autocheckcenter.pt,autocheckcenter.ro|Nexus|auto ?check ?center
Carby|carby.pt|
ExpressGlass|expressglass.pt|
TOP TRUCK|toptruck.pt|Groupauto International|\\btop ?truck\\b
Alltrucks|alltrucks.com|Bosch, Knorr-Bremse and ZF|\\balltrucks\\b
O.K. Serwis|okserwis.pl|
Q-Service|qservicecastrol.eu,q-service.hu,q-service.sk,q-service.bg,q-service.hr|Inter Cars|\\bq[- ]?service\\b
MotoDocs||
Autoland|auto-land.pl|
Speed Car|speedcar.pl|
ProfiAuto Serwis|profiauto.pl|Moto-Profil|profi ?auto serwis
Perfect Service||Inter Cars|perfect service
MECA|meca.no,meca.se|Meko
Mekonomen|mekonomen.no,mekonomen.se,mekonomen.fi,mekonomen.pl|Meko
MekoPartner|mekopartner.se|Meko
Speedy Bilservice|speedybilservice.se|Meko
Autoexperten|autoexperten.se|
AD Bilverkstad|adbildelar.se||ad bilverkstad
Vianor|vianor.no,vianor.se,vianor.fi,vianor.com,vianor.ua|Nokian Tyres
Däckskiftarna|dackskiftarna.se|
Däckia|dackia.se|
Super Däck|superdack.se|
DäckTeam|dackteam.se,dekkteam.no|Goodyear|d[äe]c?k ?team
Däckpartner|dackpartner.se,daekpartner.dk||d[äæ]c?kpartner
Werksta|werksta.se,werksta.no|
Ryds Bilglas|rydsbilglas.se,rydsglas.se|
Besikta Bilprovning|besikta.se|
Opus Bilprovning|opus.se|
Bilprovningen|bilprovningen.se|
Carspect|carspect.se|
Superdekk|superdekk.no|
Sjekkpunkt|sjekkpunkt.no|
Automester|automester.no,automester.dk|
MPS Bilskade|mpsbilskade.no|
BilXtra|bilxtra.no|
Snap Drive|snapdrive.no|
Riis Bilglass|bilglass.no|
NAF Senter|naf.no|
Thansen|thansen.no,thansen.dk|
Din Bilpartner|dinbilpartner.dk|
CarPeople|carpeople.dk|
Quickpoint|quickpoint.dk|
Hella Service Partner|hellaservicepartner.dk|Hella|hella service
Super Dæk Service|sds.dk|
Dansk Bilglas|bilglas.dk,dansk-bilglas.dk|
AutoMester Autoplus||
A-Katsastus|a-katsastus.fi|
K1 Katsastus|k1katsastus.fi|
Plus Katsastus|plus.fi||plus katsastus
Autoklinikka|autoklinikka.fi|
Raskone|raskone.fi|
Atoy Autohuolto|atoyautohuolto.fi|
Profile Tyrecenter|profile.nl,profiletyrecenter.nl,profile.be,profiletyrecenter.be|
Autotaalglas|autotaalglas.nl|
AutoVakmeester|autovakmeester.nl|
NexDrive|nexdrive.nl|Nexus
CarProf|carprof.nl|LKQ
James Autoservice|jamesautoservice.nl|
Bosch Car Service Vakgarage|||
Vakgarage|vakgarage.nl||vakgarage
AutoFirst|autofirst.nl||\\bautofirst\\b
ASN Autoschade|asnautoschade.nl|
Care Autoschade|care-autoschade.nl|
ABS Autoherstel|absautoherstel.nl|
Schadenet|schadenetreco.nl,schadenet.nl||schadenet
Q-Team|qteam.be|
Auto 5|auto5.be|Mobivia|\\bauto ?5\\b
Autoglass Clinic|autoglassclinic.be|
123 Autoservice|123autoservice.be|
AutoCrew|autocrew.com|Bosch|auto ?crew
Auto Kelly Autoservis|autokelly.cz|LKQ|auto ?kelly
AG Experts|agexperts.cz|
Hornet Autosklo|hornet.sk|
Bárdi Autó|bardiauto.hu,bardiauto.ro,bardiauto.sk|
Marso|marso.hu|
Unix Autó|unixauto.hu|
Autokarma|autokarma.ro|
Austroglass|austroglass.ro|
Castrol Service|castrol.com,castrolautoservice.in|Castrol|castrol (auto )?service
Quartz Auto Services|totalenergies.com,totalenergies.ng,totalenergies.tn,totalenergies.com.pr,totalenergies.ma,totalenergies.rs,totalenergies.my,totalenergies.ae,totalenergiesenergies.com|TotalEnergies|quartz auto|rapid oil change
Mobil 1 Center|mobil.co.th,mobil.eg,mobil.com,mobil.co.in|ExxonMobil|mobil 1 (centre|center|car care)
Mobil Autocare|mobil.co.id|ExxonMobil|mobil car care
Shell Helix Service|shell.eg,shellservicecentersa.com,shellpartnerworkshops.in|Shell|shell (helix )?(service|auto ?care)
AMZS|amzs.si|
Mr. KTEO|mrkteo.gr||mr\\.? ?kteo
Lassa|lassa.com.tr|Brisa|\\blassa\\b
Petlas|petlas.com.tr|Petlas|\\bpetlas\\b
Otopratik|otopratik.com.tr|Brisa
Pilot Garage|pilotgarage.com|
Otorapor|otorapor.com|
Umran Oto Ekspertiz|umranoto.com.tr|
RS Oto Ekspertiz|rsotoekspertiz.com|
Auto King|autoking.com.tr|
Lasmax|lasmax.com.tr|
Wilgood|wilgood.ru||wilgood|вилгуд
FIT Service|fitauto.ru||fit ?service|фит ?сервис
Koleso|koleso.ru||^колесо
ShinService|shinservice.ru||шинсервис
Belyi Servis|beliyservice.ru||белый сервис
Avtomotiv|avtomotiv.ru|
Bi-bi|bi-bi.ru|
Bitstop|bitstop.ru|
Tire Centre (Kazakhstan)|tyre-service.kz|
Repco Authorised Service|repcoservice.net,repco.com.au,repco.co.nz|GPC Asia Pacific|repco (authorised|service)
mycar Tyre & Auto|mycar.com.au||mycar tyre|kmart tyre
Ultra Tune|ultratune.com.au|
Bridgestone Select|bridgestone.com.au,bridgestonetyres.com.au,bridgestone.co.in,bridgestone.co.nz,bridgestonetyres.co.nz|Bridgestone|bridgestone (select|service|tyre cent)
Beaurepaires|beaurepaires.com.au,beaurepaires.co.nz|Goodyear
Bob Jane T-Marts|bobjane.com.au||bob jane
JAX Tyres & Auto|jaxtyres.com.au|Hankook|\\bjax tyre
Goodyear Autocare|goodyearautocare.com.au,goodyear.com|Goodyear|goodyear auto ?care
Tyrepower|tyrepower.com.au,tyrepower.co.nz|
Tyreright|tyreright.com.au|
Tyres & More|tyresandmore.com.au,tyresandmore.com|
TYREPLUS|tyreplus.com.au,tyreplus.co.th,tyreplus.com.my,tyreplus.com.tw,tyreplus-me.com|Michelin|tyre ?plus|驰加
Dunlop Super Dealer|dunlopsuperdealer.com.au|Goodyear
Pedders Suspension|pedders.com.au|
Carline|carline.com.au|
Natrad|natrad.com.au|
O'Brien AutoGlass|obrien.com.au|Belron|o.?brien auto ?glass
Instant Windscreens|instantwindscreens.com.au|Belron
Capital S.M.A.R.T|capitalsmart.com.au||capital s\\.?m\\.?a\\.?r\\.?t
Smith&Smith|smithandsmith.co.nz|Belron|smith ?& ?smith
Pit Stop (New Zealand)|pitstop.co.nz|
Advantage Tyres|advantagetyres.co.nz|
VTNZ|vtnz.co.nz|
Auto Super Shoppe|autosupershoppes.co.nz|
Tony's Tyre Service|tonys.nz|
Carters Tyre Service|carterstyres.co.nz|
MRF Tyres|mrftyres.com|MRF|\\bmrf (tyre|t&s|tires)
JK Tyre Steel Wheels|jktyre.com|JK Tyre|jk tyre
Apollo Tyres Zone|apollotyres.com|Apollo Tyres|apollo (tyre|zone)
CEAT Shoppe|ceat.com|CEAT|ceat shoppe
Yokohama Club Network|yokohama-india.com|Yokohama
Michelin Priority Partner|michelin.in|Michelin
Bosch Car Service India|||
Mahindra First Choice|mahindrafirstchoice.com|Mahindra|mahindra first choice
GoMechanic|gomechanic.in||go ?mechanic
Carz||
VehicleCare|vehiclecare.in|
Doctor Garage|doctorgarage.in|
CarzSpa|carzspa.com|
3M Car Care|3mindia.co.in|3M|3m car care
Hero Service|heromotocorp.com|Hero MotoCorp
TVS Service|tvsmotor.com|TVS
LAUGFS Eco Sri|ecosri.lk|
Auto Miraj|automiraj.lk|
Autobacs|autobacs.com,autobacs.co.th|Autobacs Seven
Yellow Hat|yellowhat.jp|Yellow Hat
Tire-kan|taiyakan.co.jp|Bridgestone
Jms|jms-car.com|Toyota|ジェームス
Keeper Labo|keeperlabo.jp|
Kobac|kobac.co.jp|Kobac
Speedmate|speedmate.com|SK Speedmate
Bluehands|hyundai.com/kr|Hyundai
Tyre More|tyremore.co.kr||타이어모어
Tire Bank|tirebank.com|Tire Bank
Tire Pro|tirepro.co.kr|Kumho
Auto Oasis|autooasis.com||
Tire Tech Plus|nexentire.com|Nexen
B-Quik|b-quik.com|Meltemi|b-?quik|บี-?ควิก
Cockpit|cockpit.co.th|Bridgestone|ค็อกพิท
Autoclik|autoclikfastfit.com|ACG|auto ?clik
Thai Car Glass|thaicarglass.com|
Planet Ban|planetban.com|
Shop&Drive|shopanddrive.com|Astra Otoparts|shop ?& ?drive
AHASS|astra-honda.com|Astra Honda|\\bahass\\b
Dokter Mobil|doktermobil.com|
Auto2000|auto2000.co.id|Toyota|\\bauto ?2000\\b
Rapidé|rapide.ph|
Motech|motechonline.com|
Motolite|motolite.com|
Michelin Car Service|michelin.vn|Michelin|michelin car service
Otopro|otopro.net|
Auto365|auto365.vn|
Carpla Service|carpla.vn|
Continental BestDrive Malaysia|continental-tyres.com.my|Continental
MyMechanic|mymechanic.me|
Dr. Cermin|drcermin.com|
Lim Tayar|limtayar.com.my|
Puspakom|puspakom.com.my|
9to9|9to9.com.tw|
Car1 (車麗屋)|car1.com.tw||車麗屋
NTI Car Service|nti.hk|
Vicom|vicom.com.sg|
Supa Quick|supaquick.com,supaquick.co.za|Bridgestone
Tiger Wheel & Tyre|twt.co.za,twt.co.zw|
PG Glass|pgglass.co.za|Belron
Glasfit|glasfit.com|
Autoboys|autoboys.co.za|
Tyremart|tyremart.co.za|
Cartime|cartime.co.za|
Battery Centre|batterycentre.co.za,firstbatterycentre.co.za|
Car Care Clinic|carcareclinic.co.za|
Trentyre|trentyre.co.za|Goodyear
AutoXpress|auto-xpress.co.ke,auto-xpress.co.ug,auto-xpress.co.tz,auto-xpress.co.zm,auto-xpress.co.rw|AutoXpress|auto ?xpress
Fit & Fix|fitandfix.com||fit ?(&|and) ?fix
Ghataty|ghataty.com||ghataty|غطاطي
Tamco|tamcotire.com,tamcoshop.com|
Petromin Express|petromin.com|Petromin|petromin express|بترومين
Fast Track (Emarat)|fasttrackemarat.com|Emarat
Al Mailem Tires|almailemgroup.com||al ?mailem
Armtek|armtek.by,armtek.ru|Armtek|armtek
Meineke Saudi||
Winzer Auto||
Technocar Service||
Texx Service|texx.by|
Inter Cars workshops|||
Nesdekk|nesdekk.is|
N1|n1.is||\\bn1 bíla
Tyre Warehouse|tyrewarehousejm.com|
Auto Kadiu|kadiu.al|'''
D={};X=[];GR={}
for l in T.split('\n'):
    p=(l+'|||').split('|'); n=p[0].strip(); w,g,r=p[1],p[2].strip(),'|'.join(l.split('|')[3:])
    if not w and not r: continue
    for d in w.split(','):
        if d: D[d.strip()]=n
    if g: GR[n]=g
    b=re.sub(r'\\ ',r'[ -]?',re.escape(re.sub(r' \(.*','',n).lower()))
    X.append((n,re.compile(r if r else r'^'+b+r'\b' if len(n)>4 else r'^\b$',re.I)))
import json,os
for d,n in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"networks_local.json"),encoding="utf8")).items(): D.setdefault(d,n)   # smaller networks, known by the website that their workshops share
def host(w):
    m=re.match(r'(?:https?:/+)?(?:www\d?\.)?([^/:?#]+)',(w or '').lower()); d=m[1].split('.') if m else ['']
    return '.'.join(d[-3:]) if len(d)>2 and len(d[-2])<=3 and len(d[-1])==2 else '.'.join(d[-2:])
NO=re.compile(r'^(napa auto parts|repco|supercheap)|parking|car ?wash',re.I)
def world(name,web=''):
    """Network of a workshop, or ''"""
    h=host(web); n=D.get(h)
    if n: return n
    for k,r in X:
        if r.search(name): return k
    return ''
