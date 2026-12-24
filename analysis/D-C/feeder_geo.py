"""Join test: nearest Pepco feeder (public load-capacity map lines) to DC benchmarked buildings, and feeder length by ward.
Usage: python3 -I feeder_geo.py GEODIR OUTDIR   (lines stay in GEODIR; only aggregates are written)"""
import json,sys,csv,collections as C,math
import numpy as np, shapely
from shapely.geometry import shape
G,O=sys.argv[1:3]
K=111320;c=math.cos(math.radians(38.9));pj=lambda g:shapely.transform(shapely.force_2d(g),lambda a:a*[K*c,K])
A={};parts=[];own=[]
for n in(0,):  # layer 0 already contains the mainline lines of layer 1
    for f in json.load(open(f'{G}/load_{n}.geojson'))['features']:
        p=f['properties']
        if p['State']!='DC' or not f['geometry']: continue
        A[p['FEEDERID']]=p
        for g in shapely.get_parts(pj(shape(f['geometry']))): parts.append(g);own.append(p['FEEDERID'])
print('feeders with lines',len(A),'line parts',len(parts),flush=True)
W=[(str(f['properties']['WARD']),pj(shape(f['geometry']))) for f in json.load(open(G+'/wards.geojson'))['features']]
W.sort();[shapely.prepare(p) for _,p in W]
xy,ix=shapely.get_coordinates(parts,return_index=True);same=ix[1:]==ix[:-1]
a,b=xy[:-1][same],xy[1:][same];k=ix[:-1][same];d=np.hypot(*(a-b).T);m=(a+b)/2
names=sorted(A);pos={x:i for i,x in enumerate(names)};fi=np.array([pos[x] for x in own])[k]
tot=np.bincount(fi,d,len(names));sh=[]
for _,p in W: sh.append(np.bincount(fi,d*shapely.contains_xy(p,m[:,0],m[:,1]),len(names))/tot)
with open(O+'/dc_feeder_ward_shares.csv','w',newline='') as g:
    w=csv.writer(g);w.writerow(['feeder_id','substation','line_miles']+['share_ward_'+x for x,_ in W]+['main_ward','main_ward_share','share_outside_dc','source_id'])
    for i,x in enumerate(names):
        s=[float(q[i]) for q in sh];j=max(range(8),key=lambda t:s[t])
        w.writerow([x,A[x]['Substation'],round(tot[i]/1609.34,3)]+[round(q,3) for q in s]+[W[j][0],round(s[j],3),round(1-sum(s),3),'C1;C22'])
S=np.array(sh);print('miles',round(tot.sum()/1609.34,1),'single-ward (>=95%)',int((S.max(0)>=.95).sum()),flush=True)
seg=shapely.linestrings(np.stack([a,b],1));T=shapely.STRtree(seg)
B=[b for b in json.load(open(G+'/bench.json')) if b['LATITUDE'] and b['LONGITUDE']]
P=shapely.points([[b['LONGITUDE']*K*c,b['LATITUDE']*K] for b in B])
q,t=T.query(P,predicate='dwithin',distance=150);x=shapely.distance(P[q],seg[t]);near=[{} for _ in B]
for i,f,dd in zip(q,fi[t],x):
    if dd<near[i].get(f,1e9): near[i][f]=dd
n=len(B);ok=[i for i in range(n) if near[i]];print('buildings',n,'with a feeder within 150 m',len(ok))
lo=[min(near[i].values()) if near[i] else 1e9 for i in range(n)]
for r in(15,30,60): print('nearest within',r,'m',round(sum(v<=r for v in lo)/n,3))
sub=lambda f:A[names[f]]['Substation'];net=lambda f:A[names[f]]['Transformer']=='Network'
cand={i:[f for f,v in near[i].items() if v<=lo[i]+15] for i in ok}
F=lambda g:round(sum(g(i) for i in ok)/len(ok),3)
print('one candidate feeder (15 m margin)',F(lambda i:len(cand[i])==1));print('candidates share one substation',F(lambda i:len({sub(f) for f in cand[i]})==1));print('nearest is network',F(lambda i:net(min(near[i],key=near[i].get))))
rad=[i for i in ok if not net(min(near[i],key=near[i].get))];nt=[i for i in ok if i not in set(rad)]
for nm,z in(('radial',rad),('network',nt)): print(nm,len(z),'one feeder',round(sum(len(cand[i])==1 for i in z)/len(z),3),'one substation',round(sum(len({sub(f) for f in cand[i]})==1 for i in z)/len(z),3))
g=C.defaultdict(lambda:[0,0,0.0,0.0])
for i in ok:
    r=g[sub(min(near[i],key=near[i].get))];r[0]+=1;r[1]+=len({sub(f) for f in cand[i]})==1;r[2]+=float(B[i]['ELECTRICITYUSE_GRID_KWH'] or 0);r[3]+=float(B[i]['REPORTEDBUILDINGGROSSFLOORAREA'] or 0)
with open(O+'/dc_benchmarked_load_by_substation.csv','w',newline='') as h:
    w=csv.writer(h);w.writerow('substation benchmarked_buildings buildings_with_one_candidate_substation reported_grid_kwh_2024 reported_floor_area_ft2 source_id'.split())
    for s,r in sorted(g.items()): w.writerow([s,r[0],r[1],round(r[2]),round(r[3]),'C1;C22'])
print('GWh',round(sum(r[2] for r in g.values())/1e6,1))
