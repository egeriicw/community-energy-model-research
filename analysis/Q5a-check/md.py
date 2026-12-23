"""EIA-861 annual Pepco DC and MD vs site; SMALL/negatives; filing customer counts by supply; losses arithmetic"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/code')
from load import *; import openpyxl
g=lambda v: v if isinstance(v,(int,float)) else 0
M=sales('md20*.csv'); X=sales('dc20*.csv')
for y in(2023,2025):
    rows=list(openpyxl.load_workbook(glob.glob(D+f'x{y}/**/Sales_Ult_Cust_{y}.xlsx',recursive=True)[0],read_only=True).worksheets[0].iter_rows(values_only=True))
    for st,Z in(('MD',M),('DC',X)):
        q=[r for r in rows if len(r)>6 and r[6]==st and r[1]==15270]
        a=sum(g(r[10]) for r in q)/1e3; b=sum(g(r[13])+g(r[16])+g(r[19]) for r in q)/1e3
        s={c:sum(sum(x or 0 for x in v) for (d,k),v in Z.items() if k==c and d.year==y)/1e6 for c in('RESIDENTIAL','SMALL','LARGE')}
        print(y,st,'EIA res %.0f nonres %.0f'%(a,b),{k:round(v) for k,v in s.items()},'ratio res %.3f nonres %.3f'%(s['RESIDENTIAL']/a,(s['SMALL']+s['LARGE'])/b))
print('min DC SMALL',min((x,k,h+1) for k,v in X.items() if k[1]=='SMALL' for h,x in enumerate(v) if x))
print('neg MD',sum(1 for v in M.values() for x in v if x and x<0))
