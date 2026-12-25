"""Read the headlines of a company's own news page or feed: only the title, the date and the link."""
import re,subprocess,html,datetime as D,urllib.parse as U,urllib.robotparser as RP
from lxml import html as H, etree
UA='VehicleDataRadar/1.0 (+https://sladela.github.io/vehicle-data-radar/)'; NAME='VehicleDataRadar'
TODAY=D.date.today()
MON={m:i+1 for i,ms in enumerate(['january jan januar enero janvier','february feb februar febrero','march mar märz marzo mars','april apr abril avril','may mai mayo','june jun juni junio juin','july jul juli julio juillet','august aug agosto','september sep sept septiembre','october oct oktober octubre okt','november nov noviembre','december dec dezember diciembre dez']) for m in ms.split()}
MN='|'.join(sorted(MON,key=len,reverse=True))
PATS=[(re.compile(r'\b(20[12]\d)[-/.](0?[1-9]|1[0-2])[-/.](0?[1-9]|[12]\d|3[01])\b'),'ymd'),(re.compile(rf'\b(0?[1-9]|[12]\d|3[01])(?:st|nd|rd|th|\.)?[\s-]+({MN})\.?,?[\s-]+(20[12]\d)\b',re.I),'dMy'),(re.compile(rf'\b({MN})\.?\s+(0?[1-9]|[12]\d|3[01])(?:st|nd|rd|th)?,?\s+(20[12]\d)\b',re.I),'Mdy'),(re.compile(rf'\b(20[12]\d)[-\s]({MN})[-\s](0?[1-9]|[12]\d|3[01])\b',re.I),'yMd'),(re.compile(r'\b(0?[1-9]|[12]\d|3[01])\.(0?[1-9]|1[0-2])\.(20[12]\d|2\d)\b'),'dmy'),(re.compile(r'\b(\d{1,2})/(\d{1,2})/(20[12]\d)\b'),'sl')]
def dates(t,us=None):
    o=[]
    for p,k in PATS:
        for m in p.finditer(t):
            a,b,c=m.groups()
            try:
                if k=='ymd': d=D.date(int(a),int(b),int(c))
                elif k=='dMy': d=D.date(int(c),MON[b.lower()],int(a))
                elif k=='Mdy': d=D.date(int(c),MON[a.lower()],int(b))
                elif k=='yMd': d=D.date(int(a),MON[b.lower()],int(c))
                elif k=='dmy': d=D.date(int(c)+(2000 if int(c)<100 else 0),int(b),int(a))
                else:
                    x,y=int(a),int(b)   # 03/04/2026 can be March or April: we only use it when it is clear
                    if x>12: d=D.date(int(c),y,x)
                    elif y>12: d=D.date(int(c),x,y)
                    elif us is None: continue
                    else: d=D.date(int(c),x,y) if us else D.date(int(c),y,x)
                if d<=TODAY+D.timedelta(1): o.append(d)
            except ValueError: pass
        if o: break
    return o
_c={}
def get(u,t=30):
    r=subprocess.run(['curl','-sL','--compressed','-m',str(t),'--retry','1','--retry-max-time','40','-A',UA,'-w','\n@@%{http_code} %{url_effective}',u],capture_output=True).stdout.decode('utf8','ignore'); b,_,m=r.rpartition('\n@@'); c,_,e=m.partition(' '); return c,b,e
def allowed(u):
    """Does robots.txt let us read this page?"""
    p=U.urlsplit(u); k=p.scheme+'://'+p.netloc
    if k not in _c:
        c,b,_=get(k+'/robots.txt',15); r=RP.RobotFileParser()
        if c=='200' and '<html' not in b[:600].lower(): r.parse(b.splitlines())
        elif c in('401','403'): r.disallow_all=True
        else: r.allow_all=True
        _c[k]=r
    return _c[k].can_fetch(NAME,u)
clean=lambda t:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>|<!\[CDATA\[|\]\]>',' ',t or ''))).strip()
def feed(b,base):
    o=[]
    for it in re.findall(r'<(?:item|entry)\b.*?</(?:item|entry)>',b,re.S):
        t=clean((re.findall(r'<title[^>]*>(.*?)</title>',it,re.S) or [''])[0]); l=(re.findall(r'<link[^>]*href="([^"]+)"',it) or [clean(x) for x in re.findall(r'<link[^>]*>(.*?)</link>',it,re.S)] or [''])[0]; ds=dates(clean((re.findall(r'<(?:pubDate|updated|published|dc:date)[^>]*>(.*?)</',it,re.S) or [''])[0]),True)
        if t and l and ds: o.append((ds[0],t,U.urljoin(base,html.unescape(l))))
    return o
SKIP=re.compile(r'^(read|learn|find|see|show|view|discover) (more|all|out)|cookie|privacy|contact|subscribe|download|^press release$|terms|sign in|log ?in|careers',re.I)
def page(b,base,us=None):
    try: T=H.fromstring(b.encode('utf8'),parser=H.HTMLParser(encoding='utf-8'))
    except Exception: return []
    for x in T.xpath('//script|//style|//noscript|//nav|//footer|//svg'):
        x.drop_tree() if x.getparent() is not None else None
    host='.'.join(U.urlsplit(base).netloc.split('.')[-2:]); O={}
    for a in T.xpath('//a[@href]'):
        h=a.get('href').strip()
        if h.startswith(('#','mailto','tel','javascript')): continue
        u=U.urljoin(base,h).split('#')[0]
        if host.split('.')[0] not in u or u==base or u.lower().endswith(('.pdf','.jpg','.png','.zip')): continue
        box=a; ds=[]
        for _ in range(6):   # go up until there is a date; stop if the box holds other news
            ds=dates(' '.join(box.itertext())+' '+' '.join(x for x in box.xpath('.//time/@datetime')),us)
            if ds or box.getparent() is None: break
            up=box.getparent(); 
            if len({U.urljoin(base,x).split('#')[0] for x in up.xpath('.//a/@href')} - {u})>3: break
            box=up
        if not ds: continue
        hs=[clean(' '.join(x.itertext())) for x in box.xpath('.//h1|.//h2|.//h3|.//h4|.//h5|.//h6|.//*[contains(@class,"title") or contains(@class,"headline")]')]+[clean(' '.join(a.itertext())),a.get('title') or '',a.get('aria-label') or '']
        def cut(t):
            for p,_ in PATS: t=p.sub(' ',t)
            return re.sub(r'^\W+|\s+(read more|learn more|more)\W*$','',re.sub(r'\s+',' ',t),flags=re.I).strip(' |-–•·')
        hs=[t for t in map(cut,hs) if 18<=len(t)<=230 and ' ' in t and not SKIP.search(t)]
        if hs and u not in O: O[u]=(ds[0],hs[0],u)
    return list(O.values())
def read(u,us=None):
    if not allowed(u): return 'rules',[]
    c,b,e=get(u)
    if c!='200': return c,[]
    R=feed(b,e or u) if re.search(r'<(rss|feed|rdf:RDF)\b',b[:3000]) else page(b,e or u,us)
    S={}; 
    for d,t,l in sorted(R,reverse=True): S.setdefault(t.lower(),(d,t,l))
    return 'ok',list(S.values())
