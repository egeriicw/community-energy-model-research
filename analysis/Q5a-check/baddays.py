"""Whole-day anomalies: class/profile daily ratio against 21-day median; and summer shape change of RDNS vs class"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/code')
from load import *; import numpy as np
Q={}
for y in range(2021,2027):
    for r in list(csv.reader(open(D+f'pf{y}.csv')))[1:]:
        if r[2] in('RDNS','RDSH','DCMMA','DCGT','DCND'): Q[dt.datetime.strptime(r[0],'%m/%d/%Y').date(),r[2]]=[f(x) or 0 for x in r[3:27]]
X=sales('dc20*.csv')
for s,c in(('RESIDENTIAL','RDNS'),('LARGE','DCGT'),('SMALL','DCND')):
    R={d:sum(v)/sum(Q[d,c]) for (d,k),v in X.items() if k==s and (d,c) in Q}
    ds=sorted(R); out=[]
    for i,d in enumerate(ds):
        m=np.median([R[x] for x in ds[max(0,i-10):i+11]]); q=R[d]/m-1
        if abs(q)>.12: out.append((str(d),round(100*q)))
    print(s,len(out),out[:60])
for d in(dt.date(2025,11,26),dt.date(2025,11,27),dt.date(2025,11,28),dt.date(2024,11,28),dt.date(2024,1,15),dt.date(2024,1,16),dt.date(2024,1,17),dt.date(2024,12,7)):
    print(d); 
    for s in('RESIDENTIAL','SMALL','LARGE'): print('  ',s,[round(x/1e3) for x in X[d,s]])
    print('   RDNS',[round(x,2) for x in Q[d,'RDNS']])
print('mean Jun-Aug shape, hours 10-23 (index to day mean)')
for y in range(2021,2027):
    for n,g in(('class',lambda d:X[d,'RESIDENTIAL']),('RDNS',lambda d:Q.get((d,'RDNS'))),('RDSH',lambda d:Q.get((d,'RDSH'))),('DCMMA',lambda d:Q.get((d,'DCMMA')))):
        V=[g(d) for d in sorted({d for d,k in X}) if d.year==y and d.month in(6,7,8)]; V=np.array([v for v in V if v])
        if len(V): a=V.mean(0); print(y,n,(a/a.mean())[9:23].round(2),'peak h',int(a.argmax())+1)
