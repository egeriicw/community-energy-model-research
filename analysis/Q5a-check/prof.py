"""Profile codes: gaps, sums, peaks, temperature response, fit to residential class total"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/code')
from load import *; import numpy as np
from scipy.optimize import nnls
Q={}
for p in sorted(glob.glob(D+'pf20*.csv')):
    for r in list(csv.reader(open(p)))[1:]:
        d=dt.datetime.strptime(r[0],'%m/%d/%Y').date(); k=(d,r[2]); v=[f(x) for x in r[3:28]]
        if k in Q and Q[k]!=v: print('conflict dup',k)
        Q[k]=v
codes=sorted({k[1] for k in Q})
for y in range(2021,2027):
    print(y,{c:sum(1 for d,k in Q if k==c and d.year==y) for c in codes})
for c in ['RDNS','RDSH','DCMMA','DRTM','DCND','DCGS','DCGT','RMNS','RMSH','MRTMNS','MRTMSH','MMA1']:
    H={(d,h+1):(x or 0) for (d,k),v in Q.items() if k==c and d.year==2025 for h,x in enumerate(v)}
    m=max(H,key=H.get); print(c,'2025 kWh %.0f'%sum(H.values()),'peak %.2f'%H[m],m,'min %.3f'%min(x for (d,h),x in H.items() if h not in(25,3)))
for d in (dt.date(2025,3,9),dt.date(2025,11,2)): print(d,Q.get((d,'RDNS')))
X=sales('dc20*.csv')
for c in ['RDNS','RDSH','RMNS','RMSH','DCMMA']:
    a=lambda ms:np.mean([sum(x or 0 for x in v) for (d,k),v in Q.items() if k==c and d.year==2025 and d.month in ms])
    print(c,'mean daily kWh Jan/Apr-May/Jul 2025 %.1f %.1f %.1f'%(a([1]),a([4,5]),a([7])))
for yy in (2024,2025):
    R=[];Y=[]
    for d in sorted({k[0] for k in X}):
        if d.year==yy and d.month not in(3,11) and all((d,c) in Q for c in('RDNS','RDSH','DCMMA')):
            for h in range(24): R.append([Q[d,c][h] for c in('RDNS','RDSH','DCMMA')]); Y.append(X[d,'RESIDENTIAL'][h])
    R=np.array(R);Y=np.array(Y); 
    for cols in ([0,1],[0,1,2]):
        w,res=nnls(R[:,cols],Y); fit=R[:,cols]@w; print(yy,len(Y),'NNLS customers RDNS,RDSH[,DCMMA]',w.round(0),'R2 %.4f'%(1-((Y-fit)**2).sum()/((Y-Y.mean())**2).sum()),'mape %.3f'%np.mean(abs(fit/Y-1)))
