"""DC share of the PJM Pepco zone, hour by hour: supplier-site DC class totals grossed up by Schedule 2 loss factors / EIA-930 PEP demand.
Prints and saves summaries only (no supplier-site rows)."""
import pandas as pd,numpy as np
D='/tmp/claude-0/s/105343616819/scratchpad/data-E/'
c=pd.read_csv('/tmp/claude-0/s/105343616819/scratchpad/pepco-supplier/data/dc.csv'); c.columns=[x.strip() for x in c.columns]
dt=c.columns[0]; hc=[x for x in c.columns if 'HOUR' in x.upper()]; st=[x for x in c.columns if 'SERV' in x.upper() or 'CLASS' in x.upper() or 'TYPE' in x.upper()][0]
print(c.columns.tolist()[:6],len(c))
l=c.melt(id_vars=[dt,st],value_vars=hc,var_name='h',value_name='kwh'); l['h']=l.h.str.extract(r'(\d+)').astype(int); l=l[l.h<=24]
l['kwh']=pd.to_numeric(l.kwh.astype(str).str.replace(',',''),errors='coerce')
# energy factors; LARGE blend uses 2011 DC delivery shares GT LV 4887.4, GTHV 2742.6, 69 kV 216.3, RT 318.9
E={'RESIDENTIAL':1.0572,'SMALL':1.0572,'LARGE':(4887.4*1.0559+2742.6*1.0347+216.3*1.0268+318.9*1.0354)/(4887.4+2742.6+216.3+318.9)}
print(E)
l['zone_mw']=l.kwh*l[st].str.strip().str.upper().map(E)/1000; l['mw']=l.kwh/1000
s=l.groupby([dt,'h'])[['mw','zone_mw']].sum().reset_index(); s['t']=pd.to_datetime(s[dt])+pd.to_timedelta(s.h,unit='h')
z=pd.read_pickle(D+'raw/pep930.pkl')[['t','mw']].rename(columns={'mw':'pep'}).drop_duplicates('t')
m=s.merge(z,on='t').dropna(); m['y']=(m.t-pd.Timedelta(hours=1)).dt.year; m['share']=m.zone_mw/m.pep
m=m[(m.share>.2)&(m.share<.65)]
g=m.groupby('y').agg(hours=('mw','size'),dc_meter_gwh=('mw',lambda x:x.sum()/1e3),dc_at_zone_gwh=('zone_mw',lambda x:x.sum()/1e3),zone_gwh=('pep',lambda x:x.sum()/1e3),share_p5=('share',lambda x:x.quantile(.05)),share_median=('share','median'),share_p95=('share',lambda x:x.quantile(.95)),corr=('mw',lambda x:np.corrcoef(x,m.loc[x.index,'pep'])[0,1])); g['dc_share_energy']=g.dc_at_zone_gwh/g.zone_gwh
i=m.groupby('y').pep.idxmax(); g['zone_peak_hour']=m.loc[i,'t'].astype(str).values; g['zone_peak_mw']=m.loc[i,'pep'].values; g['dc_at_zone_peak_mw_energy_factors']=m.loc[i,'zone_mw'].values.round(0); g['dc_share_at_zone_peak']=m.loc[i,'share'].values
g=g.round(4).reset_index().rename(columns={'y':'year'}); g['source_id']='E-SHARE'; print(g.T.to_string()); g.to_csv(D+'out/dc_share_of_pepco_zone_by_year.csv',index=False)
for lag in (-1,0,1): 
    a=s.copy();a['t']+=pd.Timedelta(hours=lag);b=a.merge(z,on='t').dropna();print(lag,round(np.corrcoef(b.mw,b.pep)[0,1],4))
for t in ['2026-07-02 18:00','2026-07-01 18:00','2026-07-15 18:00','2026-07-16 18:00','2026-09-01 18:00']: print(m[m.t==t][['t','mw','zone_mw','pep','share']].round(3).values.tolist())
e=s.merge(z,on='t').dropna();e['mo']=e.t.dt.month;e['hr']=e.h;e['share']=e.zone_mw/e.pep;print(e.groupby('mo').share.median().round(3).to_dict());print(e.groupby('hr').share.median().round(3).to_dict())
