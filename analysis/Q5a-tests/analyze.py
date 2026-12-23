"""usage: analyze.py dc.csv eia861m.xlsx"""
import sys,csv
from datetime import datetime,date
from collections import defaultdict
import openpyxl
S=['RESIDENTIAL','SMALL','LARGE']
D={}
for r in csv.DictReader(open(sys.argv[1])):
    d=datetime.strptime(r['Date'],'%m/%d/%Y').date()
    k=(d,r['SERVICE TYPE']);assert k not in D,k
    D[k]=[float((r[f'HOUR_{h}'] or '0').replace(',','')) for h in range(1,25)]
days=sorted({k[0] for k in D}); print('days',days[0],days[-1],len(days),'expected',(days[-1]-days[0]).days+1)
z=[(k[0].isoformat(),k[1],h+1) for k,v in D.items() for h,x in enumerate(v) if x==0]; print('zero cells',len(z),sorted(z)[:24])
print('negatives',sum(x<0 for v in D.values() for x in v),'rows w/ missing class',[d for d in days if any((d,s) not in D for s in S)])
wb=openpyxl.load_workbook(sys.argv[2],read_only=True)
E={}
for ws in wb:
    print('sheet',ws.title)
    for i,r in enumerate(ws.iter_rows(values_only=True)):
        if i<3 and ws.title==wb.sheetnames[0]: print(r[:26])
        if 'DC' in r[:4]:
            E.setdefault((r[0],r[1]),(r,ws.title))
print('sample',E.get((2023,1)),E.get((2025,12)))
def col(r,i): 
    v=r[i]; return float(v) if isinstance(v,(int,float)) else 0.
# columns: Year Month State Status then Rev,Sales,Cust,Price per sector
def eia(y,m,sec): 
    r=E.get((y,m)); 
    return col(r[0],4+4*sec+1)/1000 if r else None
for y in range(2021,2027):
    ds=[d for d in days if d.year==y]
    print('\n=====',y,len(ds))
    ann={}
    ser={s:{(d,h+1):D[d,s][h] for d in ds for h in range(24)} for s in S}
    ser['NONRES']={k:ser['SMALL'][k]+ser['LARGE'][k] for k in ser['SMALL']}
    ser['TOTAL']={k:ser['RESIDENTIAL'][k]+ser['NONRES'][k] for k in ser['SMALL']}
    n=len(ds)*24
    for s,v in ser.items():
        su=max(((x,k) for k,x in v.items() if 6<=k[0].month<=9)); wi=max(((x,k) for k,x in v.items() if k[0].month in(1,2,12)))
        an=max((x,k) for k,x in v.items()); e=sum(v.values())
        f=lambda p:f'{p[0]/1e3:.0f} MW {p[1][0]} h{p[1][1]}'
        print(f'{s:12}{e/1e6:9.1f} GWh | summer {f(su)} | winter {f(wi)} | annual {f(an)} | LF {e/n/an[0]:.3f}')
    k=max((x,k) for k,x in ser['TOTAL'].items())[1]; print('at total peak',k,{s:round(ser[s][k]/1e3) for s in S})
    kw=max((x,k) for k,x in ser['TOTAL'].items() if k[0].month in(1,2,12))[1]; print('at winter total peak',kw,{s:round(ser[s][kw]/1e3) for s in S})
    A=defaultdict(float)
    print('mon  res small large total | EIA res com ind trans tot | custs res | ratio res, nonres(ex trans), total')
    for m in range(1,13):
        q={s:sum(x for k,x in ser[s].items() if k[0].month==m)/1e6 for s in ser}
        if (y,m) not in E: print(m,{a:round(b,1) for a,b in q.items()}); continue
        e=[eia(y,m,i) for i in range(5)]
        r=E[(y,m)][0]
        for a,b in q.items(): A[a]+=b
        for i,b in enumerate(e): A[i]+=b
        A['cust']+=col(r,6)/12; A['ccust']+=col(r,10)/12
        print(f"{m:2} {q['RESIDENTIAL']:7.1f}{q['SMALL']:7.1f}{q['LARGE']:7.1f}{q['TOTAL']:7.1f} |"+''.join(f'{x:7.1f}' for x in e)+f" | {col(r,6):.0f} {r[3]} | {q['RESIDENTIAL']/e[0]:.3f} {q['NONRES']/(e[1]+e[2]):.3f} {q['TOTAL']/e[4]:.3f}")
    if A[0]: print('YR',{a:round(b,1) for a,b in A.items()},'res',round(A['RESIDENTIAL']/A[0],3),'nonres/comind',round(A['NONRES']/(A[1]+A[2]),3),'nonres/all nonres',round(A['NONRES']/(A[1]+A[2]+A[3]),3),'tot',round(A['TOTAL']/A[4],3))
