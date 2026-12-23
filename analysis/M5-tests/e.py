import sys;sys.path.insert(0,'code')
from lib import *
d=load();fr={}
for y in (2022,2023,2024):
  x=d[(d.REPORTINGYEAR==y)&(d.A>0)].drop_duplicates('PID');x=x[x[E].gt(0).all(axis=1)&(x.el/x.A).between(1,400)]
  q=[];
  for _,r in x.iterrows():
    f=fit(r[E].values,y);t=f['base']+f['heat']+f['cool'];q.append((r.PID,f['base']/t,f['heat']/t,f['cool']/t,r.el))
  q=pd.DataFrame(q,columns=['PID','b','h','c','el']).set_index('PID');fr[y]=q
  D=DD[y];n=D['n'];X=np.array([np.ones(12),D['H'][20],D['C'][30]]).T;tot=np.zeros(3)
  from scipy.optimize import nnls
  for _,r in x.iterrows():
    u=r[E].values.astype(float)/n;p,_=nnls(X*np.sqrt(n)[:,None],u*np.sqrt(n));tot+=p*(X*n[:,None]).sum(0)
  print(y,len(q),'variable',[round((q[k]*q.el).sum()/q.el.sum(),3) for k in 'bhc'],'fixed 60/70',(tot/tot.sum()).round(3))
j=fr[2022].join(fr[2023],lsuffix='1',rsuffix='2',how='inner')
for k in 'bhc':print(k,'median abs change pts',(j[k+'1']-j[k+'2']).abs().median().round(3),'p90',(j[k+'1']-j[k+'2']).abs().quantile(.9).round(3),'r',j[k+'1'].corr(j[k+'2']).round(2))
R=pd.read_pickle('data/elfit.pkl');c=R[(R['T']=='Multifamily Housing')&(R.kind=='HC')&R.r2.between(.955,.975)&R.A.between(80000,160000)&(R.heat/R.el).between(.12,.25)&(R.cool/R.el).between(.12,.25)&R.cv24.lt(.12)]
print(c.head(8).to_string())
r=c.iloc[0];z=d[(d.PID==r.PID)&(d.REPORTINGYEAR==2023)].iloc[0];z4=d[(d.PID==r.PID)&(d.REPORTINGYEAR==2024)].iloc[0]
f=fit(z[E].values,2023);D=DD[2023]
print(z.PID,z.SSL,z['T'],z.A,z.YEARBUILT,z.ga,f)
print('T',D['tm'].round(1));print('n',D['n']);print('kWh',(z[E].values.astype(float)/3.412).round(0));print('kWh/d',(z[E].values.astype(float)/3.412/D['n']).round(0));print('fit/d',(f['fit']/3.412).round(0));print('H',D['H'][f['bh']].round(1));print('C',D['C'][f['bc']].round(1));print('p kWh',np.array(f['p'])/3.412,'parts',f['base']/3412,f['heat']/3412,f['cool']/3412)
print('2024 act',z4[E].sum()/3412,'pred',pred(f,2024).sum()/3412,'2023',z.el/3412)
# normalise to normal-ish mean DD of 2018-24
g=[];
for y in (2018,2019,2020,2021,2022,2023,2024):
  g.append(pred(f,y).sum()/DD[y]['n'].sum()*365/3412)
print('normalized avg',np.mean(g),np.round(g,1))
