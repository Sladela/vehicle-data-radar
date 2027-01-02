"""Networks that the operator describes on its own page (or the press), for countries where the map names none. CC: [[network, points or 0]]"""
N={'GHA':[['Quartz Auto Service',0]],       # totalenergies.com.gh
'ETH':[['Quartz Auto Service',27]],       # totalenergies.et, list of centres
'FJI':[['Quartz Auto Service',0]],          # totalenergies.com.fj
'GAB':[['Rapid Oil Change (TotalEnergies)',0]], # totalenergies.ga
'HND':[['Llantilandia',11]],                # laprensa.hn, elheraldo.hn
'CUB':[['SASA',0],['MCV Servicios',0]],     # SASA: directoriocubano.info; MCV: its own leaflet
'MNG':[['Doctor Auto',0]]}                  # cardoctor.mn, ikon.mn
def apply(I):
    for c,l in N.items():
        h=I['nw'].setdefault(c,[]); a={x[0].lower() for x in h}; h.extend(x for x in l if x[0].lower() not in a)
    for c,l in I['nw'].items():           # the same name written twice
        m={}
        for n,v in l:
            k=n.lower(); m[k]=[m[k][0],m[k][1]+v] if k in m else [n,v]
        I['nw'][c]=sorted(m.values(),key=lambda x:-x[1])
