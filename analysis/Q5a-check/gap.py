"""Where the filed-report gap sits: filed SOS/supplier vs EIA-861 bundled/delivery; EIA net metering"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/code')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): 
    ns={}; exec(open('/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/code/filed.py').read(),ns)
F=ns['F']; D=ns['D']; import openpyxl,glob
g=lambda v: v if isinstance(v,(int,float)) else 0
for y in(2020,2021,2022,2023):
    rows=list(openpyxl.load_workbook(glob.glob(D+f'x{y}/**/Sales_Ult_Cust_{y}.xlsx',recursive=True)[0],read_only=True).worksheets[0].iter_rows(values_only=True))
    q={r[4]:r for r in rows if len(r)>6 and r[6]=='DC' and r[1]==15270}
    f=[sum(F[y,m][i] for m in range(1,13))/1e3 for i in range(6)]
    B,L=q['Bundled'],q['Delivery']; nr=lambda r:(g(r[13])+g(r[16])+g(r[19]))/1e3
    e=[g(L[10])/1e3,g(B[10])/1e3,nr(L),nr(B)]; ff=[f[0],f[1],f[3],f[4]]
    print(y,*[f'{n}: filed {a:.0f} EIA {b:.0f} ratio {a/b:.3f};' for n,a,b in zip(('res supplier','res SOS','nonres supplier','nonres SOS'),ff,e)])
rows=list(openpyxl.load_workbook(D+'x2023/Net_Metering_2023.xlsx',read_only=True).worksheets[0].iter_rows(values_only=True))
for r in rows[:4]: print([ (i,c) for i,c in enumerate(r) if c][:60] if r is not rows[3] else r[:60])
print([[(i,c) for i,c in enumerate(r) if c not in (None,'.',0)] for r in rows if 'DC' in r[:6]])
