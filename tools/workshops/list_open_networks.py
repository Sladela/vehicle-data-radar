import urllib.request,zipfile,io,re,json
U='https://alltheplaces-data.openaddresses.io/runs/2026-12-12-13-32-53/output.zip'; N=3591513151
class H(io.RawIOBase):
    p=0
    def seekable(s): return True
    def readable(s): return True
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else N+o; return s.p
    def tell(s): return s.p
    def read(s,n=-1):
        n=N-s.p if n<0 else min(n,N-s.p)
        if n<=0: return b''
        d=urllib.request.urlopen(urllib.request.Request(U,headers={'Range':f'bytes={s.p}-{s.p+n-1}','User-Agent':'VehicleDataRadar/1.0'}),timeout=60).read(); s.p+=len(d); return d
z=zipfile.ZipFile(H()); L=[(i.filename.split('/')[-1][:-8],i.file_size) for i in z.infolist() if i.filename.endswith('.geojson')]; json.dump(L,open('names.json','w')); print(len(L))
P=re.compile(r'truck|scania|^daf|^man_|iveco|volvo|renault|mercedes|thermo_?king|carrier|cargobull|krone|bpw|knorr|wabco|euromaster|bosch|tyre|reifen|vergolst|isuzu|fuso|hino|ford|setra|neoplan|deere|claas|fendt|new_holland|case_ih|cnh|massey|agco|kubota|caterpillar|^jcb|komatsu|liebherr|bobcat|linde|jungheinrich|toyota_mat|repar|motrio|midas|norauto|feu_vert|speedy|first_stop|point_?s|autofit|garage|taller|deutz|valtra|manitou|yamaha|honda|ktm|bmw_m|piaggio|ducati|dekra|tuv|tuev|_itv|apk|mot_|kwik|goodyear|michelin|bridgestone|continental|pirelli|autodistr|^ad_|carglass|glass',re.I)
print([n for n,s in L if P.search(n) and s>600])
