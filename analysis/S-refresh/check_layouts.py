"""Before a refresh: does each publisher file still have the layout the scripts read, and how far does it run?
Usage: python3 -I check_layouts.py SALES_REVENUE.xlsx SMALL_SCALE_SOLAR.xlsx N3010DC2m.xls N3020DC2m.xls NOAA.csv.gz"""
import sys,warnings,pandas as pd
warnings.filterwarnings('ignore');S,Z,GR,GC,N=sys.argv[1:6];bad=0
def ok(n,t,m):
    global bad;bad+=not t;print('ok  ' if t else 'FAIL',n,'|',m)
x=pd.read_excel(S,sheet_name='Monthly-States',header=[0,1,2]);x.columns=['|'.join(str(a) for a in c if 'Unnamed' not in str(a)) for c in x.columns]
ok('EIA-861M columns',{'State','Year','Month','RESIDENTIAL|Sales|Megawatthours','RESIDENTIAL|Customers|Count'}<=set(x.columns),'names prep_inputs.py uses')
d=x[x.State=='DC'].sort_values(['Year','Month']);st=[c for c in x.columns if 'Status' in c]
print('     DC runs to',int(d.Year.iloc[-1]),int(d.Month.iloc[-1]),'|',d.groupby(['Year',st[0]]).size().tail(3).to_dict() if st else '')
z=pd.read_excel(Z,sheet_name='Monthly Totals- States',header=None);h=z[:3].ffill(axis=1).astype(str);q=z[z[2]=='DC']
ok('EIA solar columns',z.shape[1]>=12 and len(q)>0,f'{z.shape[1]} columns; column 9 heading: '+' / '.join(h[8].tolist()));print('     months',sorted(int(m) for m in q[1]),'| first row is month',int(q[1].iloc[0]),'(order has changed before)')
L=[]
for n,f in(('home gas',GR),('commercial gas',GC)):
    g=pd.read_excel(f,sheet_name='Data 1',header=2);ok(n+' columns',g.shape[1]==2,str(g.columns[1])[:70]);v=g.dropna();L.append(pd.to_datetime(v.iloc[-1,0]));print('     last month with a value',str(L[-1])[:7],'| blank months at the end',len(g)-g.iloc[:,1].last_valid_index()-1)
p=pd.read_csv(N,header=None,usecols=[1,2],names=['d','e'],low_memory=False);t=p[p.e.isin(['TMAX','TMIN'])]
ok('NOAA',len(t)>0,f"last day {t.d.max()}");print('FAILURES',bad,'| last month usable in the S1 regression = the earliest of the above');sys.exit(bad>0)
