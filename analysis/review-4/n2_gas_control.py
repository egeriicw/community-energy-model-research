"""Review 4. Homes' gas: library against 2022-2025 sales at 2018 weather, before and after the count step. Usage: n2 N3010DC2.xls noaa.csv.gz DC_upgrade0.csv.gz"""
import sys,numpy as np,pandas as pd
q=pd.read_excel(sys.argv[1],sheet_name='Data 1',header=2);q.columns=['d','v'];q['d']=pd.to_datetime(q.d);q['y']=q.d.dt.year;q['m']=q.d.dt.month
p=pd.read_csv(sys.argv[2],header=None,usecols=[1,2,3],names=['d','e','v'],low_memory=False);p=p[p.e.isin(['TMIN','TMAX'])];p['v']=pd.to_numeric(p.v)*.18+32;p['d']=pd.to_datetime(p.d.astype(str),errors='coerce')
p=p.pivot_table(index='d',columns='e',values='v');t=(p.TMIN+p.TMAX)/2;W=pd.DataFrame({'h':(62-t).clip(lower=0)}).resample('MS').sum().loc['2009':'2026-10'];B=.5*W+.5*W.shift(1);B['y']=B.index.year;B['m']=B.index.month
A=q.merge(B,on=['y','m']);A['days']=pd.to_datetime(dict(year=A.y,month=A.m,day=1)).dt.days_in_month
z=pd.read_csv(sys.argv[3],low_memory=False).dropna(subset=['weight']);g=[c for c in z if c.startswith('out.natural_gas.total.energy_consumption') and 'intensity' not in c][0];lib=(z[g]*z.weight).sum()*3412/1.037e9
for ys in([2018],[2022,2023,2024,2025],[2025]):
  a=A[A.y.isin(ys)];b=np.linalg.lstsq(a[['days','h']].values.astype(float),a.v.values,rcond=None)[0];P=b@np.array([365,B[B.y==2018].h.sum()])
  print(ys,'sales at 2018 weather %.0f MMcf; library %.0f = %.2f; with count +17.8%%: %.2f -> factor %.2f'%(P,lib,lib/P,lib*1.1778/P,P/lib/1.1778))
