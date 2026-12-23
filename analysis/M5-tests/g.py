import pandas as pd,numpy as np
x=pd.read_pickle('data/x.pkl')
print('GWh',x.el.sum()/3.412e6,'area Msf',x.A.sum()/1e6)
w=x[x['T']=='Wastewater Treatment Plant'];print(w[['PROPERTYNAME','ward','A','eui']],w.p/w.el-1)
for nm,z in(('all',x),('excl WWTP',x[x['T']!='Wastewater Treatment Plant'])):
  g=z.groupby('ward').agg(n=('el','size'),el=('el','sum'),p=('p','sum'));g['e']=(g.p/g.el-1).round(3);print(nm,g[['n','e']].T.to_string())
s=x.sort_values('el',ascending=False).el;print('top1%',s.head(27).sum()/s.sum(),'top 5%',s.head(134).sum()/s.sum(),'top10%',s.head(268).sum()/s.sum())
e=x.groupby('T2').agg(n=('el','size'),el=('el','sum'),A=('A','sum'));e['agg']=e.el/e.A;e['med']=x.groupby('T2').eui.median();e['p25']=x.groupby('T2').eui.quantile(.25);e['p75']=x.groupby('T2').eui.quantile(.75);print(e.sort_values('el',ascending=False)[['n','agg','med','p25','p75']].head(8).round(1))
