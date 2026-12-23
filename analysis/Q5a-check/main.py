"""Recompute headline figures. python3 -I main.py  (self-contained path insert)"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/code')
from load import *; import openpyxl
from zoneinfo import ZoneInfo
S=['RESIDENTIAL','SMALL','LARGE']; X=sales('dc20*.csv')
days=sorted({k[0] for k in X}); print(days[0],days[-1],len(days),(days[-1]-days[0]).days+1,'incomplete',[d for d in days if any((d,s) not in X for s in S)],'classes',{k[1] for k in X})
print('blank/zero cells:'); 
for (d,s),v in sorted(X.items()):
    for h,x in enumerate(v):
        if not x or x<0: print(' ',d,s,h+1,x,end=';')
print()
# DST: autumn day, hour2 relative to neighbours (doubling?) and hour3 of spring day
for d in days:
    if d.month==11 and d.weekday()==6 and d.day<=7: print('autumn',d,[round(x/1e3) for x in X[d,'RESIDENTIAL'][:6]],[round(x/1e3) for x in X[d,'LARGE'][:6]])
wb=openpyxl.load_workbook(D+'eia.xlsx',read_only=True); E={}
for r in wb['Monthly-States'].iter_rows(values_only=True):
    if r[2] in('DC','MD'): E[r[2],r[0],r[1]]=r
P={}
for (d,s),v in X.items(): P[d.year,d.month,s]=P.get((d.year,d.month,s),0)+sum(x or 0 for x in v)/1e6
for y in range(2021,2027):
    H={}
    for d in days:
        if d.year==y:
            for h in range(24):
                q=[X[d,s][h] or 0 for s in S]; H[d,h+1]=q+[sum(q)]
    print('\n==',y)
    for i,s in enumerate(S+['TOTAL']):
        e=sum(v[i] for v in H.values()); su=max((v[i],k) for k,v in H.items() if 6<=k[0].month<=9); wi=max((v[i],k) for k,v in H.items() if k[0].month in(12,1,2)); an=max(su,wi,max((v[i],k) for k,v in H.items()))
        print(f"{s:12}{e/1e6:9.1f} GWh sum {su[0]/1e3:.0f} {su[1][0]} h{su[1][1]} win {wi[0]/1e3:.0f} {wi[1][0]} h{wi[1][1]} LF {e/len(H)/an[0]:.3f}")
    k=max(H,key=lambda k:H[k][3]); print('at total peak',k,[round(x/1e3) for x in H[k]])
    k=max((k for k in H if k[0].month in(12,1,2)),key=lambda k:H[k][3]); print('at win total peak',k,[round(x/1e3) for x in H[k]])
    if y<2026: 
        eR=sum(E['DC',y,m][5] for m in range(1,13))/1e3; eN=sum(E['DC',y,m][c] for m in range(1,13) for c in(9,13,17))/1e3; cu=sum(E['DC',y,m][6] for m in range(1,13))/12
        a=[sum(P[y,m,s] for m in range(1,13)) for s in S]; print('EIA res %.0f nonres %.0f cust %.0f | site/EIA res %.3f nonres %.3f tot %.3f | kWh/cust site %.0f eia %.0f'%(eR,eN,cu,a[0]/eR,(a[1]+a[2])/eN,sum(a)/(eR+eN),a[0]*1e6/cu,eR*1e6/cu))
    if y in(2023,2025,2026):
        for m in range(1,13):
            if (y,m,'SMALL') in P: r=E.get(('DC',y,m)); print(m,*[round(P[y,m,s],1) for s in S],'| EIA',*( [round(r[c]/1e3,1) for c in (5,9,13,17)]+[r[3],round(P[y,m,S[0]]/(r[5]/1e3),2)] if r else []))
# MD
M=sales('md20*.csv')
for y in(2023,2025):
    print('Pepco MD',y,{s:round(sum(sum(x or 0 for x in v) for (d,c),v in M.items() if d.year==y and c==s)/1e6) for s in S})
