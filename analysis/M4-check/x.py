import pandas as pd,numpy as np
D='/tmp/claude-0/s/105343616819/scratchpad/check-M4/data/'
a=pd.read_parquet(D+'amy2018.meta.parquet').reset_index().set_index('bldg_id')
i=pd.read_parquet(D+'ind15.parquet');i.columns=i.columns.astype(int);H=i.values.astype(float).T.reshape(1265,-1,4).sum(2);a=a.loc[i.columns]
t=pd.date_range('2018',periods=8760,freq='h');wi=np.isin(t.month,[12,1,2]);su=np.isin(t.month,[6,7,8,9])
rng=np.random.default_rng(5)
# unmet: does top-10-day-average peak reduce sampling spread at n=100,300?
def q(v): 
    d=v.reshape(365,24).max(1);m=t[::24].month;return np.sort(d[np.isin(m,[12,1,2])])[-10:].mean(),np.sort(d[np.isin(m,[6,7,8,9])])[-10:].mean()
f=q(H.mean(0))
for n in(100,300,1000):
    r=np.array([q(H[rng.integers(0,1265,n)].mean(0)) for _ in range(500)])/f-1
    print(n,'top10-day W,S',np.percentile(r*100,[2.5,97.5],0).round(0).tolist())
# setpoint contradictions share
def num(c): return pd.to_numeric(a[c].astype(str).str.extract(r'(\d+)')[0],errors='coerce').to_numpy()
h,c=num('in.heating_setpoint'),num('in.cooling_setpoint');print('share heating>cooling setpoint',(h>c).mean())
o=(a['in.vacancy_status']=='Occupied').to_numpy(dtype=bool);print('occupied',(h>c)[o].mean())
print('pre1940 share',(a['in.vintage']=='<1940').mean(),'pre1950',a['in.vintage'].isin(['<1940','1940s']).mean())
