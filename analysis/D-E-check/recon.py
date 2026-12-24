"""Supplier-site DC total vs EIA-861/861M Pepco DC retail sales; zone vs PJM metered."""
import pandas as pd,numpy as np
S='/tmp/claude-0/s/105343616819/scratchpad/';R='/home/user/community-energy-model-research/data/pepco-public/E/'
p=pd.read_pickle(S+'check-DE/dc.pkl'); p['d']=pd.to_datetime(p.Date); p['y']=p.d.dt.year;p['mo']=p.d.dt.month
a=p.groupby('y')[['LARGE','RESIDENTIAL','SMALL','mw']].sum(); a[['LARGE','RESIDENTIAL','SMALL']]/=1e6; a.mw/=1e3
m=pd.read_csv(R+'eia861m_pepco_dc_monthly_sales_customers.csv'); s=m[(m.measure=='Sales')&(m.unit=='Megawatthours')]
print(s.groupby(['part','service_type','sector']).size())
t=s[~s.sector.str.contains('otal',case=False)].groupby('year').value.sum()/1e3; a['eia']=t; a['ratio']=a.mw/a.eia; print(a.round(3))
mm=s[~s.sector.str.contains('otal',case=False)].groupby(['year','month']).value.sum()/1e3; q=p.groupby(['y','mo']).mw.sum()/1e3; x=pd.concat([q,mm],axis=1).dropna(); x['r']=x.iloc[:,0]/x.iloc[:,1]; print(x.r.unstack().round(2))
r=s[s.sector.str.lower()=='residential'].groupby('year').value.sum()/1e3; print((a.RESIDENTIAL/r).round(3).to_dict())
z=pd.read_pickle(S+'check-DE/pep.pkl'); z['y']=(z['loc']-pd.Timedelta(hours=1)).dt.year; print(z.groupby('y').pep.agg(['sum','max','count']))
e=pd.read_csv(R+'eia861_pepco_dc_2020_2025.csv'); print(e.sheet.unique()); print(e[e.measure.str.contains('TOTAL',case=False)&e.column.str.contains('Megawatthours')&e.sheet.str.contains('State')].to_string()[:3000])
print(e[e.sheet.str.contains('Oper|Peak',case=False)|e.measure.str.contains('Peak|Loss',case=False)].to_string()[:3500])
