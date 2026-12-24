"""Review 5: recompute the [Atlas] figures. python3 -I r1_atlas_numbers.py"""
import pandas as pd, numpy as np
R='/home/user/community-energy-model-research/data/pepco-public/';A=R+'atlas/'
n=lambda s:pd.to_numeric(s,errors='coerce')
print('--- energy 2025'); print(pd.read_csv(A+'reconciliation_2025.csv').to_string())
c=pd.read_csv(A+'class_table_annual.csv'); q=c[(c.year.isin([2022,2025]))&c.measure.isin(['kwh','customers','kWh','energy_kwh'])]; print(c.measure.unique()); print(q.to_string())
b=pd.read_csv(R+'B/billing_determinants_blocks_rad_2021_2022.csv'); print(b.groupby(['rate_schedule','determinant','year']).value.agg(['size','sum']).to_string())
print('--- losses'); print('sec/sub', 1.03357/1.00833,1.04672/1.01339, '34kV',1.03357/1.01354,1.04672/1.01722)
print('--- DC share'); e=[37.1,36.9,37.1,37.3,37.2]; p=[34.5,33.5,32.8,32.7,34.7]; p2=[33.3,32.3,31.7,31.6,33.6]; print(np.mean(e),np.mean(p),np.mean(p2),min(p2),max(p))
s=pd.read_csv(A+'substation_table.csv',dtype={'substation_no':str}); print([k for k in s.columns])
f=pd.read_csv(A+'feeder_table_filings_only.csv',dtype=str,keep_default_na=False)
print('filings-only non-empty map cols',{k:int((f[k]!='').sum()) for k in f.columns if 'map' in k or 'network' in k or 'share' in k or 'terms' in k}); print(f.status.value_counts())
print(pd.read_csv(A+'substation_long.csv').groupby(['measure','source_id']).size().to_string())
