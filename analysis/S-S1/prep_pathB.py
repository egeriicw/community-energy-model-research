"""S1 step 1b: reduce the national sources for Path B, and the DC measurements used to score it, to aggregates -> pathB_inputs.json
Usage: python3 -I prep_pathB.py RAW <resstock DC csv.gz> <noaa.csv.gz> <repo> <solar_dir 2018,2023-2025> <NG_CONS_NUM_DCU_SDC_A.xls> inputs.json pathB_inputs.json
RAW holds: ts_<type>.csv (four ResStock 15-minute state aggregates, upgrade 0, DC); dcw.csv (the library's DC weather file); recs.csv (RECS 2020
public microdata v7); acs5y2019-b25002.dat and -b25024.dat; CO-EST2019-ANNHU-11.xlsx; s2019..s2022.xlsx (EIA small-scale solar). URLs: Sources sheet.
Aggregates only: library models are simulated homes. No statistic rests on fewer than five models; percentiles need ten.
For another community change: the ResStock extract and state files, 'DC' (EIA solar), '0500000US11001', 'District of Columbia', the weather station,
the RECS division, and leave out every block marked DC ONLY (they only score the method)."""
import sys,json,numpy as np,pandas as pd,warnings
warnings.filterwarnings('ignore')
RAW,RS,NOAA,REPO,SOL,NUM,INP,OUT=sys.argv[1:9];D=json.load(open(INP));o={}
r=pd.read_csv(RS,low_memory=False).dropna(subset=['weight']).copy();w=float(r.weight.iloc[0]);assert (r.weight==w).all() and (r['in.upgrade_name']=='Baseline').all()
TY={'Single-Family Detached':'SFD','Single-Family Attached':'SFA','2 Unit':'MF2-4','3 or 4 Unit':'MF2-4','50 or more Unit':'MF50+'}
VT={'<1940':'pre-1940','1940s':'1940-79','1950s':'1940-79','1960s':'1940-79','1970s':'1940-79','1980s':'1980-99','1990s':'1980-99','2000s':'2000 on','2010s':'2000 on'}
r['t']=r['in.geometry_building_type_acs'].map(lambda x:TY.get(x,'MF5-49'));r['v']=r['in.vintage'].map(VT);h=r['in.hvac_heating_type_and_fuel'].fillna('None')
r['f']=np.where(h.str.startswith('Natural'),'Gas',np.where(h.str.contains('HP'),'Heat pump',np.where(h.str.startswith('Electricity'),'Resistance','Other/none')));r['occ']=r['in.vacancy_status']=='Occupied'
r['e']=r['out.electricity.total.energy_consumption..kwh'];r['g']=r['out.natural_gas.total.energy_consumption..kwh']*3412.14/1e5
o['fact']={'n':len(r),'n_occ':int(r.occ.sum()),'weight':w,'puma':{k[-3:]:int(v) for k,v in r['in.puma'].value_counts().sort_index().items()},'pv_n':int((r['in.has_pv']=='Yes').sum()),'wcity':r['in.weather_file_city'].iloc[0],'lat':float(r['in.weather_file_latitude'].iloc[0]),'lon':float(r['in.weather_file_longitude'].iloc[0]),'gas_n':int((r.g>0).sum())}
o['seg']=[]
for s in D['seg']:
  a=r[r.t.isin(s['types'])&r.v.isin(s['vs'])&(r.f==s['fuel'])];b=a[a.occ];assert len(b)==s['n']>=5
  q=lambda c:[float(b[c].quantile(p)) for p in(.1,.5,.9)] if len(b)>=10 else [None]*3
  o['seg'].append({'n_all':len(a),'n_occ':len(b),'sd_e':float(b.e.std()),'q_e':q('e'),'sd_g':float(b.g.std()),'q_g':q('g')})
assert sum(s['n_all'] for s in o['seg'])==len(r)
o['types']={k:int(v) for k,v in r['in.geometry_building_type_acs'].value_counts().items()};o['tenure']={k:int(v) for k,v in r['in.tenure'].value_counts().items()}
P=[1,2.5,5]+list(range(10,95,5))+[95,97.5,99];o['pct']=[[p,float(np.percentile(r.e,p))] for p in P]
# library months, all homes
A=0;nm=0
for t in['multi-family_with_2_-_4_units','multi-family_with_5plus_units','single-family_attached','single-family_detached']:
  z=pd.read_csv(f'{RAW}/ts_{t}.csv');k=lambda c:z[f'out.electricity.{c}.energy_consumption..kwh'].fillna(0);nm+=int(z.models_used.iloc[0])
  A=A+pd.DataFrame({'m':(pd.to_datetime(z.timestamp)-pd.Timedelta(minutes=1)).dt.month,'tot':k('total'),'heat':sum(k(c) for c in['heating','heating_fans_pumps','heating_hp_bkup','heating_hp_bkup_fa']),'cool':k('cooling')+k('cooling_fans_pumps')}).groupby('m').sum()/1e6
assert nm==len(r) and abs(A.tot.sum()-D['lib']['gwh'])<.01;o['months']=A.values.tolist()
# weather: the library's own file against the station record
x=pd.read_csv(f'{RAW}/dcw.csv');x['t']=x.iloc[:,1]*1.8+32;g=x.groupby((pd.to_datetime(x.date_time)-pd.Timedelta(hours=1)).dt.date).t.agg(['min','max']);t=g.mean(axis=1)
o['wfile']=[float((60-t).clip(lower=0).sum()),float((65-t).clip(lower=0).sum()),float((t-65).clip(lower=0).sum()),float(x.t.min())]
p=pd.read_csv(NOAA,header=None,usecols=[1,2,3],names=['d','e','v'],low_memory=False);p=p[p.e.isin(['TMIN','TMAX'])];p['v']=pd.to_numeric(p.v)*.18+32;p['d']=pd.to_datetime(p.d.astype(str),errors='coerce');p=p.pivot_table(index='d',columns='e',values='v')
t=((p.TMIN+p.TMAX)/2).loc['2017-12':'2022-12'];o['tmin18']=float(p.TMIN.loc['2018'].min());W=pd.DataFrame({'h':(60-t).clip(lower=0),'c':(t-65).clip(lower=0)}).resample('MS').sum()
o['mdd']={y:[[float(W.h[f'{a}-{m:02d}-01']),float(W.c[f'{a}-{m:02d}-01'])] for a,m in[(y-1,12)]+[(y,m) for m in range(1,13)]] for y in(2018,2022)}
# EIA solar, all years and the two scored years by month
S={}
for y in range(2018,2026):
  z=pd.read_excel(f'{RAW}/s{y}.xlsx' if 2018<y<2023 else f'{SOL}/s{y}.xlsx',sheet_name='Monthly Totals- States',header=None);z=z[z[2]=='DC']
  for a in z.itertuples(index=False):S[(int(a[0]),int(a[1]))]=float(a[8])/1e3
o['solar']={y:sum(S[(y,m)] for m in range(1,13)) for y in range(2018,2026)};o['msol']={y:[S[(y,m)] for m in range(1,13)] for y in(2018,2022)}
z=pd.read_excel(NUM,sheet_name='Data 1',header=None)[3:];o['gascust']={pd.Timestamp(a).year:float(v) for a,v in zip(z[0],z[1]) if pd.Timestamp(a).year>=2018}
z=pd.read_excel(f'{RAW}/CO-EST2019-ANNHU-11.xlsx',header=None);l=z[z[0]=='District of Columbia'].iloc[0];o['pep']={y:int(l[3+y-2010]) for y in(2018,2019)}
def acs(t):
  for a in open(f'{RAW}/acs5y2019-{t}.dat'):
    if a.startswith('GEO_ID'):H=a.strip().split('|')
    if a.startswith('0500000US11001|'):return {k.split('_')[1]:float(v) for k,v in list(zip(H,a.strip().split('|')))[1:]}
o['acs19']={t:acs(t) for t in('b25002','b25024')}
# RECS 2020: South Atlantic division (the rival) and the DC sample (memo)
c=['state_postal','DIVISION','TYPEHUQ','FUELHEAT','NWEIGHT','KWH','KWHSPH','KWHCOL','BTUNG','TOTSQFT_EN'];q=pd.read_csv(f'{RAW}/recs.csv',usecols=c);q['th']=q.BTUNG/100;q['eh']=q.FUELHEAT==5;q['tt']=q.TYPEHUQ.map({2:'SFD',3:'SFA',4:'MF2-4',5:'MF5+'})
o['recs']={}
for n,z in(('SA',q[q.DIVISION=='South Atlantic']),('DC',q[q.state_postal=='DC'])):
  R={'n':len(z),'cells':[]}
  for t in('SFD','SFA','MF2-4','MF5+'):
    for eh in(False,True):
      a=z[(z.tt==t)&(z.eh==eh)]
      if len(a)<5:a=z[z.tt==t] # too few: use the type average
      R['cells'].append([t,int(eh),len(a)]+[float(np.average(a[k],weights=a.NWEIGHT)) for k in('KWH','KWHSPH','KWHCOL','th','TOTSQFT_EN')])
    a=z[(z.tt==t)&(z.FUELHEAT==1)];R.setdefault('gas',[]).append([t,len(a),float(np.average(a.th,weights=a.NWEIGHT))]);assert len(a)>=5
  a=z.dropna(subset=['tt']);sh=r.t.replace({'MF5-49':'MF5+','MF50+':'MF5+'}).value_counts(normalize=True);u=a.NWEIGHT*a.tt.map(sh/a.groupby('tt').NWEIGHT.sum());i=np.argsort(a.KWH.values);cw=np.cumsum(u.values[i])/u.sum();R['pct']=[[p_,float(np.interp(p_/100,cw,a.KWH.values[i]))] for p_ in P];o['recs'][n]=R
# DC ONLY: measurements that score the method
b=pd.read_csv(f'{REPO}/data/pepco-public/B/monthly_billing_determinants_2009_2023.csv');b=b[(b.section=='Rate Schedule')&(b.rate_schedule=='Total Residential')&(b.metric=='kwh')]
o['bill']={y:[float(b[(b.year==y)&(b.month==m)].value.iloc[0])/1e6 for m in range(1,13)] for y in(2018,2022)}
d=pd.read_csv(f'{REPO}/data/pepco-public/B/residential_usage_distribution_2018.csv');o['dist']=[[int(a.kwh_low),None if pd.isna(a.kwh_high) else int(a.kwh_high),int(a.accounts),float(a.average_kwh_per_month),int(e.accounts),float(e.average_kwh_per_month)] for a,e in zip(d[d.population.str.contains('not RAD')].sort_values('kwh_low').itertuples(),d[d.population=='RAD customers'].sort_values('kwh_low').itertuples())]
u=pd.read_csv(f'{REPO}/data/pepco-public/B2/master_metered_accounts_units_and_usage.csv');o['mma']=[len(u),int(u.dwelling_units_on_account.sum()),float((u.dwelling_units_on_account*u.avg_monthly_kwh_per_unit).sum()/u.dwelling_units_on_account.sum()*12)]
k=pd.read_csv(f'{REPO}/data/pepco-public/B2/master_metered_units_by_usage_band_2014_2016.csv');o['mmaband']={}
for y,a in k.groupby('year'):
  a=a.sort_values('avg_monthly_kwh_per_unit_from');cs=a.percent_of_accounts.cumsum()/a.percent_of_accounts.sum();i=int((cs<.5).sum());lo,hi=a.iloc[i].avg_monthly_kwh_per_unit_from,a.iloc[i].avg_monthly_kwh_per_unit_below;p0=cs.iloc[i-1];o['mmaband'][int(y)]=float(lo+(hi-lo)*(.5-p0)/(cs.iloc[i]-p0))
# test (d): use in the first 400 kWh of each billed month of 2022, by segment, on a grid of yearly factors. Billed month = 47% this month, 53% last
ev=lambda n:r[f'out.electricity.{n}.energy_consumption..kwh'].fillna(0) if f'out.electricity.{n}.energy_consumption..kwh' in r else 0.
r['eh_']=sum(ev(k) for k in('heating','heating_fans_pumps','heating_hp_bkup','heating_hp_bkup_fa'));r['ec_']=ev('cooling')+ev('cooling_fans_pumps');DAY=[31,31,28,31,30,31,30,31,31,30,31,30,31];GR=[.6,.7,.8,.85,.9,.95,1.,1.1,1.2,1.4];cal=D['dd_cal']['2018']
def b400(H_,C_,O_,md,ch,cc,k):  # arrays of yearly use; md = 13 months of degree days; ch, cc = the degree days the yearly use belongs to
  m=[(H_*md[i][0]/ch+C_*md[i][1]/cc+O_*DAY[i]/365)*k for i in range(13)];return sum(np.minimum(.47*m[i]+.53*m[i-1],400) for i in range(1,13))
q['tt4']=q.tt;q['eh4']=q.eh.astype(int);o['b400']={'grid':GR,'adj':[],'raw':[],'SA':[],'DC':[]};tq={'MF5-49':'MF5+','MF50+':'MF5+'};d22,d18=o['mdd'][2022],o['mdd'][2018];s22=[sum(a[j] for a in d22[1:]) for j in(0,1)]
for s in D['seg']:
  a=r[r.t.isin(s['types'])&r.v.isin(s['vs'])&(r.f==s['fuel'])];O=a.e-a.eh_-a.ec_
  for nm_,md in(('adj',d22),('raw',d18)):o['b400'][nm_].append([float(b400(a.eh_,a.ec_,O,md,cal[1],cal[4],k).mean()) for k in GR])
  for n,z in(('SA',q[q.DIVISION=='South Atlantic']),('DC',q[q.state_postal=='DC'])):
    c_=[]
    for t in s['types']:
      zt=z[z.tt==tq.get(t,t)];x=zt[zt.eh==(s['fuel'] in('Resistance','Heat pump'))];x=x if len(x)>=5 else zt
      c_.append([float(np.average(b400(x.KWHSPH,x.KWHCOL,x.KWH-x.KWHSPH-x.KWHCOL,d22,s22[0],s22[1],k),weights=x.NWEIGHT)) for k in GR])
    o['b400'][n].append(np.mean(c_,0).tolist())
z=pd.read_csv(f'{REPO}/data/pepco-public/B/billing_determinants_blocks_rad_2021_2022.csv');z=z[(z.rate_schedule=='R')&(z.year==2022)].pivot_table(index='month',columns='determinant',values='value');o['blk']=[[float(z.loc[m,k]) for k in('Customers','1st 400 kWh','Excess kWh')] for m in range(1,13)]
json.dump(o,open(OUT,'w'),indent=0);print(json.dumps({k:o[k] for k in('fact','wfile','tmin18','solar','gascust','pep','mma','mmaband','dist')},indent=0)[:3500]);print(o['recs']['SA']['cells'],o['recs']['SA']['gas'],o['recs']['DC']['gas'],o['pct'],o['mdd'])
