"""Flag hours that jump >35% (or class-scaled) from the mean of neighbours. usage: outliers.py dc.csv"""
import sys,csv
from datetime import datetime
D={}
for r in csv.DictReader(open(sys.argv[1])):
    d=datetime.strptime(r['Date'],'%m/%d/%Y')
    D.setdefault(r['SERVICE TYPE'],{})[d]=[float(r[f'HOUR_{h}'].replace(',','')) for h in range(1,25)]
for s,v in D.items():
    seq=[(d,h+1,x) for d in sorted(v) for h,x in enumerate(v[d])]
    n=0
    for i in range(1,len(seq)-1):
        a=(seq[i-1][2]+seq[i+1][2])/2; x=seq[i][2]
        if x and seq[i-1][2] and seq[i+1][2] and abs(x/a-1)>.2:
            n+=1; print(s,seq[i][0].date(),'h',seq[i][1],round(x/1e3,1),'neighbours',round(a/1e3,1))
    print(s,'flagged',n,'min',min(x for _,_,x in seq if x)/1e3)
