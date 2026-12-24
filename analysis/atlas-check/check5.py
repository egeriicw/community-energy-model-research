"""Remaining spot tests. python3 -I check5.py"""
import pandas as pd, numpy as np
P='/home/user/community-energy-model-research/data/pepco-public/'; r=lambda f,**k:pd.read_csv(P+f,**k); n=lambda s:pd.to_numeric(s,errors='coerce')
m=r('C/map-derived/dc_feeders_2026.csv',dtype={'feeder_id':str}); w=r('C/map-derived/dc_feeder_ward_shares.csv',dtype={'feeder_id':str}); m=m.merge(w,on='feeder_id',suffixes=('','_w')); m['pk']=m.implied_feeder_peak_mw; m['net']=m.supply_type=='network'
bad=m.substation.str.contains('Naval Research|Champlain|Mt. Vernon|Harvard|Northwest 4kV|Benning East'); g=m[~bad]
print('network share all',m[m.net].pk.sum()/m.pk.sum(),'without do-not-use rows',g[g.net].pk.sum()/g.pk.sum(),'MW in do-not-use',m[bad].pk.sum(), m[bad].groupby('substation').pk.sum().to_dict())
for i in range(1,9):
    s=m[f'share_ward_{i}'].astype(float); mw=m.main_ward.astype(str)==str(i)
    print('ward',i,'by main ward',round(100*m[mw&m.net].pk.sum()/m[mw].pk.sum()),'by length share',round(100*(s*m.pk*m.net).sum()/(s*m.pk).sum()))
c=r('atlas/class_table_monthly.csv',low_memory=False); c['y']=c.month.str[:4]; q=c[c.level.astype(str).str.contains('EIA')&(c.y=='2025')&(c.measure=='kwh')]; print(q.groupby(['source_id','code']).value.sum()/1e6)
y=r('atlas/class_table_annual.csv'); print(y[(y.year==2025)&y.measure.eq('kwh')][['schedule_or_class','value']].to_string())
L=r('B2/large_customer_monthly_kwh_2016.csv'); s=L[L.rate_schedule.str.contains('LV')].kwh_total_excluding_april.sort_values(ascending=False); print('GT-LV top tenth',s.head(round(len(s)/10)).sum()/s.sum(),len(s))
a=r('C/map-derived/dc_feeders_2026.csv'); print('mapped generation MW',a.active_gen_kw_heatmap.sum()/1e3)
