"""Part 2 spot figures. python3 -I check4.py"""
import pandas as pd, numpy as np
P='/home/user/community-energy-model-research/data/pepco-public/'; r=lambda f,**k:pd.read_csv(P+f,**k); n=lambda s:pd.to_numeric(s,errors='coerce')
q=r('D/dlc_devices_by_substation_quarterly.csv'); q['t']=n(q.devices_50pct)+n(q.devices_75pct)+n(q.devices_100pct); print(q.groupby('quarter')[[c for c in q.columns if c.startswith(('devices','est','prem'))]+['t']].sum().to_string())
a=r('D/arrearage_disconnection_monthly_2023_2026.csv'); print(a.tail(2).T.to_string())
e=r('D/dlc_events_2023_2025.csv'); print(e.to_string())
v=r('D/pv_peak_reduction_by_substation_annual.csv'); print(v[v.area=='District'][['source_id','year','program','peak_reduction_mw']].to_string())
o=r('atlas/place_table_long.csv',dtype=str); z=o[(o.measure=='outage_customer_minutes')&(o.area=='3')]; print(z[['period','value']].to_string())
E=r('E/eia861m_pepco_dc_monthly_sales_customers.csv'); print(E.part.unique(),E.service_type.unique(),E.year.min()); x=E[(E.year==2025)&(E.measure=='Sales')]; print(x.pivot_table(index='sector',columns=['part','service_type'],values='value',aggfunc='sum'))
h=r('B2/residential_and_mma_kwh_by_hour_2014_2016.csv'); h=h[(h.year==2016)&(h.season=='summer')]; 
for c,g in h.groupby('class'): p=100*g.kwh/g.kwh.sum(); print(c,p.max().round(2),g.hour_ending[p.idxmax()],p.min().round(2))
L=r('B2/large_customer_monthly_kwh_2016.csv'); print(L.columns.tolist())
g=L[L.rate_schedule.str.contains('LV')]; cols=[c for c in g.columns if c.lower()[:3] in('jan','feb','mar','may','jun','jul','aug','sep','oct','nov','dec')]; print(cols)
if cols: s=g[cols].apply(n).sum(axis=1).sort_values(ascending=False); print('top10% share',s.head(round(len(s)*.1)).sum()/s.sum())
c=r('atlas/class_table_monthly.csv',low_memory=False); c['y']=c.month.str[:4]; print(c[(c.source_id.isin(['EIA-861M','B13','D11']))&(c.y=='2025')&(c.measure.isin(['kwh']))].groupby(['source_id','level','code']).value.sum()/1e6)
