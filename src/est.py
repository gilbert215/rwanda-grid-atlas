# name: (lat,lon,radius_km,confidence,basis,source,bus)
import json,math,os
from shapely.geometry import shape,Point
from shapely.ops import unary_union
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L=lambda a:[(f['properties']['shapeName'],shape(f['geometry'])) for f in json.load(open(os.path.join(ROOT,'data',a+'.json'),encoding='utf-8'))['features']]
D=dict(L('adm2'));S=L('adm3')
def dist(n,dx=0,dy=0):
    u=unary_union([s for m,s in S if D[n].contains(s.representative_point())]);c=u.centroid
    if not u.contains(c): c=u.representative_point()
    return round(c.y+dy,4),round(c.x+dx,4),round(math.sqrt(u.area*110.57*111.2/math.pi))
WB='World Bank report on Rwanda NDC priorities, table 3.4'
RG='Published coordinates (NHPP I impact assessment paper), checked against district'
def E():
    o={}
    o['Murunda']=(-1.9111,29.3726,1,'published','Published point, falls in Murunda sector, Rutsiro',RG,'KB')
    o['Nyabahanga I']=(-2.0779,29.4163,1,'published','Published point, falls in Rubengera sector, Karongi',RG,'KR')
    o['Mukungu']=(-2.2322,29.4098,1,'published','Published GPS point in Karongi','Research paper, PMC7002852','KR')
    o['Gatuna']=(-1.4333,30.0152,1,'published','Border crossing point, Gicumbi','Wikipedia, Gatuna','RL')
    o['Gihira']=(-1.6907,29.2775,2,'estimated','Unnamed hydro plant in Rubavu on OpenStreetMap, matched by elimination','OpenStreetMap; '+WB,'RB')
    o['KP1']=(-2.0558,29.3383,3,'estimated','Kibuye, Karongi. One World Bank table says Rubavu instead','Wikipedia; REG project page','KB')
    o['Musarara']=(-1.6255,29.6530,5,'estimated','On the Gaseke River, so placed beside the Gaseke plant','Amahoro Energy; OpenStreetMap','MG')
    o['Janja']=(-1.6673,29.7116,4,'estimated','Centre of Janja sector, Gakenke, from its name. World Bank table says neighbouring Nyabihu',WB,'MG')
    o['Rubagabaga']=(-1.6900,29.6053,4,'estimated','Centre of Shyira sector, Nyabihu','Wikipedia, Nyabihu District; East African Power','NH')
    o['Ntaruka A']=(-1.4739,29.7424,5,'estimated','Centre of Ntaruka cell, Burera, from its name only','Administrative boundaries','NK')
    for n,d,dx,dy,s,b in(('Nyamyotsi I','Nyabihu',-.02,0,WB,'NH'),('Nyamyotsi II','Nyabihu',.02,0,WB,'NH'),('Agatobwe','Nyaruguru',.0,-.04,WB,'RK'),('Mazimeru','Nyaruguru',.0,.03,WB,'RK'),('Nyirantaruko','Nyamasheke',0,0,'F.EE, turbine supplier','KG'),('Kigasa','Musanze',0,0,'PAM, pipe supplier','MG')):
        la,lo,r=dist(d,dx,dy);o[n]=(la,lo,r,'district','District centre, '+d,s,b)
    return o
if __name__=='__main__':
    for k,v in E().items(): print(k,v[:4],next((n for n,s in D.items() if s.contains(Point(v[1],v[0]))),None))
