"""Is the class total simply profiles x counts? Month-by-month NNLS. Also peak vs Brattle/losses."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/code')
from load import *; import numpy as np; from scipy.optimize import nnls
Q={}
for y in (2024,2025):
    for r in list(csv.reader(open(D+f'pf{y}.csv')))[1:]: Q[dt.datetime.strptime(r[0],'%m/%d/%Y').date(),r[2]]=[f(x) or 0 for x in r[3:27]]
X=sales('dc202[45].csv')
sets={'RESIDENTIAL':['RDNS','RDSH','DCMMA','DRTM'],'SMALL':['DCND','SL','TN'],'LARGE':['DCGS','DCGT','SL','TN']}
for s,cs in sets.items():
    for y in(2024,2025):
        o=[]
        for m in range(1,13):
            ds=sorted({d for d,k in X if d.year==y and d.month==m and d not in(dt.date(2025,3,9),dt.date(2024,3,10),dt.date(2025,11,2),dt.date(2024,11,3))})
            A=np.array([[Q[d,c][h] for c in cs] for d in ds for h in range(24)]); Y=np.array([X[d,s][h] for d in ds for h in range(24)])
            w,_=nnls(A,Y); e=Y-A@w; o.append((round(1-(e**2).sum()/((Y-Y.mean())**2).sum(),4),round(100*float(np.mean(abs(e)/Y)),1)))
        print(s,y,'month (R2, mean abs %):',o)
# fixed 322k homes: how much energy is left over in 2025
for a in (0,.26,.41,1): 
    n=322000; print('share RDSH',a,'home GWh',round(n*((1-a)*6649+a*7542)/1e6),'left for other accounts of 2458')
a=1097/.52;b=557/.26
print('Brattle 2024 implied',round(a),round(b),'| site 2024 1839 x1.0572 =',round(1839*1.0572),'2025',round(1904*1.0572))
