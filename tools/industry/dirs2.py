"""Members of the associations of Germany, Italy and France (public pages)."""
import json,re,sys; sys.path.insert(0,'/home/claude/vehicle-data-radar/tools/news'); from read_page import *; from concurrent.futures import ThreadPoolExecutor as TP
O={}; SOC=re.compile(r'linkedin|facebook|instagram|youtube|twitter|x\.com|google|vimeo|xing|cookie|wp\.org|w3\.org|gmpg|fonts|schema',re.I)
FREE=re.compile(r'gmail|libero|hotmail|outlook|t-online|gmx|web\.de|orange\.fr|wanadoo|pec\.|legalmail|tin\.it|yahoo|virgilio|alice|free\.fr|arubapec',re.I)
def site(b,own):
    for x in re.findall(r'href=["\'](https?://[^"\'\s]+)',b):
        if own not in x and not SOC.search(x): return html.unescape(x)
    m=re.search(r'(?<![\w@./-])(www\.[\w.-]+\.[a-z]{2,6})',b)
    if m: return 'https://'+m[1]
    for d in re.findall(r'[\w.+-]+@([\w-]+(?:\.[\w-]+)+)',html.unescape(b)):
        if own not in d and not FREE.search(d): return 'https://www.'+d
    return ''
def ziv():
    b=get('https://www.ziv-zweirad.de/mitglieder/')[1]; o=[]
    for x in re.split(r'<div class="logo-dropdown">',b)[1:]:
        n=re.search(r'<h5[^>]*>(.*?)</h5>',x,re.S)
        if n: o.append(dict(n=clean(n[1]),w=site(x,'ziv-zweirad'),t=clean(x)[:200],img=(re.findall(r'src="[^"]*/([^/"]+)"',x) or [''])[0]))
    return o
def links(u,own,cut=None):
    b=get(u,40)[1]; T=H.fromstring(b.encode(),parser=H.HTMLParser(encoding='utf-8')); o={}
    for a in T.xpath('//a[@href]'):
        h=a.get('href')
        if h.startswith('http') and own not in h and not SOC.search(h): o.setdefault(h,clean(' '.join(a.itertext())) or ' '.join(a.xpath('.//img/@alt|.//img/@title'))[:60])
    return [dict(n=v,w=k) for k,v in o.items()]
def anfia():
    b=get('https://www.anfia.it/it/imprese-associate/anagrafica/imprese-associate',60)[1]; R=re.findall(r'class="openModal" data-id="(\d+)">\s*(.*?)\s*</button>\s*</td>\s*<td>(.*?)</td>\s*<td>(.*?)</td>\s*<td>(.*?)</td>',b,re.S); O['anfia_js']=re.findall(r'.{0,300}openModal.{0,900}',re.sub(r'\s+',' ',b))[-1][:1300]
    return [dict(id=i,n=clean(n),k=clean(k),r=clean(p)) for i,n,k,_,p in R]
def ancma():
    b=get('https://www.ancma.it/associati/',40)[1]; o=[]
    for x in re.split(r'<article ',b)[1:]:
        m=re.search(r'<h2[^>]*><a href="([^"]+)">(.*?)</a>',x)
        if m: o.append(dict(n=clean(m[2]),u=m[1],mail=site(x,'ancma.it')))
    def det(d):
        b=get(d['u'],30)[1]; d['w']=site(re.sub(r'<(header|footer)\b.*?</\1>','',b,flags=re.S),'ancma.it') or d['mail']; t=clean(re.sub(r'<(script|style|header|footer|nav)\b.*?</\1>','',b,flags=re.S)); d['t']=t[:500]; return d
    with TP(8) as p: return list(p.map(det,o))
def feder():
    o={}
    def let(a):
        b=get(f'https://www.federunacoma.it/it/chisiamo/aziende_search.php?DITTA={a}&DITTA_TXT=&REGIONE=&PROV=&ASSOCIAZIONE=&PRODUZIONE=',40)[1]; return a,b
    with TP(6) as p: R=list(p.map(let,'ABCDEFGHIJKLMNOPQRSTUVWXYZ'))
    O['feder_sample']=re.sub(r'\s+',' ',re.sub(r'<(script|style|header|nav)\b.*?</\1>','',R[1][1],flags=re.S))[-9000:-5000]
    return [dict(a=a,l=len(b),h=re.findall(r'href="([^"]*(?:azien|scheda|ditta)[^"]*)"',b)[:60]) for a,b in R]
def fiev():
    U_=set()
    for c in 'ABCDEFGHIJKLMNOPQRSTUVWZ': U_|=set(re.findall(r'https://www\.fiev\.fr/nos-adherents/[\w-]+/',get(f'https://www.fiev.fr/nos-adherents/?filter-char={c}')[1]))
    def det(u):
        b=get(u)[1]; b2=re.sub(r'<(script|style|header|footer|nav)\b.*?</\1>','',b,flags=re.S); return dict(n=clean((re.findall(r'<h1[^>]*>(.*?)</h1>',b2,re.S) or [u.split('/')[-2]])[0]),w=site(b2,'fiev.fr'),t=clean(b2)[:600])
    with TP(8) as p: return list(p.map(det,sorted(U_)))
def evolis():
    b=get('https://www.evolis.org/fr/lorganisation/nos-adherents',40)[1]
    return [dict(n=clean(n),w=(re.findall(r'href="([^"]+)"',r) or [''])[0]) for n,r in re.findall(r'<div class="member">\s*<h4>(.*?)</h4>(.*?)(?=<div class="member">|$)',b,re.S)]
def thu():
    b=get('https://www.automotive-thueringen.de/mitglieder/mitgliedsunternehmen/',40)[1]; O['thu_sample']=re.sub(r'\s+',' ',b[len(b)//2:len(b)//2+2500]); return links('https://www.automotive-thueringen.de/mitglieder/mitgliedsunternehmen/','automotive-thueringen')
for k,f in dict(ziv=ziv,vdik=lambda:links('https://www.vdik.de/ueber-uns/marken-der-mitglieder/','vdik.de'),ivm=lambda:links('https://ivm-ev.de/verband/mitglieder','ivm-ev'),anfia=anfia,ancma=ancma,feder=feder,fiev=fiev,evolis=evolis,thu=thu,amz=lambda:links('https://www.amz-sachsen.de/','amz-sachsen'),unacea=lambda:links('https://www.unacea.org/it/','unacea'),csiam=lambda:links('https://csiam-fr.org/','csiam')).items():
    try: O[k]=f(); print('\n==',k,len(O[k]),str(O[k][:3])[:700],flush=True)
    except Exception as e: print('ERR',k,repr(e)[:200],flush=True)
    json.dump(O,open('raw/dirs2.json','w'),ensure_ascii=False,indent=0)
for k in('anfia_js','feder_sample','thu_sample'): print('\n##',k,O.get(k))
