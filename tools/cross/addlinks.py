import re,json
JS=r'''const SHOPS=[['Cojali','Truck electronics, brakes and cooling','https://www.cojaliparts.com/en/catalog/search/?ref={q}'],['febi / SWAG / Blue Print','Car and truck parts. For trucks, press the truck symbol on their page','https://partsfinder.bilsteingroup.com/en/search?t=n&q={q}'],['Filtron','Filters','https://filtron.eu/en/catalog/search-results.html?mode=smart&displayView=Grid&smart={q}&smartSearchTerm={q}'],['Hengst','Filters','https://www.hengst.com/en/search?q={q}'],['Knorr-Bremse','Truck brakes, compressors and steering','https://truckservices.knorr-bremse.com/en/de/search/?query={q}']],
OWN=[['John Deere','Their own numbers, with the machine that uses each part','https://partscatalog.deere.com/jdrc/search/type/parts/term/{q}'],['Schaeffler / FAG / INA','Their own bearing numbers','https://medias.schaeffler.com/en/search/searchpage?text={q}'],['Timken','Their own bearing numbers','https://cad.timken.com/keyword/?keyword={q}'],['Vignal','Their own light numbers','https://www.vignal-group.com/en/recherche?motclef={q}']],
HAND=[['AJUSA','Gaskets and turbos','https://ajusa.online/es/catalogo'],['FAE','Sensors and switches','https://web.tecalliance.net/fae/en/home'],['Mahle','Filters and engine parts','https://web.tecalliance.net/mahle-catalog/'],['MANN-FILTER','Filters','https://www.mann-filter.com/en/catalog.html'],['Meyle','Car and truck parts','https://www.meyle.com/en/parts-catalog'],['Nissens','Cooling','https://catalogue.nissens.com/'],['Sakura Filters','Filters','https://www.sakurafilter.com/products'],['Teknorot','Steering and suspension','https://www.teknorot.com/']];
function shops(raw){const n=raw.trim().toUpperCase().replace(/\s+/g,''),u=encodeURIComponent(n),li=L=>L.map(r=>`<li><a href="${E(r[2].replaceAll('{q}',u))}" target="_blank" rel="noopener">${E(r[0])}<span>${E(r[1])}</span></a></li>`).join('');return`<section class="shops"><h2>Search ${E(n)} in the makers' catalogues</h2><p class="soft wide">These are the official catalogues, open to everyone. We do not know which makers have your part: open them to see.</p><h3>These also search original (OEM) numbers</h3><ul class="makers">${li(SHOPS)}</ul><h3>These search only their own numbers</h3><ul class="makers">${li(OWN)}</ul><h3>Here you must write the number yourself</h3><p><button class="more" id="cp" type="button">Copy ${E(n)}</button></p><ul class="makers">${li(HAND)}</ul></section>`}
function copyBtn(){const b=$('#cp');if(!b)return;const n=b.textContent.slice(5);b.onclick=async()=>{try{await navigator.clipboard.writeText(n);b.textContent='Copied: '+n}catch(e){const r=document.createRange();r.selectNodeContents(b);getSelection().removeAllRanges();getSelection().addRange(r)}}}
'''
for f in('site2/cross.html','lite/index.html'):
    s=open(f).read()
    if 'SHOPS' in s: continue
    def R(a,b):
        global s
        assert s.count(a)==1,(f,a[:60],s.count(a)); s=s.replace(a,b)
    R('async function find(raw)',JS+'async function find(raw)')
    R("M.innerHTML=h;const b=$('#mo')","M.innerHTML=h+shops(raw);copyBtn();const b=$('#mo')")
    R(":gm?'':`<ul class=\"makers\">${makers()}</ul>`}`;M.innerHTML=h}}",":''}`;M.innerHTML=h+shops(raw);copyBtn()}}")
    R("(gm?'':'Check the number, or look for the maker below. ')+'","'Check the number, or open the catalogues below. ")
    R('.makers{display:grid','.shops{margin-top:36px}.shops h3{font-size:22px;margin:26px 0 0}.shops .makers{margin-top:8px}.makers{display:grid')
    R('See the numbers of other manufacturers for the same part.</p>','See the numbers of other manufacturers for the same part, or search it in their official catalogues.</p>')
    R('<a href="#n=FF5052">FF5052</a>','<a href="#n=FF5052">FF5052</a>, <a href="#n=41285073">41285073</a>')
    open(f,'w').write(s)
# Haldex asks for written consent before any link to its site
for d in('site2','lite'):
    p=f'{d}/cross/meta.json'; m=json.load(open(p))
    for r in m['world']:
        if r[0]=='Haldex': r[3]=''
    for r in m['makers']:
        if r[0]=='Haldex': r[2]=''
    json.dump(m,open(p,'w'),separators=(',',':'),ensure_ascii=False)
    f=f'{d}/'+('cross.html' if d=='site2' else 'index.html'); s=open(f).read()
    a='<a href="${E(m[2])}" rel="noopener">Official site</a>, where you can check each part.'
    if s.count(a)==1: s=s.replace(a,"${m[2]?`<a href=\"${E(m[2])}\" rel=\"noopener\">Official site</a>, where you can check each part.`:''}")
    s=s.replace('<a href=\\"${E(gm[2])}\\"','<a href="${E(gm[2])}"'); a=' <a href="${E(gm[2])}" rel="noopener">Look for it on the official ${E(gm[0])} site</a>.'
    if s.count(a)==1: s=s.replace(a,"${gm[2]?` <a href=\"${E(gm[2])}\" rel=\"noopener\">Look for it on the official ${E(gm[0])} site</a>.`:''}")
    else: print('gm link',d,s.count(a))
    open(f,'w').write(s)
