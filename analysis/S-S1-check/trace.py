"""S1 check: trace Inputs cells to freshly fetched sources and repo tables. Usage: python3 trace.py <workbook> <src dir> <repo>"""
import sys,re,json,openpyxl,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
W,D,R=sys.argv[1:4];I=openpyxl.load_workbook(W,data_only=True)['Inputs'];n=bad=0
def t(cell,exp,tol=5e-4,lab=''):
    global n,bad;v=I[cell].value;n+=1
    if v is None or abs(float(v)-exp)>tol*max(1,abs(exp)):bad+=1;print('MISMATCH',cell,lab,v,exp)
def tally(s,a=[0,0]):
    print(f'{s}: {n-a[0]} cells, {bad-a[1]} mismatches');a[:]=[n,bad]
def acs(x):
    L=open(f'{D}/acs1y2025-{x}.dat',encoding='utf-8-sig').read().splitlines();return dict(zip([h.split('_')[-1] for h in L[0].split('|')],[l for l in L if l.startswith('0400000US11|')][0].split('|')))
a,b,o=acs('b25024'),acs('b25032'),acs('b25040')
own=dict(zip(range(25,35),(3,4,5,6,7,8,9,10,11,12)))
for r in range(25,35):
    t(f'B{r}',float(a[f'E{r-23:03d}']));t(f'C{r}',float(a[f'M{r-23:03d}']));t(f'D{r}',float(b[f'E{own[r]:03d}']));t(f'E{r}',float(b[f'E{own[r]+11:03d}']))
for r in range(49,58):t(f'B{r}',float(o[f'E{r-47:03d}']));t(f'C{r}',float(o[f'M{r-47:03d}']))
c=acs('b25127');e=lambda k:float(c[f'E{k:03d}'])
for k in range(6):
    for col,js in zip('BCDE',((0,5),(1,),(2,3),(4,))):t(f'{col}{40+k}',sum(e(s+7*k+j) for s in(4,47) for j in js),lab='B25127')
tally('Census ACS 2025 1-year')
h=[r for r in openpyxl.load_workbook(D+'/hu.xlsx',data_only=True).active.iter_rows(values_only=True) if r[0]=='District of Columbia'][0]
for i in range(6):t(f'B{16+i}',h[2+i])
tally('Census housing estimates')
k=pd.read_csv(R+'/data/pepco-public/atlas/class_table_annual.csv');k=k.set_index(['year','schedule_or_class','measure']).value
for r in range(14,22):
    y=2004+r
    for col,s,m in(('C','R','kwh'),('D','R','customers_average'),('E','MMA','kwh'),('F','MMA','customers_average')):t(f'{col}{r}',float(k[(y,s,m)]))
tally('Pepco class table')
x=pd.read_excel(D+'/eia861m.xlsx',sheet_name='Monthly-States',header=[0,1,2]);x.columns=['|'.join(str(q) for q in z if 'Unnamed' not in str(q)) for z in x.columns];x=x[x.State=='DC'];g=x.groupby(x.Year.astype(int))
q=pd.read_excel(D+'/gas.xls',sheet_name='Data 1',header=2);q.columns=['d','v'];q=q.groupby(pd.to_datetime(q.d).dt.year).v.sum()
for r in range(14,22):
    y=2004+r;t(f'G{r}',g['RESIDENTIAL|Sales|Megawatthours'].sum()[y]/1e3);t(f'H{r}',g['RESIDENTIAL|Customers|Count'].mean()[y]);t(f'I{r}',q[y])
for y,r in((2023,19),(2024,20),(2025,21)):
    s=pd.read_excel(f'{D}/solar{y}.xlsx',sheet_name='Monthly Totals- States',header=None);t(f'J{r}',s[s[2]=='DC'][8].astype(float).sum()/1e3)
tally('EIA')
s=open(D+'/wg.txt').read().splitlines()
f=lambda key:[float(z.replace(',','')) for z in re.findall(r'\d[\d,]*\d',[l for l in s if key in l][0].split(key)[1])]
bl=f('Number of Bills');th=f('Total Normal Weather Therms - Throughput');bl=[z for z in bl if z>12] if len(bl)>12 else bl
bills={144:1627379,145:131084,146:42794,147:7177,148:20485,149:10430}
for r,bn in bills.items():
    assert bn in bl;t(f'B{r}',bn)
for r,key in zip(range(144,150),(1,2,3,9,10,11)):t(f'C{r}',th[key],lab='WG therms')
tally('Washington Gas filing')
u=pd.read_csv(R+'/data/pepco-public/B2/master_metered_accounts_units_and_usage.csv').dwelling_units_on_account
for r,(lo,hi) in zip((138,139,140),((1,4),(5,49),(50,10**6))):
    m=u[(u>=lo)&(u<=hi)];t(f'B{r}',len(m));t(f'C{r}',m.sum())
tally('Master-metered accounts')
p=pd.read_csv(D+'/noaa.csv.gz',header=None,usecols=[1,2,3],names=['d','e','v'],low_memory=False);p=p[p.e.isin(['TMIN','TMAX'])];p['v']=pd.to_numeric(p.v)*.18+32;p['d']=pd.to_datetime(p.d.astype(str))
p=p.pivot_table(index='d',columns='e',values='v');m=(p.TMIN+p.TMAX)/2
for r in range(153,188):
    y=1838+r;z=m[m.index.year==y]
    for col,v in zip('BCDEFG',[(bb-z).clip(lower=0).sum() for bb in(55,60,62,65)]+[(z-bb).clip(lower=0).sum() for bb in(65,70)]):t(f'{col}{r}',v,1e-3,'degree days')
tally('NOAA degree days')
d=pd.read_csv(D+'/rs.csv.gz',low_memory=False).dropna(subset=['weight']);oc=d[d['in.vacancy_status']=='Occupied']
hh=oc['in.hvac_heating_type_and_fuel'].fillna('');ty=oc['in.geometry_building_type_acs'];vi=oc['in.vintage'];mid=['1940s','1950s','1960s','1970s']
E='out.electricity.%s.energy_consumption..kwh';G='out.natural_gas.%s.energy_consumption..kwh';kk=3412.14/1e5
def seg(r,mask):
    z=oc[mask];t(f'E{r}',len(z));t(f'F{r}',sum(z[E%c].mean() for c in('heating','heating_fans_pumps','heating_hp_bkup','heating_hp_bkup_fa')),lab='ResStock');t(f'G{r}',(z[E%'cooling']+z[E%'cooling_fans_pumps']).mean());t(f'H{r}',z[E%'hot_water'].mean());t(f'J{r}',(z[G%'heating']+z[G%'heating_hp_bkup'].fillna(0)).mean()*kk);t(f'K{r}',z[G%'hot_water'].mean()*kk);t(f'N{r}',z['in.sqft..ft2'].mean())
gas=hh.str.startswith('Natural')
seg(61,(ty=='Single-Family Detached')&gas&(vi=='<1940'));seg(65,(ty=='Single-Family Attached')&gas&(vi=='<1940'));seg(66,(ty=='Single-Family Attached')&gas&vi.isin(mid));seg(80,ty.isin(['5 to 9 Unit','10 to 19 Unit','20 to 49 Unit'])&gas&vi.isin(mid));seg(91,(ty=='50 or more Unit')&gas&vi.isin(mid));seg(97,(ty=='50 or more Unit')&hh.str.startswith('Electricity')&~hh.str.contains('HP')&vi.isin(['2000s','2010s']))
t('B104',d.weight.sum());t('B105',oc.weight.sum());t('B106',len(d));t('B107',(d[E%'total']*d.weight).sum()/1e6);t('B108',(d[G%'total']*d.weight).sum()*kk)
tally('ResStock (six segments and totals)')
w=json.load(open(R+'/data/pepco-public/atlas/ward_housing_acs_2020_2024.json'))
for i,z in enumerate(sorted(w['features'],key=lambda z:z['attributes']['NAMELSAD'])):
    for col,kx in(('B',1),('C',2),('D',3),('E',7),('F',8),('N',63),('O',65)):t(f'{col}{253+i}',z['attributes'][f'DP04_{kx:04d}E'])
tally('Ward housing');print('TOTAL',n,'mismatches',bad)
