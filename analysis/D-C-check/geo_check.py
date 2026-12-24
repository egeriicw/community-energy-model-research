"""Independent geometry check (State Plane-like local projection, clipping by polygon intersection). Usage: geo_check.py GEODIR REPO"""
import json,sys,csv,math,random,collections as C
import numpy as np, shapely
from shapely.geometry import shape
G,R=sys.argv[1:3];D=R+'/data/pepco-public/C/map-derived/'
lat0=38.9;mx=111412.84*math.cos(math.radians(lat0))-93.5*math.cos(3*math.radians(lat0));my=111132.95-559.82*math.cos(2*math.radians(lat0))
pj=lambda g:shapely.transform(shapely.force_2d(g),lambda a:np.c_[a[:,0]*mx,a[:,1]*my])
W={str(f['properties']['WARD']):pj(shape(f['geometry'])) for f in json.load(open(G+'/wards.geojson'))['features']}
F={}
for f in json.load(open(G+'/load_0.geojson'))['features']:
    p=f['properties']
    if p['State']=='DC' and f['geometry']: F[p['FEEDERID']]=(p,pj(shape(f['geometry'])))
T={r['feeder_id']:r for r in csv.DictReader(open(D+'dc_feeder_ward_shares.csv'))}
random.seed(3);s=random.sample(sorted(F),60);err=[];lerr=[]
for k in s:
    g=F[k][1];L=g.length
    lerr.append(abs(L/1609.34-float(T[k]['line_miles']))/max(L/1609.34,.01))
    for w,p in W.items(): err.append(abs(g.intersection(p).length/L-float(T[k]['share_ward_'+w])))
print('ward shares: 60 feeders x 8, max abs diff',round(max(err),4),'over .01:',sum(e>.01 for e in err),'length max rel err',round(max(lerr),4))
B=[b for b in json.load(open(G+'/bench.json')) if b['LATITUDE'] and b['LONGITUDE']];print('buildings',len(B),B[0])
ids=sorted(F);geo=[F[k][1] for k in ids]
parts=[];own=[]
for i,g in enumerate(geo):
    c,ix=shapely.get_coordinates(shapely.get_parts(g),return_index=True);m=ix[1:]==ix[:-1]
    parts.append(np.stack([c[:-1][m],c[1:][m]],1));own+= [i]*int(m.sum())
seg=shapely.linestrings(np.concatenate(parts));own=np.array(own);tr=shapely.STRtree(seg)
pt=shapely.points([[b['LONGITUDE']*mx,b['LATITUDE']*my] for b in B]);ix,d=tr.query_nearest(pt,return_distance=True,all_matches=False)
near={int(i):(ids[own[j]],float(x)) for (i,j),x in zip(ix.T,d)}
g=C.defaultdict(lambda:[0,0.,0.]);kwh=lambda b:float(b['ELECTRICITYUSE_GRID_KWH'] or 0)
for i,(k,x) in near.items():
    if x<=150: v=g[F[k][0]['Substation']];v[0]+=1;v[1]+=kwh(B[i])
P={r['substation']:r for r in csv.DictReader(open(D+'dc_benchmarked_load_by_substation.csv'))};Sb={r['substation']:r for r in csv.DictReader(open(D+'dc_substations_2026.csv'))}
print('sum GWh',sum(kwh(b) for b in B)/1e6,'sum bldgs',sum(v[0] for v in g.values()),'blank kWh',sum(not b['ELECTRICITYUSE_GRID_KWH'] for b in B))
print('top10 kWh',[(b.get('PROPERTYNAME'),kwh(b)/1e6,float(b['REPORTEDBUILDINGGROSSFLOORAREA'] or 0)) for b in sorted(B,key=kwh,reverse=True)[:8]])
tot=0
for s in sorted(P):
    a=P[s];pk=float(Sb[s]['implied_substation_peak_mw']);e=float(a['reported_grid_kwh_2024'])/1e3
    print(s,a['benchmarked_buildings'],g[s][0],'GWh',round(e/1e3,1),round(g[s][1]/1e6,1),'single-sub %',round(100*int(a['buildings_with_one_candidate_substation'])/max(1,int(a['benchmarked_buildings']))),'implied LF if whole sub load',round(e/8760/pk,2))
