import numpy as np
exec(open('/tmp/claude-0/s/105343616819/scratchpad/M10/ex3.py').read().split("k=F.sum()")[0])
vol=F@p0;cut=1-6*bills/vol;p1=p0*cut
raw=np.array([130,15,100,60,50])*1e3
w=raw*N/raw.sum();k=F.sum()/(w@X).sum()
Xk=np.array([q(s*k,x*k) for _,s,x in S])
print('kwh-only class rev err',(18.09*bills+w@(Xk@p0))/(18.09*bills+vol)-1)
d=lambda XX,ww:(ww*(XX@(p1-p0)+72))
cal=np.array([114090,16997,104016,49966,48913.])
for nm,XX,ww in(('kwh-only',Xk,w),('cal',X,cal)):print(nm,(XX@(p1-p0)+72)/12,'net rev chg',d(XX,ww).sum())
from scipy.optimize import linprog
g=[(s,x) for s in range(100,2001,50) for x in range(100,2001,50) if .5<=s/x<=2]
G=np.array([q(*x) for x in g]);ch=G@(p1-p0)+72
A=np.vstack([np.ones(len(g))/1,(G/ (F/N)).T]);b=np.ones(5)
for c in(1,-1):
  r=linprog(c*(ch>0),A_eq=A,b_eq=b);print('share worse off',c*r.fun,r.status)
