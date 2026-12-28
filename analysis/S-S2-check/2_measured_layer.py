"""Checker's rebuild of the 2024 measured layer from the raw layer, written from the method note's words.
Usage: python3 -I 2_measured_layer.py RAW/bench.json OUTDIR (OUTDIR = scratch; holds building rows)"""
import json,sys,re,numpy as np,pandas as pd
b=pd.DataFrame(json.load(open(sys.argv[1])));O=sys.argv[2]
assert b.REPORTINGYEAR.max()<=2024
M='JANUARY FEBRUARY MARCH APRIL MAY JUNE JULY AUGUST SEPTEMBER OCTOBER NOVEMBER DECEMBER'.split()
E=['ELECTRICITYUSE_KBTU_'+m for m in M];G=['NATURALGAS_KBTU_'+m for m in M]
n=lambda c:pd.to_numeric(b[c],errors='coerce')
b['A']=n('REPORTEDBUILDINGGROSSFLOORAREA');b['kwh']=n('ELECTRICITYUSE_GRID_KWH');b['th']=n('NATURALGASUSE_THERMS').fillna(0)
for c in E+G:b[c]=n(c)
ty=b.PRIMARYPROPERTYTYPE_EPACALC.fillna(b.PRIMARYPROPERTYTYPE_SELFSELECT).fillna('');b['ty']=ty
infra=ty.isin(['Wastewater Treatment Plant','Drinking Water Treatment & Distribution','Other - Utility','Energy/Power Station'])
ok=~b.REPORTSTATUS.isin(["Exempt from this year's disclosure",'No Report Received','Incomplete Report'])&(b.A>0)&(b[E]>0).all(axis=1)&(b.kwh>0)
ok&=(b.kwh*3.412/b.A).between(1,400)&~((b.th*100/b.A)>300)&~infra
b['ok']=ok
k=b[ok].copy()
drop=[]
for y,g in k.groupby('REPORTINGYEAR'):
    p=set(g.PMPROPERTYID.dropna());c=g[g.PMPARENTPROPERTYID.notna()&(g.PMPARENTPROPERTYID!=g.PMPROPERTYID)&g.PMPARENTPROPERTYID.isin(p)];drop+=list(c.index)
    r=g.drop(c.index);drop+=list(r[r.duplicated(['SSL','A','kwh'])].index)
k=k.drop(drop);print('usable by year');print(k.groupby('REPORTINGYEAR').agg(n=('A','size'),A=('A','sum'),kwh=('kwh','sum'),th=('th','sum')))
lots=lambda s:{re.sub(r'\s+',' ',p).strip() for p in str(s).split(';')}-{'','None'}
u=k[k.REPORTINGYEAR==2024].copy();seen=set().union(*map(lots,u.SSL));naive=u.copy()
for y in(2023,2022):
    g=k[(k.REPORTINGYEAR==y)&~k.PID.isin(u.PID)];g=g[[not lots(s)&seen for s in g.SSL]];g=g[~g.PMPARENTPROPERTYID.isin(set(u.PMPROPERTYID.dropna()))|g.PMPARENTPROPERTYID.isna()]
    u=pd.concat([u,g]);seen|=set().union(*map(lots,g.SSL)) if len(g) else set()
print('all',len(u),u.A.sum()/1e6,u.kwh.sum()/1e6,u.th.sum()/1e6)
o=u[u.REPORTINGYEAR<2024];print('carried',len(o),o.groupby('REPORTINGYEAR').agg(n=('A','size'),A=('A','sum'),kwh=('kwh','sum'),th=('th','sum')))
# why did they not have a usable 2024 record?
b24=b[b.REPORTINGYEAR==2024].drop_duplicates('PID').set_index('PID')
o=o.assign(s24=o.PID.map(b24.REPORTSTATUS).fillna('no 2024 row'),k24=o.PID.map(b24.kwh),A24=o.PID.map(b24.A));print(o.groupby('s24').agg(n=('A','size'),gwh=('kwh',lambda s:s.sum()/1e6),A=('A','sum')))
q=o[(o.k24>0)];print('carried with some 2024 kWh:',len(q),'2024/carried',q.k24.sum()/q.kwh.sum(),'median',(q.k24/q.kwh).median())
print(o.nlargest(12,'kwh')[['REPORTINGYEAR','ty','s24','A','kwh','k24','th']].to_string())
# drift: records usable in both years
for y in(2022,2023):
    a=k[k.REPORTINGYEAR==y].drop_duplicates('PID').set_index('PID');c=k[k.REPORTINGYEAR==2024].drop_duplicates('PID').set_index('PID');j=a.index.intersection(c.index)
    print('same buildings 2024/',y,len(j),'kwh',c.kwh[j].sum()/a.kwh[j].sum(),'therms',c.th[j].sum()/a.th[j].sum())
i=b[infra&b.REPORTINGYEAR.ge(2018)];print('plants');print(i.groupby(['REPORTINGYEAR']).agg(n=('A','size'),gwh=('kwh',lambda s:s.sum()/1e6),th=('th','sum'),st=('REPORTSTATUS',lambda s:list(s))).to_string());print(i[['REPORTINGYEAR','ty','kwh','PMPARENTPROPERTYID']].groupby(['ty','REPORTINGYEAR']).kwh.agg(['size','sum']).to_string())
u.to_pickle(O+'/u.pkl');k.to_pickle(O+'/k.pkl');b.to_pickle(O+'/b.pkl')
bd=pd.cut(u.A,[0,1e4,2.5e4,5e4,1e12],right=False,labels=['<10','10-25','25-50','50+'])
print(u.groupby(['ty',bd],observed=True).agg(n=('A','size'),A=('A','sum'),kwh=('kwh','sum'),th=('th','sum')).query('n>=15').to_string())
