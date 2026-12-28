"""S1 check: EIA small-scale solar series break, and the bill regression with a consistent on-site series.
Usage: python3 solar_and_regression.py <dir with solar2023-5.xlsx, nm2023-5.xlsx> <S1 inputs.json>"""
import sys,json,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
D,J=sys.argv[1:3];inp=json.load(open(J));M=np.array(inp['monthly'],float);dd=inp['ddcols']
cap={};nm={}
for y in(2023,2024,2025):
    s=pd.read_excel(f'{D}/solar{y}.xlsx',sheet_name='Monthly Totals- States',header=None);s=s[s[2]=='DC']
    for _,r in s.iterrows():cap[(y,int(r[1]))]=(float(r[4]),float(r[8])/1e3)
for y in(2023,2024,2025):
    s=pd.read_excel(f'{D}/nm{y}.xlsx',sheet_name=None,header=None);s=s[[n for n in s if 'Monthly_Totals-St' in n][0]];s=s[s[2]=='DC']
    f=lambda v:pd.to_numeric(v,errors='coerce')
    for _,r in s.iterrows():nm[(y,int(r[1]))]=f(r[4])
print('month: solar-file residential MW | net-metering on-site MW | rest (virtual) MW')
for k in sorted(cap):
    print(k,cap[k][0],nm.get(k),round(cap[k][0]-nm[k],3) if k in nm else 'net-metering file ends May 2024')
rows=[]
for v,share in(('as built, 74% every year',{2023:.74,2024:.74,2025:.74}),('on-site series: 100% 2023-24, 74% 2025',{2023:1,2024:1,2025:.74})):
    sol=np.array([share[int(r[0])]*r[4] for r in M]);yv=M[:,3]+sol
    X=np.c_[M[:,2],M[:,6+dd.index('HDD60')],M[:,6+dd.index('CDD65')]]
    b,_,_,_=np.linalg.lstsq(X,yv,rcond=None);res=yv-X@b
    print('\n',v,'slopes',b.round(4),'R2',round(1-(res**2).sum()/((yv-yv.mean())**2).sum(),3),'RMSE GWh/month',round(res.std(),1))
    for y in(2023,2024,2025):
        i=M[:,0]==y;print(y,'on-site solar %.1f; actual %.1f; predicted %.1f; gap %.1f (%.1f%%)'%(sol[i].sum(),yv[i].sum(),(X@b)[i].sum(),(X@b-yv)[i].sum(),100*(X@b-yv)[i].sum()/yv[i].sum()))
