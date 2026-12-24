exec(open('eia.py').read().split("for y,v in A.items()")[0])
import numpy as np
T=[(y,m) for (y,m) in sorted(E) if (y,m,'kwh','Total Retail') in K and (y,m)>(2009,1)]
pv=lambda y,m:(y,m-1) if m>1 else (y-1,12)
def fit(yrs):
    X=np.array([[E[t]['tot'],E[pv(*t)]['tot']] for t in T if t[0] in yrs],float);b=np.array([K[t+('kwh','Total Retail')]/1e3 for t in T if t[0] in yrs])
    c,*_=np.linalg.lstsq(X,b,rcond=None);e=np.abs(X@c/b-1);print(yrs,'coef same,prev',c.round(2),'median abs err %.1f%% p90 %.1f%%'%(100*np.median(e),100*np.quantile(e,.9)), 'same only median %.1f%%'%(100*np.median(np.abs(X[:,0]/b-1))))
fit(range(2009,2016));fit(range(2016,2024));fit(range(2009,2024))
