"""Write news.html and put its link in the menu and on the first page."""
import re
r=open('recalls.html',encoding='utf8').read(); head=r[:r.index('<nav')]; count=r[r.index('<!--count-->'):r.index('<!--/count-->')+13]
D_='News of the vehicle industry: what truck, bus, car, machine and part makers publish on their own pages, and what the press writes about them. Follow only the companies you choose. Free, no account.'
head=re.sub(r'<title>.*?</title>','<title>Vehicle industry news · Vehicle Data Radar</title>',head); head=re.sub(r'(name="description" content=")[^"]*',lambda m:m[1]+D_,head); head=re.sub(r'(property="og:title" content=")[^"]*',lambda m:m[1]+'Vehicle industry news',head); head=re.sub(r'(property="og:description" content=")[^"]*',lambda m:m[1]+D_,head); head=head.replace('recalls.html','news.html')
LINK='<a href="news.html">Industry news</a>'
for f in('index','recalls','parts','cross','registrations'):
    s=open(f+'.html',encoding='utf8').read()
    if LINK not in s: s=s.replace('</div></nav>',LINK+'</div></nav>',1); open(f+'.html','w',encoding='utf8').write(s)
nav=re.search(r'<nav.*?</nav>',open('recalls.html',encoding='utf8').read(),re.S)[0].replace(' aria-current="page"','').replace(LINK,LINK.replace('>',' aria-current="page">',1))
import hashlib; V=hashlib.md5(open('now.css','rb').read()+open('now.js','rb').read()).hexdigest()[:8]
B=r'''
<link rel="stylesheet" href="now.css?v=@V@">
<style>
.which{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.which button{border:3px solid #fff;background:none;color:#fff;border-radius:10px;min-height:52px;padding:4px 20px;font:700 23px/1.1 "Barlow Condensed","Arial Narrow",Arial,sans-serif}
.which button:hover{background:#ffffff24}.which button[aria-pressed=true]{background:var(--plate);border-color:var(--plate);color:#111}
.head{display:flex;flex-wrap:wrap;gap:10px 20px;align-items:end;justify-content:space-between}.head p{color:var(--soft);margin-top:6px}
.day{font-size:24px;margin:34px 0 0;padding-bottom:8px;border-bottom:2px solid var(--ink)}
.news{list-style:none;margin:0;padding:0}
.news li{display:grid;grid-template-columns:44px 220px minmax(0,1fr);gap:0 14px;padding:14px 0;border-bottom:1px solid var(--line);align-items:start}
.news .co{border:0;background:none;padding:0;text-align:start;font-weight:600;color:var(--ink);line-height:1.35;padding-top:2px}.news button.co:hover{text-decoration:underline}
.news .co small{display:block;font-weight:400;color:var(--soft);font-size:14px;overflow-wrap:anywhere}
.news a.t{font-size:18px;font-weight:500;line-height:1.35;color:var(--ink);text-decoration-color:var(--line);text-underline-offset:4px;overflow-wrap:anywhere}.news a.t:hover{color:var(--link);text-decoration-color:currentColor}.news a.t:visited{color:var(--soft)}
.tags{margin-top:6px;color:var(--soft);font-size:14px}
.star{border:0;background:none;width:44px;height:44px;margin-top:-9px;display:grid;place-items:center;border-radius:8px}.star:hover{background:light-dark(#eef2f8,#1b2942)}
.star svg{width:24px;height:24px;fill:none;stroke:var(--soft);stroke-width:1.8;stroke-linejoin:round}.star[aria-pressed=true] svg{fill:var(--plate);stroke:light-dark(#0a6b4e,#12a87b)}
.center{text-align:center;margin-top:24px}.wait{padding:32px 0;color:var(--soft);max-width:60ch}.wait button{margin-top:14px}
.cos{background:light-dark(#f2f5fa,#0a111c)}
.cos h3{font-size:26px;margin:32px 0 0;padding-bottom:8px;border-bottom:2px solid var(--ink);display:flex;justify-content:space-between;align-items:end;gap:12px}.cos h3 button{font:500 15px/1.2 Barlow,sans-serif}
.cos ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:36px}
.cos li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:0 8px;padding:12px 0;border-bottom:1px solid var(--line)}.cos li b{font-weight:600}.cos li span{color:var(--soft)}
.cos .ln{display:flex;flex-wrap:wrap;gap:2px 16px;font-size:15px}.cos .ln a{padding:5px 0}
.cos .no{font-size:14px;color:var(--soft)}
@media(max-width:760px){.news li{grid-template-columns:44px minmax(0,1fr)}.news li>div{grid-column:2;margin-top:4px}.news a.t{font-size:17px}.cos ul{grid-template-columns:minmax(0,1fr)}}
.last{display:flex;gap:18px;align-items:center;margin-top:24px;background:#12a87b;color:#0e1830;border-radius:14px;padding:16px 18px;max-width:640px}.hero .last p{font-size:17px;font-weight:500;margin-top:4px}
</style>
<header class="band hero"><div class="in">
  <h1>News of the vehicle industry</h1>
  <p>What the makers of trucks, buses, cars, machines and parts publish on their own pages, and what the press writes about them.</p>
  <div class="last"><div class="cal"><b id="lm">–</b><span id="ld">–</span></div><div><h2 id="lt">Latest news</h2><p id="ls"></p></div></div>
  <div class="which" id="which" role="group" aria-label="Which news">
    <button data-k="t" aria-pressed="true">Today</button><button data-k="0" aria-pressed="false">From the companies</button><button data-k="1" aria-pressed="false">In the press</button><button data-k="m" aria-pressed="false">My list</button>
  </div>
</div></header>
<main><section class="now one" id="now" data-show="fairs" aria-label="Trade fairs"></section><div class="band"><div class="in">
  <div class="head"><div><h2 id="title">Loading the news…</h2><p id="sub" aria-live="polite"></p></div><button class="ghost" id="clear" hidden>Clear the filters</button></div>
  <div class="tools">
    <label>Word<input id="word" type="text" placeholder="e.g. battery, brake" autocomplete="off"></label>
    <label>Company<select id="co"><option value="">All companies</option></select></label>
    <label>Kind of company<select id="grp"><option value="">All kinds</option></select></label>
    <label>Topic<select id="topic"><option value="">All topics</option></select></label>
  </div>
  <div id="out"></div>
  <div class="center"><button class="ghost" id="next" hidden>Show older news</button></div>
</div></div>
<section class="band cos" id="companies"><div class="in">
  <h2>Choose the companies to follow</h2>
  <p class="note">Press the star to add a company to your list. The list stays in this browser: nobody else sees it, and it needs no account.</p>
  <div id="cos"></div>
</div></section>
<section class="band"><div class="in"><h2>Dates</h2>
  <p class="note">News of the companies: the last 13 months. News of the press: the last 45 days.</p>
</div></section></main>
<footer class="band"><div class="in">
  <p>Vehicle Data Radar is an independent, free and open project. It is not endorsed by any company named here. The headlines and the brands belong to their owners.</p>
  <p>News of the press: <a href="https://www.gdeltproject.org/">The GDELT Project</a> and the open feeds of the magazines. Updated on <span id="made">–</span> (UTC).</p>
</div></footer>
<script>
{
const $=i=>document.getElementById(i), E=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])), nf=n=>n.toLocaleString('en');
const SAFE=u=>/^https?:\/\//.test(u)?u:'#', KEY='vdr-companies';
const STAR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3 2.700 5.800 6.300.8-4.600 4.400 1.200 6.300L12 17.200l-5.600 3.100 1.200-6.300L3 9.600l6.300-.8z"/></svg>';
const T0=new Date,NOW=`${T0.getFullYear()}-${String(T0.getMonth()+1).padStart(2,'0')}-${String(T0.getDate()).padStart(2,'0')}`;
let D,mine=new Set,kind='t',shown=60,S;
try{mine=new Set(JSON.parse(localStorage.getItem(KEY)||'[]'))}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify([...mine]))}catch(e){}};
const star=i=>{const n=D.c[i][0],on=mine.has(n);return`<button class="star" type="button" data-s="${i}" aria-pressed="${on}" aria-label="${on?'Stop following':'Follow'} ${E(n)}" title="${on?'Stop following':'Follow'} ${E(n)}">${STAR}</button>`};
const long=d=>{const t=new Date(d+'T12:00Z');return t.toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long',year:'numeric',timeZone:'UTC'})};
function row(r){const[d,k,t,u,s,w,tp]=r,c=k==='x'?[]:w;
  const who=c.length?`<button class="co" type="button" data-c="${c[0]}">${E(c.map(i=>D.c[i][0]).slice(0,2).join(', '))}${k?`<small>${E(s)}</small>`:''}</button>`:`<span class="co">${E(s)}</span>`;
  return`<li>${c.length?star(c[0]):'<span></span>'}${who}<div><a class="t" href="${E(SAFE(u))}" target="_blank" rel="noopener">${E(t)}</a>${tp.length?`<p class="tags">${tp.map(i=>E(D.t[i])).join(' · ')}</p>`:''}</div></li>`}
function draw(keep){if(!D)return;if(!keep)shown=60;
  const w=$('word').value.trim().toLowerCase().split(/\s+/).filter(Boolean),co=$('co').value,g=$('grp').value,tp=$('topic').value;
  const L=D.r.filter(r=>(kind==='t'?r[0]>=D.day2:kind==='m'?r[5].some(i=>mine.has(D.c[i][0])):r[1]==kind)&&(co===''||r[5].includes(+co))&&(!g||r[5].some(i=>D.c[i][2]===g))&&(tp===''||r[6].includes(+tp))&&w.every(x=>(r[2]+' '+r[4]+' '+r[5].map(i=>D.c[i][0]).join(' ')).toLowerCase().includes(x)));
  const f=co!==''||g||tp!==''||w.length; $('clear').hidden=!f;
  $('title').textContent=(co!==''?D.c[co][0]:kind==='t'?(D.day===NOW?'Today and the day before':'The last two days'):kind==='m'?'The companies of my list':kind==='1'?'In the press':'From the companies');
  $('sub').textContent=kind==='m'&&!mine.size?'':`${nf(L.length)} ${L.length===1?'headline':'headlines'}${kind==='m'?` from ${mine.size} ${mine.size===1?'company':'companies'}, from their pages and from the press`:''}`;
  let h='',day='';for(const r of L.slice(0,shown)){if(r[0]!==day){h+=(day?'</ul>':'')+`<h3 class="day">${long(day=r[0])}</h3><ul class="news">`}h+=row(r)}
  if(h)h+='</ul>';else if(kind==='m'&&!mine.size)h='<div class="wait"><p>Your list is empty. Press the star of the companies you want to follow, and their news will be here.</p><a class="ghost" href="#companies" style="display:inline-grid;place-items:center;margin-top:14px;text-decoration:none;color:inherit">Choose companies</a></div>';
  else{const no=co!==''&&!D.c[co][4]&&kind==='0';h=`<div class="wait"><p>${no?E(D.c[co][0])+': see its news in the press.':'No news with these filters.'}</p>${no?'<button class="ghost" type="button" id="press">See it in the press</button>':''}</div>`}
  $('out').innerHTML=h;$('next').hidden=L.length<=shown;const b=$('press');if(b)b.onclick=()=>pick('1')}
function pick(k){kind=k;document.querySelectorAll('#which button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===k));draw()}
function list(){const n=mine.size;document.querySelector('[data-k=m]').textContent=n?`My list (${n})`:'My list';
  $('cos').innerHTML=S.map(g=>{const I=D.c.map((c,i)=>[c,i]).filter(x=>x[0][2]===g),all=I.every(x=>mine.has(x[0][0]));return`<h3>${E(g)}<button class="ghost" type="button" data-g="${E(g)}">${all?'Remove all':'Follow all'}</button></h3><ul>`+I.map(([c,i])=>{const l=D.links[c[0]]||{};return`<li>${star(i)}<div><b>${E(c[0])}</b> <span>${E(c[1])}</span><div class="ln"><a href="${E(SAFE(c[3]))}" target="_blank" rel="noopener">Website</a>${Object.entries(l).map(([k,u])=>`<a href="${E(SAFE(u))}" target="_blank" rel="noopener">${k}</a>`).join('')}</div>${c[4]?'':'<p class="no">Its own news cannot be read here. You see the press.</p>'}</div></li>`}).join('')+'</ul>'}).join('')}
function toggle(i){const n=D.c[i][0];mine.has(n)?mine.delete(n):mine.add(n);save();const y=scrollY;list();draw(true);scrollTo(0,y)}
document.addEventListener('click',e=>{const s=e.target.closest('[data-s]'),c=e.target.closest('[data-c]'),g=e.target.closest('[data-g]');
  if(s){const q=s.closest('#cos')?'#cos':'#out';toggle(+s.dataset.s);const b=document.querySelector(`${q} [data-s="${s.dataset.s}"]`);if(b)b.focus({preventScroll:true})}
  else if(c){$('co').value=c.dataset.c;draw();$('title').scrollIntoView({block:'start'})}
  else if(g){const I=D.c.filter(x=>x[2]===g.dataset.g),all=I.every(x=>mine.has(x[0]));I.forEach(x=>all?mine.delete(x[0]):mine.add(x[0]));save();list();draw(true)}});
document.querySelectorAll('#which button').forEach(b=>b.onclick=()=>pick(b.dataset.k));
for(const i of['co','grp','topic'])$(i).onchange=()=>draw();$('word').oninput=()=>draw();$('next').onclick=()=>{shown+=60;draw(true)};
$('clear').onclick=()=>{for(const i of['co','grp','topic','word'])$(i).value='';draw()};
fetch('data/news/news.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>{D=d;D.links=Object.fromEntries(d.s);S=[...new Set(d.c.map(c=>c[2]))];
  $('co').insertAdjacentHTML('beforeend',S.map(g=>`<optgroup label="${E(g)}">${d.c.map((c,i)=>[c,i]).filter(x=>x[0][2]===g).sort((a,b)=>a[0][0].localeCompare(b[0][0])).map(([c,i])=>`<option value="${i}">${E(c[0])}</option>`).join('')}</optgroup>`).join(''));
  $('grp').insertAdjacentHTML('beforeend',S.map(g=>`<option>${E(g)}</option>`).join(''));$('topic').insertAdjacentHTML('beforeend',d.t.map((t,i)=>`<option value="${i}">${E(t)}</option>`).join(''));
  $('made').textContent=d.u;d.day=d.r[0][0];d.day2=(d.r.find(r=>r[0]<d.day)||d.r[0])[0];d.r.sort((a,b)=>b[0].localeCompare(a[0])||a[1]-b[1]);
  {const t=d.day===NOW,n=d.r.filter(r=>r[0]===d.day).length;$('lm').textContent=new Date(d.day+'T12:00Z').toLocaleDateString('en-GB',{month:'short',timeZone:'UTC'});$('ld').textContent=+d.day.slice(8);$('lt').textContent=t?'Today’s news':'Latest news';$('ls').textContent=`${long(d.day)} · ${nf(n)} ${n===1?'headline':'headlines'}`;if(!t)document.querySelector('[data-k=t]').textContent='Latest'}const known=new Set(d.c.map(c=>c[0]));mine=new Set([...mine].filter(n=>known.has(n)));list();draw()
}).catch(()=>{$('title').textContent='The news did not load';$('sub').textContent='Check your connection and open the page again.'});
}
</script>
<script src="now.js?v=@V@"></script>
'''
open('news.html','w',encoding='utf8').write(head+nav+B.replace('@V@',V)+count+'</body>\n</html>\n')
s=open('index.html',encoding='utf8').read()
if 'href="news.html" class' not in s:
    tile='''    <a href="news.html" class="wide"><h2>Industry news</h2><p>What the makers of trucks, buses, cars, machines and parts publish on their own pages, and what the press writes. Follow only the companies you choose.</p></a>\n  </div>\n  <section class="band facts">'''
    s=s.replace('  </div>\n  <section class="band facts">',tile,1); s=s.replace('.signs text{','.signs a.wide{grid-column:1/-1;min-height:0;background:light-dark(#fff,#0d1522);color:var(--ink);border-bottom:1px solid var(--line)}\n.signs text{',1)
    s=s.replace('<li>Only official and open sources, always named and linked.</li>','<li>Official and open sources, always named and linked. The news also comes from the companies and the press.</li>')
    open('index.html','w',encoding='utf8').write(s)
