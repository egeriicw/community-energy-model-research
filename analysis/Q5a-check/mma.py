"""Does the filed-report residential gap look like master-metered load? Seasonal shape of EIA minus filed and site minus filed, 2021-2024 means"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/code')
import io,contextlib
ns={}
with contextlib.redirect_stdout(io.StringIO()): exec(open('/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/code/filed.py').read(),ns)
F,E,S,D=ns['F'],ns['E'],ns['S'],ns['D']; import csv,datetime as dt
m2={}
for y in(2021,2024,2025):
    for r in list(csv.reader(open(D+f'pf{y}.csv')))[1:]:
        if r[2] in('DCMMA','RDNS','RDSH'): m=int(r[0].split('/')[0]); m2.setdefault((r[2],m),[]).append(sum(float(x.replace(',','')or 0) for x in r[3:28]))
me=lambda c,m: sum(m2[c,m])/len(m2[c,m])
print('m  EIA-filed site-filed filed | DCMMA, RDNS daily index')
for m in range(1,13):
    ys=[y for y in range(2021,2025) if (y,m)!=(2024,11)]
    a=sum(E[y,m,'R']/1e6-F[y,m][2]/1e3 for y in ys)/len(ys); b=sum(S[y,m,'R']/1e6-F[y,m][2]/1e3 for y in ys)/len(ys); c=sum(F[y,m][2]/1e3 for y in ys)/len(ys)
    print(m,round(a,1),round(b,1),round(c,1),'|',round(me('DCMMA',m)),round(me('RDNS',m),1),round(me('RDSH',m),1))
for y in range(2021,2025):
    ms=[m for m in range(1,13) if (y,m)!=(2024,11)]
    print(y,'site-filed',round(sum(S[y,m,'R']/1e6-F[y,m][2]/1e3 for m in ms)),'EIA-filed',round(sum(E[y,m,'R']/1e6-F[y,m][2]/1e3 for m in ms)),'nonres EIA-filed',round(sum(E[y,m,'N']/1e6-F[y,m][5]/1e3 for m in ms)))
