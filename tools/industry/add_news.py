"""Add news with a summary, or correct a date or a link, without building everything again.
python3 tools/industry/add_news.py new.json
new.json = {"news": [[date, country code, company, original headline, link, summary], ...], "fixes": [[old text, new text], ...]}
A fix changes one exact text (a date or a link) in the associations, the fairs and the companies. All is kept in extra_news.json for the next full build."""
import json,sys,os,re,datetime as D
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(H,'../../data/industry/industry.json'); KEEP=H+'/extra_news.json'
def fix(x,a,b): return b if x==a else [fix(y,a,b) for y in x] if isinstance(x,list) else x
def apply(J,X):
    ix={(c[1],c[0]):i for i,c in enumerate(J['co'])}; n=0
    for d,cc,co,t,u,s in X.get('news',[]):
        if (cc,co) not in ix: print('company not in the directory:',cc,co); continue
        if any(z[3]==u for z in J['news']): continue
        J['news'].append([d,ix[cc,co],t[:200],u,s]); n+=1
    J['news'].sort(reverse=True)
    for a,b in X.get('fixes',[]):
        for k in('a','f','co'): J[k]=fix(J[k],a,b)
    return n
def check(X):
    today=D.date.today().isoformat()
    for r in X.get('news',[]):
        assert len(r)==6 and re.fullmatch(r'20\d\d-\d\d-\d\d',r[0]) and r[0]<=today,('date',r); assert r[4].startswith('http') and 20<len(r[5])<=220 and r[5].endswith('.'),('link or summary',r)
    for r in X.get('fixes',[]): assert len(r)==2 and all(isinstance(z,str) and z for z in r) and r[0]!=r[1] and len(r[0])>7,r
if __name__=='__main__':
    X=json.load(open(sys.argv[1],encoding='utf8')); check(X); J=json.load(open(OUT,encoding='utf8')); n=apply(J,X); J['u']=D.date.today().isoformat()
    old=json.load(open(KEEP,encoding='utf8')) if os.path.exists(KEEP) else dict(news=[],fixes=[])
    for k in old: old[k]+=[r for r in X.get(k,[]) if r not in old[k]]
    json.dump(old,open(KEEP,'w',encoding='utf8'),ensure_ascii=False,indent=0); json.dump(J,open(OUT,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':')); print('added',n,'news in total',len(J['news']))
