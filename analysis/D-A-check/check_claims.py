"""usage: python3 -I check_claims.py DATA_ROOT : join counts quoted in the finding with no script behind them"""
import csv,re,sys,collections as C,statistics as st
P=sys.argv[1]; rd=lambda n:list(csv.DictReader(open(f'{P}/{n}.csv')))
z=lambda f:f.lstrip('0')
a={r['feeder']:r for r in rd('A/feeder_substation_crosswalk')}
cr={z(r['feeder_id']):r for r in rd('C/map-derived/dc_feeders_2026')}
def no(s):
    m=re.search(r'Su[bt]\.?\s*(\d+)',s); return m.group(1) if m else s
k=[f for f in a if f in cr];ag=[];net=[];mis=[]
for f in k:
    n=no(cr[f]['substation']); (ag if n==a[f]['substation_no'] else net if 'Network' in n else mis).append(f)
print('A-C common',len(k),'agree',len(ag),'map gives only a 4kV network name',len(net),'conflict',mis,'13kV common',sum(len(f)>=5 for f in k),'13kV agree',sum(len(f)>=5 for f in ag))
dl=rd('D/dlc_devices_by_feeder_quarterly');print(dl[0].keys())
fk=[c for c in dl[0] if 'feeder' in c][0]
q=C.defaultdict(C.Counter)
for r in dl: q[z(r[fk])][r.get('substation_number') or r.get('substation')or r.get('substation_name')]+=1
print('DLC feeders',len(q),'common',len(set(q)&set(a)),'multi',[(f,dict(v)) for f,v in q.items() if len(v)>1][:30]); 
m={r['feeder_no_zeros']:r for r in rd('D/feeder_master')}
print(C.Counter(r['substation_source'] for r in m.values()),C.Counter(r['number_check_vs_lane_a'] for r in m.values()))
for f in ('128','14896','14900','365','133','152','414','416'): print(f,'A',a[f]['substation_no'],a[f]['other_substations_seen'],'| D',m[f]['substation_name'],m[f]['substation_number'],m[f]['substation_source'],m[f]['number_check_vs_lane_a'],'| map',cr.get(f,{}).get('substation'),dict(q.get(f,{})))
# customers
L=rd('A/feeder_long'); cu=C.defaultdict(dict)
for r in L:
    if r['measure']=='customers_served': cu[r['feeder']].setdefault(int(r['year']),[]).append((float(r['value']),r['source_id']))
print('feeders with customers',len(cu),'3+ years',sum(len(v)>=3 for v in cu.values()))
print('same feeder-year two values >10% apart',[(f,y,v) for f,d in cu.items() for y,v in d.items() if max(x[0] for x in v)>1.1*min(x[0] for x in v)and min(x[0] for x in v)>20])
xb=C.defaultdict(dict)
for r in rd('A/feeder_cross_border_customers'): xb[r['feeder']][int(r['year_end'])]=int(r['md_customers'])+int(r['dc_customers'])
ch=[xb[f][y]/xb[f][y-1]-1 for f in xb for y in xb[f] if xb[f].get(y-1)]
print('changes',len(ch),'median abs',round(100*st.median(map(abs,ch)),2),'>10%',sum(abs(x)>.1 for x in ch))
inf={z(r['feeder']):r for r in rd('D/feeder_customers_inferred')};print(list(inf.values())[0].keys())
o=[]
for f,d in cu.items():
    for y,v in d.items():
        for val,s in v:
            x=inf.get(f,{}).get(f'c{y}')
            if x and val>0: o.append((float(x)/val,f,y,val,x))
print('printed v inferred',len(o),'5%',sum(abs(i[0]-1)<=.05 for i in o),'10%',sum(abs(i[0]-1)<=.1 for i in o),'extreme',sorted(o)[:3],sorted(o)[-3:])
# ward: device wards v vegetation, v lane D, v map
W={r['feeder']:C.Counter({p.split(':')[0]:int(p.split(':')[1]) for p in r['device_events_by_2022_ward'].split('; ')}) for r in rd('A/feeder_location_from_outage_devices_2014_2015')}
v=C.defaultdict(set)
for r in rd('A/feeder_ward_from_vegetation_schedules'): v[r['feeder'],r['year']].add(r['ward'])
t=[(f,y) for f,y in v if f in W]; print('veg feeder-years',len(t),'agree',sum(W[f].most_common(1)[0][0] in v[f,y] for f,y in t))
ws=rd('C/map-derived/dc_feeder_ward_shares');print(ws[0])
