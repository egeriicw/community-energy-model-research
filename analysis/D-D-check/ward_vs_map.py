"""Outage-based ward against lane C's feeder line geometry (length share by ward)."""
import csv,statistics as st
D='/home/user/community-energy-model-research/data/pepco-public/'
rd=lambda f:list(csv.DictReader(open(D+f)))
X={r['feeder'].lstrip('0'):r for r in rd('D/feeder_ward_crosswalk_from_outages.csv')}
G={r['feeder_id'].lstrip('0'):r for r in rd('C/map-derived/dc_feeder_ward_shares.csv')}
g=lambda s:float(s or 0)
c=[(f,X[f],G[f]) for f in X if f in G]; print('compare',len(c),'of',len(X))
same=[f for f,x,m in c if x['main_ward']==m['main_ward'].replace('Ward ','').split('.')[0]]
hit=[f for f,x,m in c if g(m[f"share_ward_{x['main_ward']}"])>.05]
print('same main ward',len(same),'outage ward holds >5% of line',len(hit),'none of line',[ (f,x['main_ward'],m['main_ward'],x['n_outages']) for f,x,m in c if g(m[f"share_ward_{x['main_ward']}"])==0])
for lo,hi in((1,1),(2,3),(4,99)):
    s=[(f,x,m) for f,x,m in c if lo<=int(x['n_outages'])<=hi]; print(lo,hi,len(s),'same main',sum(f in same for f,_,_ in s))
n=lambda m:sum(g(m[f'share_ward_{i}'])>.05 for i in range(1,9))
print('feeders with >5% of line in 2+ wards: crosswalk feeders',sum(n(m)>1 for _,_,m in c),'/',len(c),'| all map',sum(n(m)>1 for m in G.values()),'/',len(G),'| crosswalk says single ward but map says multi',sum(x['share_main_ward']=='1.0' and n(m)>1 for _,x,m in c),'/',sum(x['share_main_ward']=='1.0' for _,x,_ in c))
print('median main-ward line share',st.median(g(m['main_ward_share']) for _,_,m in c),'share <80%',sum(g(m['main_ward_share'])<.8 for _,_,m in c))
A=[r for r in rd('D/feeder_master.csv') if r['last_year_in_index'] in('2025','2026') and r['main_ward']]
for s in('outage reports','annual report (lane A)'):
    z=[r for r in A if r['ward_source']==s and r['feeder'].lstrip('0') in G]; print('master',s,len(z),'same main',sum(r['main_ward']==G[r['feeder'].lstrip('0')]['main_ward'].replace('Ward ','').split('.')[0] for r in z))
F={r['feeder_id'].lstrip('0'):r for r in rd('C/map-derived/dc_feeders_2026.csv')}
I=rd('D/feeder_customers_inferred.csv'); L=[r for r in I if r['customers_latest'] and int(r['last_year_listed'])>=2025]
for t in('radial','network'): z=[r for r in L if F.get(r['feeder'].lstrip('0'),{}).get('supply_type')==t]; print(t,'feeders with estimate',len(z),'customers',sum(int(r['customers_latest']) for r in z))
z=[r for r in L if r['feeder'].lstrip('0') not in F]; print('not on DC map',len(z),sum(int(r['customers_latest']) for r in z))
v=[(float(F[r['feeder'].lstrip('0')]['implied_feeder_peak_mw'])*1000/int(r['customers_latest']),r['feeder'],r['customers_latest'],r['confidence']) for r in L if F.get(r['feeder'].lstrip('0'),{}).get('implied_feeder_peak_mw') and int(r['customers_latest'])>0]
q=[x[0] for x in v]; print('implied peak kW per customer deciles',[round(i,1) for i in st.quantiles(q,n=10)])
