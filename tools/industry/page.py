"""Write industry.html and put its link in the menu of every page."""
import re,os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
r=open('recalls.html',encoding='utf8').read(); head=r[:r.index('<nav')]; count=r[r.index('<!--count-->'):r.index('<!--/count-->')+13]
D_='Directory of the vehicle industry by country and by type of vehicle: makers of vehicles and parts, associations and news with a short summary. Make your own list. Free, no account.'
head=re.sub(r'<title>.*?</title>','<title>Vehicle industry directory by country · Vehicle Data Radar</title>',head); head=re.sub(r'(name="description" content=")[^"]*',lambda m:m[1]+D_,head)
LINK='<a href="industry.html">Industry directory</a>'
for f in('index','recalls','parts','cross','registrations','news','workshops'):
    if not os.path.exists(f+'.html'): continue
    s=open(f+'.html',encoding='utf8').read()
    if 'href="industry.html"' not in s[:s.index('</nav>')]: s=s.replace('</div></nav>',LINK+'</div></nav>',1); open(f+'.html','w',encoding='utf8').write(s)
nav=re.search(r'<nav.*?</nav>',open('recalls.html',encoding='utf8').read(),re.S)[0].replace(' aria-current="page"','').replace(LINK,LINK.replace('>',' aria-current="page">',1))
B=r'''
<style>
.pick{margin-top:24px;max-width:560px}.pick label{display:block;font-weight:600;margin-bottom:6px}
.pick select{width:100%;min-height:62px;border:4px solid #111;border-radius:12px;box-shadow:0 0 0 3px #fff;background:#fff;color:#111;padding:0 14px;font:700 clamp(22px,5vw,32px)/1.2 "Barlow Condensed","Arial Narrow",Arial,sans-serif}
.tabs{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:26px}
.tabs button{border:2px solid var(--line);background:none;border-radius:10px;min-height:48px;padding:4px 16px;font:700 21px/1.1 "Barlow Condensed","Arial Narrow",Arial,sans-serif}.tabs button:hover{border-color:var(--ink)}
.tabs button[aria-pressed=true]{background:var(--plate);border-color:var(--plate);color:#111}
.head{display:flex;flex-wrap:wrap;gap:10px 20px;align-items:end;justify-content:space-between}.head p{color:var(--soft);margin-top:6px;max-width:70ch}
.tools{grid-template-columns:repeat(3,minmax(0,1fr))}@media(max-width:760px){.tools{grid-template-columns:repeat(2,minmax(0,1fr))}.tools label:first-child{grid-column:1/-1}}
details.cat{border-bottom:2px solid var(--ink);margin-top:0}
details.cat>summary{list-style:none;cursor:pointer;padding:18px 0;display:grid;grid-template-columns:minmax(0,1fr) auto 28px;gap:2px 16px;align-items:center}
details.cat>summary::-webkit-details-marker{display:none}
details.cat>summary::after{content:"+";font:600 30px/1 Barlow,sans-serif;color:var(--link);text-align:center;grid-column:3;grid-row:1}details.cat[open]>summary::after{content:"–"}
details.cat h3{font-size:clamp(23px,4vw,28px)}details.cat summary p{grid-column:1/-1;color:var(--soft);font-size:15px}details.cat summary b{font:700 24px/1 "Barlow Condensed","Arial Narrow",Arial,sans-serif;font-variant-numeric:tabular-nums}
.code{display:inline-block;background:light-dark(#14213d,#eef1f5);color:var(--bg);border-radius:5px;padding:1px 7px;font-weight:600;font-size:14px;margin-inline-end:8px}
.kd{font-size:19px;margin:18px 0 0;color:var(--soft);font-family:Barlow,"Segoe UI",sans-serif;font-weight:600}
.list{list-style:none;margin:0;padding:0}
.list li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:0 8px;padding:12px 0;border-top:1px solid var(--line)}
.list b{font-weight:600;font-size:18px}.list .m{color:var(--soft);overflow-wrap:anywhere}.list details.pr{margin-top:2px}details.pr summary{cursor:pointer;padding:6px 0;font-weight:600;color:var(--link)}details.pr dl{margin:4px 0 8px;padding-left:14px;border-left:3px solid var(--line)}details.pr dt{font-weight:600;margin-top:10px}details.pr dt:first-child{margin-top:0}details.pr dd{margin:2px 0 0;color:var(--soft)}.ln{display:flex;flex-wrap:wrap;gap:0 18px}.list .ln a{padding:6px 0;font-weight:500}
.list .t{font-size:18px;font-weight:600;overflow-wrap:anywhere}.list time{color:var(--soft);font-variant-numeric:tabular-nums}
.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:36px}@media(max-width:760px){.two{grid-template-columns:minmax(0,1fr)}}
.star{border:0;background:none;width:44px;height:44px;margin-top:-8px;display:grid;place-items:center;border-radius:8px}.star:hover{background:light-dark(#eef2f8,#1b2942)}
.star svg{width:24px;height:24px;fill:none;stroke:var(--soft);stroke-width:1.8;stroke-linejoin:round}.star[aria-pressed=true] svg{fill:var(--plate);stroke:light-dark(#0a6b4e,#12a87b)}
.wait{padding:26px 0;color:var(--soft);max-width:62ch}.wait button,.wait a{margin-top:12px}
.state{display:inline-block;border-radius:6px;padding:2px 9px;font-weight:600;font-size:14px;background:light-dark(#fff3b0,#4a3f00);color:light-dark(#4a3d00,#ffe978)}.state.ok{background:light-dark(#d9f2e3,#0f3d25);color:light-dark(#0b5a2f,#9be8bb)}
.ctry{list-style:none;margin:10px 0 0;padding:0;columns:3;column-gap:32px}@media(max-width:900px){.ctry{columns:2}}@media(max-width:520px){.ctry{columns:1}}
.ctry li{break-inside:avoid;border-bottom:1px solid var(--line)}.ctry button{width:100%;display:flex;justify-content:space-between;gap:10px;border:0;background:none;padding:10px 0;text-align:start}.ctry button:hover{color:var(--link)}.ctry span{color:var(--soft);font-variant-numeric:tabular-nums;flex:none}
.alt{background:light-dark(#f2f5fa,#0a111c)}.alt table{width:100%;border-collapse:collapse;margin-top:18px}.alt th,.alt td{text-align:start;vertical-align:top;padding:10px 12px 10px 0;border-bottom:1px solid var(--line)}.alt th{color:var(--soft);font-weight:500}
@media(max-width:560px){.alt table,.alt tbody,.alt tr,.alt td{display:block}.alt thead{display:none}.alt td{border:0;padding:2px 0}.alt tr{border-bottom:1px solid var(--line);padding:10px 0;display:block}}
</style>
<header class="band hero"><div class="in">
  <h1>Vehicle industry directory</h1>
  <p>Who makes vehicles and parts in each country, sorted by type of vehicle. With associations and news.</p>
  <div class="pick"><label for="country">Country</label><select id="country" data-country><option value="">All countries</option></select></div>
</div></header>
<main><div class="band"><div class="in">
  <div class="tabs" id="tabs" role="group" aria-label="What to see"><button data-t="co" aria-pressed="true">Companies</button><button data-t="news" aria-pressed="false">News</button><button data-t="as" aria-pressed="false">Associations</button><button data-t="my" aria-pressed="false">My list</button></div>
  <div class="head"><div><h2 id="title">Loading…</h2><p id="sub" aria-live="polite"></p></div><button class="ghost" id="csv" hidden>Download this list (CSV)</button></div>
  <div class="tools" id="tools">
    <label>Company or word<input id="word" type="text" autocomplete="off" placeholder="e.g. brakes"></label>
    <label>Type of vehicle<select id="cat"><option value="">All types</option></select></label>
    <label>Kind of company<select id="kind"><option value="">All kinds</option></select></label>
  </div>
  <div id="out" style="margin-top:26px"></div>
  <div style="text-align:center;margin-top:22px"><button class="ghost" id="next" hidden>Show more</button></div>
</div></div>
<section class="band alt"><div class="in"><h2>All countries</h2>
  <div id="all"></div></div></section>
<section class="band"><div class="in"><h2>Types of vehicle</h2>
  <p class="note">The official categories of the <a href="https://unece.org/transport/vehicle-regulations">United Nations (R.E.3)</a>. A company that works for several types of vehicle appears in each one of them.</p>
  <div class="alt" style="background:none"><table><thead><tr><th>Name here</th><th>Official category</th><th>What it is</th></tr></thead><tbody id="cats"></tbody></table></div>
  <p class="note">The list is not complete. If a company is missing or is wrong, <a href="https://github.com/Sladela/vehicle-data-radar/issues">write to us on GitHub</a>.</p>
</div></section></main>
<footer class="band"><div class="in">
  <p>Vehicle Data Radar is an independent, free and open project. It is not endorsed by any company or association named here. The brands and the headlines belong to their owners.</p>
  <p>Registers: <a href="https://vpic.nhtsa.dot.gov/">NHTSA</a>, United States, and <a href="https://avoindata.prh.fi/en">Finnish business register (PRH)</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, <a href="https://komorabih.ba/registar-kompanija/">Foreign Trade Chamber</a> and <a href="https://www.isbih.gov.ba/">Institute for Standardization</a> of Bosnia and Herzegovina, <a href="https://data.gov.hr/ckan/dataset/proizvodjaci-vozila-dijelova">Croatian Standards Institute</a> (open licence) and <a href="https://dzm.gov.hr/">State Office for Metrology</a> of Croatia. Lists of members: <a href="https://autosap.cz/clenove/">AutoSAP</a>, <a href="https://www.sdzt.cz/clenove/">SDZT</a>, <a href="https://www.azetcz.cz/clenove/">AZET</a> and <a href="https://autoklastr.cz/cs/clenove/">Autoklastr</a>, Czechia; <a href="https://www.sdcm.pl/">SDCM</a>, <a href="https://www.pzpm.org.pl/">PZPM</a>, <a href="https://pigmiur.pl/">PIGMiUR</a> and <a href="https://stm.org.pl/katalog-firm/">STM</a>, Poland; <a href="https://iaaf.co.uk/">IAAF</a> and <a href="https://gea.co.uk/">GEA</a>, United Kingdom; <a href="https://bmwt.nl/over-bmwt/bmwt-ledenlijst">BMWT</a>, Netherlands; <a href="https://acarom.ro/membri/">ACAROM</a> and <a href="https://www.apia.ro/membri-apia">APIA</a>, Romania; <a href="https://majosz.hu/tagok-rendes/">MAJOSZ</a>, Hungary; <a href="https://zapsr.sk/o-zvaze/clenovia/">ZAP SR</a>, Slovakia; <a href="https://www.taysad.org.tr/">TAYSAD</a>, <a href="https://www.oss.org.tr/">OSS</a> and <a href="https://treder.org.tr/">TREDER</a>, Türkiye; <a href="https://vipar.com/suppliers">VIPAR</a>, United States; <a href="https://www.siam.in/about-us/members">SIAM</a> and catalogue of <a href="https://bharat-mobility.com/">Bharat Mobility Global Expo</a>, India; <a href="https://www.japia.or.jp/">JAPIA</a> and <a href="https://www.jabia.or.jp/">JABIA</a>, Japan; <a href="https://kaica.or.kr/">KAICA</a>, South Korea; <a href="https://www.sindipecas.org.br/">Sindipeças</a>, Brazil; <a href="https://naacam.org.za/">NAACAM</a>, South Africa; <a href="https://transport.ch/">transport.ch</a> and <a href="https://www.saa.swiss/">SAA</a>, Switzerland; <a href="https://cafas.org.ar/">CAFAS</a>, Argentina; <a href="https://www.apma.ca/">APMA</a>, Canada; <a href="https://autotuojat.fi/">Autotuojat</a>, Finland; <a href="http://www.autobransjen.no/">ABL</a> and <a href="https://ofv.no/">OFV</a>, Norway; <a href="https://www.carep.cl/">CAREP</a>, Chile; <a href="https://www.aeade.net/">AEADE</a> and <a href="https://www.cinae.org.ec/">CINAE</a>, Ecuador; <a href="https://www.acau.com.uy/">ACAU</a>, Uruguay; <a href="https://www.acs-giz.si/">ACS</a>, Slovenia; <a href="https://www.amtel.ee/">AMTEL</a>, Estonia; <a href="https://www.autoasociacija.lv/">Auto Asociācija</a>, Latvia; <a href="https://www.taia.or.th/">TAIA</a>, Thailand; <a href="https://giamm.org/">GIAMM</a> and <a href="https://www.gaikindo.or.id/">GAIKINDO</a>, Indonesia; <a href="https://www.maa.org.my/">MAA</a> and <a href="https://macpma.org.my/">MACPMA</a>, Malaysia; <a href="https://campiauto.org/">CAMPI</a>, Philippines; <a href="https://www.saso.gov.sa/">SASO</a>, Saudi Arabia; <a href="https://www.car-importers.org.il/">IVIA</a>, Israel; <a href="https://taa.tn/">TAA</a>, Tunisia; <a href="https://www.ttmf.org.nz/">TTMF</a>, New Zealand; <a href="https://oar-info.ru/">OAR</a>, Russia.</p>
  <p>Updated on <span id="made">–</span>.</p>
</div></footer>
<script>
{
const $=i=>document.getElementById(i),E=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),nf=n=>n.toLocaleString('en'),SAFE=u=>/^https?:\/\//.test(u)?u:'#',KEY='vdr-industry';
const STAR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3 2.700 5.800 6.300.8-4.600 4.400 1.200 6.300L12 17.200l-5.600 3.100 1.200-6.300L3 9.600l6.300-.8z"/></svg>';
let D,NAME={},CNT={},tab='co',shown=40,mine=new Set,open=new Set;
try{mine=new Set(JSON.parse(localStorage.getItem(KEY)||'[]'))}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify([...mine]))}catch(e){}},id=c=>c[1]+'|'+c[0],ext='target="_blank" rel="noopener"';
const cname=k=>k==='EUR'?'Europe':k==='WLD'?'World':k==='XXX'?'Other places, not in the UN list':NAME[k]||k;
const day=d=>d.length<8?d:new Date(d+'T12:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'});
const star=i=>{const c=D.co[i],on=mine.has(id(c));return`<button class="star" type="button" data-s="${i}" aria-pressed="${on}" aria-label="${on?'Remove from my list':'Add to my list'}: ${E(c[0])}" title="${on?'Remove from my list':'Add to my list'}">${STAR}</button>`};
const prod=(i,f)=>(D.pr&&D.pr[i]||[]).map(g=>f(g[0],g[1].map(x=>Array.isArray(x)?x:['',x])));
function prods(i){const n=prod(i,(g,l)=>l.length).reduce((a,b)=>a+b,0);return n?`<details class="pr"><summary>Products (${nf(n)})</summary><dl>${prod(i,(g,l)=>`<dt>${E(g)}</dt><dd>${l.map(x=>(x[0]?`<code>${E(x[0])}</code> `:'')+E(x[1])).join('<br>')}</dd>`).join('')}</dl></details>`:''}
function item(i){const c=D.co[i],cc=$('country').value;return`<li>${star(i)}<div><b>${E(c[0])}</b>${cc?'':` <span class="m">${E(cname(c[1]))}</span>`}<div class="m">${E(D.k[c[2]])}</div>${chips(c[4])}<div class="ln">${c[5]?`<a href="${E(SAFE(c[5]))}" ${ext}>${/ytj\.fi|\/registar-|data\.gov\.hr|dzm\.gov\.hr/.test(c[5])?'Official register':'Website'}</a>`:c[6].some(x=>D.s[x]==='NHTSA register')?`<a href="https://vpic.nhtsa.dot.gov/mid/" ${ext}>Official register</a>`:''}${c[7]?`<a href="${E(SAFE(c[7]))}" ${ext}>Its news</a>`:''}${c[8]?`<a href="${E(SAFE(c[8]))}" ${ext}>Catalogue</a>`:''}</div>${prods(i)}</div></li>`}
const chips=(a,k='')=>a.length?`<div class="chips">${a.map(x=>`<span${k?` class="${k}"`:''}>${E(x)}</span>`).join('')}</div>`:'';
const SOON='<div class="wait"><p style="font-size:26px;font-weight:600">Soon</p></div>';
const words=()=>$('word').value.trim().toLowerCase().split(/\s+/).filter(Boolean);
function pickCo(my){const cc=$('country').value,k=$('kind').value,w=words();return D.co.map((c,i)=>i).filter(i=>{const c=D.co[i];return(!cc||c[1]===cc)&&(k===''||c[2]==k)&&(!my||mine.has(id(c)))&&w.every(x=>(c[0]+' '+c[4].join(' ')+' '+prod(i,(g,l)=>g+' '+l.flat().join(' ')).join(' ')+' '+D.k[c[2]]+' '+cname(c[1])).toLowerCase().includes(x))})}
function cats(L){const ct=$('cat').value,G=[...D.cats.map((c,j)=>[j,L.filter(i=>D.co[i][3].includes(j))]),[-1,L.filter(i=>!D.co[i][3].length)]].filter(g=>g[1].length&&(ct===''||g[0]==ct));
  const mx=Math.max(...G.map(g=>g[1].length));return G.map(([j,I])=>{const c=D.cats[j]||['none','Type of vehicle not stated','',''],o=open.has(j)||G.length===1;return`<details class="cat" data-j="${j}"${o?' open':''}><summary><h3>${E(c[1])}</h3><b>${nf(I.length)}</b><p>${c[2]?`<span class="code">${E(c[2])}</span>`:''}${E(c[3])}</p><span class="bar" aria-hidden="true"><i style="--w:${Math.max(1,I.length/mx*100)}%"></i></span></summary><div>${o?body(j,I):''}</div></details>`}).join('')}
const LIM={};function body(j,I){const n=LIM[j]||60;let h='',k=-1;const ko=k=>k===6?3.5:k,S=[...I].sort((a,b)=>ko(D.co[a][2])-ko(D.co[b][2])||D.co[a][0].localeCompare(D.co[b][0]));for(const i of S.slice(0,n)){const c=D.co[i];if(c[2]!==k){h+=(k>=0?'</ul>':'')+`<h4 class="kd">${E(D.k[k=c[2]])}s</h4><ul class="list two">`}h+=item(i)}h=h.replace('branchs<','branches<').replace('diagnosticss<','diagnostics<').replace('Distributor or dealers<','Distributors and dealers<').replace('Other company of the industrys<','Other companies of the industry<');return h+'</ul>'+(S.length>n?`<p style="text-align:center;margin:14px 0"><button class="ghost" type="button" data-more="${j}">Show ${nf(Math.min(100,S.length-n))} more</button></p>`:'')}
function newsList(L){return L.length?'<ul class="list">'+L.slice(0,shown).map(n=>{const c=D.co[n[1]];return`<li>${star(n[1])}<div><time>${day(n[0])}</time> · <b>${E(c[0])}</b> <span class="m">${E(cname(c[1]))}</span><div class="t">${E(n[4]||n[2])}</div>${n[4]?`<div class="m">Original headline: ${E(n[2])}</div>`:'<div class="m">Original headline</div>'}<div class="ln"><a href="${E(SAFE(n[3]))}" ${ext}>Read the news</a></div></div></li>`}).join('')+'</ul>':''}
function draw(keep){if(!D)return;if(!keep)shown=40;const cc=$('country').value,ct=$('cat').value,w=words(),nm=cc?cname(cc):'all countries';let h='',n=0,more=false;
  $('tools').hidden=tab==='as'||tab==='fa';$('csv').hidden=!(tab==='co'||tab==='my');
  if(tab==='co'||tab==='my'){let L=pickCo(tab==='my');if(ct!=='')L=L.filter(i=>D.co[i][3].includes(+ct));n=L.length;$('csv').hidden=!n;
    $('title').textContent=tab==='my'?'My list':cc?`Companies in ${nm}`:'Companies in all countries';
    $('sub').innerHTML=tab==='my'&&!mine.size?'':`${nf(n)} ${n===1?'company':'companies'}. A company with several types of vehicle is in each one.`;
    if(tab==='my'){const N=D.news.filter(x=>mine.has(id(D.co[x[1]]))&&L.includes(x[1]));h=(N.length?`<h3 style="font-size:26px;margin-bottom:12px">News of my companies</h3>${newsList(N)}<h3 style="font-size:26px;margin-top:34px">My companies</h3>`:'')+cats(L);if(!mine.size)h='<div class="wait"><p>Your list is empty. Press the star of the companies that you want to follow. The list stays in this browser: nobody else sees it.</p><button class="ghost" type="button" data-go="co">See the companies</button></div>'}
    else h=cats(L);
    if(cc&&!CNT[cc]&&tab==='co'){h=SOON;$('sub').textContent='';$('tools').hidden=true}else if(!h)h='<div class="wait"><p>No company with these filters.</p></div>'}
  else if(tab==='news'){const L=D.news.filter(x=>{const c=D.co[x[1]];return(!cc||c[1]===cc)&&(ct===''||c[3].includes(+ct))&&($('kind').value===''||c[2]==$('kind').value)&&w.every(z=>(x[2]+' '+x[4]+' '+c[0]).toLowerCase().includes(z))});n=L.length;more=n>shown;$('title').textContent=cc?`News from ${nm}`:'News of the industry';$('sub').textContent=`${nf(n)} news.`;const none=cc&&!D.news.some(x=>D.co[x[1]][1]===cc);h=none?SOON:newsList(L)||'<div class="wait"><p>No news with these filters.</p></div>';if(none){$('sub').textContent='';$('tools').hidden=true}}
  else if(tab==='as'){const L=D.a.filter(a=>!cc||a[0]===cc).sort((a,b)=>cname(a[0]).localeCompare(cname(b[0]))||a[1].localeCompare(b[1]));n=L.length;$('title').textContent=cc?`Associations in ${nm}`:'Associations';$('sub').textContent=`${nf(n)} ${n===1?'association':'associations'} of the vehicle industry.`;h=n?'<ul class="list two">'+L.map(a=>`<li><span></span><div><b>${E(a[1])}</b>${cc?'':` <span class="m">${E(cname(a[0]))}</span>`}<div class="m">${E(a[2])}</div><div class="ln"><a href="${E(SAFE(a[3]))}" ${ext}>Website</a></div></div></li>`).join('')+'</ul>':SOON;if(!n)$('sub').textContent=''}
  else{const T=new Date().toISOString().slice(0,10),L=D.f.filter(f=>(!cc||f[0]===cc)&&!(f[3]&&f[3]<T)).sort((a,b)=>(a[2]||'9').localeCompare(b[2]||'9'));n=L.length;$('title').textContent=cc?`Trade fairs in ${nm}`:'Trade fairs';$('sub').textContent='Check the dates with the organiser before you travel.';h=n?'<ul class="list">'+L.map(f=>`<li><span></span><div><time>${!f[2]?'Next date not published':f[3]?`${day(f[2])} to ${day(f[3])}`:f[2].length===4?`${f[2]}, day not published`:'January 2027, see the days on its page'}</time><div class="t">${E(f[1])}</div><div class="m">${E(f[4])}, ${E(cname(f[0]))} · ${E(f[5])}</div><div class="ln"><a href="${E(SAFE(f[6]))}" ${ext}>Website</a></div></div></li>`).join('')+'</ul>':SOON;if(!n)$('sub').textContent=''}
  $('out').innerHTML=h;$('next').hidden=!more;document.querySelector('[data-t=my]').textContent=mine.size?`My list (${mine.size})`:'My list'}
function go(t){tab=t;document.querySelectorAll('#tabs button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===t));draw()}
document.addEventListener('toggle',e=>{const d=e.target;if(!d.matches||!d.matches('details.cat'))return;const j=+d.dataset.j;if(d.open){open.add(j);const b=d.querySelector('div');if(!b.innerHTML){const L=pickCo(tab==='my');b.innerHTML=body(j,L.filter(i=>j<0?!D.co[i][3].length:D.co[i][3].includes(j)))}}else open.delete(j)},true);
document.addEventListener('click',e=>{const s=e.target.closest('[data-s]'),m=e.target.closest('[data-more]'),g=e.target.closest('[data-go]'),c=e.target.closest('[data-cc]');
  if(s){const i=+s.dataset.s,k=id(D.co[i]);mine.has(k)?mine.delete(k):mine.add(k);save();if(tab==='my')draw(true);else{document.querySelectorAll(`[data-s="${i}"]`).forEach(b=>b.outerHTML=star(i));const b=document.querySelector(`#out [data-s="${i}"]`);if(b)b.focus({preventScroll:true})}document.querySelector('[data-t=my]').textContent=mine.size?`My list (${mine.size})`:'My list'}
  else if(m){LIM[m.dataset.more]=(LIM[m.dataset.more]||60)+100;const y=scrollY;draw(true);scrollTo(0,y)}
  else if(g)go(g.dataset.go);else if(c){$('country').value=c.dataset.cc;go('co');document.querySelector('.tabs').scrollIntoView({block:'start'})}});
document.querySelectorAll('#tabs button').forEach(b=>b.onclick=()=>go(b.dataset.t));
for(const i of['country','cat','kind'])$(i).onchange=()=>{if(i==='country'){open.clear();for(const k in LIM)delete LIM[k];try{history.replaceState(null,'',$('country').value?'#'+$('country').value:location.pathname)}catch(e){}}draw()};$('word').oninput=()=>draw();$('next').onclick=()=>{shown+=40;draw(true)};
$('csv').onclick=()=>{const q=s=>{s=String(s);if(/^[=+\-@]/.test(s))s="'"+s;return'"'+s.replace(/"/g,'""')+'"'},ct=$('cat').value,R=[['Country','Type of vehicle','Official category','Company','Kind','What it makes','Website','News','Catalogue','Products']];for(const i of pickCo(tab==='my')){const c=D.co[i];for(const j of c[3].length?c[3]:[-1]){if(ct!==''&&j!=ct)continue;const t=D.cats[j]||['','Not stated',''];R.push([cname(c[1]),t[1],t[2],c[0],D.k[c[2]],c[4].join(', '),c[5],c[7],c[8],prod(i,(g,l)=>g+': '+l.map(x=>x.filter(Boolean).join(' ')).join(', ')).join('; ')])}}
  const a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\ufeff'+R.map(r=>r.map(q).join(',')).join('\r\n')],{type:'text/csv'}));a.download=`vehicle-industry-${($('country').value||'all').toLowerCase()}.csv`;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)};
fetch('data/industry/industry.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>{D=d;for(const c of d.cn)NAME[c[0]]=c[1];for(const c of d.co)CNT[c[1]]=(CNT[c[1]]||0)+1;
  const reg={};for(const c of d.cn)(reg[c[3]||c[2]]=reg[c[3]||c[2]]||[]).push(c);
  const lab=c=>c[1]+(CNT[c[0]]?` (${nf(CNT[c[0]])})`:' (soon)');$('country').insertAdjacentHTML('beforeend',['Europe','Americas','Asia','Africa','Oceania','Other'].map(R=>`<optgroup label="${R}">${d.cn.filter(c=>c[2]===R).map(c=>`<option value="${c[0]}">${E(lab(c))}</option>`).join('')}</optgroup>`).join('')+(CNT.XXX?`<option value="XXX">${E(cname('XXX'))} (${CNT.XXX})</option>`:''));
  $('cat').insertAdjacentHTML('beforeend',d.cats.map((c,j)=>`<option value="${j}">${E(c[1])}</option>`).join(''));$('kind').insertAdjacentHTML('beforeend',d.k.map((k,j)=>`<option value="${j}">${E(k)}</option>`).join(''));
  $('cats').innerHTML=d.cats.map(c=>`<tr><td><b>${E(c[1])}</b></td><td><span class="code">${E(c[2])}</span></td><td>${E(c[3])}.</td></tr>`).join('');
  $('all').innerHTML=['Europe','Americas','Asia','Africa','Oceania','Other'].map(R=>`<h3 style="font-size:26px;margin-top:28px">${R}</h3><ul class="ctry">${d.cn.filter(c=>c[2]===R).map(c=>`<li><button type="button" data-cc="${c[0]}"><b style="font-weight:${CNT[c[0]]?600:400}">${E(c[1])}</b><span>${CNT[c[0]]?nf(CNT[c[0]]):'Soon'}</span></button></li>`).join('')}</ul>`).join('');
  $('made').textContent=day(d.u);const h=location.hash.slice(1);if(NAME[h])$('country').value=h;const ok=new Set(d.co.map(id));mine=new Set([...mine].filter(x=>ok.has(x)));draw()
}).catch(()=>{$('title').textContent='The directory did not load';$('sub').textContent='Check your connection and open the page again.'});
}
</script>
'''
open('industry.html','w',encoding='utf8').write(head+nav+B+count+'</body>\n</html>\n')
s=open('index.html',encoding='utf8').read()
if 'href="industry.html" class' not in s:
    s=s.replace('  </div>\n  <section class="band facts">','    <a href="industry.html" class="wide"><h2>Industry directory</h2><p>Who makes vehicles and parts in each country, sorted by the official types of vehicle. With associations and news.</p></a>\n  </div>\n  <section class="band facts">',1); open('index.html','w',encoding='utf8').write(s)
