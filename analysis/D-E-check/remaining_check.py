"""Remaining look-ups: address sample (masked), class kWh, zone split, neighbourhoods, 861 meters/net metering, 861M sample, PJM monthly."""
import pandas as pd,re,glob,openpyxl,random,warnings; warnings.filterwarnings('ignore')
S='/tmp/claude-0/s/105343616819/scratchpad/';D=S+'data-E/raw/';R='/home/user/community-energy-model-research/data/pepco-public/E/'
exec(open('/home/user/community-energy-model-research/analysis/D-E-check/address_links.py').read().split("fe=collections")[0])
random.seed(3); ks=random.sample(sorted(pairs),14)
for k in ks:
    fd,fn=sorted(pairs[k])[0]; f=glob.glob(S+'data-[A-D]*/raw/**/'+fn,recursive=True)[0]
    l=next((l for l in open(f,errors='replace') if k[0] in l and fd in l and k[2][0] in l),''); print(fd,fn[:22],re.sub(r'\s+',' ',l).replace(k[0],'###')[:210])
num=lambda s:re.sub(r'[\s,]','',s)
m=pd.read_csv(R+'monthly_kwh_by_detailed_class_2016_2017.csv',dtype=str); p=[num(x) for x in open(S+'data-B/raw/txt/DR1156-38__86380.txt').read().split('\f')]
print('class kWh on page',sum(r.kwh in p[int(r.pdf_page)-1] for r in m.itertuples()),len(m))
z=pd.read_csv(R+'pepco_zone_split_dc_md_2011_2015.csv',dtype=str); t={'59805':num(open(D+'ed/59805.txt').read()),'86380':''.join(p)}
print('zone split 2015 on page',[(sum(num(r.value).split('.')[0] in t[k] for r in z.itertuples() if k in r.source),sum(k in r.source for r in z.itertuples())) for k in t]); print(z[z.source.str.contains('59805')&z.measure_and_period.str.contains('peak')].value.tolist())
n=pd.read_csv(R+'feeder_neighborhoods.csv',dtype=str); q={}
def pg(a,i):
    if a not in q:
        c=glob.glob(D+f'ed/{a}.txt')+glob.glob(S+f'data-*/raw/**/*{a}*.txt',recursive=True); q[a]=open(c[0],errors='replace').read().split('\f') if c else None
    return q[a][i-1] if q[a] and i<=len(q[a]) else None
ok=no=nf=0
for r in n.itertuples():
    x=pg(r.edocket_attachment_id,int(r.pdf_page))
    if x is None: nf+=1; continue
    g=re.sub(r'\W+','',x.lower()); first=re.sub(r'\W+','',r.neighborhoods.split(',')[0].lower()); h=r.feeder.lstrip('0') in x and first in g; ok+=h; no+=not h
print('neighbourhood rows ok',ok,'no',no,'no file',nf)
e=pd.read_csv(R+'eia861_pepco_dc_2020_2025.csv',dtype=str)
for y in ('2020','2025'):
    for k,fn in (('meters','Advanced_Meters_'),('netmeter','Net_Metering_')):
        w=openpyxl.load_workbook(D+f'x{y}/{fn}{y}.xlsx',read_only=True,data_only=True); s=set()
        for ws in w:
            for r in ws.iter_rows(values_only=True):
                if 'DC' in r and 15270 in r: s|={f'{float(c):g}' for c in r if isinstance(c,(int,float))}
        g=e[(e.year==y)&(e.source_id=='EIA861-'+k)]; print(y,k,len(g),sum((lambda v:v in s)(f'{float(v):g}' if re.fullmatch(r'-?[\d.]+',str(v)) else v) for v in g.value))
a=pd.read_csv(R+'eia861m_pepco_dc_monthly_sales_customers.csv'); c={}
def f861(fn):
    if fn not in c:
        try: w=pd.read_excel(D+'m861/'+fn,sheet_name=None,header=None)
        except Exception as x: c[fn]=None; return None
        s=set()
        for d in w.values():
            for r in d[d.apply(lambda r:15270 in r.values and 'DC' in r.values,axis=1)].values: s|={round(float(v),3) for v in r if isinstance(v,(int,float)) and v==v}
        c[fn]=s
    return c[fn]
b=a[a.year.isin([2017,2020,2024,2026])].dropna(subset=['value']).sample(40,random_state=2); r=[(f861(x.file) is None,round(x.value,3) in (f861(x.file) or ())) for x in b.itertuples()]; print('861M sample 40: unreadable',sum(x[0] for x in r),'found',sum(x[1] for x in r))
b=pd.read_csv(R+'pjm_pepco_zone_monthly_forecast_2026_2046.csv'); w=openpyxl.load_workbook(D+'pjm/2026-load-report-data.xlsx',read_only=True,data_only=True); g=[(int(x[1]),int(x[2]),x[3],x[4]) for x in list(w['PEPCO'].iter_rows(values_only=True))[1:]]; print('PJM monthly equal',sum(x in set(g) for x in b[['year','month','peak_mw','energy_gwh']].itertuples(index=False,name=None)),len(b))
