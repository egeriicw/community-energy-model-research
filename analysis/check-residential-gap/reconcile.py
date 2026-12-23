"""Decompose library vs utility gap. Usage: python3 -I reconcile.py <base_dir>
K-1 figures typed from FC1176 filing PDF pp. 2084-2085 (Tables 10.1a, 10.1b)."""
import sys,numpy as np,pandas as pd
D=sys.argv[1]
x=pd.read_excel(D+'/eia/861m.xlsx',sheet_name='Monthly-States',header=[0,1,2]);x.columns=['|'.join(str(a) for a in c if 'Unnamed' not in str(a)) for c in x.columns]
d=x[x['State']=='DC'];M=pd.DataFrame({'y':d.Year.astype(int),'m':d.Month.astype(int),'s':pd.to_numeric(d['RESIDENTIAL|Sales|Megawatthours'])/1e3,'c':pd.to_numeric(d['RESIDENTIAL|Customers|Count'])}).sort_values(['y','m'])
S=M.groupby('y').s.sum();C=M.groupby('y').c.mean()
K={2017:(267548,54758,2130.071,301.200),2018:(273633,54416,2187.619,295.032),2019:(281192,54029,2206.376,284.482),2020:(289503,53583,2262.395,278.947),2021:(297377,53193,2292.238,265.832),2022:(305510,52647,2263.894,256.006),2023:(313091,52389,2387.121,269.485),2024:(320070,52062,2400.407,264.029),2025:(327022,51735,2413.167,256.492)}
print('yr  EIAcust-R  units  EIA GWh  K1 GWh  R/EIA (R+M)/EIA  EIA/cust EIA/unit K1/unit R/cust MMA/unit')
for k,(a,m,r,q) in K.items():print(k,round(C[k]-a),a+m,round(S[k]),round(r+q),round(r/S[k],3),round((r+q)/S[k],3),round(S[k]*1e6/C[k]),round(S[k]*1e6/(a+m)),round((r+q)*1e6/(a+m)),round(r*1e6/a),round(q*1e6/m))
t=range(2017,2023);print('2017-22 sums: EIA %.0f R %.0f R+MMA %.0f'%(sum(S[k] for k in t),sum(K[k][2] for k in t),sum(K[k][2]+K[k][3] for k in t)))
z=pd.read_csv(D+'/rs/r25_18.csv.gz',low_memory=False).dropna(subset=['weight']);print('rows',len(z))
e='out.electricity.total.energy_consumption..kwh';w=z.weight.iloc[0];n=len(z);kw=z[e];occ=z['in.vacancy_status']=='Occupied'
L=n*w;E=kw.sum()*w/1e6;kl=kw.mean();se=kw.std()/n**.5;print('lib',L,E,kl,'SE',se,'%.1f%%'%(100*se/kl),'occ',kw[occ].mean(),'vac GWh',kw[~occ].sum()*w/1e6)
for nm,T in(('EIA',S[2018]),('K-1',K[2018][2]+K[2018][3])):
  u=sum(K[2018][:2]);ku=T*1e6/u
  print('2018',nm,'gap %.0f = count %.0f + per-home %.0f; ratio per home %.3f (SE %.3f) total %.3f count %.3f'%(E-T,(L-u)*ku/1e6,(kl-ku)*L/1e6,kl/ku,se/ku,E/T,L/u))
  uo=occ.sum()*w;print('   occupied-only if vacant homes hold no account: lib occ units/billed %.3f, occ kWh/billed %.3f'%(uo/u,kw[occ].mean()/ku))
print('customers walk: 319665-274613 =',round(L-C[2018]),'= MMA 54416 - EIA-over-R',round(C[2018]-273633),'- shortfall',round(328049-L))
mf=z['in.geometry_building_type_recs'].str.contains('5\\+');rent=z['in.tenure'].astype(str).str.contains('Rent')
print('5+ units',mf.sum()*w,kw[mf].mean(),'renters 5+',(mf&rent).sum()*w,kw[mf&rent].mean())
print(z['in.hvac_has_shared_system'].value_counts()*w)
eu=lambda s:[c for c in z if c.startswith('out.electricity.'+s) and '.energy_consumption..' in c]
cool=z[eu('cooling')].sum(axis=1);heat=z[eu('heating')].sum(axis=1);
for v,g in z.groupby('in.hvac_has_shared_system'):print(v,'cool GWh',round(cool[g.index].sum()*w/1e6),'heat GWh',round(heat[g.index].sum()*w/1e6),'total',round(kw[g.index].sum()*w/1e6))
# weather normalisation: EIA month ~ days,HDD60,CDD65 with 50/50 billing lag
p=pd.read_csv(D+'/eia/noaa.csv.gz',header=None,usecols=[1,2,3],names=['d','e','v'],low_memory=False);p=p[p.e.isin(['TMIN','TMAX'])];p['v']=pd.to_numeric(p.v)*.18+32;p['d']=pd.to_datetime(p.d.astype(str),errors='coerce')
p=p.pivot_table(index='d',columns='e',values='v');t=(p.TMIN+p.TMAX)/2;W=pd.DataFrame({'h':(60-t).clip(lower=0),'c':(t-65).clip(lower=0)}).resample('MS').sum().loc['2009':'2026-10']
print('HDD60/CDD65',W.groupby(W.index.year).sum().round(0).loc[[2012,2018,2023,2024,2025]].to_dict('index'))
B=.5*W+.5*W.shift(1)
for q in(W,B):q['y']=q.index.year;q['m']=q.index.month
for f in(M,):f['days']=pd.to_datetime(dict(year=f.y,month=f.m,day=1)).dt.days_in_month
A=M.merge(B.rename(columns={'h':'hh','c':'cc'}),on=['y','m'])
w18=B[B.y==2018][['h','c']].sum()
def pred(yrs):
  g=A[A.y.isin(yrs)];X=g[['days','hh','cc']].values.astype(float);b=np.linalg.lstsq(X,g.s.values,rcond=None)[0];return b@np.array([365,*w18])
sol=pd.concat([pd.read_excel(f'{D}/solar/s{y}.xlsx',sheet_name='Monthly Totals- States',header=None) for y in(2018,2023,2024,2025)]);sol=sol[sol[2]=='DC'];G=pd.to_numeric(sol[8]).groupby(sol[0].astype(int)).sum()/1e3;print('res solar GWh',G.round(1).to_dict())
for k in(2018,2023,2024,2025):
  u=C[k]+K[k][1] if k>2022 else sum(K[k][:2]);P=pred([k]);print(k,'units %.0f actual %.0f at-2018-weather %.0f per unit act %.0f norm %.0f | library/: per unit act %.3f norm %.3f, +solar norm %.3f; factor per unit norm %.2f, total norm %.2f, +solar per unit %.2f'%(u,S[k],P,S[k]*1e6/u,P*1e6/u,kl/(S[k]*1e6/u),kl/(P*1e6/u),kl/((P+G[k])*1e6/u),P*1e6/u/kl,P/E,(P+G[k])*1e6/u/kl))
P=pred([2022,2023,2024,2025]);u=C[2025]+51735;print('pooled 22-25 at 2018 weather %.0f; total factor %.2f per-unit factor %.2f'%(P,P/E,P*1e6/u/kl))
