"""Write workshops.html and put its link in the menu of every page."""
import re,os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
r=open('recalls.html',encoding='utf8').read(); head=r[:r.index('<nav')]; count=r[r.index('<!--count-->'):r.index('<!--/count-->')+13]
D_='Find workshops by country, by type of vehicle and by type of work: cars, trucks, farm machines, motorcycles and bicycles. Free, no account.'
head=re.sub(r'<title>.*?</title>','<title>Workshops by country, vehicle and type · Vehicle Data Radar</title>',head); head=re.sub(r'(name="description" content=")[^"]*',lambda m:m[1]+D_,head)
LINK='<a href="workshops.html">Workshops</a>'
for f in('index','recalls','parts','cross','registrations','news','industry'):
    s=open(f+'.html',encoding='utf8').read()
    if 'href="workshops.html"' not in s[:s.index('</nav>')]: s=s.replace('</div></nav>',LINK+'</div></nav>',1); open(f+'.html','w',encoding='utf8').write(s)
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
.list b{font-weight:600;font-size:18px}.list .m{color:var(--soft);overflow-wrap:anywhere}.list .ln{display:flex;flex-wrap:wrap;gap:0 18px}.list .ln a{padding:6px 0;font-weight:500}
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
<style>.list li.w{grid-template-columns:minmax(0,1fr)}.tools.four{grid-template-columns:repeat(5,minmax(0,1fr))}@media(max-width:900px){.tools.four{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:420px){.tools.four{grid-template-columns:minmax(0,1fr)}}</style>
<header class="band hero"><div class="in">
  <h1>Workshops</h1>
  <p>Find a workshop by country, by type of vehicle and by type of work.</p>
  <div class="pick"><label for="country">Country</label><select id="country"><option value="">Choose a country</option></select></div>
</div></header>
<main><div class="band"><div class="in">
  <div class="head"><div><h2 id="title">Loading…</h2><p id="sub" aria-live="polite"></p></div><button class="ghost" id="csv" hidden>Download this list (CSV)</button></div>
  <div class="tools four" id="tools" hidden>
    <label>Name<input id="word" type="text" autocomplete="off"></label>
    <label>Town<input id="town" type="text" autocomplete="off"></label>
    <label>Type of vehicle<select id="veh"></select></label>
    <label>Type of workshop<select id="typ"></select></label>
    <label>Network, brand or group<select id="net"></select></label>
  </div>
  <div id="out" style="margin-top:26px"></div>
  <div style="text-align:center;margin-top:22px"><button class="ghost" id="next" hidden>Show more</button></div>
</div></div>
<section class="band"><div class="in" id="nets"><h2>More truck and trailer workshops</h2><p class="note">These networks have their own finder.</p><ul class="ctry"><li><a href="https://www.daf.com/en/dealer-locator-page" target="_blank" rel="noopener" style="display:block;padding:10px 0">DAF</a></li><li><a href="https://www.fordtrucks.com.tr/en/find-dealer" target="_blank" rel="noopener" style="display:block;padding:10px 0">Ford Trucks</a></li><li><a href="https://www.mercedes-benz-trucks.com/es/es/dealer-locator.html" target="_blank" rel="noopener" style="display:block;padding:10px 0">Mercedes-Benz Trucks</a></li><li><a href="https://www.renault-trucks.fr/dealer-locator" target="_blank" rel="noopener" style="display:block;padding:10px 0">Renault Trucks</a></li><li><a href="https://alltrucks.com/en/truck-workshop/" target="_blank" rel="noopener" style="display:block;padding:10px 0">Alltrucks</a></li><li><a href="https://www.toptruck.es/talleres" target="_blank" rel="noopener" style="display:block;padding:10px 0">TOP TRUCK Spain</a></li><li><a href="https://www.toptruck.pt/" target="_blank" rel="noopener" style="display:block;padding:10px 0">TOP TRUCK Portugal</a></li><li><a href="https://www.toptruck.it/" target="_blank" rel="noopener" style="display:block;padding:10px 0">TOP TRUCK Italy</a></li><li><a href="https://aftermarket.zf.com/en/aftermarket-portal/our-catalog/partner-finder/" target="_blank" rel="noopener" style="display:block;padding:10px 0">ZF</a></li><li><a href="https://www.bpw.de/en/service/service-network" target="_blank" rel="noopener" style="display:block;padding:10px 0">BPW</a></li><li><a href="https://www.krone-trailer.com/en/360-services/service-locator/" target="_blank" rel="noopener" style="display:block;padding:10px 0">Krone</a></li><li><a href="https://www.cargobull.com/en/services/trailer-services/service-partner-search" target="_blank" rel="noopener" style="display:block;padding:10px 0">Schmitz Cargobull</a></li><li><a href="https://dealers.thermoking.com/dealer-locator.html" target="_blank" rel="noopener" style="display:block;padding:10px 0">Thermo King</a></li><li><a href="https://locator.ttdealers.carrier.com/" target="_blank" rel="noopener" style="display:block;padding:10px 0">Carrier Transicold</a></li></ul>
  <h2 style="margin-top:40px">More networks of Spain and Portugal</h2><p class="note">These networks have their own finder.</p><ul class="ctry"><li><a href="https://www.boschcarservice.com/es/es/buscador-de-talleres/" target="_blank" rel="noopener" style="display:block;padding:10px 0">Bosch Car Service</a></li><li><a href="https://www.spgtalleres.com/spgworkshops" target="_blank" rel="noopener" style="display:block;padding:10px 0">SPG Talleres (Grupo Serca)</a></li><li><a href="https://talleresdp.es/yith-store-locator/" target="_blank" rel="noopener" style="display:block;padding:10px 0">Talleres DP (Dipart)</a></li><li><a href="https://www.vulco.es/" target="_blank" rel="noopener" style="display:block;padding:10px 0">Vulco (Goodyear)</a></li><li><a href="https://www.rodi.es/talleres-mecanicos/" target="_blank" rel="noopener" style="display:block;padding:10px 0">Rodi Motor Services</a></li><li><a href="https://www.centersauto.com/talleres.aspx" target="_blank" rel="noopener" style="display:block;padding:10px 0">Center\'s Auto</a></li><li><a href="https://www.redeinnov.pt/" target="_blank" rel="noopener" style="display:block;padding:10px 0">RedeInnov (Portugal)</a></li><li><a href="https://www.roady.pt/" target="_blank" rel="noopener" style="display:block;padding:10px 0">Roady (Portugal)</a></li><li><a href="https://industria.gob.es/Calidad-Industrial/vehiculos/Paginas/tacografos.aspx" target="_blank" rel="noopener" style="display:block;padding:10px 0">Official tachograph centres of Spain</a></li></ul>
  <h2 style="margin-top:40px">Associations of workshops</h2><p class="note">Ask them which workshops are members.</p><ul class="ctry" id="aso"></ul></div></section>
<section class="band alt"><div class="in"><h2>All countries</h2><div id="all"></div></div></section>
</main>
<footer class="band"><div class="in">
  <p>Vehicle Data Radar is an independent, free and open project. It is not endorsed by any workshop or brand named here. The list is not complete. Call the workshop before you go.</p>
  <p>Workshops: © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>, <a href="https://opendatacommons.org/licenses/odbl/1-0/">ODbL</a>. Networks: <a href="https://www.alltheplaces.xyz/">All the Places</a>, CC0. Registers: <a href="https://analisi.transparenciacatalunya.cat/d/ebyt-8dme">Government of Catalonia</a>, open licence, and <a href="https://datosabiertos.jcyl.es/web/jcyl/set/es/industria/talleres-reparacion-vehiculos/1284993284985">Junta de Castilla y León</a>, CC BY 4.0, the <a href="https://istp.data.md.gov.cz/">Ministry of Transport of Czechia</a>, open data, the Czech office <a href="https://unmz.gov.cz/">ÚNMZ</a>, public register, the Polish office of measures <a href="https://www.trans-tacho.gum.gov.pl/rejestr-podmiotow-posiadajacych-zezwolenie">GUM</a>, public register of tachograph workshops, <a href="https://www.nidirect.gov.uk/articles/approved-tachograph-centres">nidirect</a>, Northern Ireland, the companies recognised by the <a href="https://opendata.rdw.nl/Erkende-bedrijven/Open-Data-RDW-Erkende-Bedrijven/5k74-3jha">RDW</a>, Netherlands, open data in the public domain, and the <a href="https://avoindata.prh.fi/en">Finnish business register (PRH)</a>, CC BY 4.0, all of December 2026; people registered with their own name are not shown. MOT test stations: contains public sector information of the <a href="https://www.gov.uk/government/publications/active-mot-test-stations">DVSA</a>, licensed under the <a href="https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/">Open Government Licence v3.0</a>, September 2026. Polish networks, from their own finders: <a href="https://profiauto.pl/warsztaty-samochodowe">ProfiAuto Serwis</a>, <a href="https://maxserwis.com.pl/znajdz-swoj-warsztat/">MaXserwis</a>, <a href="https://nexusautopolska.pl/warsztaty-nexusauto">Nexus Auto</a> and <a href="https://eurowarsztat.pl/warsztat">EuroWarsztat</a>. Dutch network: <a href="https://truckxl.eu/vestigingen/">TruckXL</a>. Towns: <a href="https://www.geonames.org/">GeoNames</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Updated on <span id="made">–</span>.</p>
</div></footer>
<script>
{
const $=i=>document.getElementById(i),E=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),nf=n=>n.toLocaleString('en'),ext='target="_blank" rel="noopener"',low=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
let I,CN=[],NAME={},J=null,cc='',shown=40,asked=0;const KEEP={},KIND={n:'node',w:'way',r:'relation'};
const day=d=>new Date(d+'T12:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'});
function pick(){const w=low($('word').value.trim()),t=low($('town').value.trim()),v=$('veh').value,y=$('typ').value,n=$('net').value;return J.w.filter((o,i)=>(!w||J.k[i].includes(w))&&(!t||J.q[o[1]].includes(t))&&(v===''||o[3].includes(+v))&&(y===''||o[4].includes(+y))&&(n===''||(n[0]==='g'?grp(o).includes(n.slice(1)):labs(o).includes(n))))}
const mapu=o=>{const i=o[7].slice(1);if(o[7][0]==='h')return'https://www.openstreetmap.org/search?query='+encodeURIComponent(o[0]+', '+J.p[o[1]]+', '+NAME[cc]);if(o[7][0]==='a')return'https://www.openstreetmap.org/search?query='+encodeURIComponent(i.replace(/ núm\\.|Pol Ind.*/g,'')+', '+J.p[o[1]]+', '+NAME[cc]);if(o[7][0]!=='p')return`https://www.openstreetmap.org/${KIND[o[7][0]]}/${i}`;const[a,b]=i.split(',');return`https://www.openstreetmap.org/?mlat=${a}&mlon=${b}#map=17/${a}/${b}`};
const labs=o=>[...(o[5]>=0?[J.n[o[5]]]:[]),...(o[8]||[])],grp=o=>[...new Set(labs(o).map(n=>I.g[n]).filter(Boolean))],tag=o=>{const a=labs(o),g=grp(o),r=o[9];return(a.length?`<div class="m"><span class="state ok">${E(a.join(', '))}</span>${g.length?' Group: '+E(g.join(', ')):''}</div>`:'')+(r?`<div class="m">${E(r)}</div>`:'')};
const place=o=>J.p[o[1]]?(o[2]?'near ':'')+J.p[o[1]]:'';
function draw(keep){if(!keep)shown=40;const on=cc&&J;$('tools').hidden=!on;$('csv').hidden=true;$('next').hidden=true;
  if(!cc){$('title').textContent='Choose a country';$('sub').textContent='';$('out').innerHTML='';return}
  $('title').textContent='Workshops in '+NAME[cc];
  if(!I.c[cc]){$('sub').textContent='';$('out').innerHTML='<div class="wait"><p style="font-size:26px;font-weight:600">Soon</p></div>';return}
  if(!J){$('sub').textContent='Loading…';$('out').innerHTML='';return}
  const L=pick();$('sub').textContent=`${nf(L.length)} ${L.length===1?'workshop':'workshops'}`;$('csv').hidden=!L.length;
  $('out').innerHTML=L.length?'<ul class="list two">'+L.slice(0,shown).map(o=>`<li class="w"><div><b>${E(o[0])}</b> <span class="m">${E((o[7][0]==='a'&&o[7].length>1?o[7].slice(1)+', ':'')+place(o))}</span><div class="m">${E(o[4].map(i=>I.t[i]).join(' · '))}</div><div class="m">${E(o[3].map(i=>I.v[i]).join(', '))}</div>${tag(o)}<div class="ln">${/^https?:/.test(o[6])?`<a href="${E(o[6])}" ${ext}>Website</a>`:''}<a href="${mapu(o)}" ${ext}>Map</a></div></div></li>`).join('')+'</ul>':'<div class="wait"><p>No workshop with these filters.</p></div>';$('next').hidden=L.length<=shown}
function opts(){const c=I.c[cc],n={},gg={};for(const o of J.w){for(const x of labs(o))n[x]=(n[x]||0)+1;for(const x of grp(o))gg[x]=(gg[x]||0)+1}const lst=(m,pre)=>Object.entries(m).filter(x=>x[1]>2).sort((a,b)=>b[1]-a[1]).slice(0,80).map(x=>`<option value="${pre+E(x[0])}">${E(x[0])} (${nf(x[1])})</option>`).join('');
  $('veh').innerHTML='<option value="">All vehicles</option>'+I.v.map((x,i)=>c[1][i]?`<option value="${i}">${E(x)} (${nf(c[1][i])})</option>`:'').join('');$('typ').innerHTML='<option value="">All types</option>'+I.t.map((x,i)=>c[2][i]?`<option value="${i}">${E(x)} (${nf(c[2][i])})</option>`:'').join('');
  $('net').innerHTML='<option value="">All</option><optgroup label="Network or brand">'+lst(n,'')+'</optgroup><optgroup label="Group">'+lst(gg,'g')+'</optgroup>'}
function load(c){cc=c;J=null;$('word').value=$('town').value='';try{history.replaceState(null,'',c?'#'+c:location.pathname)}catch(e){}$('country').value=c;draw();if(!c||!I.c[c])return;const me=++asked;
  (KEEP[c]=KEEP[c]||get(c)).then(j=>{if(!j.k){j.k=j.w.map(o=>low(o[0]));j.q=j.p.map(low)}if(me!==asked)return;J=j;opts();draw()}).catch(()=>{delete KEEP[c];if(me===asked)$('sub').textContent='The list did not load. Check your connection and choose the country again.'})}
const js=f=>fetch(`data/workshops/${f}.json`).then(r=>{if(!r.ok)throw 0;return r.json()}),get=async c=>{const j=await js(c);for(const[f,label]of(I.r||{})[c]||[]){let q;try{q=await js('r/'+f)}catch(e){continue}const P=q.p.map(t=>{let i=j.p.indexOf(t);if(i<0)i=j.p.push(t)-1;return i}),N=q.n.map(t=>{let i=j.n.indexOf(t);if(i<0)i=j.n.push(t)-1;return i});for(const o of q.w){const z=[...o];z[1]=P[o[1]];z[5]=o[5]<0?-1:N[o[5]];z[8]=o[8]||[];z[9]=label;j.w.push(z)}}const sk=o=>low(o[0]).replace(/^[^a-z0-9]+/,'')||'~';j.w=j.w.map(o=>[sk(o),o]).sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0).map(x=>x[1]);return j};
for(const i of['veh','typ','net'])$(i).onchange=()=>J&&draw();let tm;for(const i of['word','town'])$(i).oninput=()=>{clearTimeout(tm);tm=setTimeout(()=>J&&draw(),150)};
$('next').onclick=()=>{shown+=40;draw(true)};$('country').onchange=()=>load($('country').value);
document.addEventListener('click',e=>{const b=e.target.closest('[data-cc]');if(b){load(b.dataset.cc);$('title').scrollIntoView({block:'start'})}});
$('csv').onclick=()=>{const q=s=>{s=String(s);if(/^[=+\-@]/.test(s))s="'"+s;return'"'+s.replace(/"/g,'""')+'"'},R=[['Workshop','Town','Town is approximate','Vehicles','Type of workshop','Network or brand','Group','Source','Website','Map']].concat(pick().map(o=>[o[0],J.p[o[1]],o[2]?'Yes':'No',o[3].map(i=>I.v[i]).join(', '),o[4].map(i=>I.t[i]).join(', '),labs(o).join(', '),grp(o).join(', '),o[9]||'OpenStreetMap or its network',o[6],mapu(o)]));
  const a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\ufeff'+R.map(r=>r.map(q).join(',')).join('\r\n')],{type:'text/csv'}));a.download=`workshops-${cc.toLowerCase()}.csv`;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)};
fetch('data/workshops/index.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>{I=d;CN=d.cn;for(const c of CN)NAME[c[0]]=c[1];const R=['Europe','Americas','Asia','Africa','Oceania','Other'],m=c=>I.c[c]?nf(I.c[c][0]):'';
  $('country').insertAdjacentHTML('beforeend',R.map(g=>`<optgroup label="${g}">${CN.filter(c=>c[2]===g).map(c=>`<option value="${c[0]}">${E(c[1])} (${m(c[0])||'soon'})</option>`).join('')}</optgroup>`).join(''));
  $('all').innerHTML=R.map(g=>`<h3 style="font-size:26px;margin-top:28px">${g}</h3><ul class="ctry">${CN.filter(c=>c[2]===g).map(c=>`<li><button type="button" data-cc="${c[0]}"><b style="font-weight:${m(c[0])?600:400}">${E(c[1])}</b><span>${m(c[0])||'Soon'}</span></button></li>`).join('')}</ul>`).join('');
  $('made').textContent=day(d.u);fetch('data/industry/industry.json').then(r=>r.json()).then(q=>{$('aso').innerHTML=q.a.filter(a=>/workshop/i.test(a[2])).map(a=>`<li><a href="${E(a[3])}" ${ext} style="display:block;padding:10px 0">${E(a[1])}<span style="display:block;flex:none">${E(a[2])}, ${E(NAME[a[0]]||'Europe')}</span></a></li>`).join('')}).catch(()=>{});const h=location.hash.slice(1);NAME[h]?load(h):draw()
}).catch(()=>{$('title').textContent='The list did not load';$('sub').textContent='Check your connection and open the page again.'});
}
</script>
'''
open('workshops.html','w',encoding='utf8').write(head+nav+B+count+'</body>\n</html>\n')
s=open('index.html',encoding='utf8').read()
if 'href="workshops.html" class' not in s:
    s=s.replace('  </div>\n  <section class="band facts">','    <a href="workshops.html" class="wide"><h2>Workshops</h2><p>Find a workshop by country, by type of vehicle and by type of work.</p></a>\n  </div>\n  <section class="band facts">',1); open('index.html','w',encoding='utf8').write(s)
