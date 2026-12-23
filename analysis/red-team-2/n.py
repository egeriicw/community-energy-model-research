import pandas as pd
n=pd.read_csv('data/noaa.csv.gz',header=None,usecols=[1,2,3],names=['d','e','v'],skiprows=0,low_memory=False)
n=n[n.e.isin(['TMIN','TMAX'])];n['v']=pd.to_numeric(n.v)/10*9/5+32;n['d']=pd.to_datetime(n.d.astype(str),errors='coerce')
p=n.pivot_table(index='d',columns='e',values='v');p['hdd']=(65-(p.TMIN+p.TMAX)/2).clip(lower=0);p['cdd']=((p.TMIN+p.TMAX)/2-65).clip(lower=0)
g=p.groupby(p.index.year);print(pd.DataFrame({'min':g.TMIN.min(),'max':g.TMAX.max(),'hdd':g.hdd.sum(),'cdd':g.cdd.sum(),'n':g.TMIN.count()}).loc[2015:].round(0))
q=g.TMIN.min().loc[1994:2024];print((q<q[2024]).sum(),(q<=10).sum(),q.quantile(.1))
print(p.TMIN[p.index.year.isin([2018,2023,2025])].groupby(p.index[p.index.year.isin([2018,2023,2025])].year).nsmallest(6))
