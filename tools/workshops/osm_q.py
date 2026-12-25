"""Workshops of each country from OpenStreetMap, one request at a time."""
import json,os,subprocess,time,sys
M=json.load(open('raw/m49.json')); E=['https://maps.mail.ru/osm/tools/overpass','https://overpass.private.coffee','https://overpass-api.de','https://overpass.kumi.systems']
L=['DEU','ESP','ITA','FRA','AUT','BEL','BLR','ALB','AND','ALA']+[k for k,m in M.items() if m['reg']=='Europe']; L=list(dict.fromkeys(L))
def q(cc): return f'''[out:json][timeout:280];area["ISO3166-1"="{M[cc]['iso2']}"]->.a;(nwr["shop"~"^(car_repair|truck_repair|motorcycle_repair|tyres)$"](area.a);nwr["shop"~"^(car|truck|motorcycle|trailer|caravan|agrarian|tractor)$"][~"^service(:vehicle)?(:.*)?$"~"repair|yes"](area.a);nwr["shop"="motorcycle"]["motorcycle:repair"="yes"](area.a);nwr["shop"="bicycle"]["service:bicycle:repair"="yes"](area.a);nwr["craft"="agricultural_engines"](area.a);nwr["amenity"="vehicle_inspection"](area.a););out tags center;'''
