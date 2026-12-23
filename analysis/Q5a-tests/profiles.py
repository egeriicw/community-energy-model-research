"""DC load-profile files: annual use per profile unit, coverage, and which profiles explain which class total.
usage: profiles.py dc.csv prof_YYYY_*.out"""
import sys,re,csv,html
from datetime import datetime
from collections import defaultdict
import numpy as np
P=defaultdict(dict)
for f in sys.argv[2:]:
    t=open(f).read()
    for r in re.findall(r'(?s)<tr[^>]*>(.*?)</tr>',t):
        c=[html.unescape(re.sub(r'<[^>]+>','',x)).strip() for x in re.findall(r'(?s)<td[^>]*>(.*?)</td>',r)]
        if len(c)==28 and re.match(r'\d+/',c[0]):
            d=datetime.strptime(c[0],'%m/%d/%Y').date()
            P[c[2]].setdefault(d,[]).append([float(x.replace(',','') or 0) if x not in('','\xa0') else 0. for x in c[3:]])
T=defaultdict(dict)
for r in csv.DictReader(open(sys.argv[1])):
    T[r['SERVICE TYPE']][datetime.strptime(r['Date'],'%m/%d/%Y').date()]=[float(r[f'HOUR_{h}'].replace(',','')) for h in range(1,25)]
for y in sorted({d.year for v in P.values() for d in v}):
    print('==',y)
    for k,v in sorted(P.items()):
        ds=[d for d in v if d.year==y]; dup=sum(len(v[d])>1 for d in ds)
        if not ds: continue
        a=np.array([v[d][0][:24] for d in ds])
        h25=[(d.isoformat(),v[d][0][24]) for d in ds if v[d][0][24]]
        i=np.unravel_index(a.argmax(),a.shape)
        print(f'{k:8} days {len(ds)} dup {dup} annual {a.sum():12.0f} peak {a.max():9.2f} {ds[i[0]]} h{i[1]+1} LF {a.mean()/a.max():.2f} h25 {h25[:2]}')
    dc=[k for k in ('RDNS','RDSH','DCMMA','DRTM','DCND','DCGS','DCGT') if any(d.year==y for d in P[k])]
    days=sorted(set.intersection(*[{d for d in P[k] if d.year==y} for k in dc]))
    X=np.column_stack([np.array([P[k][d][0][:24] for d in days]).ravel() for k in dc])
    for s in T:
        Y=np.array([T[s][d] for d in days]).ravel(); 
        print(s,'corr',{k:round(float(np.corrcoef(Y,X[:,i])[0,1]),3) for i,k in enumerate(dc)})
    R=np.array([T['RESIDENTIAL'][d] for d in days]).ravel()
    for cols in (['RDNS','RDSH'],['RDNS','RDSH','DCMMA']):
        A=X[:,[dc.index(c) for c in cols]]; b,*_=np.linalg.lstsq(A,R,rcond=None); e=R-A@b
        print('residential ~',dict(zip(cols,b.round(0))),'R2',round(1-e.var()/R.var(),4),'share kWh',(A.sum(0)*b/R.sum()).round(3))
