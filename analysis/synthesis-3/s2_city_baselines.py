"""Naive baselines for DC monthly sales, rolling origin. Usage: python3 -I s2_city_baselines.py eia.xlsx noaa.csv.gz"""
import sys,numpy as np,pandas as pd
x=pd.read_excel(sys.argv[1],sheet_name='Monthly-States',header=[0,1,2]);x.columns=['|'.join(str(a) for a in c if 'Unnamed' not in str(a)) for c in x.columns]
d=x[x['State']=='DC'];f=lambda k:pd.to_numeric(d[k]).values
D=pd.DataFrame({'y':d.Year.astype(int).values,'m':d.Month.astype(int).values,'res':f('RESIDENTIAL|Sales|Megawatthours'),'nr':f('COMMERCIAL|Sales|Megawatthours')+f('INDUSTRIAL|Sales|Megawatthours')}).sort_values(['y','m'])
n=pd.read_csv(sys.argv[2],header=None,usecols=[1,2,3],names=['d','e','v'],low_memory=False);n=n[n.e.isin(['TMIN','TMAX'])];n['v']=pd.to_numeric(n.v)*.18+32;n['d']=pd.to_datetime(n.d.astype(str),errors='coerce')
p=n.pivot_table(index='d',columns='e',values='v');t=(p.TMIN+p.TMAX)/2;w=pd.DataFrame({'h':(60-t).clip(lower=0),'c':(t-65).clip(lower=0)}).resample('MS').sum().loc['2009':]
w=.5*w+.5*w.shift(1);w['y']=w.index.year;w['m']=w.index.month;D=D.merge(w,on=['y','m']);D['days']=pd.to_datetime(dict(year=D.y,month=D.m,day=1)).dt.days_in_month
X=lambda y:D[D.y==y][['days','h','c']].values.astype(float)
out=[]
for k in('res','nr'):
  a=lambda y:D[D.y==y][k].values.astype(float)
  for Y in range(2013,2026):
    tr=[Y-3,Y-2,Y-1];b=np.linalg.lstsq(np.vstack([X(y) for y in tr]),np.concatenate([a(y) for y in tr]),rcond=None)[0]
    P={'persist':a(Y-1),'wn_persist':a(Y-1)*(X(Y)@b)/(X(Y-1)@b),'degree_day_3y':X(Y)@b}
    A=a(Y)
    for m,v in P.items():out.append((k,Y,m,(v.sum()/A.sum()-1)*100,abs(v/A-1).mean()*100))
o=pd.DataFrame(out,columns=['class','year','method','annual','monthly'])
print(o.pivot_table(index=['class','year'],columns='method',values=['annual','monthly']).round(1).to_string())
z=o[~o.year.isin([2020,2021])];z=z.assign(annual=z.annual.abs());g=z.groupby(['class','method'])[['annual','monthly']]
print('excluding 2020-21: median, max');print(g.agg(['median','max']).round(1))
