# name | regular expression on the company name | what it makes | official site
RAW='''Caterpillar|^CATERPILLAR|Engines and machines|https://parts.cat.com/
Cummins|^CUMMINS (?!FILT)|Engines|https://www.cummins.com/parts
Fleetguard|^FLEETGUARD|^CUMMINS FILT|Filters|https://www.fleetguard.com/
General Motors / ACDelco|^GENERAL MOTORS|^GM |^AC DELCO|^ACDELCO|Vehicles and parts|https://www.acdelco.com/
Ford / Motorcraft|^FORD MOTOR|^MOTORCRAFT|Vehicles and parts|https://www.motorcraft.com/
Stellantis / Mopar|^CHRYSLER|^FCA US|^MOPAR|Vehicles and parts|https://www.mopar.com/
Navistar / International|^NAVISTAR|^INTERNATIONAL HARV|Trucks and engines|https://www.internationaltrucks.com/
Detroit Diesel|^DETROIT DIESEL|Engines|https://www.demanddetroit.com/
MTU / Rolls-Royce Power Systems|^ROLLS-ROYCE SOLUTIONS|^MTU |Engines|https://www.mtu-solutions.com/
Daimler Truck / Freightliner|^DAIMLER|^FREIGHTLINER|Trucks|https://www.daimlertruck.com/
Mercedes-Benz|^MERCEDES|Vehicles|https://www.mercedes-benz.com/
Volvo|^VOLVO|^AKTIEBOLAGET VOLVO|Trucks, machines and engines|https://www.volvotrucks.com/
Mack|^MACK TRUCKS|Trucks|https://www.macktrucks.com/
PACCAR / Kenworth / Peterbilt / DAF|^PACCAR|^KENWORTH|^PETERBILT|^DAF |Trucks|https://www.paccarparts.com/
MAN|^MAN TRUCK|^MAN DIESEL|^MAN NUTZ|^MAN AKT|Trucks and engines|https://www.man.eu/
Scania|^SCANIA|Trucks and engines|https://www.scania.com/
Iveco|^IVECO|Trucks|https://www.iveco.com/
Renault Trucks / Renault|^RENAULT|Trucks and cars|https://www.renault-trucks.com/
Volkswagen|^VOLKSWAGEN|Vehicles|https://www.volkswagen.com/
BMW|^BMW|^BAYERISCHE MOT|Vehicles|https://www.bmwgroup.com/
Toyota|^TOYOTA|Vehicles|https://www.toyota-global.com/
Nissan|^NISSAN|Vehicles|https://www.nissan-global.com/
Isuzu|^ISUZU|Trucks and engines|https://www.isuzu.co.jp/world/
Land Rover / Jaguar|^LAND ROVER|^JAGUAR|Vehicles|https://www.jaguarlandrover.com/
Oshkosh|^OSHKOSH|Trucks|https://oshkoshdefense.com/
AM General|^AM GENERAL|Trucks|https://www.amgeneral.com/
John Deere|^DEERE|^JOHN DEERE|Farm machines and engines|https://partscatalog.deere.com/
CNH / Case / New Holland|^CNH|^CASE |^NEW HOLLAND|Farm machines|https://www.mycnhstore.com/
AGCO / Massey Ferguson|^AGCO|^MASSEY|Farm machines|https://www.agcocorp.com/
Komatsu|^KOMATSU|Machines|https://www.komatsu.com/
JCB|^JCB|^J\\.? ?C\\.? ?BAMFORD|Machines|https://www.jcb.com/
Perkins|^PERKINS ENG|Engines|https://www.perkins.com/
Deutz|^DEUTZ|Engines|https://www.deutz.com/
Kubota|^KUBOTA|Engines and machines|https://www.kubota.com/
Yanmar|^YANMAR|Engines|https://www.yanmar.com/
Lister Petter|^LISTER|Engines|https://www.lister-petter.com/
Bosch|^BOSCH|^ROBERT BOSCH|Electrical, injection, brakes|https://www.boschaftermarket.com/
ZF|^ZF |^SACHS|^LEMFORDER|^TRW AUTO|Gearboxes, steering, chassis|https://aftermarket.zf.com/
WABCO|^WABCO|^WESTINGHOUSE BREM|Brakes for trucks|https://www.wabco-customercentre.com/
Knorr-Bremse|^KNORR|Brakes for trucks|https://www.knorr-bremse.com/
Bendix|^BENDIX|Brakes for trucks|https://www.bendix.com/
Haldex|^HALDEX|Brakes for trucks|https://www.haldex.com/
Meritor|^MERITOR|^ARVINMERITOR|^ROCKWELL (INTERNATIONAL|AUTOMOTIVE).*(AUTO|AXLE)|Axles and brakes|https://www.meritor.com/
Dana / Spicer|^DANA |^SPICER|Axles and drivelines|https://www.dana.com/
Eaton|^EATON|Clutches and gearboxes|https://www.eaton.com/
Allison Transmission|^ALLISON TRANS|Gearboxes|https://www.allisontransmission.com/
BorgWarner|^BORG ?WARNER|^BORG-WARNER|Turbos and drivetrain|https://www.borgwarner.com/
Garrett|^GARRETT|Turbos|https://www.garrettmotion.com/
Delphi|^DELPHI|Injection and electrical|https://www.delphiautoparts.com/
Denso|^DENSO|^NIPPONDENSO|Electrical and air conditioning|https://www.denso-am.eu/
Stanadyne|^STANADYNE|Injection|https://stanadyne.com/
Prestolite / Leece-Neville|^PRESTOLITE|^LEECE|Starters and alternators|https://www.prestolite.com/
Delco Remy|^DELCO REMY|^REMY|Starters and alternators|https://www.delcoremy.com/
Valeo|^VALEO|Electrical, clutches, lights|https://www.valeoservice.com/
Hella|^HELLA|Lights and electrical|https://www.hella.com/
Truck-Lite|^TRUCK-LITE|^TRUCK LITE|Lights|https://www.truck-lite.com/
Grote|^GROTE|Lights|https://www.grote.com/
Donaldson|^DONALDSON|Filters|https://shop.donaldson.com/
Baldwin|^BALDWIN FILT|Filters|https://www.baldwinfilters.com/
WIX|^WIX|Filters|https://www.wixfilters.com/
MANN-FILTER|^MANN.?(\\+|AND|U)?.?HUMMEL|^MANN ?& ?HUMMEL|^FILTERWERK MANN|Filters|https://www.mann-filter.com/
Mahle / Knecht|^MAHLE|^KNECHT|Filters and engine parts|https://www.mahle-aftermarket.com/
Parker / Racor|^PARKER.?HANNIFIN|^RACOR|Filters and hydraulics|https://www.parker.com/
Luber-finer / Champion Laboratories|^CHAMPION LAB|Filters|https://www.luberfiner.com/
K&N|^K ?(&|AND) ?N ENG|Filters|https://www.knfilters.com/
Champion|^CHAMPION SPARK|Spark plugs|https://www.championautoparts.com/
NGK|^NGK|Spark plugs|https://www.ngkntk.com/
Gates|^GATES|Belts and hoses|https://www.gates.com/
Dayco|^DAYCO|Belts and hoses|https://www.dayco.com/
Continental|^CONTINENTAL (TEVES|AUTO|AKT|TIRE|AG|GUMMI|REIFEN)|Tyres, belts, brakes|https://www.continental.com/
Goodyear|^GOODYEAR|^THE GOODYEAR|Tyres and belts|https://www.goodyear.com/
Michelin|^MICHELIN|Tyres|https://www.michelin.com/
Bridgestone / Firestone|^BRIDGESTONE|^FIRESTONE|Tyres and air springs|https://www.bridgestone.com/
Federal-Mogul / Fel-Pro|^FEDERAL.?MOGUL|^FEL-?PRO|Seals and engine parts|https://www.drivparts.com/
Garlock / Stemco|^STEMCO|^GARLOCK|Seals and hubs|https://www.stemco.com/
Freudenberg / Corteco|^FREUDENBERG|^CORTECO|Seals|https://www.corteco.com/
SKF / Chicago Rawhide|^SKF|^CHICAGO RAWHIDE|^CR SERVICES|Bearings and seals|https://www.skf.com/
Timken|^TIMKEN|^THE TIMKEN|^TORRINGTON|^MPB CORP|Bearings|https://www.timken.com/
Schaeffler / FAG / INA / LuK|^SCHAEFFLER|^FAG |^INA |^LUK |Bearings and clutches|https://vehiclelifetimesolutions.schaeffler.com/
NSK|^NSK|^RHP |Bearings|https://www.nsk.com/
NTN / SNR|^NTN|^SNR |^SOCIETE NOUVELLE DE ROUL|^BOWER|Bearings|https://www.ntn-europe.com/
Koyo / JTEKT|^KOYO|^JTEKT|Bearings|https://koyo.jtekt.co.jp/en/
RBC / Fafnir|^RBC |^ROLLER BEARING CO|^FAFNIR|Bearings|https://www.rbcbearings.com/
New Hampshire Ball Bearings|^NEW HAMPSHIRE BALL|Bearings|https://www.nhbb.com/
Monroe / Tenneco|^MONROE AUTO|^TENNECO|Shock absorbers|https://www.monroe.com/
Exide|^EXIDE|Batteries|https://www.exidegroup.com/
EnerSys / Hawker|^ENERSYS|^HAWKER|Batteries|https://www.enersys.com/
Brembo|^BREMBO|Brakes|https://www.bremboparts.com/
Modine|^MODINE|Cooling|https://www.modine.com/
Behr|^BEHR|Cooling|https://www.mahle-aftermarket.com/
Webasto|^WEBASTO|Heating|https://www.webasto.com/
Eberspächer|^EBERSP|^ESPAR|Heating|https://www.eberspaecher.com/
Horton|^HORTON|Fan clutches|https://www.hortonww.com/
Holset|^HOLSET|Turbos|https://www.cummins.com/components/turbo-technologies
Hyster-Yale|^HYSTER|^YALE MAT|Forklifts|https://www.hyster-yale.com/
Clark|^CLARK (MATERIAL|EQUIP)|Forklifts|https://www.clarkmhc.com/
Mercury Marine|^BRUNSWICK|^MERCURY MARINE|Boat engines|https://www.mercurymarine.com/
Harley-Davidson|^HARLEY|Motorcycles|https://www.harley-davidson.com/
Honda|^HONDA|^AMERICAN HONDA|Vehicles and engines|https://global.honda/
Yamaha|^YAMAHA|Motorcycles and boat engines|https://global.yamaha-motor.com/
Polaris|^POLARIS|Off-road vehicles|https://www.polaris.com/
Briggs & Stratton|^BRIGGS|Small engines|https://www.briggsandstratton.com/
Kohler|^KOHLER|Small engines|https://www.kohlerengines.com/
'''
import re
B=[]
for l in RAW.strip().split('\n'):
    f=l.split('|'); n,site,what=f[0],f[-1],f[-2]; rx='|'.join(f[1:-2]); B.append((n,re.compile(rx),what,site))
