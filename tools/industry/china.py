"""Corrections for the companies of China that came from the open list: new name, kind, vehicles, link, what they make. None = not shown (closed, repeated, or its page now belongs to somebody else)."""
V,B,P,W,I,O,D=range(7)
DROP=['Aiways','Banggood','BYD Auto','Dongfeng Motor Group Company Limited','FAW Car Company','Hanteng Autos','Heibao','Hunkt','IT BOX','Ji Yue','Jidu Auto','Qoros','Rayttle','Renault China','Sincerity Holding Group','Sinogold','Skyworth Auto','Sol','Tengzhong','Xiaomi','Xinkai','Changhe']
FIX={
'ANKUSI Forged Wheels':(None,P,'car',None,'wheels'),'BAIC BluePark':(None,V,'car'),'BAIC Group':(None,V,'car,truck,off'),'BAIC Motor':(None,V,'car'),'CF Moto':('CFMoto',V,'moto,quad'),
'Bosuer':(None,V,'moto','https://www.bsemotor.com/'),'Changan Automobile':(None,V,'car,van'),'Changan Ford Automobile':('Changan Ford',V,'car'),'Chengli Automobile Group':(None,B,'truck,trailer'),'Chengxin Lithium Group':(None,P,'',None,'lithium for batteries'),
'Chery Fulwin':(None,V,'car'),'Chery Holding':(None,O,'car'),'China National Heavy Duty Truck Group':('Sinotruk',V,'truck'),'China South Industries Group':(None,O,'car,moto'),'Chun Nan Jun':('Nanjun Auto',V,'truck'),
'Dongfeng Automobile Company Limited':(None,V,'van,truck'),'Eπ Automobiles Technology Co':('Dongfeng Aeolus (eπ)',V,'car'),'ESML Suzhou Technology Co':('ESML Suzhou',O,'car',None,'cleaning and assembly machines for parts makers'),'EZ Auto':(None,D,'car',None,'car export,spare parts'),
'FAW Bus and Coach':(None,V,'bus',''),'Foton Motor':(None,V,'truck,van,bus'),'GAC Group':(None,V,'car'),'Gotion':(None,P,'car,truck',None,'batteries'),'Great Wall Motor':(None,V,'car,van'),
'Guangzhou Automobile Industry Group':(None,O,'car'),'Guangzhou Shunxing Hengchang Trading Co':('Vinbox Auto',D,'car',None,'spare parts'),'Hangzhou Fuxin Auto Parts Co':('Fuxin Brake',P,'car',None,'brakes'),'Hebei Huami New Material Technology Co':('Huami New Material',P,'',None,'rubber'),
'Henan Hamster U-CAR Automobile Trading Co':('Hamster U-Car',D,'car',None,'car export'),'HiPhi':(None,V,'car'),'JAC Group':(None,V,'car,van,truck'),'Jaecoo':('Omoda & Jaecoo',V,'car'),'Jiangling Motors':('Jiangling Motors (JMC)',V,'van,truck'),'Jiangling Motors Corporation Group':(None,V,'van,truck'),
'Jiangsu Yueda Kia Motors':('Yueda Kia',V,'car'),'Johnson Electric':(None,P,'car',None,'electric motors'),'Joyson Electronics':(None,P,'car',None,'safety systems,electronics'),'Kandi Technologies':(None,V,'car,quad'),'Karry':('Chery Commercial Vehicle (Karry)',V,'van,truck,bus'),
'Lingyun Industrial Corporation':(None,P,'car',None,'body parts'),'Linhai':(None,V,'moto,quad','http://www.linhai.cn'),'LiuGong':(None,V,'off','https://www.liugong.com'),'Lynk':('Lynk & Co',V,'car'),'Maxus':(None,V,'car,van,truck','https://www.saicmaxus.com'),
'Nanjing Golden Dragon Bus':('Skyworth Commercial Vehicle',V,'bus,van','https://www.skyworthcv.com'),'Nanjing Vehicle':('Naveco (Iveco)',V,'van,truck'),'Nio Inc':('Nio',V,'car'),'Ouling Auto':('Ouling (T-King)',V,'truck',''),'Qianjiang Motorcycle':('Qianjiang (QJMotor)',V,'moto,moped'),
'SAIC-GM-Wuling':(None,V,'car,van'),'Seres Auto (Hubei)':('DFSK (Dongfeng Sokon)',V,'car,van'),'SG Automotive':(None,V,'car,bus',''),'Shineray Group':(None,V,'car,moto'),'SWM Motors':(None,V,'car'),'Toseven Motors':(None,P,'bike',None,'electric motors'),
'Volkswagen (Anhui) Automotive Co':('Volkswagen Anhui',V,'car'),'Volkswagen (China) Investment Co':('Volkswagen Group China',I,'car'),'Wanxiang':(None,P,'car,truck'),'Weichai (Chongqing) Automotive':('Weichai Group',P,'truck,off,agri',None,'engines'),'Weichai Lovol':(None,V,'agri'),'Weichai Power':(None,P,'truck,bus,off',None,'engines'),
'Wuling Motors':(None,V,'car,van'),'Xiangyang Tenglong Automobile Co':('Tenglong Bus',V,'bus'),'Xiaomi Auto':(None,V,'car'),'XPeng':(None,V,'car','https://www.xiaopeng.com'),'Yangzhou Asiastar Bus Co':('Asiastar Bus',V,'bus','https://www.yaxingbus.com'),'YTO Group':(None,V,'agri,off','https://www.ytogroup.com'),
'Zeekr':(None,V,'car','https://www.zeekrlife.com/global/'),'Zhejiang Miao Sheng Automobile Co':('Miao Sheng',B,'truck',None,'refrigerated trucks and motorhomes'),'Zhengzhou Nissan Automobile Company':('Zhengzhou Nissan',V,'car,van'),'Zhongneng Vehicle Group':('Znen (Zhongneng)',V,'moto,moped')}
def apply(R):
    left=set(FIX)|set(DROP)
    for k,r in list(R.items()):
        if r['cc']!='CHN' : continue
        n=next((a for a in left if a.lower()==r['n'].lower()),None)
        if not n: continue
        left.discard(n)
        if n in DROP: del R[k]; continue
        nn,kd,c,u,h=(FIX[n]+(None,None))[:5]; r['n']=nn or r['n']; r['k']=kd; r['c']=set(filter(None,c.split(',')))
        if u is not None: r['w']=u
        if h: r['m']=h.split(',')
        r['nu']='' if u is not None else r['nu']
    print('China, corrections without company',left)
