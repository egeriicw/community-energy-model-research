"""Rebuild/compare map-derived tables against raw layers. Usage: check_tables.py HUBDIR REPO"""
import csv,sys,random,collections as C
H,R=sys.argv[1:3];random.seed(7)
rd=lambda p:list(csv.DictReader(open(p,encoding='utf-8-sig')))
T=rd(R+'/data/pepco-public/C/map-derived/dc_feeders_2026.csv');L={r['FEEDERID']:r for r in rd(H+'/load_0.csv')};HT={r['FEEDERID']:r for r in rd(H+'/heat_2025.csv') if r['COMPANY']=='PEPCO'};HC={r['FeederID']:r for r in rd(H+'/hc_oct26_0.csv') if r['State']=='DC'}
bad=0;n=0
for r in T:
    s=L[r['feeder_id']]
    for a,b in(('feeder_normal_rating_mva','Feeder_NormRating_MVA'),('feeder_available_capacity_mw','Feeder_Capacity_MW'),('substation_normal_rating_mva','Substation_NormRating_MVA'),('substation_available_capacity_mw','Substation_Capacity_MW'),('substation','Substation'),('voltage_kv','Voltage_kV')):
        n+=1;bad+=r[a]!=s[b]
    for a,b,q in(('active_gen_kw_heatmap','Total_Active_Gen_kW',HT),('solar_hosting_capacity_kw','Allowable_PV_kW',HC)):
        n+=1;bad+=(r[a] or '')!=(q[r['feeder_id']][b] if r['feeder_id'] in q else '')
print('feeders cells',n,'bad',bad)
X=rd(R+'/data/pepco-public/C/map-derived/dc_feeder_hosting_history.csv')
src={'layer last updated to October 2022':'hc_2021_2','layer last updated to February 2024':'hc_2024_2','June 2026 layer':'hc_public_0','September 2026 layer':'hc_oct26_0'}
b=0
for lay,f in src.items():
    q=C.defaultdict(list);[q[r['FeederID']].append(r) for r in rd(f'{H}/{f}.csv')]
    v=[r for r in X if r['layer']==lay];b+=sum(not any(r['active_gen_kw']==s['Total_Active_Gen_kW'] and r['solar_hosting_capacity_kw']==s['Allowable_PV_kW'] for s in q[r['feeder_id']]) for r in v);print(lay,len(v),'dups',len(v)-len({r['feeder_id'] for r in v}),'MW',sum(float(r['active_gen_kw'] or 0) for r in v)/1000)
print('history bad',b)
ids=set.intersection(*[{r['feeder_id'] for r in X if r['layer']==l} for l in src]);print('in all four',len(ids),[round(sum(float(r['active_gen_kw'] or 0) for r in X if r['layer']==l and r['feeder_id'] in ids)/1000,1) for l in src])
S=C.defaultdict(lambda:[0,0.0])
for r in csv.DictReader(open(H+'/section_dcbox.csv',encoding='utf-8-sig')):
    pass
