import json,pandas as pd,numpy as np
d=pd.DataFrame(json.load(open('data/bench.json')))
print(d.REPORTINGYEAR.value_counts().sort_index())
M=['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER']
e=['ELECTRICITYUSE_KBTU_'+m for m in M]
for y in range(2018,2026):
  x=d[d.REPORTINGYEAR==y];print(y,len(x),(x[e].notna().all(axis=1)&(x[e]>0).all(axis=1)).sum(), x[e].sum().sum()/3.412e9)
x=d[d.REPORTINGYEAR==2024]
print(x.REPORTSTATUS.value_counts());print(x.PRIMARYPROPERTYTYPE_EPACALC.value_counts().head(25))
print(x.iloc[5].to_dict())
c=pd.DataFrame(json.load(open('data/camacom.json')));print(c.head(3).T)
print(c.STRUCT_CL_D.value_counts().head(20)); print(c.USECODE.value_counts().head(20))
