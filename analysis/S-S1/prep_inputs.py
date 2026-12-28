"""S1 step 1: reduce public source files to the aggregates the workbook needs -> inputs.json
Usage: python3 -I prep_inputs.py <resstock r25_18.csv.gz> <eia861m.xlsx> <solar_dir> <N3010DC2.xls> <noaa.csv.gz> <repo> <DC benchmarking json> <dir of acsdt1y2025-*.dat> <CO-EST2025-HU-11.xlsx> <NG_CONS_HEAT_DCU_SDC_A.xls> <out.json>
Aggregates only. ResStock samples are simulated models, not real buildings. URLs are in the workbook's Sources sheet.
DC filters written into this script (change them for another place): the ResStock file is the DC extract; 'State'=='DC' (EIA-861M); z[2]=='DC'
(EIA solar); the state gas and heat-content series files; the weather station file; schedules 'R' and 'MMA' and the list NB below (Pepco class table);
'Pepco DC Residential All Electric Svc'; '0400000US11|' (Census state record); 'District of Columbia' (housing estimates); eight wards."""
import sys,json,numpy as np,pandas as pd,warnings
warnings.filterwarnings('ignore')
RS,EIA,SOL,GAS,NOAA,REPO,BENCH,ACS,HU,HEAT,OUT=sys.argv[1:12]; o={}
r=pd.read_csv(RS,low_memory=False).dropna(subset=['weight']).copy()
TY={'Single-Family Detached':'SFD','Single-Family Attached':'SFA','2 Unit':'MF2-4','3 or 4 Unit':'MF2-4','50 or more Unit':'MF50+'}
VT={'<1940':'pre-1940','1940s':'1940-79','1950s':'1940-79','1960s':'1940-79','1970s':'1940-79','1980s':'1980-99','1990s':'1980-99','2000s':'2000 on','2010s':'2000 on'}
r['t']=r['in.geometry_building_type_acs'].map(lambda x:TY.get(x,'MF5-49')); r['v']=r['in.vintage'].map(VT)
h=r['in.hvac_heating_type_and_fuel'].fillna('None')
r['f']=np.where(h.str.startswith('Natural'),'Gas',np.where(h.str.contains('HP'),'Heat pump',np.where(h.str.startswith('Electricity'),'Resistance','Other/none')))
r['occ']=r['in.vacancy_status']=='Occupied'
def s(fuel,keys): return sum(r[f'out.{fuel}.{k}.energy_consumption..kwh'].fillna(0) for k in keys)
r['e_heat']=s('electricity',['heating','heating_fans_pumps','heating_hp_bkup','heating_hp_bkup_fa']); r['e_cool']=s('electricity',['cooling','cooling_fans_pumps']); r['e_wh']=s('electricity',['hot_water'])
r['e_tot']=r['out.electricity.total.energy_consumption..kwh']; r['e_oth']=r.e_tot-r.e_heat-r.e_cool-r.e_wh
K=3412.14/1e5 # kWh -> therms
r['g_heat']=s('natural_gas',['heating','heating_hp_bkup'])*K; r['g_wh']=s('natural_gas',['hot_water'])*K; r['g_tot']=r['out.natural_gas.total.energy_consumption..kwh']*K; r['g_oth']=r.g_tot-r.g_heat-r.g_wh
r['o_tot']=(r['out.fuel_oil.total.energy_consumption..kwh']+r['out.propane.total.energy_consumption..kwh'])*K
r['sqft']=r['in.sqft..ft2']; r['ducts']=(r['in.hvac_has_ducts']=='Yes').astype(int); r['shared']=h.str.contains('Shared').astype(int); r['wh_gas']=(r['in.water_heater_fuel']=='Natural Gas').astype(int)
o['seed']=r.groupby(['t','v','f']).size().reset_index(name='n').values.tolist()
C=['e_heat','e_cool','e_wh','e_oth','g_heat','g_wh','g_oth','o_tot','sqft','ducts','shared','wh_gas']
# Published segments: every one rests on 10+ occupied library samples, except "Other/none", which rests on 5 or more.
V4=['pre-1940','1940-79','1980-99','2000 on'];P,A,B8,Z=[V4[0]],V4[1:],V4[2:],V4
SEG=[]
def add(ts,f,*bands):
  for lab,vs in bands: SEG.append((ts,f,lab,vs))
add(['SFD'],'Gas',('pre-1940',P),('1940 on',A));add(['SFD'],'Resistance',('all years',Z));add(['SFD'],'Heat pump',('all years',Z))
add(['SFA'],'Gas',('pre-1940',P),('1940-79',V4[1:2]),('1980 on',B8));add(['SFA'],'Resistance',('pre-1940',P),('1940 on',A));add(['SFA'],'Heat pump',('pre-1940',P),('1940 on',A))
add(['SFD','SFA'],'Other/none',('all years',Z))
for f in('Gas','Resistance','Heat pump'):add(['MF2-4'],f,('pre-1940',P),('1940 on',A))
F4=[(v,[v]) for v in V4]
add(['MF5-49'],'Gas',F4[0],F4[1],('1980 on',B8));add(['MF5-49'],'Resistance',*F4);add(['MF5-49'],'Heat pump',F4[0],F4[1],('1980 on',B8));add(['MF5-49'],'Other/none',('all years',Z))
add(['MF50+'],'Gas',*F4);add(['MF50+'],'Resistance',*F4);add(['MF50+'],'Heat pump',F4[0],F4[1],('1980 on',B8));add(['MF50+'],'Other/none',('all years',Z))
o['seg']=[]
for ts,f,lab,vs in SEG:
  g=r[r.t.isin(ts)&r.v.isin(vs)&(r.f==f)&r.occ];n=len(g);assert n>=(5 if f=='Other/none' else 10),(ts,f,lab,n)
  o['seg'].append({'types':ts,'fuel':f,'vint':lab,'vs':vs,'n':n,'mean':[float(g[c].mean()) for c in C],'se_kwh':float(g.e_tot.std()/n**.5),'se_th':float(g.g_tot.std()/n**.5)})
o['segcols']=C
o['vac']={c:float(r[~r.occ][c].mean()/r[r.occ][c].mean()) for c in C[:8]}
o['vac_abs']={c:[float(r[r.occ][c].mean()),float(r[~r.occ][c].mean())] for c in C[:8]}
o['lib']={'dwellings':float(r.weight.sum()),'occ':float(r.weight[r.occ].sum()),'n':len(r),'gwh':float((r.e_tot*r.weight).sum()/1e6),'therms':float((r.g_tot*r.weight).sum()),'weight':float(r.weight.iloc[0]),'therms_shared':float((r.g_tot*r.weight*r.shared).sum())}
x=pd.read_excel(EIA,sheet_name='Monthly-States',header=[0,1,2]);x.columns=['|'.join(str(a) for a in c if 'Unnamed' not in str(a)) for c in x.columns]
d=x[x['State']=='DC'];M=pd.DataFrame({'y':d.Year.astype(int),'m':d.Month.astype(int),'gwh':pd.to_numeric(d['RESIDENTIAL|Sales|Megawatthours'])/1e3,'cust':pd.to_numeric(d['RESIDENTIAL|Customers|Count'])})
q=pd.read_excel(GAS,sheet_name='Data 1',header=2);q.columns=['d','v'];q['y']=pd.to_datetime(q.d).dt.year;q['m']=pd.to_datetime(q.d).dt.month
S={}
for y in(2018,2023,2024,2025):
  z=pd.read_excel(f'{SOL}/s{y}.xlsx',sheet_name='Monthly Totals- States',header=None);z=z[z[2]=='DC']
  for a in z.itertuples(index=False):S[(int(a[0]),int(a[1]))]=float(a[8])/1e3
p=pd.read_csv(NOAA,header=None,usecols=[1,2,3],names=['d','e','v'],low_memory=False);p=p[p.e.isin(['TMIN','TMAX'])];p['v']=pd.to_numeric(p.v)*.18+32;p['d']=pd.to_datetime(p.d.astype(str),errors='coerce')
p=p.pivot_table(index='d',columns='e',values='v');t=(p.TMIN+p.TMAX)/2;t=t.loc['1990-12':'2026-11'];o['noaa_missing_days_1991_2025']=int(12784-t.loc['1991':'2025'].notna().sum())
W=pd.DataFrame({**{f'HDD{b}':(b-t).clip(lower=0) for b in(55,60,62,65)},**{f'CDD{b}':(t-b).clip(lower=0) for b in(65,70)}}).resample('MS').sum();B=.5*W+.5*W.shift(1)
cal=W.groupby(W.index.year).sum();bil=B.groupby(B.index.year).sum();o['ddcols']=list(W.columns)
o['dd_cal']={int(y):cal.loc[y].round(1).tolist() for y in range(1991,2026)};o['dd_bill']={int(y):bil.loc[y].round(1).tolist() for y in range(1992,2026)}
o['monthly']=[]
for _,a in M.sort_values(['y','m']).iterrows():
  y,m=int(a.y),int(a.m)
  if 2023<=y<=2025:
    b=B.loc[pd.Timestamp(y,m,1)];o['monthly'].append([y,m,pd.Timestamp(y,m,1).days_in_month,a.gwh,S[(y,m)],float(q[(q.y==y)&(q.m==m)].v.iloc[0]),*b.round(1).tolist()])
o['eia']={int(y):[float(g.gwh.sum()),float(g.cust.mean())] for y,g in M.groupby('y') if 2018<=y<=2025};o['gas']={int(y):float(v) for y,v in q.groupby('y').v.sum().items() if 2018<=y<=2025};o['solar']={y:sum(v for (a,b),v in S.items() if a==y) for y in(2018,2023,2024,2025)}
c=pd.read_csv(REPO+'/data/pepco-public/atlas/class_table_annual.csv')
o['class']={f'{a}|{y}|{m}':v for y,a,m,v in c[c.schedule_or_class.isin(['R','MMA','RESIDENTIAL (R+MMA)','ALL'])&c.measure.isin(['kwh','customers_average'])&c.year.between(2009,2025)][['year','schedule_or_class','measure','value']].values}
b=pd.read_csv(REPO+'/data/pepco-public/B/monthly_billing_determinants_2009_2023.csv');b=b[(b.rate_schedule=='Pepco DC Residential All Electric Svc')&(b.year<2023)]
o['ae']={int(y):[float(g[g.metric=='customers'].value.sum()/12),float(g[g.metric=='kwh'].value.sum())] for y,g in b.groupby('year')}
u=pd.read_csv(REPO+'/data/pepco-public/B2/master_metered_accounts_units_and_usage.csv').dwelling_units_on_account
o['mma']=[[int(((u>=a)&(u<=z)).sum()),int(u[(u>=a)&(u<=z)].sum())] for a,z in((1,4),(5,49),(50,99999))]
w=json.load(open(REPO+'/data/pepco-public/atlas/ward_housing_acs_2020_2024.json'));A=[('units',1),('occ',2),('vac',3),('d',7),('a',8),('u2',9),('u34',10),('u59',11),('u1019',12),('u20',13),('mob',14),('boat',15),('gas_h',63),('elec_h',65)]
o['ward']={f['attributes']['NAMELSAD']:[f['attributes'][f'DP04_{k:04d}E'] for _,k in A] for f in w['features']};o['wardcols']=[a for a,_ in A]
def acs(t):
  L=open(f'{ACS}/acs1y2025-{t}.dat',encoding='utf-8-sig').read().splitlines();H=L[0].split('|');l=[l for l in L if l.startswith('0400000US11|')][0].split('|');return {k.split('_')[1]:float(v) for k,v in zip(H,l) if '_E' in k or '_M' in k}
o['acs']={t:acs(t) for t in('b25002','b25024','b25032','b25034','b25040','b25127')}
for a in pd.read_excel(HU,header=None).itertuples(index=False):
  if a[0]=='District of Columbia':o['pep']=dict(zip(range(2020,2026),[int(v) for v in a[2:8]]))
m=pd.DataFrame(json.load(open(BENCH)));m=m[(m.REPORTINGYEAR==2024)&(m.PRIMARYPROPERTYTYPE_EPACALC.astype(str).str.contains('Multifamily')|m.PRIMARYPROPERTYTYPE_SELFSELECT.astype(str).str.contains('Multifamily'))].drop_duplicates('PID').copy() # 2024 only: 2025 records are locked (Spec 2.4)
for c in('ELECTRICITYUSE_GRID_KWH','NATURALGASUSE_THERMS','REPORTEDBUILDINGGROSSFLOORAREA'):m[c]=pd.to_numeric(m[c],errors='coerce')
k=m.ELECTRICITYUSE_GRID_KWH/m.REPORTEDBUILDINGGROSSFLOORAREA;m=m[(k>.5)&(k<40)];o['bench']=[len(m),float(m.ELECTRICITYUSE_GRID_KWH.sum()),float(m.NATURALGASUSE_THERMS.sum()),float(m.REPORTEDBUILDINGGROSSFLOORAREA.sum())]
z=pd.read_excel(HEAT,sheet_name='Data 1',header=None)[3:];o['heat']={pd.Timestamp(a).year:float(v) for a,v in zip(z[0],z[1]) if pd.Timestamp(a).year>=2018}
# all schedules, kWh (homes, commercial and non-building); same list as workbook S2
NB=['R','MMA','GS ND','GS LV','GS 3A','MGT LV','GT LV','GT 3A+3B','TEMP','RT','SL','TS','TN']
c=pd.read_csv(REPO+'/data/pepco-public/atlas/class_table_annual.csv');q=c[c.schedule_or_class.isin(NB)&(c.measure=='kwh')];o['allkwh']={int(y):float(g.value.sum()) for y,g in q.groupby('year') if y>=2022}
b=pd.read_csv(REPO+'/data/pepco-public/B/monthly_customers_and_billed_revenue_2025_2026.csv');b=b[(b.year==2025)&b.metric.str.contains('customer')&(b.rate_schedule=='R')];assert len(b)==12;o['b08_R_2025']=float(b.value.mean())
json.dump(o,open(OUT,'w'),indent=0)
