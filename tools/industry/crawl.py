"""Open the page of each company: is it alive, which vehicles does it name, its news and its catalogue."""
import json,sys,re,os,collections,threading; sys.path.insert(0,'/home/claude/vehicle-data-radar/tools/news'); from read_page import *; from concurrent.futures import ThreadPoolExecutor
KW={'car':r'passenger cars?|passenger vehicles?|turismos?|coches|autom[oó]viles|pkw|voitures|personenwagens?|personenauto|cars|легков\w+','van':r'light commercial vehicles?|vans|furgonetas?|furgones|comerciales? ligeros?|lcv|kleintransporter|transporter|bestelwagens?|utilitaires? légers?|veh[ií]culos? comercial(?:es)?|микроавтобус\w*',
'truck':r'trucks?|camiones|cami[oó]n|commercial vehicles?|heavy[- ]duty|veh[ií]culos? industrial(?:es)?|veh[ií]culos? pesados?|lkw|lastkraftwagen|nutzfahrzeuge?n?|poids lourds?|camions?|vrachtwagens?|грузов\w+|самосвал\w*','bus':r'buses|autobuses|autob[uú]s|autocar(?:es)?|coaches|omnibuss?e?|busse|bussen|autobus|minibuses|автобус\w*|троллейбус\w*',
'trailer':r'trailers?|semi-?trailers?|remolques?|semirremolques?|anhänger|auflieger|sattelauflieger|remorques?|semi-remorques?|aanhangwagens?|opleggers?|aanhangers?|прицеп\w*|полуприцеп\w*','agri':r'agricultural (?:vehicles?|machin\w+|tractors?|equipment)|agriculture|agricultural|tractors?|tractores|maquinaria agr[ií]cola|agr[ií]colas?|landwirtschaft\w*|landtechnik|traktoren|traktor|agricoles?|tracteurs?|landbouw\w*|трактор\w*|сельскохозяйственн\w+|комбайн\w*',
'off':r'off-?highway|off-?road (?:vehicles?|machin\w+|equipment)|construction (?:machin\w+|equipment|vehicles?)|earth-?moving|maquinaria de (?:obras?(?: p[uú]blicas?)?|construcci[oó]n)|obras? p[uú]blicas?|excavadoras?|excavators?|forklifts?|carretillas? elevadoras?|dumpers?|miner[ií]a|mining|baumaschinen|stapler|engins de chantier|ohw|погрузчик\w*|экскаватор\w*','moto':r'motorcycles?|motocicletas?|motos|motorr[aä]d\w*|motorbikes?|motorfietsen|motocyclettes?|мотоцикл\w*',
'moped':r'mopeds?|scooters?|ciclomotor(?:es)?|cyclomoteurs?|bromfietsen|скутер\w*|мопед\w*','quad':r'quadricycles?|cuadriciclos?|atvs?|utvs?|quads?|three-?wheelers?|triciclos?|квадроцикл\w*','bike':r'bicycles?|bicicletas?|e-?bikes?|bikes|fahrr[aä]d\w*|fietsen|fiets|v[eé]los?|велосипед\w*'}
KP={k:re.compile(r'(?<![\w-])(?:'+v+r')(?![\w-])',re.I) for k,v in KW.items()}
NAV=re.compile(r'product|sector|industr|market|mercado|aplicaci|application|vehicul|vehicle|marca|brand|branche|gamma|range|solution|solucion|produkt|empresa|about|company|nosotros|unternehmen|продукц|каталог',re.I)
CAT=re.compile(r'catalog|catálogo|katalog|catalogue|каталог|catalogus',re.I)
def anchors(b,e): 
    o=[]
    for h,t in re.findall(r'<a\b[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>',b,re.S):
        if h.startswith(('#','mailto','tel','javascript')): continue
        o.append((U.urljoin(e,html.unescape(h.strip())).split('#')[0],clean(t)[:90]))
    return list(dict.fromkeys(o))
strip=lambda b:clean(re.sub(r'<(script|style|noscript|svg)\b.*?</\1>','',b,flags=re.S))
def one(x):
    r=dict(k=(x['cc'],x['n']),w=x['w'],st='',hits={},cat=None,news=[],nu=None,desc='')
    try:
        if not x['w']: r['st']='no site'; return r
        if not allowed(x['w']): r['st']='rules'; return r
        c,b,e=get(x['w'],22); r['st']=c; r['eff']=e
        if c!='200': return r
        A=anchors(b,e); host='.'.join(U.urlsplit(e).netloc.split('.')[-2:]); own=[a for a in A if host in U.urlsplit(a[0]).netloc]; r['desc']=clean((re.findall(r'<meta[^>]+(?:name|property)=["\'](?:og:)?description["\'][^>]+content=["\']([^"\']{20,400})',b) or [''])[0])
        T=[strip(b)]; sub=[u for u,t in own if NAV.search(u+' '+t) and not re.search(r'\.(pdf|jpe?g|png|zip)$|login|cookie|privac|legal|/tag/|/blog/',u,re.I)]
        en=[u for u in sub if '/en' in u]; done=0
        for u in list(dict.fromkeys(en[:2]+sub))[:5]:
            if u==e or not allowed(u): continue
            c2,b2,_=get(u,18)
            if c2=='200': T.append(strip(b2)); done+=1; A+=anchors(b2,u)
            if done>=4: break
        for t in T:
            for k,p in KP.items():
                for m in p.findall(t): r['hits'].setdefault(k,collections.Counter())[m.lower()]+=1
        r['hits']={k:dict(v.most_common(4)) for k,v in r['hits'].items()}; r['len']=sum(map(len,T))
        cs=[(u,t) for u,t in A if CAT.search(t+' '+u) and not re.search(r'login|cart|cookie',u)]
        if cs: cs.sort(key=lambda z:(not re.search(r'catalog|catálogo|katalog|catalogue|каталог',z[1],re.I),not z[0].lower().endswith('.pdf'),len(z[0]))); r['cat']=cs[0]
        nc=[u for u,t in own if (re.search(r'\b(news|noticias|actualidad|novedades|blog|prensa|press|newsroom|aktuelles|neuigkeiten|presse|nieuws|actualités|новости|lajme)\b',t,re.I) and len(t)<45) or re.search(r'/(news|noticias|actualidad|novedades|blog|prensa|press|newsroom|aktuelles|presse|nieuws|novosti)/?$',u,re.I)]
        best=None
        for u in list(dict.fromkeys(nc))[:4]:
            s,R=read(u,False)
            if R and (best is None or (R[0][0],len(R))>(best[1][0][0],len(best[1]))): best=(u,R)
        if best: r['nu']=best[0]; r['news']=[(str(d),t,l) for d,t,l in best[1][:25]]
        elif nc: r['nu']=nc[0]
    except Exception as z: r['st']+=' error '+type(z).__name__
    return r
if __name__=='__main__':
    CC=sys.argv[1].split(','); L=[x for x in json.load(open('raw/all.json')) if x['cc'] in CC]; f=f'raw/crawl_{sys.argv[2]}.json'
    R=json.load(open(f)) if os.path.exists(f) else []; have={tuple(r['k']) for r in R}; todo=[x for x in L if (x['cc'],x['n']) not in have]; print(len(L),'todo',len(todo),flush=True); lock=threading.Lock()
    def go(x):
        r=one(x)
        with lock:
            R.append(r)
            if len(R)%25==0: json.dump(R,open(f,'w'),ensure_ascii=False); print(len(R),flush=True)
    with ThreadPoolExecutor(int(sys.argv[3]) if len(sys.argv)>3 else 20) as p: list(p.map(go,todo))
    json.dump(R,open(f,'w'),ensure_ascii=False); print('done',len(R),collections.Counter(r['st'] for r in R).most_common(12),'news',sum(bool(r['news']) for r in R),'catalogue',sum(bool(r['cat']) for r in R))
