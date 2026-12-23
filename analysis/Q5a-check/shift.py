"""Per-day best hour offset between LARGE class and DCGT profile, and RESIDENTIAL and RDNS; daily ratio jumps. Tests DST handling."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/code')
from load import *; import numpy as np, openpyxl, collections
Q={}
for y in range(2021,2027):
    for r in list(csv.reader(open(D+f'pf{y}.csv')))[1:]:
        if r[2] in('DCGT','RDNS','DCGS'): Q[dt.datetime.strptime(r[0],'%m/%d/%Y').date(),r[2]]=[f(x) or 0 for x in r[3:27]]
X=sales('dc20*.csv')
for s,c in(('LARGE','DCGT'),('LARGE','DCGS'),('RESIDENTIAL','RDNS')):
    off={}
    for (d,k),v in X.items():
        if k==s and (d,c) in Q and 0 not in v:
            q=Q[d,c]; cc={o:np.corrcoef(v[2:22],q[2+o:22+o])[0,1] for o in(-2,-1,0,1,2)}; off[d]=max(cc,key=cc.get)
    bad=collections.Counter((d.strftime('%Y-%m'),o) for d,o in off.items() if o); print(s,c,'days',len(off),'offset!=0:',{k:n for k,n in sorted(bad.items()) if n>=4})
for a in((2025,11),(2024,1),(2024,12)):
    print(a,[(d.day,round(sum(X[d,'RESIDENTIAL'])/sum(Q[d,'RDNS'])/1e3)) for d in sorted({d for d,k in X}) if (d.year,d.month)==a and (d,'RDNS') in Q])
E={};
for r in openpyxl.load_workbook(D+'eia.xlsx',read_only=True)['Monthly-States'].iter_rows(values_only=True):
    if r[2]=='DC': E[r[0],r[1]]=(r[5]*1e3,r[6])
P={}
for (d,s),v in X.items():
    if s[0]=='R': P[d.year,d.month]=P.get((d.year,d.month),0)+sum(v)
ks=[(y,m) for y in range(2021,2026) for m in range(1,13)]; pv=lambda k:(k[0],k[1]-1) if k[1]>1 else (k[0]-1,12)
for w in(0,.25): print('lag weight',w,'mean abs gap %.1f%%'%(100*np.mean([abs(((1-w)*P[k]+w*P[pv(k)])/E[k][0]-1) for k in ks])))
print('cust 2018,2025',[round(np.mean([E[y,m][1] for m in range(1,13)])) for y in(2018,2025)],'2018 kWh/cust',round(sum(E[2018,m][0] for m in range(1,13))/np.mean([E[2018,m][1] for m in range(1,13)])))
