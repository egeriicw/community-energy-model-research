import sys;sys.path.insert(0,'code')
from lib import *
for y in (2018,2019,2022,2023,2024):print(y,'days',DD[y]['n'].sum(),'HDD65',round((DD[y]['H'][25]*DD[y]['n']).sum()),'CDD65',round((DD[y]['C'][25]*DD[y]['n']).sum()))
d=load();x=d[(d.REPORTINGYEAR==2023)]
x=x[x[E].gt(0).all(axis=1)&(x.A>0)];x=x.drop_duplicates('PID');x['eui']=x.el/x.A
print(len(x));lo,hi=1,400
x=x[(x.eui>lo)&(x.eui<hi)];print('screened',len(x))
R=[]
z=d[(d.REPORTINGYEAR==2024)].drop_duplicates('PID').set_index('PID')
act=[];pr=[];nv=[]
for _,r in x.iterrows():
  f=fit(r[E].values,2023);o=dict(PID=r.PID,T=r['T'],A=r.A,el=r.el,kind=f['kind'],r2=f['r2'],cv=f['cv'],base=f['base'],heat=f['heat'],cool=f['cool'],TH=f['TH'],TC=f['TC'])
  if r.PID in z.index and (z.loc[r.PID,E]>0).all():
    a=z.loc[r.PID,E].values.astype(float);p=pred(f,2024);s=r[E].values.astype(float)
    o.update(cv24=np.sqrt(((a-p)**2).mean())/a.mean(),bias24=p.sum()/a.sum()-1,nv=np.sqrt(((a-s)**2).mean())/a.mean());act.append(a);pr.append(p);nv.append(s)
  R.append(o)
R=pd.DataFrame(R);R.to_pickle('data/elfit.pkl')
print('ELEC models',R.kind.value_counts(normalize=True).round(3).to_dict());print(R[['r2','cv','cv24','bias24','nv']].describe(percentiles=[.1,.25,.5,.75,.9]).round(3))
print('share cv<15%',(R.cv<.15).mean(),'r2>0.7',(R.r2>.7).mean())
t=R.groupby('T').agg(n=('el','size'),el=('el','sum'),b=('base','sum'),h=('heat','sum'),c=('cool','sum'),r2=('r2','median'),cv=('cv','median'))
for k in 'bhc':t[k]=(t[k]/t.el).round(3)
print(t.sort_values('el',ascending=False).head(12).round(3));print('all',(R[['base','heat','cool']].sum()/R.el.sum()).round(3).to_dict())
a=np.array(act);p=np.array(pr);n=np.array(nv);r=a.sum(1)
ok=(p.sum(1)/r<2)&(p.sum(1)/r>.5);print('2024 matched',len(a),'within factor2',ok.sum())
for nm,m in (('all',ok|True),('ok',ok)):
  A=a[m].sum(0);P=p[m].sum(0);S=n[m].sum(0);print(nm,'agg CV',np.sqrt(((A-P)**2).mean())/A.mean(),'bias',P.sum()/A.sum()-1,'maxabs',np.abs(P/A-1).max(),(P/A-1).round(3),'naive cv',np.sqrt(((A-S)**2).mean())/A.mean())
# gas
g=d[(d.REPORTINGYEAR==2023)&(d.A>0)].drop_duplicates('PID');g=g[g[G].notna().all(axis=1)&(g.ga/g.A>.5)&(g.ga/g.A<300)]
Q=[]
for _,r in g.iterrows():
  f=fit(r[G].values,2023,'g');Q.append(dict(PID=r.PID,T=r['T'],ga=r.ga,kind=f['kind'],r2=f['r2'],cv=f['cv'],base=f['base'],heat=f['heat'],TH=f['TH']))
Q=pd.DataFrame(Q);Q.to_pickle('data/gasfit.pkl')
print('GAS',len(Q),Q.kind.value_counts(normalize=True).round(3).to_dict());print(Q[['r2','cv']].describe().round(3));print((Q[['base','heat']].sum()/Q.ga.sum()).round(3).to_dict())
t=Q.groupby('T').agg(n=('ga','size'),ga=('ga','sum'),h=('heat','sum'),r2=('r2','median'));t.h/=t.ga;print(t.sort_values('ga',ascending=False).head(8).round(3))
