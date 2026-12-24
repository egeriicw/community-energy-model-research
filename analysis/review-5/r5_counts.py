"""Review 5: counts quoted in the requests table and VPP section"""
import pandas as pd
R='/home/user/community-energy-model-research/data/pepco-public/'
n=lambda s:pd.to_numeric(s,errors='coerce')
d=pd.read_csv(R+'D/dlc_devices_by_substation_quarterly.csv');print(d.columns.tolist());print(d.tail(2).to_string())
q=[c for c in d.columns if 'quarter' in c or 'year' in c];v=[c for c in d.columns if d[c].dtype!=object and c not in q];print(d.groupby(q)[v].sum(numeric_only=True).tail(4).to_string())
c=pd.read_csv(R+'C/map-derived/dc_feeders_2026.csv',dtype=str);print(len(c),c.columns.tolist())
for k in c.columns:
    if 'gen' in k.lower() or 'solar' in k.lower(): x=n(c[k]);print(k,x.notna().sum(),(x==0).sum(),x.sum())
e=pd.read_csv(R+'E/eia861m_pepco_dc_monthly_sales_customers.csv');print(e.columns.tolist());e=e[e.iloc[:,0].astype(str).str.startswith('2025')];print(e.select_dtypes('number').sum())
f=pd.read_csv(R+'atlas/feeder_table.csv',dtype=str,keep_default_na=False);f=f[f.status.str.startswith('active')&(f.voltage_class=='13 kV')]
for no in('7','136','190','129','133','10','77','18'):
    g=f[(f.substation_no==no)&(f.network_or_radial=='radial')];print(no,len(g),'radial, customers known',(g.customers!='').sum())
x=pd.read_csv(R+'atlas/substation_table.csv',dtype={'substation_no':str});print('substation res 2025',x.customers_residential_2025.sum(),x.customers_residential_2025.sum()/323828.1,x.customers_commercial_2025.sum()/27309)
print('class curve / EIA',9960.7/10237.9,'enrolled share',23354/323828.1,'AE of billed homes 2017',74409/267548,74409/(267548+54758))
