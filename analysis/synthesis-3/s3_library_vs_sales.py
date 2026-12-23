"""Factor the library would need, by month, per dwelling, against today's homes at 2018 weather.
Usage: python3 -I s3_library_vs_sales.py eia.xlsx noaa.csv.gz dir_with_state_aggregates(r_*.csv,c_*.csv)"""
import sys,glob,numpy as np,pandas as pd
x=pd.read_excel(sys.argv[1],sheet_name='Monthly-States',header=[0,1,2]);x.columns=['|'.join(str(a) for a in c if 'Unnamed' not in str(a)) for c in x.columns]
d=x[x['State']=='DC'];f=lambda k:pd.to_numeric(d[k]).values
D=pd.DataFrame({'y':d.Year.astype(int).values,'m':d.Month.astype(int).values,'res':f('RESIDENTIAL|Sales|Megawatthours'),'nr':f('COMMERCIAL|Sales|Megawatthours')+f('INDUSTRIAL|Sales|Megawatthours')}).sort_values(['y','m'])
n=pd.read_csv(sys.argv[2],header=None,usecols=[1,2,3],names=['d','e','v'],low_memory=False);n=n[n.e.isin(['TMIN','TMAX'])];n['v']=pd.to_numeric(n.v)*.18+32;n['d']=pd.to_datetime(n.d.astype(str),errors='coerce')
p=n.pivot_table(index='d',columns='e',values='v');t=(p.TMIN+p.TMAX)/2;w=pd.DataFrame({'h':(60-t).clip(lower=0),'c':(t-65).clip(lower=0)}).resample('MS').sum().loc['2009':]
W0=w.copy();w=.5*w+.5*w.shift(1)
for q in(w,W0):q['y']=q.index.year;q['m']=q.index.month
D['days']=pd.to_datetime(dict(year=D.y,month=D.m,day=1)).dt.days_in_month
L=D.merge(w,on=['y','m']);C=D.merge(W0,on=['y','m'])
def ctrl(k):
  q=L[L.y.isin([2022,2023,2024,2025])];b=np.linalg.lstsq(q[['days','h','c']].values.astype(float),q[k].values.astype(float),rcond=None)[0]
  return C[C.y==2018][['days','h','c']].values.astype(float)@b/1e3   # calendar-month GWh at 2018 weather
def lib(pat):
  o=None
  for g in sorted(glob.glob(sys.argv[3]+'/'+pat)):
    h=pd.read_csv(g,nrows=0).columns;c=[v for v in h if v.startswith('out.electricity.') and 'intensity' not in v and '.energy_consumption' in v and 'total' not in v.split('.')[2]]+[v for v in h if v.startswith('out.electricity.total.energy_consumption') and 'intensity' not in v]
    z=pd.read_csv(g,usecols=['timestamp']+c);ts=pd.to_datetime(z.timestamp)-pd.Timedelta(minutes=15);z=z.drop(columns='timestamp');z.columns=[v.split('.')[2] for v in z.columns];m=z.groupby(ts.dt.month).sum()/1e6;m=m.T.groupby(level=0).sum().T;o=m if o is None else o.add(m,fill_value=0)
  return o
r=lib('r_*.csv');T=r['total'];hv=[c for c in r if c.startswith(('heating','cooling','ventilation','mech_vent')) or 'heating' in c and 'hot' not in c]
k=ctrl('res');U=376497/319665
print('residential cols hvac',hv);o=pd.DataFrame({'library':T.values,'control':k,'lib_nonHVAC':(T-r[[c for c in hv]].sum(axis=1)).values},index=range(1,13))
o['factor_total_same_count']=o.control/o.library;o['factor_per_dwelling_2025count']=o.control/(o.library*U);o['nonHVAC_scaled_vs_control']=o.lib_nonHVAC*U/o.control
print(o.round(2));s=o.sum();print('annual factor same count %.2f, at 2025 dwelling count %.2f'%(s.control/s.library,s.control/s.library/U))
c=lib('c_*.csv')['total'];kn=ctrl('nr');print('nonres library/control',(c.values/kn).round(2),round(c.sum()/kn.sum(),2))
