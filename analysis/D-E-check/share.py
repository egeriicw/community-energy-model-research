"""Check re-derivation of DC share of PEP zone: own loss treatments, DST alignment, per-hour residuals. Summaries only."""
import pandas as pd,numpy as np,glob
S='/tmp/claude-0/s/105343616819/scratchpad/'
L=[]
for f in sorted(glob.glob(S+'data-E/raw/e930/*.csv')):
    d=pd.read_csv(f,dtype=str); L.append(d[(d['Balancing Authority']=='PJM')&(d['Sub-Region']=='PEP')])
d=pd.concat(L); print(d.columns.tolist()); print(d.iloc[0].to_dict())
f='%m/%d/%Y %I:%M:%S %p'
d['utc']=pd.to_datetime(d['UTC Time at End of Hour'],format=f); d['loc']=pd.to_datetime(d['Local Time at End of Hour'],format=f)
d['pep']=pd.to_numeric(d['Demand (MW)'].str.replace(',',''),errors='coerce')
print('dup utc',d.utc.duplicated().sum(),'dup local',d['loc'].duplicated().sum()); print('offset hrs',((d.utc-d['loc']).dt.total_seconds()/3600).value_counts().to_dict())
print('utc gaps',(d.sort_values('utc').utc.diff().dt.total_seconds()/3600).value_counts().head(6).to_dict(),'missing',d.pep.isna().sum())
d=d.drop_duplicates('utc').sort_values('utc'); d.to_pickle(S+'check-DE/pep.pkl')
q=d.set_index('utc').pep; o=q[(q<1500)|(q>7000)]; print('outliers',o.to_string()[:1500])
c=pd.read_csv(S+'pepco-supplier/data/dc.csv'); c.columns=[x.strip() for x in c.columns]
print(c.groupby('SERVICE TYPE').size().to_dict(),'dup',c.duplicated(['Date','SERVICE TYPE']).sum())
l=c.melt(id_vars=['Date','SERVICE TYPE'],value_vars=[x for x in c if x.startswith('HOUR')],value_name='kwh'); l['h']=l.variable.str[5:].astype(int); l['kwh']=pd.to_numeric(l.kwh.astype(str).str.replace(',',''),errors='coerce')
p=l.pivot_table(index=['Date','h'],columns='SERVICE TYPE',values='kwh').reset_index(); p['loc']=pd.to_datetime(p.Date)+pd.to_timedelta(p.h,unit='h')
p['mw']=p[['LARGE','RESIDENTIAL','SMALL']].sum(axis=1,min_count=3)/1000
p['e']=(1.0572*(p.RESIDENTIAL+p.SMALL)+1.0472*p.LARGE)/1000
# 2011 peak factors: DC meter 2281.372, gen 2461.642 total
p.to_pickle(S+'check-DE/dc.pkl')
m=p.merge(d.drop_duplicates('loc')[['loc','pep']],on='loc').dropna(subset=['mw','pep']); m['y']=(m['loc']-pd.Timedelta(hours=1)).dt.year; m['mo']=(m['loc']-pd.Timedelta(hours=1)).dt.month
m['s']=m.e/m.pep; print('dropped share<.2 or >.65:',((m.s<.2)|(m.s>.65)).sum()); print(m[(m.s<.2)|(m.s>.65)].groupby('y').size().to_dict())
g=m[(m.s>.2)&(m.s<.65)]
a=g.groupby('y')[['mw','e','pep']].sum(); a['s']=a.e/a.pep; a['s_meter']=a.mw/a.pep; print(a)
print('all hours',m.e.sum()/m.pep.sum())
# lag by season
for nm,mm in (('winter',[12,1,2]),('summer',[6,7,8])):
  for lag in(-1,0,1):
    b=p.copy(); b['loc']+=pd.Timedelta(hours=lag); b=b.merge(d.drop_duplicates('loc')[['loc','pep']],on='loc').dropna(subset=['mw','pep']); b=b[b['loc'].dt.month.isin(mm)&(b.pep>1500)&(b.mw<2600)]
    # corr of hourly diffs
    x=b.sort_values('loc'); print(nm,lag,round(x.mw.corr(x.pep),4),round(x.mw.diff().corr(x.pep.diff()),4))
# error from fixed share
for y in range(2021,2027):
    h=g[g.y==y]; k=h.e.sum()/h.pep.sum(); r=k*h.pep-h.e; top=h.nlargest(100,'e'); tz=h.nlargest(100,'pep')
    print(y,'k',round(k,4),'hourly MAPE',round((r.abs()/h.e).mean(),4),'CVRMSE',round((r**2).mean()**.5/h.e.mean(),4),'p95 abs',round((r.abs()/h.e).quantile(.95),3),'bias top100 DC hrs',round((r.loc[top.index]/top.e).mean(),3),'bias top100 zone hrs',round((r.loc[tz.index]/tz.e).mean(),3),'DC peak est',round(k*h.pep.max()),'act',round(h.e.max()),h.loc[h.e.idxmax(),'loc'])
h=g[g.y>=2022]; print(h.groupby('mo').apply(lambda x:x.e.sum()/x.pep.sum()).round(3).to_dict()); print(h.groupby('h').apply(lambda x:x.e.sum()/x.pep.sum()).round(3).to_dict())
print(g[g.y==2021].groupby('mo').apply(lambda x:pd.Series(dict(s=x.e.sum()/x.pep.sum(),dc=x.e.mean(),pep=x.pep.mean()))).round(3)); print(g[g.y==2022].groupby('mo').apply(lambda x:pd.Series(dict(s=x.e.sum()/x.pep.sum(),dc=x.e.mean(),pep=x.pep.mean()))).round(3))
# month x hour table model, leave-one-year-out
g=g.copy(); g['we']=g['loc'].dt.dayofweek>=5
for y in range(2022,2027):
    tr=g[(g.y!=y)&(g.y>=2022)]; te=g[g.y==y]; T=tr.groupby(['mo','h','we'])[['e','pep']].sum(); T=(T.e/T.pep).rename('k'); te=te.join(T,on=['mo','h','we']); r=te.k*te.pep-te.e; tz=te.nlargest(20,'e')
    print('table model',y,'MAPE',round((r.abs()/te.e).mean(),4),'energy bias',round(r.sum()/te.e.sum(),4),'top20 DC hrs bias',round((r.loc[tz.index]/tz.e).mean(),4),'worst',round((r.loc[tz.index]/tz.e).min(),3))
