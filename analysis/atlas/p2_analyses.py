"""Part 2 analyses. Prints the tables used in synthesis/pepco-data-atlas.md. python3 -I p2_analyses.py. Reads held-back map tables locally; writes derived summaries only."""
import pandas as pd, numpy as np
ROOT='/home/user/community-energy-model-research/data/pepco-public/'; A=ROOT+'atlas/'
n=lambda s:pd.to_numeric(s,errors='coerce')
f=pd.read_csv(A+'feeder_table.csv',dtype=str,keep_default_na=False); f=f[f.status.str.startswith('active')]
for c in['customers','map_forecast_2027_peak_mw','dlc_devices_2026q3']: f[c]=n(f[c])
s=pd.read_csv(A+'substation_table.csv',dtype={'substation_no':str}); m=pd.read_csv(ROOT+'C/map-derived/dc_feeders_2026.csv',dtype=str); print(m.columns.tolist())
f['mw']=f.map_forecast_2027_peak_mw
print('--5 share by network/radial'); g=f[f.mw.notna()].groupby('network_or_radial').agg(n=('feeder','size'),mw=('mw','sum'),cust=('customers','sum'),k=('customers','count')); print(g,g.mw/g.mw.sum())
print(f[f.mw.notna()].groupby(['voltage_class','network_or_radial']).mw.agg(['size','sum']))
print('--substation error'); t=s[(s.voltage_class=='13 kV')].copy(); e=n(t.map_vs_measured_2025_pct); ok=t.map_check.astype(str); print(ok.unique()); 
x=t[e.notna()&~ok.str.contains('do not use',case=False)]; e=n(x.map_vs_measured_2025_pct); print(len(e),e.describe(),'sd',e.std())
ne=[]
for q in x.itertuples():
    v=f[(f.substation_no==q.substation_no)&f.mw.notna()&(f.voltage_class=='13 kV')].mw; ne.append(v.sum()**2/(v**2).sum() if len(v) else np.nan)
ne=np.array(ne); print('effective feeders median',np.nanmedian(ne),'implied single-feeder sd if all independent',e.std()*np.sqrt(np.nanmedian(ne)))
print('--customer-count model, leave one out'); y=t[(n(t.peak_mva_2025)>5)&n(t.customers_residential_2025).gt(0)]; Xm=np.c_[y.customers_residential_2025,y.customers_commercial_2025].astype(float); Y=y.peak_mva_2025.values.astype(float)
b=np.linalg.lstsq(Xm,Y,rcond=None)[0]; pr=[]
for i in range(len(Y)):
    k=np.arange(len(Y))!=i; bb=np.linalg.lstsq(Xm[k],Y[k],rcond=None)[0]; pr.append(Xm[i]@bb)
r=100*(np.array(pr)/Y-1); print(len(Y),'coef kVA',b*1000,'median abs',np.median(abs(r)),'p90',np.quantile(abs(r),.9),r.round(0))
print('--rivals, same substations, each left out in turn'); Xc=np.c_[np.ones(len(Y)),Xm]
def loo(fit): p_=np.array([fit(np.arange(len(Y))!=i,i) for i in range(len(Y))]); return np.median(abs(100*(p_/Y-1)))
print('two classes, no constant',loo(lambda k,i:Xm[i]@np.linalg.lstsq(Xm[k],Y[k],rcond=None)[0]),'with constant',loo(lambda k,i:Xc[i]@np.linalg.lstsq(Xc[k],Y[k],rcond=None)[0]),'average peak',loo(lambda k,i:Y[k].mean()),'ACR2026 2027 forecast (not left out)',np.median(abs(100*(y.forecast_mva_2027/Y-1))),'last year (not left out)',np.median(abs(100*(y.peak_mva_2024/Y-1))))
print('--feeder peaks added against measured 2025, the eight substations')
for no in('7','136','190','129','133','10','77','18'):
    v=f[(f.substation_no==no)&(f.voltage_class=='13 kV')&f.mw.notna()]; q=y[y.substation_no==no].peak_mva_2025.iloc[0]; print(no,len(v),'all radial' if (v.network_or_radial=='radial').all() else 'mixed',round(v.mw.sum(),1),q,round(100*(v.mw.sum()/q-1),1))
print('--radial groups'); f['no']=f.substation_no; R=f[(f.network_or_radial=='radial')&(f.voltage_class=='13 kV')&f.mw.notna()&(f.mw>0)]
hc=m.set_index(m.columns[0])
G=R.groupby(['no','substation_name']).agg(radial_feeders=('mw','size'),mw=('mw','sum'),known=('customers','count'),cust=('customers','sum'),wards=('main_ward',lambda v:'/'.join(v.value_counts().index[:3]))).reset_index().sort_values('mw',ascending=False); print(G.to_string()); print((G.radial_feeders>=8).sum(),G[G.radial_feeders>=8].mw.sum(),G.mw.sum(),G[G.radial_feeders>=8].cust.sum())
print('--ward per customer radial with customers known'); K=R[R.customers.notna()&(R.customers>=100)]; K=K.assign(kwpc=1000*K.mw/K.customers); print(K.groupby('main_ward').agg(n=('mw','size'),cust=('customers','sum'),mw=('mw','sum'),med=('kwpc','median'),medc=('customers','median')).assign(avg=lambda d:1000*d.mw/d.cust)); print(K.kwpc.describe(), len(K), K.customers.sum(), K.mw.sum())
print(f[f.network_or_radial=='radial'].groupby('main_ward').map_loading_band.value_counts().unstack())
print(pd.crosstab(f[f.network_or_radial=='radial'].main_ward,f[f.network_or_radial=='radial'].map_solar_hosting_band)); print(pd.crosstab(f[f.network_or_radial=='radial'].main_ward,f[f.network_or_radial=='radial'].map_solar_share_of_peak_band))
