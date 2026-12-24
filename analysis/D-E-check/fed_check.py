"""EIA-861/861M, PJM, zone summary, monthly class kWh, losses pages: compare with source workbooks / pages."""
import pandas as pd,openpyxl,re,glob,warnings; warnings.filterwarnings('ignore')
D='/tmp/claude-0/s/105343616819/scratchpad/data-E/raw/';R='/home/user/community-energy-model-research/data/pepco-public/E/'
e=pd.read_csv(R+'eia861_pepco_dc_2020_2025.csv',dtype=str)
def vals(f):
    w=openpyxl.load_workbook(f,read_only=True,data_only=True); s=set()
    for ws in w:
        for r in ws.iter_rows(values_only=True):
            if ('DC' in r) and (15270 in r or '15270' in r or any('Adjust' in str(c) for c in r)): s|={str(c) for c in r if c is not None}; s|={f'{float(c):g}' for c in r if isinstance(c,(int,float))}
    return s
for (y,src),g in e.groupby(['year','source_id']):
    k={'sales':'Sales_Ult_Cust_','dr':'Demand_Response_','reliability':'Reliability_','netmeter':'Net_Metering_'}
    n=src.split('-')[1]; f=[x for x in glob.glob(D+f'x{y}/*.xlsx') if any(x.split('/')[-1].lower().startswith(p) for p in {'sales':['sales_ult_cust_2'],'dr':['demand_r'],'reliability':['reliab']}.get(n,[n[:5].lower()]))]
    if not f: print(y,src,len(g),'no file match'); continue
    s=set()
    for x in f: s|=vals(x)
    ok=sum((v in s) or (re.fullmatch(r'-?[\d.]+',v) is not None and f'{float(v):g}' in s) for v in g.value.fillna('')); print(y,src,len(g),'found',ok)
# PJM annual
j=pd.read_csv(R+'pjm_pepco_zone_annual.csv'); print(j.groupby(['measure','pjm_table_or_file']).agg(n=('value','size'),y0=('year','min'),y1=('year','max'),v0=('value','first'),v1=('value','last')).to_string())
w=openpyxl.load_workbook(D+'pjm/2026-load-report-tables.xlsx',read_only=True,data_only=True)
for t,m in (('Table B1',None),('Table B2',None),('Table B9',None),('Table E1',None)):
    r=[[c for c in x if c not in(None,'')] for x in w[t].iter_rows(values_only=True) if 'PEPCO' in x]; print(t,r)
# monthly class kwh vs lane file
m=pd.read_csv(R+'monthly_kwh_by_detailed_class_2016_2017.csv'); print(m.groupby(['year','basis']).size()); a=m[(m.year==2017)&(m.basis!='weather_corrected')]; print(a[a.class_code.isin(['DCAE','DCR','DCRES','DC TOTAL','DCRADAE','DCRADR'])].groupby('class_code').kwh.sum())
