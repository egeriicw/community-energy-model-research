import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/code')
from load import *; import numpy as np
X=sales('dc20*.csv')
for s in('RESIDENTIAL','LARGE'):
    T={d:sum(v)/1e6 for (d,k),v in X.items() if k==s}
    w=dt.timedelta(7); o=[]
    for d in T:
        q=[T[d+i*w] for i in(-2,-1,1,2) if d+i*w in T]
        if d.year>=2023 and len(q)==4 and abs(T[d]/np.median(q)-1)>(.45 if s[0]=='R' else .22): o.append((str(d),round(T[d],2),round(float(np.median(q)),2)))
    print(s,o)
for d in((2023,1,13),(2025,3,25),(2025,4,22)): d=dt.date(*d); print(d,[round(sum(X[d+dt.timedelta(i),'LARGE'])/1e6,1) for i in(-7,-1,0,1,7)])
