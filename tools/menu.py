"""Write the same menu, and the right version of the shared style, in all pages. Run it from the main folder, after the page makers."""
import re,glob,hashlib
MENU=[('index.html','Home'),('news.html','Industry news'),('fairs.html','Trade fairs'),('recalls.html','Vehicle recalls'),('parts.html','Part recalls'),('cross.html','Part numbers'),('registrations.html','Registrations'),('industry.html','Industry directory'),('workshops.html','Workshops')]
V=hashlib.md5(open('style.css','rb').read()).hexdigest()[:8]
for f in glob.glob('*.html'):
    s=open(f,encoding='utf8').read(); cur=lambda u:' aria-current="page"' if u==f else ''
    n='<nav aria-label="Tools"><div><a href="index.html"'+cur('index.html')+'>Vehicle Data Radar</a>'+''.join(f'<a {"class=\"home\" " if u=="index.html" else ""}href="{u}"{cur(u)}>{t}</a>' for u,t in MENU)+'</div></nav>'
    t=re.sub(r'<nav aria-label="Tools">.*?</nav>',lambda m:n,s,count=1,flags=re.S); t=re.sub(r'style\.css\?v=\w+','style.css?v='+V,t)
    if t!=s: open(f,'w',encoding='utf8').write(t); print(f)
