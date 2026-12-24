"""Edit 4. Recheck of review 4's counts and hand arithmetic. Prints counts only from 2025 benchmarking records; no energy value is printed or used beyond 'filled and above zero'.
Usage: python3 -I e1_counts_and_checks.py bench.json isd2025.gz netmeter2025.xlsx com0.parquet com15.parquet com55.parquet"""
import sys,json,gzip,pandas as pd
M=['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER'];E=['ELECTRICITYUSE_KBTU_'+m for m in M]
d=pd.DataFrame(json.load(open(sys.argv[1])))
for c in E+['REPORTEDBUILDINGGROSSFLOORAREA']:d[c]=pd.to_numeric(d[c],errors='coerce')
A=d.REPORTEDBUILDINGGROSSFLOORAREA
for y in(2022,2023,2024,2025):
  q=d[(d.REPORTINGYEAR==y)&A.gt(0)].drop_duplicates('PID');u=q[q[E].gt(0).all(axis=1)];a=u.REPORTEDBUILDINGGROSSFLOORAREA;t=u.PRIMARYPROPERTYTYPE_EPACALC.notna()
  for n,m in(('all',a>0),('and typed',t)):print(y,n,'usable',int(m.sum()),'| 10-25k',int((m&a.ge(10000)&a.lt(25000)).sum()),'| 25-50k',int((m&a.ge(25000)&a.lt(50000)).sum()),'| 50k+',int((m&a.ge(50000)).sum()))
L=gzip.open(sys.argv[2],'rt',errors='replace').read().splitlines();print('ISD 2025 first and last date',L[0][15:23],L[-1][15:23],'records',len(L))
K={2020:289503+53583,2021:297377+53193,2022:305510+52647,2023:365370,2024:370842};m=sum(K.values())/5
print('billed homes 2020-2024 mean %.0f; over 324,491 households %+.1f%%'%(m,(m/324491-1)*100))
print('22%% check: library / K-1 per home %.3f; 95%% half-width %.0f'%(9205/7568,1.96*65))
x=[set(pd.read_parquet(f,columns=['bldg_id','applicability']).query('applicability==True').bldg_id) for f in sys.argv[5:7]]
c=pd.read_parquet(sys.argv[4],columns=['bldg_id','in.hvac_system_type','in.hvac_heat_type']).drop_duplicates('bldg_id')
b=set(c[(c['in.hvac_system_type'].astype(str)+c['in.hvac_heat_type'].astype(str)).str.contains('oiler')].bldg_id)
print('upgrade 15 models',len(x[0]),'upgrade 55',len(x[1]),'in both',len(x[0]&x[1]),'boiler models in 15',len(x[0]&b))
s=pd.ExcelFile(sys.argv[3]);print(s.sheet_names)
