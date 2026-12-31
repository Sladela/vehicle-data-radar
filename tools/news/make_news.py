"""Collect the headlines: what the companies publish on their own pages, and what the press writes.
We keep only the title, the date and the link. We respect robots.txt.   python3 make_news.py [hours of press news]"""
import sys,os,re,json,io,zipfile,html,subprocess,datetime as D,collections,urllib.parse as U
from concurrent.futures import ThreadPoolExecutor
from read_page import read,get,allowed,clean,TODAY
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'../../data/news'); os.makedirs(OUT,exist_ok=True)
C=[dict(zip(('n','c','g','w','f','k'),l.strip().split('|'))) for l in open(HERE+'/companies.txt',encoding='utf8') if l.strip() and l[0]!='#']
KEEP_OWN,KEEP_PRESS=400,45
PRESS={'https://www.just-auto.com/feed/':'Just Auto','https://www.aftermarketnews.com/feed/':'Aftermarket News','https://www.truckinginfo.com/rss':'Heavy Duty Trucking','https://www.fleetequipmentmag.com/feed/':'Fleet Equipment','https://www.electrive.com/feed/':'Electrive','https://www.aftermarketonline.net/feed/':'Aftermarket Online','https://www.sustainable-bus.com/feed/':'Sustainable Bus','https://www.sustainabletruckvan.com/feed/':'Sustainable Truck & Van','https://clepa.eu/feed/':'CLEPA (European part makers)','https://www.tyrepress.com/feed/':'Tyrepress','https://www.iru.org/rss.xml':'IRU (road transport)','https://www.automotiveworld.com/feed/':'Automotive World'}
TOPICS=['New products','Electric and hydrogen','Software and self-driving','Deals and partners','Factories and jobs','Results and sales','Recalls and safety','People','Fairs and awards','Parts and workshops']
TR=[re.compile(p,re.I) for p in(
 r"\b(launch\w*|unveil\w*|introduc\w+|reveal\w*|debuts?|new (model|range|line|product|truck|engine|generation|series|part|family)\w*|all-new|premier\w*|adds?|expands? (its |product|range|line|portfolio)\w*|presents?)\b",
 r"\b(electric|e-?truck|e-?bus\w*|e-?mobility|BEV|EVs?|hybrid|PHEV|hydrogen|fuel.cell|batter(y|ies)|charg(ing|er|ers)|zero.emission)\b",
 r"\b(software|autonom\w+|self-driving|driverless|robotaxi\w*|ADAS|AI|artificial intelligence|connected|digital|over-the-air|telematics|diagnostic\w*|cyber\w*)\b",
 r"\b(partner\w*|joint venture|acqui\w+|merg(er|es|ing)|agreement|contract|orders?|cooperat\w+|collaborat\w+|alliance|to buy|buys|takeover|take over|stake|sells its|divest\w*|deliver(s|y|ies) \w+)\b",
 r"\b(plants?|factory|factories|jobs?|layoffs?|lay off|strikes?|workers|union|production (line|site|start)\w*|manufacturing|shuts?|closes|closure|headquarters|opens?|invest\w*)\b",
 r"\b(results?|revenues?|sales|profits?|earnings|quarter(ly)?|forecast|outlook|dividend|market share|registrations?|shares|deliveries|bonds?|voting rights|guidance)\b",
 r"\b(recall\w*|safety|crash\w*|defect\w*|NCAP|NHTSA|brak(e|es|ing) (fault|problem|failure)|lawsuit|fined?|investigation)\b",
 r"\b(appoint\w*|CEO|CFO|chief \w+ officer|chair(man|woman)?|board (of|member)|names? \w+ \w+ (as|to)|successor|steps? down|retire\w*|personnel|joins as)\b",
 r"\b(award\w*|wins?|winner|IAA|Automechanika|CES|AAPEX|SEMA|Agritechnica|Bauma|Busworld|trade (show|fair)|exhibition|fair|expo|motor show|auto show|honou?r\w*|prize)\b",
 r"\b(aftermarket|spare parts?|parts|workshops?|repair\w*|garage\w*|remanufactur\w*|reman|part numbers?|filters?|brake (pads?|discs?|calipers?)|technicians?|service (network|centre|center|kit)|distribut\w+)\b")]
topics=lambda t:[i for i,p in enumerate(TR) if p.search(t)]
latin=lambda t:sum(ord(c)>0x2fff for c in t)==0
norm=lambda t:re.sub(r'[^a-z0-9]+',' ',t.lower()).strip()
GEN=re.compile(r'^((january|february|march|april|may|june|july|august|september|october|november|december) \d.*|.*\d\d:\d\d (AM|PM).*|latest (stories|news).*|communiqu.s de presse|press releases?|news( & events)?|all news|[\d\-T:.Z ]+|media (kit|contacts?)|calendrier.*|image( gallery)?|video)$',re.I)
LOW=re.compile(r'slashgear|torquenews|jalopnik|autospies|carsguide|carbuzz|autoevolution|topspeed|techweez|motorbiscuit|hotcars|gadgets|foreignpolicyjournal|the-sun|dailymail|express\.co|mirror\.co|autotrader|cars\.com|marketbeat|themarketsdaily|tickerreport|dailypolitical|defenseworld|americanbankingnews|etfdailynews|baseballnewssource|zacks|insidermonkey|fool\.')
def tidy(t):
    t=re.sub(r'^(Picture|Bild|Press release|News|Article|Story)\s+(?=[A-Z])','',t); t=re.sub(r'^Press information [A-Z]\w+,\s+','',t); t=re.sub(r'\s+(JPG|PNG|PDF) [\d.,]+ ?[KM]B$','',t); return t.strip()
US={'PACCAR','Peterbilt','Wabash','Ford','Rivian','Dayco','Gates','PHINIA (Delphi)','BorgWarner','Dana','Magna'}
def special(u):
    """Two sites keep their news inside the page as data."""
    if not allowed(u): return 'rules',[]
    c,b,_=get(u,60); b=b.replace('\\u002F','/')
    if 'ivecogroup' in u: R=[(d,t) for t,d in re.findall(r'"Content":\{"value":"((?:[^"\\]|\\.)*)"\},"Date":\{"value":"(20\d\d-\d\d-\d\d)',b)]
    else: R=[(d,t) for t,d in re.findall(r'"((?:[^"\\]|\\.){18,200})","(20\d\d-\d\d-\d\d)T',b)]
    o=[]
    for d,t in R:
        t=clean(clean(json.loads('"'+t+'"'))); d=D.date.fromisoformat(d)
        if t and d<=TODAY and not t.startswith(('/','http')): o.append((d,t,u))
    return c if c!='200' else 'ok',o
def own(i):
    c=C[i]; o=[]; st=[]
    if c['f']=='-': return i,'no',o
    for u in c['f'].split(';'):
        try: s,R=special(u) if 'ivecogroup' in u or 'peterbilt' in u else read(u,c['n'] in US)
        except Exception as x: s,R='error '+type(x).__name__,[]
        st.append(s if s!='ok' or R else 'empty'); o+=R
    return i,'ok' if o else ','.join(st),o
WORD=[(i,re.compile(r"(?<![\w-])"+re.escape(w.rstrip('*'))+r"(?![\w-])"),w.endswith('*')) for i,c in enumerate(C) if c['k']!='-' for w in c['k'].split(';')]
ANY=re.compile('|'.join(sorted({re.escape(w.rstrip('*')) for c in C if c['k']!='-' for w in c['k'].split(';')},key=len,reverse=True)))
BIZ=re.compile(r"\b(trucks?|bus(es)?|vehicles?|cars?|EVs?|automak\w+|carmak\w+|suppliers?|tyres?|tires?|plants?|factory|engines?|batter\w+|recalls?|sales|deliveries|profits?|revenue|shares|stocks?|CEO|workers|union|tariffs?|production|models?|SUVs?|pickup|van|hybrid|electric|autonomous|robotaxis?|tractors?|excavators?|partners?\w*|acqui\w+|joint venture|aftermarket|charging|hydrogen|launch\w*|unveil\w*)\b",re.I)
BAD=re.compile(r"for sale|used \d{4}|\b(19|20)\d\d (Ford|Toyota|Honda|Nissan|BMW|Tesla|Jeep|Chevrolet)\b.*\$|murder|killed|dies|dead|death|stabb\w+|shoot\w*|shot|stolen|theft|thie(f|ves)|robb\w+|arrest\w*|police|suspect|court hears|jailed|drunk|missing (man|woman|teen|girl|boy)|crash(ed)? into|collision|hit-and-run|fatal|\bF1\b|Formula (1|One)|Grand Prix|NASCAR|Verstappen|Hamilton|Leclerc|Le Mans|rally|Bayer Leverkusen|Premier League|Honda Classic|Honda Center|Toyota (Center|Arena|Stadium)|Ford (government|govt)|Premier Ford|Doug Ford|Harrison Ford|Tom Ford|Tim Ford|Betty Ford|(lease|cash) (deals?|offers?)|coupon|best (lease|deals)|quote of|horoscope|Worcester Bosch|discount|price cut|best-selling used|\bon the lot\b",re.I)
# short names that are safe only in the trade press
TRADE=[(i,re.compile(p)) for n,p in(('MAN Truck & Bus',r'\bMAN\b'),('DAF Trucks',r'\bDAF\b'),('Daimler Truck',r'\b(Daimler|DTNA|Mercedes-Benz (Trucks|eActros|Actros|eCitaro|Citaro))\b'),('AB Volvo (Volvo Trucks)',r'\b(Volvo (FH|FM|VNL|VNR|Buses|Penta|Construction)|Mack Trucks?|Mack)\b'),('Dana',r'\bDana\b'),('Gates',r'\bGates\b'),('Hengst',r'\bHengst\b'),('Continental',r'\bContinental\b'),('Solaris Bus',r'\bSolaris\b'),('Magna',r'\bMagna\b'),('TEXA',r'\bTEXA\b'),('BPW',r'\bBPW\b'),('International (Navistar)',r'\bInternational (LT|HV|RH|MV|truck)')) for i,c in enumerate(C) if c['n']==n]
def who(t,trade=0): t=t.replace('’',"'"); return sorted({i for i,p,amb in WORD if p.search(t) and (not amb or trade or BIZ.search(t))}|({i for i,p in TRADE if p.search(t)} if trade else set()))
def gdelt(ts):
    r=subprocess.run(['curl','-sL','--retry','2','-m','90',f'https://data.gdeltproject.org/gdeltv2/{ts}.gkg.csv.zip'],capture_output=True).stdout; o=[]
    try: z=zipfile.ZipFile(io.BytesIO(r)); t=z.read(z.namelist()[0]).decode('utf8','ignore')
    except Exception: return None
    for l in t.split('\n'):
        c=l.split('\t')
        if len(c)<27: continue
        m=re.search('<PAGE_TITLE>(.*?)</PAGE_TITLE>',c[26])
        if not m: continue
        T=html.unescape(html.unescape(m[1])).strip()
        if LOW.search(c[3]): continue
        if len(T)<25 or not ANY.search(T) or BAD.search(T) or not BIZ.search(T): continue
        T=re.sub(r'\s+[|–—-]\s+[^|–—]{2,40}$','',T) if len(T)>60 else T; w=who(T)
        if w: o.append((D.date(int(ts[:4]),int(ts[4:6]),int(ts[6:8])),T[:220],c[4],c[3],w))
    return o
def social(i):
    """The links to their networks that the company shows on its own page."""
    c=C[i]; o={}
    if not allowed(c['w']): return i,o
    _,b,_=get(c['w'],40); b=html.unescape(b.replace('\\u002F','/').replace('\\/','/'))
    for k,p in(('LinkedIn',r'https?://(?:[a-z]{2,3}\.)?linkedin\.com/(?:company|showcase)/[^"\'\s?<>\\)/]+'),('YouTube',r'https?://(?:www\.)?youtube\.com/(?:@|c/|user/|channel/)?[A-Za-z0-9_\-.]{3,}(?=["\'/?\\\s<])'),('Instagram',r'https?://(?:www\.)?instagram\.com/(?!p/|reel)[A-Za-z0-9_.]+'),('Facebook',r'https?://(?:www\.|[a-z]{2}-[a-z]{2}\.)?facebook\.com/(?!pages\b|sharer|share|tr\b|plugins|dialog|v\d)[A-Za-z0-9_.\-]+'),('X',r'https?://(?:www\.)?(?:twitter|x)\.com/(?!intent|share|home)[A-Za-z0-9_]{2,}')):
        L=[x for x in re.findall(p,b) if not re.search(r'/(watch|embed|playlist|results|iframe_api|sharer|yt|s|player_api)$',x)]
        if L: o[k]=collections.Counter(L).most_common(1)[0][0].replace('http:','https:')
    return i,o
def latest(d):
    """Small file for the first page: the newest day, one headline for each company, own pages and trade press first."""
    R=d['r']; day=R[0][0] if R else ''; L=[]; seen=set()
    for r in sorted(R[:400],key=lambda r:(r[0],r[1]==0,'.' not in r[4]),reverse=True):
        co=d['c'][r[5][0]][0] if r[5] else r[4]
        if co in seen: continue
        seen.add(co); L.append([co if r[1]==0 or not r[5] else co+' · '+r[4],re.sub(r'( : [^:]{3,25}){2,}$','',r[2]),r[3],r[1],r[0]])
        if len(L)==6: break
    json.dump(dict(u=d['u'],d=day,n=sum(r[0]==day for r in R),r=L),open(OUT+'/latest.json','w'),ensure_ascii=False,separators=(',',':'))
def main():
    hours=int(sys.argv[1]) if len(sys.argv)>1 else 26; f=OUT+'/news.json'; old=json.load(open(f)) if os.path.exists(f) else None; name=[c['n'] for c in C]; N=[]
    if old:
        m={x[0]:name.index(x[0]) for x in old['c'] if x[0] in name}
        for r in old['r']:
            w=[m[old['c'][i][0]] for i in r[5] if old['c'][i][0] in m]
            if w or r[1]==1: N.append([r[0],r[1],r[2],r[3],r[4],w])
    st={}
    with ThreadPoolExecutor(8) as p:
        for i,s,R in p.map(own,range(len(C))):
            st[i]=s
            for d,t,u in R:
                if re.search(r'[?&](topic|page|category|tag)=',u): continue
                t=tidy(t)
                if latin(t) and len(t)>14 and not GEN.match(t): N.append([str(d),0,t,u,C[i]['n'],[i]])
        for (u,n),(s,R) in zip(PRESS.items(),p.map(lambda u:read(u,True),PRESS)):
            print('press',n,s,len(R)); N+=[[str(d),1,t,l,n,who(t,1)] for d,t,l in R]
        lk=dict((old or {}).get('s',[])) if old and TODAY.weekday()!=0 else {}
        if not lk: lk={C[i]['n']:o for i,o in p.map(social,range(len(C)))}
    e=D.datetime.now(D.timezone.utc)-D.timedelta(minutes=30); e=e.replace(minute=e.minute//15*15,second=0,microsecond=0)
    with ThreadPoolExecutor(6) as p: G=list(p.map(gdelt,[(e-D.timedelta(minutes=15*k)).strftime('%Y%m%d%H%M00') for k in range(hours*4)]))
    print('press files',len(G),'missing',sum(x is None for x in G)); cnt=collections.Counter(); H={}
    for x in G:
        for d,t,u,s,w in x or []: k=norm(t); cnt[k]+=1; H.setdefault(k,[str(d),1,t,u,s,w])
    day=collections.Counter()   # the most repeated headlines first, at most 8 a day for each company
    for k,r in sorted(H.items(),key=lambda z:-cnt[z[0]]):
        if all(day[r[0],i]>=8 for i in r[5]): continue
        for i in r[5]: day[r[0],i]+=1
        N.append(r)
    S={}; a,b=str(TODAY-D.timedelta(KEEP_OWN)),str(TODAY-D.timedelta(KEEP_PRESS))
    for r in N:
        if r[0]<(a if r[1]==0 else b) or r[0]>str(TODAY): continue
        k=(r[1],norm(r[2]),r[5][0] if r[1]==0 else '')
        if k not in S or r[0]<S[k][0]: S[k]=r
    R=sorted(S.values(),key=lambda r:(r[0],r[2]),reverse=True)
    for r in R: r[6:]=[topics(r[2])]
    n0=collections.Counter(i for r in R if r[1]==0 for i in r[5]); src=lambda c:'' if c['f']=='-' else 'https://news.cision.com/'+c['f'].split('/')[3] if 'cision' in c['f'] else c['f'].split(';')[-1]
    json.dump(dict(u=D.datetime.now(D.timezone.utc).strftime('%Y-%m-%d %H:%M'),t=TOPICS,c=[[c['n'],c['c'],c['g'],c['w'],int(st[i]=='ok' or n0[i]>0)] for i,c in enumerate(C)],s=[[k,v] for k,v in lk.items()],r=R),open(f,'w'),ensure_ascii=False,separators=(',',':'))
    latest(json.load(open(f,encoding='utf8')))
    print('own',sum(r[1]==0 for r in R),'press',sum(r[1]==1 for r in R),'size',os.path.getsize(f)//1024,'KB'); print('not read:',{C[i]['n']:s for i,s in st.items() if s not in('ok','no')})
if __name__=='__main__': main()
