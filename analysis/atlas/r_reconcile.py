"""Cross-table reconciliation, 2025. python3 -I r_reconcile.py. Run last."""
import pandas as pd
ROOT='/home/user/community-energy-model-research/data/pepco-public/'; A=ROOT+'atlas/'
T=pd.read_csv(A+'class_table_monthly.csv',low_memory=False); Y=pd.read_csv(A+'class_table_annual.csv'); T['y']=T.month.str[:4].astype(int)
f=pd.read_csv(A+'feeder_table.csv',dtype=str,keep_default_na=False); f=f[f.status.str.startswith('active')&(f.substation_no!='')]; fc=pd.to_numeric(f.customers).sum(); fm=pd.to_numeric(f.map_forecast_2027_peak_mw).sum()
s=pd.read_csv(A+'substation_table.csv'); q=lambda c,m,src:T[(T.y==2025)&(T.code==c)&(T.measure==m)&(T.source_id==src)].value
ye=lambda c,m:Y[(Y.year==2025)&(Y.schedule_or_class==c)&(Y.measure==m)].value.iloc[0]
b8=T[(T.y==2025)&(T.source_id=='B08')&(T.measure=='customers')].groupby('code').value.mean(); com=b8.drop(['R','MMA']).sum()
eia=lambda sec,m:T[(T.y==2025)&(T.level=='EIA sector (Pepco)')&(T.code==sec)&(T.measure==m)].value
mk=lambda c,m:T[(T.y==2025)&(T.level=='market report')&(T.code==c+' / all')&(T.measure==m)].value
# feeder counts less those at substations with no 2025 customers, outside the DC table, or above the printed substation total (review, correction 8)
s['no']=s.substation_no.astype(str); f['c']=pd.to_numeric(f.customers); zero=set(s[s.customers_total_2025==0].no+'|'+s[s.customers_total_2025==0].voltage_class); f['key']=f.substation_no+'|'+f.voltage_class
f2=f[~f.key.isin(zero)&f.substation_no.isin(set(s.no))]; over=0
for no in('52','190'): over+=max(0,f2[f2.substation_no==no].c.sum()-s[s.no==no].customers_total_2025.sum())
fc2=f2.c.sum()-over; print('feeder customers raw',fc,'at zero-customer substations',f[f.key.isin(zero)].c.sum(),'outside DC table',f[~f.substation_no.isin(set(s.no))].c.sum(),'overshoot',over,'usable',fc2,'share',fc2/s.customers_total_2025.sum())
sub=s[['customers_residential_2025','customers_commercial_2025','customers_total_2025','peak_mva_2025']].sum()
kwh=Y[(Y.year==2025)&(Y.measure=='kwh')].value.sum()/1e6
rows=[('customers','added over feeders with a known count (2015-2026 values)',fc,'feeder table','C'),('customers','same, without substations that had no 2025 customers or lie outside the DC table, and without overshoots',fc2,'feeder table','C'),('customers','added over substations, December 2025',sub.customers_total_2025,'ACR2026','A'),('residential customers','substation table',sub.customers_residential_2025,'ACR2026','A'),('residential customers','Schedule R, 2025 average',b8['R'],'B08','A'),('residential customers','EIA, 2025 average',eia('residential','customers').mean(),'EIA-861M','A'),('residential customers','market report, 2025 average',mk('residential','customers').mean(),'D11','B'),('apartments behind master meters','Schedule MMA, 2025 average',b8['MMA'],'B08','A'),('commercial customers','substation table',sub.customers_commercial_2025,'ACR2026','A'),('commercial customers','billing schedules, 2025 average',com,'B08','A'),('commercial customers','EIA commercial, industrial and rail',sum(eia(x,'customers').mean() for x in('commercial','industrial','transportation')),'EIA-861M','A'),
('energy GWh','billing determinants by schedule',kwh,'B2-01','B, unchecked'),('energy GWh','monthly delivery sales',T[(T.y==2025)&(T.source_id=='B13')&(T.measure=='kwh')].value.sum()/1e6,'B13','A'),('energy GWh','EIA, Pepco DC',eia('total','kwh').sum()/1e6,'EIA-861M','A'),('energy GWh','market report',mk('total','kwh').sum()/1e6,'D11','C'),('energy GWh','supplier-site hourly settlement estimate, as printed in Q5a',9960.7,'Q5a','C'),
('peak MW or MVA','map feeder peaks added (2027 forecast, each at its own time)',fm,'C1','C'),('peak MW or MVA','substation peaks added (each at its own time), MVA',sub.peak_mva_2025,'ACR2026','A'),('peak MW or MVA','class shares of the transmission peak',ye('ALL','kw_at_transmission_peak')/1000,'B2-01','B, unchecked'),('peak MW or MVA','highest hour of the settlement estimate, 24 June 2025',1904,'Q5a','C')]
X=pd.DataFrame(rows,columns=['quantity','measure','value_2025','source_id','grade']); X['value_2025']=X.value_2025.astype(float).round(1); X.to_csv(A+'reconciliation_2025.csv',index=False); print(X.to_string())
print('B08 com by',b8.round(0).to_dict()); print('sl eia trans kwh',{c:round(eia(c,'kwh').sum()/1e6,1) for c in('residential','commercial','industrial','transportation')})
f=pd.read_csv(ROOT+'B2/residential_and_mma_kwh_by_hour_2014_2016.csv'); h=f[(f.year==2016)&(f.season!='total')].pivot_table(index='hour_ending',columns=['class','season'],values='kwh'); print((100*h/h.sum()).round(2).to_string())
d=pd.read_csv(ROOT+'B2/large_customer_demand_at_class_peak_2016.csv'); print(d.to_string())
print(pd.read_csv(ROOT+'B2/large_customer_annual_kwh_bands_2016.csv').to_string())
