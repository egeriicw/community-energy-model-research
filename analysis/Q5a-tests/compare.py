"""usage: compare.py dc.csv eia861m.xlsx mmr.txt : filed-series comparison and billing-lag test"""
import sys,csv,re
from datetime import datetime
from collections import defaultdict
import numpy as np, openpyxl
P=defaultdict(float)
for r in csv.DictReader(open(sys.argv[1])):
    d=datetime.strptime(r['Date'],'%m/%d/%Y'); c='R' if r['SERVICE TYPE']=='RESIDENTIAL' else 'N'
    P[d.year,d.month,c]+=sum(float(r[f'HOUR_{h}'].replace(',','')) for h in range(1,25))/1e6
E={}
for r in openpyxl.load_workbook(sys.argv[2],read_only=True)['Monthly-States'].iter_rows(values_only=True):
    if r[2]=='DC': E[r[0],r[1],'R']=r[5]/1e3; E[r[0],r[1],'N']=(r[9]+r[13]+r[17])/1e3; E[r[0],r[1],'C']=r[6]
F={}; M='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
for l in open(sys.argv[3]).read().split('CUSTOMER ENERGY USAGE (MWH) AND MARKET SHARES')[1].split('CUSTOMER DEMAND')[0].splitlines():
    m=re.match(r'\s*([A-Z][a-z]{2})-(\d\d)\s+(.*)',l)
    if m:
        v=[float(x.replace(',','')) for x in re.findall(r'[\d,.]+(?!\S*%)',m[3]) if x not in ',.']
        y,mo=2000+int(m[2]),M.index(m[1])+1
        F[y,mo,'R']=v[2]/1e3; F[y,mo,'N']=v[5]/1e3
for y in (2021,2022,2023,2024):
    for c in 'RN':
        ms=[m for m in range(1,13) if (y,m)!=(2024,11)]
        p,e,f=[sum(X[y,m,c] for m in ms) for X in (P,E,F)]; print(y,c,'portal',round(p,1),'EIA',round(e,1),'filed',round(f,1),'filed/portal',round(f/p,3),'filed/EIA',round(f/e,3))
print('2023 monthly R portal/EIA/filed',[(m,round(P[2023,m,'R'],1),round(E[2023,m,'R'],1),round(F[2023,m,'R'],1)) for m in range(1,13)])
print('2023 monthly N',[(m,round(P[2023,m,'N'],1),round(E[2023,m,'N'],1),round(F[2023,m,'N'],1)) for m in range(1,13)])
for c in 'RN':
    ks=[(y,m) for y in range(2021,2026) for m in range(1,13)]
    pv=lambda k:(k[0],k[1]-1) if k[1]>1 else (k[0]-1,12)
    e=np.array([E[k+(c,)] for k in ks]);a=np.array([P[k+(c,)] for k in ks]);b=np.array([P[pv(k)+(c,)] for k in ks])
    mape=lambda x:round(float(np.mean(abs(x/e-1))*100),1)
    best=min((mape((1-w)*a+w*b),w) for w in np.arange(0,1.01,.05)); print(c,'mean abs monthly gap % no lag',mape(a),'best',best)
for y in range(2018,2026):
    e=sum(E[y,m,'R'] for m in range(1,13));cu=np.mean([E[y,m,'C'] for m in range(1,13)]); p=sum(P[y,m,'R'] for m in range(1,13)) if y>2020 else 0
    print(y,'EIA R',round(e),'cust',round(cu),'EIA kWh/cust',round(e*1e6/cu),'portal kWh/EIA cust',round(p*1e6/cu))
