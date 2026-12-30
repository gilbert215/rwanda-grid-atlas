import json,math,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W=os.path.join(ROOT,'src','')
ways={}
for l in open(W+'ways.txt'):
    i,v,c,p=l.strip().split('|'); ways[i]=(int(v),int(c),[tuple(int(a)/1e4 for a in q.split(',')) for q in p.split()])
def km(a,b): return math.hypot((a[0]-b[0])*110.57,(a[1]-b[1])*111.25)
def L(p): return sum(km(p[i-1],p[i]) for i in range(1,len(p)))
# buses: key:(name,kV,lat,lon,mva or None)
B={}
for r in """MR|Mururu II|110|-2.5135|28.8765
M1|Mururu I|110|-2.5114|28.8792
BG|Bugarama|110|-2.6059|29.0154
GS|Gishoma|110|-2.6681|28.9395
NT|Ntendezi|110|-2.4503|29.0379
KG|Kibogora|110|-2.3392|29.1340
KR|Karongi|110|-2.1646|29.3740
KB|Kibuye|110|-2.0771|29.3248
KBH|Kibuye 220|220|-2.0700|29.3202
KL|Kilinda|110|-2.1875|29.5639
RK|Rukarara|110|-2.4572|29.4960
KI|Kigoma|110|-2.2445|29.7948
NY|Nyabarongo|110|-1.9781|29.6397
MK|Mount Kigali|110|-1.9919|30.0388
NZ|Nzove|110|-1.9538|30.0046
JB|Jabana|110|-1.8905|30.0661
J2|Jabana II|110|-1.8829|30.0739
GK|Gikondo|110|-1.9652|30.0766
GH|Gahanga|110|-2.0160|30.1032
BU|Bugesera|110|-2.0802|30.2156
BUH|Bugesera 220|220|-2.0804|30.2162
BI|Bugesera Industrial Park|110|-2.2780|30.2212
BR|Birembo|110|-1.9073|30.1265
ND|Ndera|110|-1.9323|30.1494
GG|Gasogi|110|-1.9235|30.2026
MU|Musha|110|-1.9448|30.3577
KA|Kabarondo|110|-2.0086|30.5582
RW|Rwinkwavu|110|-1.9615|30.5977
GB|Gabiro|110|-1.5515|30.4001
RL|Rulindo|110|-1.7162|29.9256
GF|Gifurwe|110|-1.5381|29.7969
NK|Ntaruka|110|-1.4779|29.7510
MG|Mukungwa|110|-1.5370|29.6826
NH|Nyabihu|110|-1.6014|29.5104
SH|Shango|110|-1.8309|30.1292
SHH|Shango 220|220|-1.8300|30.1287
RB|Rubavu|220|-1.6669|29.3062
SP|Shema Power (Symbion)|220|-1.7589|29.2772
RS|Rwabusoro|220|-2.2907|29.9443
MA|Mamba|220|-2.4785|29.9618
RU|Rusumo|220|-2.3746|30.7827
MI|Uganda border (Mirama)|220|-1.0632|30.4014""".split('\n'):
    k,n,v,a,o=r.split('|');B[k]=dict(n=n,v=int(v),p=[float(a),float(o)])
# edges: from,to,ways, reg length (2021 table) or None
E="""MR|M1|304854319|0.37
M1|BG|697548406,697478652|
M1|NT|697548406,697548405|20.89
BG|NT|697548404|17.62
GS|BG|697478648|12.27
NT|KG|697605336|18.46
KG|KR|697605334,697548396|39.20
KR|KB|697164824,697164823|12.41
KR|KL|697202340|25.11
KL|RK|1454237728,697207076|31.29
KI|KL|698119813,1088533813,698119811|27.45
KI|MK|698119820|40.33
KL|NY|1423913988|27.85
MK|GH|698119817|9.64
MK|NZ|698119819|
JB|NZ|697142824|
MK|GK|1248000929|5.22
JB|GK|665668877|8.36
JB|J2|665668880|1.29
JB|BR|665668882|6.97
BR|SH|665668875|9.59
BR|ND|697829862,697829858|
MU|KA|697842007|23.35
KA|RW|697842005|7.25
MU|GB|1245696629|45.96
GB|RL|1245696630,1245802163|63.86
JB|RL|696954758|25.73
RL|GF|1247988711,1054154893,915013242|24.93
NK|GF|697005701|8.51
MG|GF|697005720|18.46
MG|NH|1245715203,1245549108|
GH|BU|1245647019|17.31
BU|BI|1245266881|23.10
SHH|MI|696954755|
SHH|RB|696954759,700720972|106.11
SHH|BUH|1063988885|
BUH|RS|1064001873|40.64
MA|RS|1064010754|21.54
BUH|RU|1245266880|""".split('\n')
ed=[]
def chain(frm,ids):
    cur=tuple(B[frm]['p']);out=[]
    for i in ids:
        p=list(ways[i][2])
        if km(p[-1],cur)<km(p[0],cur): p=p[::-1]
        if out and km(out[-1],p[0])>1.0: print('GAP',frm,ids,i,round(km(out[-1],p[0]),2))
        out+=p; cur=p[-1]
    return out
def add(a,b,p,v,c,reg=None):
    for x,q in((a,p[0]),(b,p[-1])):
        d=km(B[x]['p'],q)
        if d>1.6: print('FAR',a,b,x,round(d,2))
    ed.append(dict(a=a,b=b,v=v,c=c,km=round(L(p),1),g=p,reg=reg))
for l in E:
    a,b,w,r=l.split('|');w=w.split(',')
    p=chain(a,w)
    if a=='SHH' and b=='MI': # clip at the border
        k=[q for q in p if q[0]<=-1.0632]+[(-1.0632,30.4014)]; p=k
    add(a,b,p,ways[w[0]][0],min(ways[i][1] for i in w),float(r) if r else None)
# Birembo-Gasogi-Musha split at Gasogi/Ndera
p=ways['697842010'][2][::-1]; g=(-1.9235,30.2026)
add('ND','GG',ways['697829858'][2][::-1]+[g],110,1); add('GG','MU',[g,p[-1]],110,1,17.48)
# Kibuye-Rubavu cut in to Shema Power
q=ways['1064034312'][2]; i=[n for n,x in enumerate(q) if x==(-1.7662,29.3237)][0]
t=ways['1453183807'][2]
add('KBH','SP',q[:i+2]+t,220,1); add('SP','RB',t[::-1]+q[i+3:],220,1)
for a,b in(('KBH','KB'),('SHH','SH'),('BUH','BU')): ed.append(dict(a=a,b=b,v=0,c=1,km=0,g=[B[a]['p'],B[b]['p']],reg=None))
ext=[dict(n=n,v=ways[i][0],g=ways[i][2]) for i,n in(('304854321','Rusizi II, towards DR Congo and Burundi'),('665172318','Rusizi II to Burundi'),('697615684','Rubavu to Goma, DR Congo'),('1247752855','Kigoma to Gisagara'),('1247752856','Gisagara to Burundi border'),('1328420877','Rusumo to Muyinga, Burundi'))]
# plants from REG LCPDP Dec 2024 table 3: name|tech|inst|avail|year|bus|lat|lon|src
P=[]
for r in """Ntaruka|R|11.25|7.9|1959|NK|-1.4774|29.7504
Mukungwa I|R|12|8.4|1982|MG|-1.5368|29.6832
Nyabarongo I|R|28|19.2|2014|NY|-1.9784|29.6392
Gisenyi|H|1.7|1.1|1957|RB|-1.7270|29.2560
Gihira|H|1.8|1.3|1984|RB||
Murunda|H|0.1|0|2010|KB||
Rukarara I|H|9|3.6|2010|RK|-2.4411|29.4958
Rugezi|H|2.6|1.3|2011|NK|-1.4217|29.8282
Keya|H|2.2|1.1|2011|RB|-1.7047|29.3127
Nyamyotsi I|H|0.1|0|2011|NH||
Nyamyotsi II|H|0.1|0|2011|NH||
Agatobwe|H|0.39|0.1|2010|RK||
Mutobo|H|0.2|0.1|2009|MG|-1.5221|29.5822
Nkora|H|0.68|0.3|2011|KB|-1.8495|29.2992
Cyimbili|H|0.3|0.2|2011|KB|-1.8277|29.2984
Gaseke|H|0.5|0.5|2017|NH|-1.6255|29.6477
Mazimeru|H|0.5|0.2|2012|RK||
Janja|H|0.2|0.2|2012|GF||
Gashashi|H|0.28|0.1|2013|KB|-1.8068|29.2928
Nyabahanga I|H|0.2|0.1|2012|KR||
Nshili I|H|0.4|0|2012|RK|-2.7737|29.5171
Rwaza Muko|H|2.6|1.6|2018|MG|-1.5649|29.6473
Musarara|H|0.4|0.2|2013|GF||
Mukungwa II|H|3.6|2.6|2013|MG|-1.5818|29.6551
Rukarara II|H|2.2|1.2|2013|RK|-2.4594|29.4356
Nyirabuhombohombo|H|0.65|0.2|2013|KG|-2.2757|29.2430
Giciye I|H|4|1.6|2013|NH|-1.6875|29.5737
Giciye II|H|4|1.6|2016|NH|-1.6690|29.5906
Giciye III|H|9.8|3.9|2020|NH|-1.6728|29.6243
Rukarara V Mushishito|H|5|3.0|2019|RK|-2.4413|29.5124
Rubagabaga|H|0.45|0.3|2019|NH||
Nyirantaruko|H|1.84|1.2|2020|MG||
Kigasa|H|0.27|0.1|2020|GF||
Mukungu|H|0.02|0|2020|KR||
Kavumu-Mwange|H|0.33|0.2|2023|NH||
Ntaruka A|H|2.10|1.3|2023|NK||
Jabana 1|D|7.8|7.4|2004|JB|-1.8910|30.0660
Jabana 2|D|21|20.0|2009|J2|-1.8825|30.0742
Gishoma|P|15|12.8|2016|GS|-2.6671|28.9400
Hakan (Mamba)|P|70|26.6|2021|MA|-2.4767|29.9634
KivuWatt|M|26.19|23.8|2016|KB|-2.0679|29.3196
KP1|M|3.6|0|2009|RB||
Shema Power Lake Kivu|M|56|50.4|2023|SP|-1.7595|29.2759
Jali|S|0.25|0|2007|JB|-1.8843|30.0163
Rwamagana (GigaWatt)|S|8.5|1.5|2013|MU|-2.0261|30.3765
Nasho|S|3.3|0.5|2017|RW|-2.0978|30.7451
Mururu I share|I|4.1|3.9|1957|M1|-2.5114|28.8792
Mururu II share|X|12|11.4|1957|MR|-2.5135|28.8765
Gatuna|I|2|1.9|2016|RL||
Mirama (Uganda)|I|100|70|2023|MI|-1.0632|30.4014
Rusumo share|X|26.7|20|2023|RU|-2.3746|30.7827""".split('\n'):
    n,t,i,a,y,b,la,lo=r.split('|');P.append(dict(n=n,t=t,i=float(i),a=float(a),y=int(y),b=b,p=[float(la),float(lo)] if la else None))
from est import E as EST
for p in P:
    if p['n']=='Gisenyi': p['p']=[-1.7101,29.2653]
    e=EST().get(p['n'])
    if e: assert p['p'] is None; p['p']=[e[0],e[1]];p['b']=e[6];p['q']=e[3];p['u']=e[2];p['w']=e[4]
import csv
with open(os.path.join(ROOT,'rwanda_small_sources_coordinates.csv'),'w',newline='',encoding='utf-8') as fh:
    c=csv.writer(fh);c.writerow('name,technology,installed_mw,latitude,longitude,confidence,uncertainty_km,basis,source'.split(','))
    T=dict(H='hydro',M='methane',I='import')
    for p in P:
        if p.get('q') or p['p'] is None:
            e=EST().get(p['n']);c.writerow([p['n'],T[p['t']],p['i'],*(p['p'] or ['','']),p.get('q','not found'),p.get('u',''),e[4] if e else 'No district found; Kavumu is the name of one sector and many cells',e[5] if e else ''])
print('plants',len(P),'inst',round(sum(p['i'] for p in P),2),'avail',round(sum(p['a'] for p in P),2),'unlocated',sum(p['p'] is None for p in P))
D={}
tot="Bugesera 81.9 Burera 90.8 Gakenke 97.2 Gasabo 89.1 Gatsibo 71.1 Gicumbi 81.4 Gisagara 63.4 Huye 75.1 Kamonyi 81.0 Karongi 89.7 Kayonza 79.0 Kicukiro 92.1 Kirehe 77.8 Muhanga 98.0 Musanze 79.5 Ngoma 79.6 Ngororero 95.3 Nyabihu 79.6 Nyagatare 76.1 Nyamagabe 79.8 Nyamasheke 97.4 Nyanza 86.7 Nyarugenge 91.3 Nyaruguru 88.8 Rubavu 82.6 Ruhango 85.6 Rulindo 85.7 Rusizi 90.4 Rutsiro 97.4 Rwamagana 86.7".split()
off="Bugesera 27.2 Burera 20.1 Gakenke 47.6 Gasabo 1.8 Gatsibo 33.9 Gicumbi 29.5 Gisagara 19.2 Huye 25.3 Kamonyi 32.7 Karongi 38.6 Kayonza 32.9 Kicukiro 1.2 Kirehe 31.1 Muhanga 35.5 Musanze 11.0 Ngoma 34.1 Ngororero 41.5 Nyabihu 21.6 Nyagatare 30.3 Nyamagabe 41.1 Nyamasheke 21.3 Nyanza 33.8 Nyarugenge 0.7 Nyaruguru 39.0 Rubavu 6.7 Ruhango 27.4 Rulindo 38.0 Rusizi 17.3 Rutsiro 33.8 Rwamagana 26.5".split()
pop="Gasabo 879505 Kicukiro 491731 Nyarugenge 374319 Nyanza 365718 Gisagara 397051 Nyaruguru 318126 Huye 381900 Nyamagabe 371501 Ruhango 359121 Muhanga 358433 Kamonyi 450849 Karongi 373869 Rutsiro 369180 Rubavu 546683 Nyabihu 319047 Ngororero 367955 Rusizi 485529 Nyamasheke 434221 Rulindo 360144 Gakenke 365292 Musanze 476522 Burera 387729 Gicumbi 448824 Rwamagana 484953 Nyagatare 653861 Gatsibo 551164 Kayonza 457156 Kirehe 460860 Ngoma 404048 Bugesera 551103".split()
bus="Nyarugenge:NZ,MK,GK Gasabo:JB,BR,ND,GG Kicukiro:GK,GH,ND Rwamagana:MU Kayonza:KA,RW Ngoma:KA Kirehe:RW Nyagatare:GB Gatsibo:GB Bugesera:BU,BI Kamonyi:MK Muhanga:KI Ruhango:KI Nyanza:KI Huye:KI Gisagara:MA Nyaruguru:RK Nyamagabe:RK Karongi:KR Rutsiro:KB Rubavu:RB Nyabihu:NH Ngororero:NH Rusizi:M1 Nyamasheke:NT,KG Rulindo:RL Gakenke:GF Musanze:MG Burera:NK Gicumbi:RL".split()
f=lambda s:{s[i]:float(s[i+1]) for i in range(0,len(s),2)}
T,O,Q=f(tot),f(off),f(pop);S={x.split(':')[0]:x.split(':')[1].split(',') for x in bus}
assert len(T)==len(O)==len(Q)==len(S)==30
print('pop',sum(Q.values()))
from shapely.geometry import shape
import shapely
gj=json.load(open(os.path.join(ROOT,'data','adm2.json'),encoding='utf-8'))
geoms={x['properties']['shapeName']:shape(x['geometry']) for x in gj['features']}
cov=shapely.coverage_simplify(list(geoms.values()),0.006) if hasattr(shapely,'coverage_simplify') else [g.simplify(.003) for g in geoms.values()]
ds=[]
for n,g in zip(geoms,cov):
    ps=g.geoms if g.geom_type=='MultiPolygon' else [g]
    rings=[[[round(y,3),round(x,3)] for x,y in p.exterior.coords] for p in ps if p.area>1e-5]
    c=geoms[n].representative_point()
    ds.append(dict(n=n,t=T[n],o=O[n],pop=int(Q[n]),b=S[n],r=rings,c=[round(c.y,3),round(c.x,3)]))
w=sum(Q.values());print('nat access pop-weighted',round(sum(T[n]*Q[n] for n in Q)/w,1),'offgrid',round(sum(O[n]*Q[n] for n in Q)/w,1))
for e in ed:
    e['g']=[[round(a,4),round(b,4)] for a,b in e['g']]
    if e['reg'] and abs(e['km']-e['reg'])/max(e['reg'],2)>.06: print('LEN',e['a'],e['b'],e['km'],e['reg'])
print('edges',len(ed),'modelled km',round(sum(e['km'] for e in ed)))
json.dump(dict(B=B,E=ed,X=ext,P=P,D=ds),open(W+'data.json','w'),separators=(',',':'));print(os.path.getsize(W+'data.json'))
