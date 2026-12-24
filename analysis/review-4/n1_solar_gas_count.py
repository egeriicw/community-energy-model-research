"""Review 4. What is left of the 0.76 factor once solar is added back; homes' gas ratio after the count step.
Usage: python3 -I n1_solar_gas_count.py eia861m.xlsx noaa.csv.gz solar_dir DC_upgrade0.csv.gz N3010DC2.xls [onsite_share]"""
import sys,numpy as np,pandas as pd
x=pd.read_excel(sys.argv[1],sheet_name='Monthly-States',header=[0,1,2]);x.columns=['|'.join(str(a) for a in c if 'Unnamed' not in str(a)) for c in x.columns]
d=x[x['State']=='DC'];M=pd.DataFrame({'y':d.Year.astype(int),'m':d.Month.astype(int),'s':pd.to_numeric(d['RESIDENTIAL|Sales|Megawatthours'])/1e3,'c':pd.to_numeric(d['RESIDENTIAL|Customers|Count'])}).sort_values(['y','m'])
p=pd.read_csv(sys.argv[2],header=None,usecols=[1,2,3],names=['d','e','v'],low_memory=False);p=p[p.e.isin(['TMIN','TMAX'])];p['v']=pd.to_numeric(p.v)*.18+32;p['d']=pd.to_datetime(p.d.astype(str),errors='coerce')
p=p.pivot_table(index='d',columns='e',values='v');t=(p.TMIN+p.TMAX)/2;W=pd.DataFrame({'h':(60-t).clip(lower=0),'cc':(t-65).clip(lower=0)}).resample('MS').sum().loc['2009':'2026-10'];B=.5*W+.5*W.shift(1);B['y']=B.index.year;B['m']=B.index.month
M['days']=pd.to_datetime(dict(year=M.y,month=M.m,day=1)).dt.days_in_month;A=M.merge(B,on=['y','m'])
G={}
for y in(2018,2023,2024,2025):
  q=pd.read_excel(f'{sys.argv[3]}/s{y}.xlsx',sheet_name='Monthly Totals- States',header=None)
  if y==2025:print(q.head(4).to_string())
  q=q[q[2]=='DC']
  for a in q.itertuples(index=False):G[(int(a[0]),int(a[1]))]=pd.to_numeric(pd.Series(list(a)[3:]),errors='coerce').tolist()
print({y:[round(sum((v[k] or 0) for (a,b),v in G.items() if a==y)/1e3,1) for k in range(len(next(iter(G.values()))))] for y in(2018,2023,2024,2025)})
z=pd.read_csv(sys.argv[4],low_memory=False).dropna(subset=['weight']);w=z.weight;k=(z['out.electricity.total.energy_consumption..kwh']*w).sum();L=w.sum();kl=k/L
w18=B[B.y==2018][['h','cc']].sum();A['g']=[G.get((a,b),[np.nan]*6)[5]/1e3 if (a,b) in G else np.nan for a,b in zip(A.y,A.m)]
def pred(yrs,sh):
  q=A[A.y.isin(yrs)];X=q[['days','h','cc']].values.astype(float);b=np.linalg.lstsq(X,(q.s+sh*q.g).values,rcond=None)[0];return b@np.array([365,*w18])
sh=float(sys.argv[6]) if len(sys.argv)>6 else .74
U={2018:328049,2023:365370,2024:370842,2025:376497}
for yrs,u in(([2018],U[2018]),([2023],U[2023]),([2024],U[2024]),([2025],U[2025]),([2023,2024,2025],U[2025])):
  for s in(0,sh,1):P=pred(yrs,s);print(yrs,'solar share added',s,'per-home factor %.3f, library-total factor %.3f, GWh %.0f'%(P*1e6/u/kl,P*1e6/k,P))
g=[c for c in z if c.startswith('out.natural_gas.total.energy_consumption') and 'intensity' not in c][0]
gl=(z[g]*w).sum()/293.07107/1e6
q=pd.read_excel(sys.argv[5],sheet_name='Data 1',header=2);q.columns=['d','v'];q['y']=pd.to_datetime(q.d).dt.year;ge=q.groupby('y').v.sum()
print('library homes gas, billion Btu-equivalent MMcf at 1,037 Btu/cf: %.0f'%(gl*1e6*1e6/1.037e9 if 0 else (z[g]*w).sum()*3412/1.037e9),'EIA MMcf',ge.loc[2016:].to_dict())
