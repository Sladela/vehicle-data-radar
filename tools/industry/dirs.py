"""Members that each association shows on its public page."""
import json,re,sys; sys.path.insert(0,'/home/claude/vehicle-data-radar/tools/news'); from read_page import *; from concurrent.futures import ThreadPoolExecutor
def body(b): return re.sub(r'<(script|style|header|footer|nav)\b.*?</\1>','',b,flags=re.S)
def sernauto():
    b=get('https://www.sernauto.es/directorio-proveedores/')[1]+get('https://www.sernauto.es/asociados')[1]; L=sorted({u.strip() for u in re.findall(r'https://www\.sernauto\.es/directorio-proveedores/empresas/[^"\'\s]+',b)})
    def one(u):
        b=get(u)[1]; t=clean(body(b)); n=clean((re.findall(r'<title>(.*?)</title>',b,re.S) or [''])[0]).split(' - Empresa')[0]; g=re.search(r'Gama de productos: (.*?)(?: Visitar| Contactar|$)',t); w=re.search(r'href="([^"]+)"[^>]*>\s*(?:<[^>]+>\s*)*Visitar sitio web',b); p=re.search(r'Productos: ([^¿]{3,900}?)(?:¿quieres|$)',t); m=re.search(r'\(([^)]*(?:Spain|España)[^)]*)\)',t); k=re.search(r'Proveedor ([^A-Z]*?(?:OEM|Recambios)[^A-Z]{0,30}(?:Recambios)?)',t)
        return dict(n=n,g=g and g[1],w=w and w[1],p=p and p[1],u=u,x=t[:2500])
    with ThreadPoolExecutor(8) as p: return list(p.map(one,L))
def ansemat():
    b=get('https://www.ansemat.org/asociados/')[1]; t=clean(body(b)); t=t[t.index('Ordenar')+8:]; o=[]
    for m in re.finditer(r'(.{2,90}?) Categoría (.*?) Maquinaria (.*?)(?: Sitio web (\S+)| (?=Categoría))',t): o.append(dict(n=m[1].strip(),k=m[2],g=m[3],w=m[4]))
    return o
def ext(u,skip,sel='//a[@href]'):
    b=get(u)[1]; T=H.fromstring(body(b).encode(),parser=H.HTMLParser(encoding='utf-8')); o={}
    for a in T.xpath(sel):
        h=a.get('href')
        if h.startswith('http') and not re.search(skip+'|facebook|linkedin|twitter|instagram|youtube|google|wa\\.me|whatsapp|x\\.com',h): o.setdefault(h,(clean(' '.join(a.itertext())) or ' '.join(x for x in a.xpath('.//img/@alt|.//img/@src'))[-70:], clean(' '.join(a.getparent().getparent().itertext()))[:140]))
    return [dict(w=k,n=v[0],c=v[1]) for k,v in o.items()]
O=dict(sernauto=sernauto(),ansemat=ansemat(),anesdor=ext('https://www.anesdor.com/asociados/','anesdor'),ascabus=ext('https://ascabus.es/asociados/','ascabus|dosespacios'),ambe=ext('https://asociacionambe.com/asociados/','asociacionambe'),anmopyc=ext('https://anmopyc.es/asociados/fabricantes/','anmopyc'),anmopyc2=ext('https://anmopyc.es/asociados/','anmopyc'),asfares=ext('https://www.asfares.com','asfares'),anfac=ext('https://anfac.com/portal-de-transparencia/marcas-asociadas/','anfac'),oica=ext('https://oica.net/all-members/','zzz'),clepa=ext('https://www.clepa.eu/membership/our-members/','clepa'),cema=ext('https://www.cema-agri.org/members','cema-agri'),cece=ext('https://www.cece.eu/about-us/members','cece'),clccr=ext('https://www.clccr.eu/our-members-and-partner-associations/','clccr'),acem=ext('https://www.acem.eu/about/acemmembers/','acem'),acea=ext('https://www.acea.auto/acea-members/','acea.auto'),fia_at=ext('https://www.fahrzeugindustrie.at','fahrzeugindustrie'),febiac=ext('https://www.febiac.be','febiac'),fedagrim=ext('https://www.fedagrim.be','fedagrim'),traxio=ext('https://www.traxio.be/partners/','traxio'),conebi=ext('https://www.conebi.eu','conebi'))
b=get('https://acstyria.com/partners/')[1]; O['acstyria_t']=clean(body(b)); O['acstyria']=ext('https://acstyria.com/partners/','acstyria')
json.dump(O,open('raw/dirs.json','w'),ensure_ascii=False,indent=1)
for k,v in O.items(): print('\n==',k,len(v)); print([(x.get('n'),x.get('w'),(x.get('g') or x.get('c') or '')[:50]) for x in v[:7]] if isinstance(v,list) else v[300:900])
