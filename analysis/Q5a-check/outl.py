"""Neighbour-average outliers, billing-lag test, DC-suspect peak hours"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/code')
from load import *
X=sales('dc20*.csv')
for s in ('RESIDENTIAL','SMALL','LARGE'):
    ds=sorted(d for d,k in X if k==s); v=[x for d in ds for x in X[d,s]]; t=[(d,h+1) for d in ds for h in range(24)]
    n={}
    for i in range(1,len(v)-1):
        if 0 in(v[i-1],v[i],v[i+1]): continue
        a=(v[i-1]+v[i+1])/2
        if abs(v[i]/a-1)>.2: n.setdefault(t[i][0].year,[]).append((str(t[i][0]),t[i][1],round(v[i]/1e3),round(a/1e3)))
    print(s,{y:len(q) for y,q in n.items()},n.get(2025,[])[:3] if s!='SMALL' else '')
for d,s,h0 in((dt.date(2025,6,24),'RESIDENTIAL',20),(dt.date(2025,1,22),'RESIDENTIAL',21),(dt.date(2023,9,6),'RESIDENTIAL',19),(dt.date(2025,2,19),'SMALL',13),(dt.date(2025,7,31),'LARGE',13),(dt.date(2023,7,28),'LARGE',15),(dt.date(2025,12,15),'LARGE',9),(dt.date(2021,8,27),'SMALL',7)):
    print(s,d,'h%d'%h0,[round(x/1e3) for x in X[d,s][max(0,h0-4):h0+3]])
# top5 daily residential peaks per year, seasons
