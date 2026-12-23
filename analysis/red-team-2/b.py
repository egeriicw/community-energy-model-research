import pandas as pd,numpy as np
d=pd.read_pickle('data/dc.pkl');d.columns=[c for c in d.columns]
f=lambda k:pd.to_numeric(d[k]).values
D=pd.DataFrame({'y':d['Year'].astype(int).values,'m':d['Month'].astype(int).values,'res':f('RESIDENTIAL|Sales|Megawatthours'),'cus':f('RESIDENTIAL|Customers|Count'),'nr':f('COMMERCIAL|Sales|Megawatthours')+f('INDUSTRIAL|Sales|Megawatthours')}).sort_values(['y','m'])
n=pd.read_csv('data/noaa.csv.gz',header=None,usecols=[1,2,3],names=['d','e','v'],low_memory=False);n=n[n.e.isin(['TMIN','TMAX'])];n['v']=pd.to_numeric(n.v)*.18+32;n['d']=pd.to_datetime(n.d.astype(str),errors='coerce')
p=n.pivot_table(index='d',columns='e',values='v');t=(p.TMIN+p.TMAX)/2;w=pd.DataFrame({'h':(60-t).clip(lower=0),'c':(t-65).clip(lower=0)}).resample('MS').sum().loc['2009':]
w=.5*w+.5*w.shift(1);w['y']=w.index.year;w['m']=w.index.month;D=D.merge(w,on=['y','m'])
D['days']=pd.to_datetime(dict(year=D.y,month=D.m,day=1)).dt.days_in_month
def fit(k,ys,per=False):
    q=D[D.y.isin(ys)];X=q[['days','h','c']].values.astype(float);Y=(q[k]/(q.cus if per else 1)).values;b=np.linalg.lstsq(X,Y,rcond=None)[0];return b
def pr(b,y,per=False):
    q=D[D.y==y];r=q[['days','h','c']].values@b;return r*(q.cus.values if per else 1)
for k in('res','nr'):
    a=lambda y:D[D.y==y][k].values
    print(k,{y:round(a(y).sum()/1e6,3) for y in range(2018,2026)})
    print(' naive last year -> 2025: annual %.1f%%, monthly MAPE %.1f%%, max %.1f%%'%((a(2024).sum()/a(2025).sum()-1)*100,abs(a(2024)/a(2025)-1).mean()*100,abs(a(2024)/a(2025)-1).max()*100))
    b=fit(k,[2022,2023,2024]);x=pr(b,2025);print(' degree-day only 22-24 -> 2025 annual %.1f%% monthly %.1f%%'%((x.sum()/a(2025).sum()-1)*100,abs(x/a(2025)-1).mean()*100))
    b=fit(k,[2022,2023,2024,2025]);x=pr(b,2018);print(' today total at 2018 weather %.3f TWh vs actual 2018 %.3f: %.1f%%'%(x.sum()/1e6,a(2018).sum()/1e6,(x.sum()/a(2018).sum()-1)*100))
b=fit('res',[2022,2023,2024,2025],True);x=pr(b,2018,True);print('res per-customer 22-25 x 2018 customers at 2018 weather: %.3f, %.1f%%'%(x.sum()/1e6,(x.sum()/D[D.y==2018].res.sum()-1)*100))
