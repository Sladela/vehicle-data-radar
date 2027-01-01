"""Write fairs.html: the trade fairs of each month. The data is data/industry/fairs.json."""
import re
r=open('recalls.html',encoding='utf8').read(); head=r[:r.index('<nav')]; nav=re.search(r'<nav.*?</nav>',r,re.S)[0]; count=r[r.index('<!--count-->'):r.index('<!--/count-->')+13]
D_='Trade fairs of the vehicle industry, month by month: trucks, buses, trailers, cars, parts, workshops, farm machines and motorcycles. With country, city, dates and website. Free, no account.'
head=re.sub(r'<title>.*?</title>','<title>Trade fairs · Vehicle Data Radar</title>',head); head=re.sub(r'(name="description" content=")[^"]*',lambda m:m[1]+D_,head); head=re.sub(r'(property="og:title" content=")[^"]*',lambda m:m[1]+'Trade fairs of the vehicle industry',head); head=re.sub(r'(property="og:description" content=")[^"]*',lambda m:m[1]+D_,head); head=head.replace('recalls.html','fairs.html')
B=r'''
<style>
.ms{display:grid;grid-template-columns:repeat(auto-fill,minmax(78px,1fr));gap:8px;margin-top:26px}
.ms button{border:0;border-radius:12px;background:#ffffff1c;color:#fff;min-height:74px;padding:8px 4px;font:700 25px/1 "Barlow Condensed","Arial Narrow",Arial,sans-serif;display:grid;place-content:center;gap:5px}
.ms button small{font:500 14px/1.1 Barlow,sans-serif}.ms button:hover{background:#ffffff38}.ms button[aria-pressed=true]{background:var(--plate);color:#0e1830}
.kd{display:flex;flex-wrap:wrap;gap:8px;margin:20px 0 0}
.kd button{display:inline-flex;align-items:center;gap:9px;min-height:48px;padding:4px 16px 4px 10px;border:2px solid transparent;border-radius:12px;background:var(--k,light-dark(#e6eaf0,#24324b));color:#14213d;font-weight:600}.kd button:not([class]){color:var(--ink)}
.kd button[aria-pressed=true]{border-color:var(--ink);box-shadow:inset 0 0 0 2px var(--bg)}
.kd button::before{content:"";width:24px;height:24px;flex:none;background:currentColor;-webkit-mask:var(--i) center/contain no-repeat;mask:var(--i) center/contain no-repeat}.kd button:not([class])::before{content:none}.kd button:not([class]){padding-left:16px}
.k-car{--k:#7fe0bf}.k-hdv{--k:#dce3f0}.k-farm{--k:#bfe9db}.k-moto{--k:#a9b5c6}
.k-car{--i:url('data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="%23000" stroke-width="2" stroke-linejoin="round"%3E%3Cpath d="M4 17v-4.500L6.200 7h11.600L20 12.500V17zM4 12.500h16M5.500 17v2.500M18.500 17v2.500"/%3E%3C/svg%3E')}
.k-hdv{--i:url('data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="%23000" stroke-width="2" stroke-linejoin="round"%3E%3Cpath d="M2 16V6h12v10M14 9h4l4 4v3H2"/%3E%3Ccircle cx="7" cy="17.500" r="2"/%3E%3Ccircle cx="17.500" cy="17.500" r="2"/%3E%3C/svg%3E')}
.k-farm{--i:url('data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="%23000" stroke-width="2" stroke-linejoin="round"%3E%3Ccircle cx="8" cy="15.500" r="5"/%3E%3Ccircle cx="19" cy="18" r="2.500"/%3E%3Cpath d="M7 10.500V4h6l1.500 7H20v4.500M13 16h3.500"/%3E%3C/svg%3E')}
.k-moto{--i:url('data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="%23000" stroke-width="2" stroke-linejoin="round"%3E%3Ccircle cx="5.500" cy="16" r="3.500"/%3E%3Ccircle cx="18.500" cy="16" r="3.500"/%3E%3Cpath d="M5.500 16l4-6h6l3 6M15.500 10L14 6h3M8 10H5"/%3E%3C/svg%3E')}
.fc{list-style:none;margin:22px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,310px),1fr));gap:12px}
.fc a{display:grid;grid-template-columns:86px minmax(0,1fr);gap:0 14px;height:100%;padding:14px;border-radius:14px;text-decoration:none;color:#14213d;background:var(--k)}.fc a:hover h3{text-decoration:underline}
.dt{align-self:start;background:#fff;border-radius:10px;overflow:hidden;text-align:center;font:700 27px/1 "Barlow Condensed","Arial Narrow",Arial,sans-serif}.dt i{display:block;font-style:normal;font-size:16px;text-transform:uppercase;background:#14213d;color:#fff;padding:5px 2px}.dt b{display:block;padding:9px 2px 10px}
.fc h3{font-size:24px;overflow-wrap:anywhere}.fc p{font-size:16px;line-height:1.3;margin-top:5px}.fc p b{font-weight:600}
.tools{grid-template-columns:repeat(2,minmax(0,1fr))}.wait{padding:32px 0;color:var(--soft)}
</style>
<header class="band hero"><div class="in">
  <h1>Trade fairs of the vehicle industry</h1>
  <p>Choose a month and see where to go.</p>
  <div class="ms" id="ms" role="group" aria-label="Month"></div>
</div></header>
<main><div class="band"><div class="in">
  <h2 id="title">Loading the trade fairs…</h2>
  <div class="kd" id="kd" role="group" aria-label="Type of vehicle"></div>
  <div class="tools"><label>Country<select id="cc" data-country><option value="">All countries</option></select></label><label>Fair, city or word<input id="q" type="text" placeholder="e.g. parts, Paris" autocomplete="off"></label></div>
  <ul class="fc" id="out" aria-live="polite"></ul><div class="wait" id="no" hidden></div>
  <p class="note">Check the dates with the organiser before you travel.</p>
</div></div></main>
<footer class="band"><div class="in"><p>Vehicle Data Radar is an independent, free and open project. It is not endorsed by any organiser named here. The dates come from the websites of the organisers and the associations.</p></div></footer>
<script src="flags.js?v=b51baa14"></script>
<script>
{
const $=i=>document.getElementById(i),E=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),SAFE=u=>/^https?:\/\//.test(u)?u:'#';
const N=new Date,TD=`${N.getFullYear()}-${String(N.getMonth()+1).padStart(2,'0')}-${String(N.getDate()).padStart(2,'0')}`,f=(d,o)=>new Date(d+'T12:00Z').toLocaleDateString('en-GB',{...o,timeZone:'UTC'}),sh=c=>c.replace(' of Great Britain and Northern Ireland','').replace('United States of America','United States');
const KC=[['hdv','Trucks, buses and trailers',['truck','bus','trailer']],['farm','Farm and building machines',['agri','off']],['moto','Motorcycles and bicycles',['moto','moped','bike','quad']],['car','Cars, vans, parts and workshops',['car','van']]];
// a card has one colour; a fair for several types is found with each of them
const kind=c=>c.includes('car')||c.includes('van')?(c.includes('truck')&&!c.includes('car')?'hdv':'car'):(KC.find(k=>c.some(x=>k[2].includes(x)))||KC[3])[0];
let F,m,k='';const LAST=(()=>{const d=new Date(Date.UTC(+TD.slice(0,4),+TD.slice(5,7)-1+12,1));return d.toISOString().slice(0,7)})();
const at=x=>x[2].length<10||x[2].slice(0,7)>LAST?'later':x[2]<TD?TD.slice(0,7):x[2].slice(0,7);
const dt=x=>{const a=x[2],c=x[3]||a;if(a.length<10)return`<i>${a||'Date'}</i><b style="font-size:17px">not yet<br>published</b>`;return a.slice(0,7)===c.slice(0,7)?`<i>${f(a,{month:'short'})}</i><b>${+a.slice(8)}${a===c?'':'–'+ +c.slice(8)}</b>`:`<i>${f(a,{month:'short'})}–${f(c,{month:'short'})}</i><b>${+a.slice(8)}–${+c.slice(8)}</b>`};
function draw(){const w=$('q').value.toLowerCase().trim().split(/\s+/).filter(Boolean),cc=$('cc').value,ok=x=>(!cc||x[0]===cc)&&(!k||x[7].some(z=>KC.find(q=>q[0]===k)[2].includes(z)))&&w.every(z=>x.slice(0,6).join(' ').toLowerCase().includes(z)),A=F.filter(ok),M=[...new Set(F.map(at))].sort(),L=A.filter(x=>m==='all'||at(x)===m);
  $('ms').innerHTML=M.map(z=>[z,z==='later'?'Later':f(z+'-01',{month:'short'}),z==='later'||z.slice(0,4)===M[0].slice(0,4)?'':z.slice(0,4),A.filter(x=>at(x)===z).length]).concat([['all','All','',A.length]]).map(z=>`<button type="button" data-m="${z[0]}" aria-pressed="${z[0]===m}">${z[1]}<small>${z[2]?z[2]+' · ':''}${z[3]} ${z[3]===1?'fair':'fairs'}</small></button>`).join('');
  $('kd').innerHTML=`<button type="button" data-k="" aria-pressed="${!k}">All types</button>`+KC.map(q=>`<button type="button" class="k-${q[0]}" data-k="${q[0]}" aria-pressed="${k===q[0]}">${q[1]}</button>`).join('');
  $('title').textContent=(m==='all'?'All the trade fairs':m==='later'?'Later, or date not published':'Trade fairs in '+f(m+'-01',{month:'long',year:'numeric'}));
  $('out').innerHTML=L.map(x=>`<li class="k-${kind(x[7])}"><a href="${E(SAFE(x[6]))}" target="_blank" rel="noopener"><span class="dt">${dt(x)}</span><span><h3>${E(x[1])}</h3><p><b>${E(x[4])}, ${fl(x[0])}${E(sh(x[0]))}</b></p><p>${E(x[5])}</p></span></a></li>`).join('');
  $('no').hidden=!!L.length;$('no').textContent=A.length?`No fair in this month with these filters. There ${A.length===1?'is 1':'are '+A.length} in other months.`:'No fair with these filters.'}
document.addEventListener('click',e=>{const a=e.target.closest('[data-m]'),b=e.target.closest('[data-k]');if(a){m=a.dataset.m;draw();document.querySelector(`[data-m="${m}"]`).focus({preventScroll:true})}else if(b){k=b.dataset.k;draw();document.querySelector(`[data-k="${k}"]`).focus({preventScroll:true})}});
$('cc').onchange=$('q').oninput=()=>draw();
fetch('data/industry/fairs.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>{F=d.filter(x=>x[2].length<10||(x[3]||x[2])>=TD).sort((a,b)=>(a[2]||'9').localeCompare(b[2]||'9'));m=[...new Set(F.map(at))].sort()[0];
  $('cc').insertAdjacentHTML('beforeend',[...new Set(F.map(x=>x[0]))].sort().map(c=>`<option value="${E(c)}">${E(sh(c))}</option>`).join(''));draw()}).catch(()=>{$('title').textContent='The trade fairs did not load. Open the page again.'});
}
</script>
'''
open('fairs.html','w',encoding='utf8').write(head+nav+B+count+'</body>\n</html>\n')
