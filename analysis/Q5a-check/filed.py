"""EIA-861 annual (utility level) and filed monthly report vs site and 861M"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/code')
from load import *; import openpyxl,re
for y in range(2020,2026):
    for p in glob.glob(D+f'x{y}/**/Sales_Ult_Cust_{y}.xlsx',recursive=True):
        wb=openpyxl.load_workbook(p,read_only=True)
        rows=list(wb.worksheets[0].iter_rows(values_only=True)); 
        if y==2023: print(rows[1],rows[2])
        dc=[r for r in rows if len(r)>6 and r[6]=='DC']
        g=lambda v: v if isinstance(v,(int,float)) else 0
        print(y,'861 annual rows'); 
        for part in sorted({r[3] for r in dc}|{r[4] for r in dc},key=str):
            q=[r for r in dc if part in(r[3],r[4])]; print('  ',part,len(q),'res MWh',sum(g(r[10]) for r in q),'cust',sum(g(r[11]) for r in q),'com',sum(g(r[13]) for r in q),'ind',sum(g(r[16]) for r in q),'trans',sum(g(r[19]) for r in q))
        for r in dc:
            if 'Potomac' in str(r[2]) or 'Pepco' in str(r[2]): print('   PEPCO row',r[1:24])
X=sales('dc20*.csv'); S={}
for (d,s),v in X.items():
    k=(d.year,d.month,'R' if s[0]=='R' else 'N'); S[k]=S.get(k,0)+sum(x or 0 for x in v)
E={}
for r in openpyxl.load_workbook(D+'eia.xlsx',read_only=True)['Monthly-States'].iter_rows(values_only=True):
    if r[2]=='DC': E[r[0],r[1],'R']=r[5]*1e3; E[r[0],r[1],'N']=(r[9]+r[13]+r[17])*1e3
F={}; T=open(D+'mmr.txt').read(); T=T[T.index('CUSTOMER ENERGY USAGE (MWH) AND'):]; M='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
for l in T.splitlines():
    m=re.match(r'\s*([A-Z][a-z]{2})-(\d\d)\s+(.*)',l)
    if m and m[1] in M:
        v=[float(x.replace(',','')) for x in re.findall(r'(?<![\d.])[\d,]+(?![\d.,]*%)(?!\.)',m[3]) if x.replace(',','')]
        k=(2000+int(m[2]),M.index(m[1])+1)
        if k not in F and len(v)>=6: F[k]=v[:6]
print('Nov24 row',F.get((2024,11)),'neighbours',F.get((2024,10)),F.get((2024,12)))
for y in range(2017,2026):
    ms=[m for m in range(1,13) if (y,m) in F and (y,m)!=(2024,11)]
    for c,i in(('R',2),('N',5)):
        f=sum(F[y,m][i] for m in ms)*1e3; e=sum(E[y,m,c] for m in ms); s=sum(S.get((y,m,c),0) for m in ms)
        print(y,c,len(ms),'filed %.0f eia %.0f site %.0f | filed/eia %.3f'%(f/1e6,e/1e6,s/1e6,f/e), '| filed/site %.3f'%(f/s) if y>2020 else '', 'supplier %.0f SOS %.0f'%(sum(F[y,m][i-2] for m in ms)/1e3,sum(F[y,m][i-1] for m in ms)/1e3))
import statistics as st
for lag in (0,1):
    r=[];q=[]
    for y in range(2021,2025):
        for m in range(1,13):
            k=(y,m); n=(y+(m+lag-1)//12,(m+lag-1)%12+1)
            if k in F and n in F and (2024,11) not in(k,n): r.append(F[n][2]*1e3/S[y,m,'R']); q.append(F[n][2]*1e3/E[y,m,'R'])
    print('monthly ratio filed(m+%d)/site mean %.3f sd %.3f; filed/eia mean %.3f sd %.3f'%(lag,st.mean(r),st.stdev(r),st.mean(q),st.stdev(q)))
