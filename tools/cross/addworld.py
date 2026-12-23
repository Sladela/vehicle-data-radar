import json,re
from brands import B
C={}
for c,l in {'United States':[0,1,2,3,4,5,6,7,9,12,13,24,25,26,28,40,42,43,44,45,46,50,51,52,55,56,57,58,59,62,63,64,65,67,68,70,73,74,77,82,83,84,85,86,88,92,94,95,96,97,100,101,102],'Germany':[8,10,14,18,19,32,36,37,38,39,54,60,61,69,75,78,89,90,91],'Sweden':[11,15,41,76],'Italy':[16,27,87],'France':[17,53,71],'Japan':[20,21,22,29,33,34,49,66,72,79,80,81,98,99],'United Kingdom':[23,30,31,35,48,93],'Switzerland':[47]}.items():
    for i in l: C[i]=c
assert len(C)==len(B),set(range(len(B)))-set(C)
W=[[r[0],r[1],r[2],r[3] if r[4][:3] in('200','403') else ''] for r in json.load(open('world.json'))]
DROP={'Fare','Graf','Airtex','Beru','Yumak','Delta Trailer / Fren Teknik','Euroricambi','Lema','Kale Oto Radyatör','MAZ','SORL','Gabriel India','Nan Hoang','Metal Leve / Mahle Brazil','Fric-Rot / Monroe Argentina','PBR','Letrika / Mahle','Knorr-Bremse Hungary','Brembo truck and car','Dayco Europe','Haldex','Delphi','ZF Commercial Vehicle India','Egyptian MCV','MANN+HUMMEL Argentina','Jawa','Philips / Lumileds','Phoenix / ContiTech','Hitachi Astemo'}
REN={'Dolz':('Dolz / Litens','Water pumps and belts','https://litensaftermarket.com/es/'),'Thai Rung / Somboon':('Somboon Advance Technology',),'Truckmaster / Winnard':('Winnard',),'Baykar / Otokar':('Otokar',),'Safety and Hydraulics Bendix':('Bendix Australia',),'Metair / First National Battery':('Metair',),'Aydınsan / Aytekin':('Aydınsan','Brake adjusters'),'Tudor / Exide Spain':('Tudor',),'ERA / Rhiag':('ERA',),'Minda / Uno Minda':('Uno Minda',),'Sakura / ADR Group':('Sakura Filters',),'Filtron / WIX Poland':('Filtron',),'TRW / Lucas':('TRW','Brakes and steering','https://aftermarket.zf.com/'),'Korea':()}
X=[]
for n,c,w,s in W:
    if n in DROP: continue
    r=REN.get(n,()); X.append([r[0] if r else n,{'Korea':'South Korea'}.get(c,c),r[1] if len(r)>1 else w,r[2] if len(r)>2 else s,-1])
X+=[['Euroricambi','Italy','Gearbox parts for trucks','',-1],['SORL','China','Truck brakes','',-1],['Hitachi Astemo','Japan','Injection and brakes','',-1],['Gabriel India','India','Shock absorbers','',-1],['MAZ','Belarus','Trucks','',-1],['MCV','Egypt','Buses and trucks','https://www.mcv-eg.com/',-1],['Lumileds','Netherlands','Lamps','',-1]]
G=json.load(open('guess.json')); G={k:v[0] for k,v in G.items() if v[1]>=70}
MAN=[['^K\\d{6}[NVK]\\d{2}$',39],['^II\\d{5}[A-Z0-9]*$',39]]
for d in('site2','lite'):
    m=json.load(open(f'{d}/cross/meta.json')); m['world']=[[b[0],C[i],b[2],b[3],i] for i,b in enumerate(B)]+X; m['world'].sort(key=lambda r:r[0].lower()); json.dump(m,open(f'{d}/cross/meta.json','w'),separators=(',',':'),ensure_ascii=False)
    json.dump(dict(p=G,r=MAN),open(f'{d}/cross/guess.json','w'),separators=(',',':'))
    f=f'{d}/'+('cross.html' if d=='site2' else 'index.html'); s=open(f).read()
    if 'function world' in s: continue
    def R(a,b):
        global s
        assert s.count(a)==1,(a[:50],s.count(a)); s=s.replace(a,b)
    R("h=`<h2>We do not have the number ${E(raw.toUpperCase())}</h2><p class=\"wide\">","const gm=await guess(q);h=`<h2>We do not have the number ${E(raw.toUpperCase())}</h2>${gm?`<p class=\"wide\"><b>It looks like a ${E(gm[0])} number.</b> We guess this from the way it is written, so it can be wrong. <a href=\"${E(gm[2])}\" rel=\"noopener\">Look for it on the official ${E(gm[0])} site</a>.</p>`:''}<p class=\"wide\">")
    R(":`<ul class=\"makers\">${makers()}</ul>`}`;M.innerHTML=h}}",":gm?'':`<ul class=\"makers\">${makers()}</ul>`}`;M.innerHTML=h}}")
    R("async function maker(i)","""async function guess(q){try{const g=await get('guess');for(const[r,i]of g.r)if(new RegExp(r).test(q))return T.makers[i];const m=q.match(/^([A-Z]*)(.*)$/),a=m[1],b=m[2],h=b.replace(/\\d/g,'9').replace(/[A-Z]/g,'A'),K=a&&b?[a+'|'+h+'|'+b[0],a+'|'+h,a+'|']:b?[q.slice(0,3)+'|'+h,q.slice(0,2)+'|'+h]:[];for(const k of K)if(k in g.p)return T.makers[g.p[k]]}catch(e){}return null}
function world(){const L=T.world,cs=[...new Set(L.map(r=>r[1]))].sort();$('#w').innerHTML=`<div class="f"><label>Country<select id="wc"><option value="">All countries</option>${cs.map(c=>`<option>${c}</option>`).join('')}</select></label><label>Name or product<input id="wt" type="search"></label></div><p id="wn" class="soft" role="status"></p><ul class="makers" id="wl"></ul>`;const d=()=>{const c=$('#wc').value,t=$('#wt').value.trim().toLowerCase(),R=L.filter(r=>(!c||r[1]===c)&&(!t||(r[0]+' '+r[2]).toLowerCase().includes(t)));$('#wn').textContent=`${R.length} ${R.length===1?'manufacturer':'manufacturers'}`;$('#wl').innerHTML=R.map(r=>{const n=r[4]<0?0:T.makers[r[4]][3],x=`${E(r[0])}<span>${E(r[1])}. ${E(r[2])}</span><span>${n?nf(n)+' numbers here':r[3]?'No numbers yet. Go to the official site':'No numbers yet'}</span>`;return`<li>${n?`<a href="#m=${r[4]}">${x}</a>`:r[3]?`<a href="${E(r[3])}" rel="noopener">${x}</a>`:`<div style="padding:10px 0;font-weight:600">${x}</div>`}</li>`}).join('')};$('#wc').onchange=d;$('#wt').oninput=d;d()}
async function maker(i)""")
    R('<section><h2>Look by manufacturer</h2><p class="soft">Choose one to see its numbers and its official site.</p><ul class="makers">${makers()}</ul></section>','<section><h2>Manufacturers by country</h2><p class="soft">Choose one to see its numbers. If we have no numbers yet, the link goes to its official site.</p><div id="w"></div></section>')
    R('</li></ul></section>`}\nasync function go','</li></ul></section>`;world()}\nasync function go')
    open(f,'w').write(s)
m=json.load(open('site2/cross/meta.json')); import collections; k=collections.Counter(r[1] for r in m['world']); print(len(m['world']),len(k),k.most_common()); print('with numbers',sum(r[4]>=0 and m['makers'][r[4]][3]>0 for r in m['world']))
