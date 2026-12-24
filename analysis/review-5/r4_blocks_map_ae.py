"""Review 5: what two use blocks can and cannot say; map bias; AE share; tariff table vs filed ladder; supply dates"""
import pandas as pd, numpy as np
from math import erf,log,sqrt,exp
R='/home/user/community-energy-model-research/data/pepco-public/';A=R+'atlas/'
n=lambda s:pd.to_numeric(s,errors='coerce')
b=pd.read_csv(R+'B/billing_determinants_blocks_rad_2021_2022.csv');b=b[(b.rate_schedule=='R')&(b.year==2022)].pivot(index='month',columns='determinant',values='value')
Phi=lambda z:.5*(1+erf(z/sqrt(2)))
rng=np.random.default_rng(0)
print('month mean cap  LN sigma share>400 share>800 | gamma k share>400 share>800 | 10% zero-use + LN')
def ln(mean,cap,k=400):
    lo,hi=.05,3
    for _ in range(80):
        s=(lo+hi)/2; mu=log(mean)-s*s/2; e=mean*Phi((log(k)-mu-s*s)/s)+k*(1-Phi((log(k)-mu)/s)); lo,hi=(s,hi) if e>cap else (lo,s)
    return s,1-Phi((log(400)-mu)/s),1-Phi((log(800)-mu)/s)
def gm(mean,cap):
    lo,hi=.2,30
    for _ in range(40):
        k=(lo+hi)/2; x=np.random.default_rng(0).gamma(k,mean/k,200000); e=np.minimum(x,400).mean(); lo,hi=(k,hi) if e<cap else (lo,k)
    return k,(x>400).mean(),(x>800).mean()
for m in (1,4,7,10):
    r=b.loc[m]; C=r['Customers']; mean=r['Total kWh']/C; cap=r['1st 400 kWh']/C; z=ln(mean/.9,cap/.9); print(m,round(mean),round(cap),[round(float(v),2) for v in ln(mean,cap)],[round(float(v),2) for v in gm(mean,cap)],[round(float(v)*(1 if i==0 else .9),2) for i,v in enumerate(z)])
s=pd.read_csv(A+'substation_table.csv',dtype={'substation_no':str}); t=s[(s.voltage_class=='13 kV')&~s.map_check.astype(str).str.contains('do not use')]
for y in(2024,2025):
    q=t[n(t[f'peak_mva_{y}'])>5]; e=100*(n(q.map_forecast_2027_peak_mw)/n(q[f'peak_mva_{y}'])-1).dropna(); print(y,len(e),'med abs',round(e.abs().median(),1),'median bias',round(e.median(),1),'mean',round(e.mean(),1),'total',round(100*(n(q.map_forecast_2027_peak_mw).sum()/n(q[f'peak_mva_{y}']).sum()-1),1),'range',e.min().round(),e.max().round(),'within15',(e.abs()<=15).sum())
m=pd.read_csv(R+'B/monthly_billing_determinants_2009_2023.csv'); print(m.rate_schedule.unique()[:25]); q=m[(m.metric=='customers')&m.year.isin([2009,2017,2018,2022])]; print(q.groupby(['year','rate_schedule']).value.mean().round().to_string()[:3500])
t=pd.read_csv(A+'tariff_table.csv',low_memory=False); g=t[(t.schedule=='R')&(t.part=='distribution')&(t.effective_from=='2025-01-01')].set_index(['charge','season']).value; c=g.loc[('customer charge','all year')]+400*g.loc[('energy, first 400 kWh','all year')]; su=c+214*g.loc[('energy, above first block','summer')]; wi=c+214*g.loc[('energy, above first block','winter')]
print('2025, 614 kWh: summer',su,'winter',wi,'5/7 weighted',(5*su+7*wi)/12,'4/8',(4*su+8*wi)/12,'filed 32.16'); print(t.groupby('part').effective_from.agg(['min','max']))
