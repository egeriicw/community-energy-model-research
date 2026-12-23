"""Can the class-curve weather fit pass its own test, and does it hold in colder weather?
Reads the Pepco class table from a LOCAL folder outside the repository; prints errors and ratios only, no load values.
Usage: python3 -I s5_curve_peak.py pepco_csv_dir noaa.csv.gz"""
import sys,csv,numpy as np,pandas as pd
f=lambda s:float(s.replace(',','')) if s.strip() else np.nan
R=[]
for y in range(2021,2027):
  for r in list(csv.reader(open(f'{sys.argv[1]}/dc{y}.csv')))[1:]:R.append((pd.Timestamp(r[0]),r[2],[f(v) for v in r[3:27]]))
d=pd.DataFrame(R,columns=['d','c','h']);H=np.array(d.h.tolist());H[H==0]=np.nan;d['pk']=np.nanmax(H,axis=1)/1e3;d['en']=np.nansum(H,axis=1)/1e6
n=pd.read_csv(sys.argv[2],header=None,usecols=[1,2,3],names=['d','e','v'],low_memory=False);n=n[n.e.isin(['TMIN','TMAX'])];n['v']=pd.to_numeric(n.v)*.18+32;n['d']=pd.to_datetime(n.d.astype(str),errors='coerce')
t=n.pivot_table(index='d',columns='e',values='v').loc['2017':];t['m']=(t.TMIN+t.TMAX)/2;t['l']=t.m.shift(1)
def X(i):
  q=t.loc[i];h=lambda s,k:(k-s).clip(lower=0).values;c=lambda s,k:(s-k).clip(lower=0).values
  s=np.sin(2*np.pi*i.dayofyear/365);co=np.cos(2*np.pi*i.dayofyear/365)
  return np.column_stack([np.ones(len(i)),i.dayofweek>=5,s,co,h(q.m,60),h(q.m,40),c(q.m,65),c(q.m,75),h(q.l,60),c(q.l,65)]).astype(float)
win=lambda i:i.month.isin([12,1,2]);smr=lambda i:i.month.isin([6,7,8,9])
top=lambda i,v,m:np.sort(v[m(i)])[-10:].mean()
d=d[d.d.isin(t.dropna(subset=['m','l']).index)]
P=d.pivot_table(index='d',columns='c',values=['pk','en'])
CU={2021:298337,2022:306464,2023:312981,2024:318780,2025:324762,2026:326795}  # EIA-861M customers; loads are fitted per customer
classes={'RES':'RESIDENTIAL'}
for lab,k in classes.items():
  cu=np.array([CU[y] for y in P.index.year]);pk=P['pk'][k]/cu;en=P['en'][k]/cu
  def fit(ys,v):i=v.index[v.index.year.isin(ys)];return np.linalg.lstsq(X(i),v[i].values,rcond=None)[0]
  for tr,te in(([2023],2025),([2023],2026),([2025],2023),([2023,2025],2026),([2023,2025],2022)):
    b=fit(tr,pk);be=fit(tr,en);i=pk.index[pk.index.year==te];a=pk[i].values;p=X(i)@b;base=pk[pk.index.year==tr[-1]];bi=base.index
    ea=en[i].sum();ep=(X(i)@be).sum()
    print(lab,'fit',tr,'->',te,'summer top10 %+.1f%% winter %+.1f%% energy %+.1f%% | naive copy of fit year: summer %+.1f%% winter %+.1f%%'%tuple(100*(v-1) for v in(top(i,p,smr)/top(i,a,smr),top(i,p,win)/top(i,a,win),ep/ea,top(bi,base.values,smr)/top(i,a,smr),top(bi,base.values,win)/top(i,a,win))))
  b=fit([2023,2025],pk);i=pd.date_range('2018-01-01','2018-12-31');p=X(i)@b
  mw=i.month.isin([11,12,1,2,3,4,5]);print(lab,'2018-weather max winter/summer ratio (tariff seasons): predicted %.2f; Exhibit E-12 chart, read by eye, 550/560 = %.2f'%(p[mw].max()/p[~mw].max(),550/560));print('  days in fit colder (daily mean) than',round(t.loc[pk.index[pk.index.year.isin([2023,2025])]].m.min(),1),'F: 2018 has',int((t.loc['2018'].m<t.loc[pk.index[pk.index.year.isin([2023,2025])]].m.min()).sum()))
# Direct test of cold extrapolation: fit without any day whose minimum is below 15F, then predict those days
q=t.loc['2020-03-01':];cold=q[q.TMIN<15];print('days with minimum below 15F since the page starts:',{str(a.date()):round(b,1) for a,b in cold.TMIN.items()})
for lab,ks in(('RES',['RESIDENTIAL']),('NONRES',['SMALL','LARGE']),('TOTAL',['RESIDENTIAL','SMALL','LARGE'])):
  if lab=='RES':v=pk
  else:
    z=d[d.c.isin(ks)];HH=np.array(z.h.tolist());g=pd.DataFrame(HH,index=z.d).groupby(level=0).sum();v=g.max(axis=1)/1e3
  u=v[(v.index.year.isin([2022,2023,2025,2026]))];tr=u[t.loc[u.index].TMIN>=15];te=u[t.loc[u.index].TMIN<15];b=np.linalg.lstsq(X(tr.index),tr.values,rcond=None)[0]
  e=(X(te.index)@b)/te.values-1;print(lab,'n cold days',len(te),'error on daily peak: mean %+.1f%%, range %+.1f%% to %+.1f%%'%(e.mean()*100,e.min()*100,e.max()*100),'| days',[str(a.date()) for a in te.index])
b=np.linalg.lstsq(X(pk.index[pk.index.year.isin([2022,2023,2025,2026])]),pk[pk.index.year.isin([2022,2023,2025,2026])].values,rcond=None)[0];p=X(i)@b
print('2018 ratio with 2022 and 2026 added: %.2f; coldest daily mean in fit %.1f, 2018 %.1f'%(p[mw].max()/p[~mw].max(),t.loc[pk.index[pk.index.year.isin([2022,2023,2025,2026])]].m.min(),t.loc['2018'].m.min()))
# Test design proposed in the specification: fit 2022-2023 (reaches 9F), test 2025 and Jan-Feb 2026 at equal energy
for lab,ks in(('RES',['RESIDENTIAL']),('NONRES',['SMALL','LARGE'])):
  z=d[d.c.isin(ks)];g=pd.DataFrame(np.array(z.h.tolist()),index=z.d).groupby(level=0).sum();pp=g.max(axis=1)/1e3;ee=g.sum(axis=1)/1e6
  for tr,(a0,a1),nm in(([2022,2023],('2025-01-01','2025-12-31'),'2025'),([2022,2023],('2026-01-01','2026-02-28'),'Jan-Feb 2026'),([2023],('2025-01-01','2025-12-31'),'2025')):
    s=pp.index.year.isin(tr);bp=np.linalg.lstsq(X(pp.index[s]),pp[s].values,rcond=None)[0];be=np.linalg.lstsq(X(pp.index[s]),ee[s].values,rcond=None)[0]
    i=pp.loc[a0:a1].index;sc=ee[i].sum()/(X(i)@be).sum();p=X(i)@bp*sc;a=pp[i].values
    ly=pp.index[pp.index.year==tr[-1]];ly=ly[(ly.month<=2)] if '2026' in nm else ly;cs=ee[i].sum()/len(i)/(ee[ly].sum()/len(ly));cp=pp[ly].values*cs
    f2=lambda m:(top(i,p,m)/top(i,a,m)-1)*100;n2=lambda m:(top(ly,cp,m)/top(i,a,m)-1)*100
    print('EQUAL ENERGY',lab,'fit',tr,'->',nm,'winter fit %+.1f%% copy %+.1f%%'%(f2(win),n2(win)),'' if '2026' in nm else '| summer fit %+.1f%% copy %+.1f%%'%(f2(smr),n2(smr)),'| energy scale %.3f'%sc)
