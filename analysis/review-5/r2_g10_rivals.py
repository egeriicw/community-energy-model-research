"""Review 5: is the G10 bar (28%, 36%) strong, stable, runnable? python3 -I r2_g10_rivals.py"""
import pandas as pd, numpy as np
R='/home/user/community-energy-model-research/data/pepco-public/';A=R+'atlas/'
n=lambda s:pd.to_numeric(s,errors='coerce')
s=pd.read_csv(A+'substation_table.csv',dtype={'substation_no':str}); t=s[s.voltage_class=='13 kV']
y=t[(n(t.peak_mva_2025)>5)&n(t.customers_residential_2025).gt(0)].reset_index(drop=True)
Y=y.peak_mva_2025.values.astype(float); N=len(Y); rc=y.customers_residential_2025.values.astype(float); cc=y.customers_commercial_2025.values.astype(float)
print(y[['substation_no','substation_name','customers_residential_2025','customers_commercial_2025','peak_mva_2024','peak_mva_2025','map_check']].to_string())
f=pd.read_csv(A+'feeder_table.csv',dtype=str,keep_default_na=False); f=f[f.status.str.startswith('active')&(f.voltage_class=='13 kV')]
fc=np.array([(f.substation_no==k).sum() for k in y.substation_no],float)
one=np.ones(N)
def err(X,log=False):
    out=[]
    for i in range(N):
        k=np.arange(N)!=i; T=np.log(Y) if log else Y
        p=X[i]@np.linalg.lstsq(X[k],T[k],rcond=None)[0]; out.append(100*((np.exp(p) if log else p)/Y[i]-1))
    return np.array(out)
M={'average':np.c_[one],'customers+const':np.c_[one,rc,cc],'total customers+const':np.c_[one,rc+cc],'commercial only+const':np.c_[one,cc],
 'feeder count, no const':np.c_[fc],'feeder count+const':np.c_[one,fc]}
E={}
for k,X in M.items():
    e=err(X);E[k]=abs(e);print(f'{k:26s} median {np.median(abs(e)):.1f} mean {abs(e).mean():.1f} p90 {np.quantile(abs(e),.9):.0f} MAE_MVA {np.mean(abs(e*Y/100)):.1f}')
print('LOO median peak', np.median([abs(100*(np.median(np.delete(Y,i))/Y[i]-1)) for i in range(N)]))
rng=np.random.default_rng(1)
for k in E:
    B=np.array([np.median(E[k][rng.integers(0,N,N)]) for _ in range(5000)]); print(k,'90% interval of median',np.quantile(B,[.05,.95]).round(0))
ix=[rng.integers(0,N,N) for _ in range(5000)]
d=[np.median(E['average'][i])-np.median(E['customers+const'][i]) for i in ix]; print('gain of customers over average, 90%',np.quantile(d,[.05,.95]).round(1))
e=100*(y.forecast_mva_2027/y.peak_mva_2025-1);print('fc27',np.median(abs(e)),'last',np.median(abs(100*(y.peak_mva_2024/Y-1))))
mp=n(y.map_vs_measured_2025_pct); print('map',mp.describe())
print('=== feeder count from filings only (no map), 13 kV, and other checks')
g=pd.read_csv(A+'feeder_table_filings_only.csv',dtype=str,keep_default_na=False)
for lab,h in {'filings active 2025-26':g[g.status.str.startswith('active')],'filings active or probable':g[g.status.str.startswith(('active','prob'))]}.items():
    h=h[h.voltage_class=='13 kV']; c=np.array([(h.substation_no==k).sum() for k in y.substation_no],float); print(lab,c.astype(int))
    for nm,X in {'no const':np.c_[c],'const':np.c_[one,c]}.items():
        e=err(X); print('  ',nm,'median',round(np.median(abs(e)),1),'mean',round(abs(e).mean(),1),'MAE MVA',round(np.mean(abs(e*Y/100)),1))
print('all-source 13 kV feeder counts',fc.astype(int)); print('errors',dict(zip(y.substation_name,err(np.c_[fc]).round(0))))
cap=n(y.ferc_transformer_capacity_mva_2020).values; ok=~np.isnan(cap); print('ferc n',ok.sum(),'median', np.median([abs(100*(cap[i]*np.sum(cap[ok&(np.arange(N)!=i)]*Y[ok&(np.arange(N)!=i)])/np.sum(cap[ok&(np.arange(N)!=i)]**2)/Y[i]-1)) for i in np.where(ok)[0]]))
keep=~y.map_check.str.contains('do not use'); print('without Harvard, NRL: n',keep.sum(),'feeder-count median error',np.median(abs(err(np.c_[fc]))[keep]),'customers',np.median(E['customers+const'][keep]))
u=[np.median(E['customers+const'][i])-np.median(abs(err(np.c_[fc]))[i]) for i in ix]; print('gain of feeder count over customers 90%',np.quantile(u,[.05,.95]).round(1))
# peaks per 2024 same rule, stability
