"""EIA-930 sub-region hourly demand for PJM's PEP (Pepco zone): monthly summary, annual peaks."""
import pandas as pd,glob
D='/tmp/claude-0/s/105343616819/scratchpad/data-E/'
L=[]
for f in sorted(glob.glob(D+'raw/e930/*.csv')):
    d=pd.read_csv(f,dtype=str); d=d[(d['Balancing Authority']=='PJM')&(d['Sub-Region']=='PEP')]; L.append(d)
d=pd.concat(L); d['mw']=pd.to_numeric(d['Demand (MW)'].str.replace(',',''),errors='coerce'); d['t']=pd.to_datetime(d['Local Time at End of Hour'],format='%m/%d/%Y %I:%M:%S %p')
d['utc']=pd.to_datetime(d['UTC Time at End of Hour'],format='%m/%d/%Y %I:%M:%S %p'); d=d.drop_duplicates('utc').sort_values('utc')
d.to_pickle(D+'raw/pep930.pkl')
print(len(d),d.t.min(),d.t.max(),'missing',d.mw.isna().sum()); print(d.mw.describe())
d['y']=(d.t-pd.Timedelta(hours=1)).dt.year; d['m']=(d.t-pd.Timedelta(hours=1)).dt.month
g=d.groupby(['y','m']).agg(hours=('mw','count'),missing=('mw',lambda x:x.isna().sum()),energy_mwh=('mw','sum'),peak_mw=('mw','max'),min_mw=('mw','min')).reset_index()
i=d.dropna(subset=['mw']).groupby(['y','m']).mw.idxmax() if d.index.is_unique else None
d=d.reset_index(drop=True); g=g[g.hours>0].copy(); i=d[d.mw.notna()].groupby(['y','m']).mw.idxmax(); g['peak_hour_ending_local']=d.loc[i,'t'].astype(str).values
g=g.rename(columns={'y':'year','m':'month'}); g['source_id']='E-EIA930'; g.to_csv(D+'out/pepco_zone_hourly_load_monthly_summary_2018_2026.csv',index=False)
print(g.groupby('year').agg(h=('hours','sum'),gwh=('energy_mwh',lambda x:x.sum()/1000),peak=('peak_mw','max'),mn=('min_mw','min')))
for t in ['2026-07-02 18:00','2026-07-01 18:00','2026-07-15 18:00','2026-07-16 18:00','2026-09-01 18:00']: print(t,d[d.t==t].mw.tolist())
