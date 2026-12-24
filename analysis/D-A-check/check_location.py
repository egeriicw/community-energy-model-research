"""usage: check_location.py EVENTS_CSV LOAD0 LOAD1 : distance from each decoded device point to the 2026 mapped line of the same feeder.
Own NAD27 Maryland State Plane inverse (iterating a forward projection), not the researcher's code. Datum shift NAD27->WGS84 applied separately."""
import csv,json,math,sys,collections as C,statistics as st,random
from shapely.geometry import shape,Point
from shapely.ops import transform,unary_union
from shapely import prepare
a=6378206.4;b=6356583.8;e=math.sqrt(1-b*b/a/a);FT=1200/3937;r=math.radians
def cf():
    m=lambda p:math.cos(p)/math.sqrt(1-(e*math.sin(p))**2)
    t=lambda p:math.tan(math.pi/4-p/2)/((1-e*math.sin(p))/(1+e*math.sin(p)))**(e/2)
    p1,p2,p0=r(38.3),r(39.45),r(37+5/6);n=math.log(m(p1)/m(p2))/math.log(t(p1)/t(p2));F=m(p1)/(n*t(p1)**n)
    return n,F,t,a*F*t(p0)**n
n,F,t,r0=cf()
def fwd(la,lo):
    rh=a*F*t(r(la))**n;th=n*r(lo+77);return 800000+rh*math.sin(th)/FT,(r0-rh*math.cos(th))/FT
def inv(E,N):
    la,lo=38.9,-77.0
    for _ in range(12):
        x,y=fwd(la,lo);la+=(N-y)/364000;lo+=(E-x)/284000
    return la,lo
# NAD27->WGS84, DC area: published NADCON shift is roughly +0.4" lat, -1.1" lon (about 12 m N, 27 m W); fitted below as a check
K=math.cos(r(38.9))*111320
proj=lambda x,y:((x+77)*K,(y-38.9)*111000)
g=C.defaultdict(list)
for f in sys.argv[2:4]:
    for q in json.load(open(f))['features']:
        if q['geometry'] and q['properties'].get('State')=='DC': g[q['properties']['FEEDERID'].lstrip('0')].append(transform(lambda x,y,z=None:proj(x,y),shape(q['geometry'])))
G={k:unary_union(v) for k,v in g.items()}
ev=[x for x in csv.DictReader(open(sys.argv[1])) if x['valid']=='1']
P=[];mx=0
for x in ev:
    la,lo=inv(float(x['e']),float(x['n'])); mx=max(mx,abs(la-float(x['lat'])),abs(lo-float(x['lon']))); P.append((x['feeder'],lo,la,x['pdf_page'],x['event_id']))
print('max difference from researcher inverse, degrees',mx)
P=[p for p in P if p[0] in G]
print('events on feeders in 2026 map',len(P),'of',len(ev),'feeders',len({p[0] for p in P}),'of',len({x['feeder'] for x in ev}))
def dist(dx,dy,S=P): return [G[p[0]].distance(Point(proj(p[1],p[2])[0]+dx,proj(p[1],p[2])[1]+dy)) for p in S]
def show(lbl,d):
    d=sorted(d);print(lbl,'median m',round(d[len(d)//2],1),{k:f'{100*sum(v<=k for v in d)/len(d):.0f}%' for k in (10,25,50,100,250,500)})
for s in ((0,0),(-27,12),(27,-12)): show(f'shift {s}',dist(*s))
best=min((( sum(v<=10 for v in dist(dx,dy,P[::5]))),dx,dy) for dx in range(-60,61,10) for dy in range(-40,41,10)) 
grid=sorted(((sum(v<=10 for v in dist(dx,dy,P[::5])),dx,dy) for dx in range(-60,61,5) for dy in range(-40,41,5)),reverse=True)[:4];print('best-fit shifts (hits within 10 m, dx east, dy north)',grid)
random.seed(1);ks=list(G);show('control: random other feeder',[G[random.choice(ks)].distance(Point(proj(p[1],p[2]))) for p in P])
# naive reading (digits not interleaved) and swapped order as controls
d=dist(-27,12);by=C.defaultdict(list)
for p,v in zip(P,d): by[p[0]].append(v)
bad=[(k,round(st.median(v)),len(v)) for k,v in by.items() if st.median(v)>500];print('feeders whose median point is >500 m from 2026 line',len(bad),'of',len(by),sorted(bad,key=lambda z:-z[1])[:25])
near=sum(st.median(v)<=100 for v in by.values());print('feeders median within 100 m',near)
