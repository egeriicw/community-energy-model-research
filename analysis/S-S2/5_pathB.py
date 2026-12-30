"""Path B (national library) inputs for workbook S2: ComStock and ResStock segments, control totals, degree days,
local floor area by use and band, and a resampling test of the scoring.
Usage: python3 -I 5_pathB.py RAWDIR COMSTOCK.parquet RESSTOCK.csv.gz EIA861M.xlsx F861_2024.zip NOAA.csv.gz WXDIR EIA_DIR from_S1.json OUT.json
Reruns 2_aggregate.py on the same raw files to get the building-level screen; writes aggregates only (no cell under five).
WXDIR holds the ComStock weather files named by county (weather/amy2018/<county>_2018.csv in the release).
2025 benchmarking energy is not read (specification 2.4)."""
import sys,json,os,io,zipfile,runpy,tempfile,numpy as np,pandas as pd,openpyxl
RAW,COM,RES,M861,Z861,NOAA,WX,EIA,FS1,OUT=sys.argv[1:11];HERE=os.path.dirname(os.path.abspath(__file__));KB=3.412;P={}
tmp=tempfile.mkdtemp()+'/agg.json';sys.argv=['2_aggregate.py',RAW,COM,RES,tmp];so=sys.stdout;sys.stdout=io.StringIO();G=runpy.run_path(HERE+'/2_aggregate.py');sys.stdout=so
new,old=json.load(open(tmp)),json.load(open(HERE+'/aggregates.json'));assert new==old,'raw files differ from the ones behind aggregates.json';print('2_aggregate.py reproduced');R0=new
u,L,X,r=G['u'],G['L'],G['X'],G['r'];BANDS=G['BANDS'];band=G['band'];CT=G['CT'];USES=G['USES']
# ---------- local property records by use and band (what a community has without benchmarking)
A=pd.concat([L[['a','use']],X.assign(use='Multifamily')[['a','use']]]);A['band']=A.a.map(band);A=A.groupby(['use','band']).a.agg(['size','sum']).reset_index();assert (A['size']>=5).all()
P['assessor']=[dict(use=a,band=b,n=int(n),A=float(s)) for a,b,n,s in A.itertuples(index=False)]
# ---------- library segments: use x band x heating fuel
c=pd.read_parquet(COM);inv={t:k for k,v in CT.items() for t in v};w=c.weight;f=lambda k:c[f'out.{k}.energy_consumption..kwh'].fillna(0)*w
EU={'heat':['electricity.heating'],'cool':['electricity.cooling'],'fans':['electricity.fans','electricity.pumps','electricity.heat_recovery','electricity.heat_rejection'],'light':['electricity.interior_lighting','electricity.exterior_lighting'],'equip':['electricity.interior_equipment'],'refrig':['electricity.refrigeration'],'water':['electricity.water_systems']}
comb=lambda s:np.where(s.isin(['NaturalGas','FuelOil','Propane','Natural Gas','Fuel Oil']),'G',np.where(s.astype(str).str.contains('District'),'D','N'))
d=pd.DataFrame(dict(src='ComStock',use=c['in.comstock_building_type'].map(inv),band=c['in.sqft..ft2'].map(band),f=comb(c['in.heating_fuel']),m=c.bldg_id,A=c['calc.weighted.sqft..ft2'],kwh=f('electricity.total'),**{'e_'+k:sum(f(x) for x in v) for k,v in EU.items()},th=f('natural_gas.total')*KB/100,g_heat=f('natural_gas.heating')*KB/100,g_water=f('natural_gas.water_systems')*KB/100,g_equip=f('natural_gas.interior_equipment')*KB/100,dist=f('district_heating.total')*KB))
assert abs(d[['e_'+k for k in EU]].sum().sum()/d.kwh.sum()-1)<1e-6 and abs(d[['g_heat','g_water','g_equip']].sum().sum()/d.th.sum()-1)<1e-6
rc=lambda k:pd.to_numeric(r[k+'.energy_consumption..kwh'],errors='coerce').fillna(0)*r.weight
ec=[x[4:-len('.energy_consumption..kwh')] for x in r if x.startswith('out.electricity.') and x.endswith('.energy_consumption..kwh')];ec=[x for x in ec if x.split('.')[1] not in('total','net','pv','purchased')]
RM={'heat':['heating','heating_hp_bkup','heating_hp_bkup_fa'],'cool':['cooling'],'fans':['cooling_fans_pumps','heating_fans_pumps','mech_vent','ceiling_fan'],'light':['lighting_exterior','lighting_garage','lighting_interior'],'refrig':['refrigerator','freezer'],'water':['hot_water','hot_water_solar_th']}
e={k:sum(rc('out.electricity.'+x) for x in v) for k,v in RM.items()};known={x for v in RM.values() for x in v};e['equip']=sum(rc('out.'+x) for x in ec if x.split('.')[1] not in known)
UB={'5 to 9 Unit':BANDS[0],'10 to 19 Unit':BANDS[1],'20 to 49 Unit':BANDS[2],'50 or more Unit':BANDS[3]};sq=pd.to_numeric(r['in.sqft..ft2'])*r.weight
gt=rc('out.natural_gas.total')*KB/100;gh=rc('out.natural_gas.heating')*KB/100;gw=rc('out.natural_gas.hot_water')*KB/100;dcols=[x[:-len('.energy_consumption..kwh')] for x in r if x.startswith('out.district_heating.total.energy_consumption')]
d2=pd.DataFrame(dict(src='ResStock',use='Multifamily',band=r['in.geometry_building_type_acs'].map(UB),f=comb(r['in.heating_fuel'].fillna('None')),m=r.bldg_id if 'bldg_id' in r else r.index,A=sq,kwh=rc('out.electricity.total'),**{'e_'+k:v for k,v in e.items()},th=gt,g_heat=gh,g_water=gw,g_equip=gt-gh-gw,dist=(rc(dcols[0])*KB if dcols else 0)))
print('ResStock end uses / total',d2[['e_'+k for k in EU]].sum().sum()/d2.kwh.sum())
D=pd.concat([d,d2],ignore_index=True);D['ki']=D.kwh/D.A;D['gi']=D.th/D.A
def wq(x,wt,q):
    o=np.argsort(x.values);cw=np.cumsum(wt.values[o]);return float(x.values[o][np.searchsorted(cw,q*cw[-1])])
# bands under five models join the next band down; fuel groups under five join the others
D['ub']=D.band;n=D.groupby(['use','band']).m.nunique()
for (a,b),k in n.items():
    if k<5:D.loc[(D.use==a)&(D.band==b),'ub']=BANDS[BANDS.index(b)-1];print('merged',a,b)
SEG=[];FL={'G':'Gas or oil heat','N':'Electric heat','D':'District heat','ND':'Electric or district heat','A':'All (not split)'}
for a in USES:
    for b in BANDS:
        q=D[(D.use==a)&(D.ub==b)]
        if not len(q):continue
        k=q.f.copy();cnt=q.groupby('f').m.nunique()
        if 0<cnt.get('D',0)<5 or 0<cnt.get('N',0)<5:k=k.where(k=='G','ND')
        cn=q.groupby(k).m.nunique()
        if (cn<5).any():k[:]='A'
        for z in('G','N','D','ND','A'):
            s=q[k==z]
            if len(s):SEG.append(dict(src=s.src.iloc[0],use=a,band=b,fuel=FL[z],g=int(z=='G'),models=int(s.m.nunique()),A=float(s.A.sum()),AG=float(s.A[s.f=='G'].sum()),**{x:float(s[x].sum()) for x in['kwh']+['e_'+y for y in EU]+['th','g_heat','g_water','g_equip','dist']},k25=wq(s.ki,s.A,.25),k75=wq(s.ki,s.A,.75),g25=wq(s.gi,s.A,.25),g75=wq(s.gi,s.A,.75)))
P['lib']=SEG;assert min(s['models'] for s in SEG)>=5
# ---------- shops under 10,000 sq ft: stand-alone and strip mall apart (check, correction 10). Memo rows: already inside the segments above
bt=c['in.comstock_building_type'];P['small_retail']=[]
for l,t in(('Stand-alone shop','RetailStandalone'),('Strip mall','RetailStripmall')):
    s=d[(bt==t)&(d.band==BANDS[0])];g=s[s.f=='G'];assert s.m.nunique()>=5 and g.m.nunique()>=5
    P['small_retail'].append(dict(type=l,models=int(s.m.nunique()),A=float(s.A.sum()),AG=float(g.A.sum()),kwhG=float(g.kwh.sum()),thG=float(g.th.sum()),**{x:float(s[x].sum()) for x in('kwh','e_heat','e_cool','th','g_heat','dist')}))
assert not ((bt=='Grocery')&(d.band==BANDS[0])).any()
# ---------- ResStock, all homes and flats in 5+ unit buildings: the national route to electricity billed in flats
ra=pd.read_csv(RES,low_memory=False).dropna(subset=['weight']);k=ra['out.electricity.total.energy_consumption..kwh']*ra.weight;P['res_all']=dict(homes=float(ra.weight.sum()),kwh=float(k.sum()),homes5=float(r.weight.sum()),kwh5=float(d2.kwh.sum()),models=int(len(ra)))
# ---------- benchmarking 2018 to 2024, same screens, 50,000 sq ft and over (check, correction 1). 2025 is not read
b=G['b'];b=b[(b.why=='')&(b.A>=50000)];assert b.REPORTINGYEAR.max()<=2024
P['years']=[dict(year=int(y),use=a,n=int(len(q)),A=float(q.A.sum()),kwh=float(q.kwh.sum()),th=float(q.th.sum())) for (y,a),q in b[b.REPORTINGYEAR>=2018].groupby(['REPORTINGYEAR','use']) if len(q)>=5]
z=b[b.use=='Office'].pivot_table(index='PID',columns='REPORTINGYEAR',values=['kwh','A'])[[('kwh',2018),('kwh',2024),('A',2018),('A',2024)]].dropna();z=z[(z['A',2018]/z['A',2024]).between(.95,1.05)];P['same_offices']=dict(n=int(len(z)),k18=float(z['kwh',2018].sum()),k24=float(z['kwh',2024].sum()))
# ---------- sample facts
wf=c['in.as_simulated_weather_file_2018'];sf=c['calc.weighted.sqft..ft2']
P['sample']=dict(models=int(c.bldg_id.nunique()),rows=int(len(c)),A=float(sf.sum()),count=float(w.sum()),pumas=int(c['in.nhgis_puma_gisjoin'].nunique()),dcwx=float(sf[wf.str.contains('Washington.National')].sum()/sf.sum()),dcwx_models=int(c.bldg_id[wf.str.contains('Washington.National')].nunique()),files=int(wf.nunique()),dist=float(sf[c['in.heating_fuel'].astype(str).str.contains('District')].sum()/sf.sum()),gas=float(sf[comb(c['in.heating_fuel'])=='G'].sum()/sf.sum()),dc=float(sf[c['in.building_subtype'].astype(str).str.endswith('_datacenter')].sum()/sf[c['in.comstock_building_type'].str.contains('Office')].sum()),big=float(sf[c['in.comstock_building_type']=='LargeOffice'].sum()/sf.sum()),res_n=int(len(d2)),res_A=float(sq.sum()))
# ---------- control totals: EIA-861 (monthly form, summed), and the annual form for the utility
x=openpyxl.load_workbook(M861,read_only=True,data_only=True)['Monthly-States'];T={}
for q in x.iter_rows(values_only=True):
    if q[2]=='DC' and q[0] in(2018,2022,2023,2024,2025):
        t=T.setdefault(str(q[0]),[0.]*5+[0]);t[5]+=1
        for i,k in enumerate((5,9,13,17,21)):t[i]+=float(q[k] or 0)*1000
assert all(t[5]==12 for t in T.values());P['eia861m']=T
q=[z for z in openpyxl.load_workbook(io.BytesIO(zipfile.ZipFile(Z861).read('Sales_Ult_Cust_2024.xlsx')),data_only=True)['States'].iter_rows(values_only=True) if z[6]=='DC' and z[1]==15270];P['eia861_utility']=dict(com=sum(float(z[13]) for z in q)*1000,res=sum(float(z[10]) for z in q)*1000)
# ---------- degree days, base 65 F, mean of daily high and low
p=pd.read_csv(NOAA,header=None,usecols=[1,2,3],names=['d','e','v'],low_memory=False);p=p[p.e.isin(['TMIN','TMAX'])];p['v']=pd.to_numeric(p.v)*.18+32;p['d']=pd.to_datetime(p.d.astype(str),errors='coerce');p=p.pivot_table(index='d',columns='e',values='v');t=((p.TMIN+p.TMAX)/2).dropna()
P['dd']={str(y):[float((65-t[t.index.year==y]).clip(lower=0).sum()),float((t[t.index.year==y]-65).clip(lower=0).sum()),int((t.index.year==y).sum())] for y in(2018,2022,2023,2024)}
k=c.groupby('in.as_simulated_nhgis_county_gisjoin')['calc.weighted.sqft..ft2'].sum();h=[]
for g,s in k.items():
    q=pd.read_csv(f'{WX}/{g}.csv');v=q[[z for z in q if 'Dry Bulb' in z][0]]*1.8+32;dy=pd.to_datetime(q[q.columns[0]]).sub(pd.Timedelta('1s')).dt.date;m=v.groupby(dy).agg(['min','max']).mean(axis=1);h.append((g,s,(65-m).clip(lower=0).sum(),(m-65).clip(lower=0).sum()))
h=pd.DataFrame(h,columns=['g','s','h','c']);z=h[h.g=='G1100010'].iloc[0];P['simdd']=dict(counties=int(len(h)),hdd=float((h.h*h.s).sum()/h.s.sum()),cdd=float((h.c*h.s).sum()/h.s.sum()),dc_hdd=float(z.h),dc_cdd=float(z.c))
# ---------- what the failed plausibility rows are made of (kBtu/sq ft site; groups of five or more records)
ty=u.PRIMARYPROPERTYTYPE_EPACALC.fillna(u.PRIMARYPROPERTYTYPE_SELFSELECT);GR=[]
for l,m,rf in(('General hospitals',ty=='Hospital (General Medical & Surgical)','Inpatient'),('Medical offices, clinics and other health',(u.use=='Hospital and health')&(ty!='Hospital (General Medical & Surgical)'),'Outpatient'),('Colleges: all records',u.use=='College/university','Education'),('Colleges: residence halls',(u.use=='College/university')&(ty=='Residence Hall/Dormitory'),'Education')):
    s=u[m];assert len(s)>=5;GR.append(dict(group=l,cbecs=rf,n=int(len(s)),A=float(s.A.sum()),k=float(s.kwh.sum()/s.A.sum()),g=float(s.th.sum()/s.A.sum()),eui=float((s.eui*s.A).sum()/s.A.sum()),med=float(s.eui.median())))
P['diag']=GR;q=d.assign(t=c['in.comstock_building_type']);P['comstock_health']={k:dict(models=int(s.m.nunique()),k=float(s.kwh.sum()/s.A.sum()),g=float(s.th.sum()/s.A.sum()),eui=float((s.kwh.sum()*KB+s.th.sum()*100+s.dist.sum())/s.A.sum())) for k,s in q[q.t.isin(['Hospital','Outpatient'])].groupby('t')}
# ---------- resampling: is the ranking of methods sturdy? buildings resampled within segments, library models within use
def cb(t):
    o={}
    for x in openpyxl.load_workbook(f'{EIA}/{t}.xlsx',data_only=True).worksheets[0].iter_rows(values_only=True):
        if x[0] and str(x[0]).strip() not in o:o[str(x[0]).strip()]=x
    return o
c14=cb('c14');CN={'Office':'Office','K-12 school':'Education','College/university':'Education','Hospital and health':'Health care','Hotel':'Lodging','Retail':'Mercantile','Food service':'Food service','Worship':'Religious worship','Warehouse':'Warehouse and storage','District government':'Public order and safety','Federal':'Federal','Other and mixed use':'Public assembly'}
P['cbecs_inout']={k:dict(k=c14[k][2],eui=v) for k,v in(('Inpatient',cb('c4')['Inpatient'][2]),('Outpatient',cb('c4')['Outpatient'][2]),('Education',cb('c4')['Education'][2]))}
X1=json.load(open(FS1))['A'];import csv
N2G,CAK=.75,600.;SFM=R0['mf_units']['known_area']/R0['mf_units']['known_units'];SR=next(q for q in P['small_retail'] if q['type']=='Stand-alone shop')   # defaults on Assumptions
mma=[float(q['value']) for q in csv.DictReader(open(HERE+'/../../data/pepco-public/atlas/class_table_annual.csv')) if q['measure']=='kwh' and q['year']=='2024' and q['schedule_or_class']=='MMA'][0]
CTL=T['2024'][1]+mma+X1['n5']*X1['k5'];PA=A.set_index(['use','band'])['sum']
ms=u.assign(band=u.A.map(band));ks=[k for k,q in ms.groupby(['use','band']) if len(q)>=5];rng=np.random.default_rng(7);grp={k:q[['A','kwh']].values for k,q in ms.groupby(['use','band'])}
base=D.groupby(['use','ub','m'])[['A','kwh']].sum().reset_index();mod=set(CT)
def once(bs):
    if bs:
        parts=[]
        for a,q in base.groupby('use'):
            ids=q.m.unique();cnt=pd.Series(rng.choice(ids,len(ids))).value_counts();z=cnt.reindex(q.m).fillna(0).values;parts.append(q.assign(A=q.A*z,kwh=q.kwh*z))
        b=pd.concat(parts)
    else:b=base
    s=b.groupby(['use','ub'])[['A','kwh']].sum();us=b.groupby('use')[['A','kwh']].sum()
    def lib(a,bd):
        a='Office' if a=='Federal' else a
        if a not in mod and a!='Multifamily':return c14[CN[a]][2]
        if a=='Retail' and bd==BANDS[0]:return SR['kwh']/SR['A']   # held fixed: no scored building is in this cell
        q=s.loc[(a,bd)] if (a,bd) in s.index and s.loc[(a,bd)].A>0 else us.loc[a];v=q.kwh/q.A;return v*N2G+CAK/SFM if a=='Multifamily' else v
    cbx=lambda k:lib(*k) if k[0]=='Multifamily' else c14[CN[k[0]]][2]   # the survey has no apartments: same library value in both
    kB={k:lib(*k) for k in PA.index};kC={k:cbx(k) for k in PA.index};fB=CTL/sum(PA[k]*kB[k] for k in PA.index);fC=CTL/sum(PA[k]*kC[k] for k in PA.index);av=CTL/PA.sum();o=[]
    m={k:(grp[k][rng.integers(0,len(grp[k]),len(grp[k]))] if bs else grp[k]).sum(0) for k in ks}
    for sel in([k for k in ks if k[0] in mod],ks):
        t=sum(m[k][1] for k in sel);W=lambda g:sum(abs(g(k)*m[k][0]-m[k][1]) for k in sel)/t
        o+=[W(lambda k:lib(*k)),W(lambda k:lib(*k)*fB),W(lambda k:cbx(k)),W(lambda k:cbx(k)*fC),W(lambda k:av)]
    return o+[fB]
b0=once(False);bs=np.array([once(True) for _ in range(1000)]);nm=[g+m for g in('modelled|','all|') for m in('B','Bcal','C','Ccal','avg')]
P['boot']=dict(point=dict(zip(nm+['fB'],[float(x) for x in b0])),low=dict(zip(nm+['fB'],np.percentile(bs,2.5,axis=0).tolist())),high=dict(zip(nm+['fB'],np.percentile(bs,97.5,axis=0).tolist())),win={g+z:float((bs[:,i]<bs[:,j]).mean()) for g,o in(('modelled|',0),('all|',5)) for z,i,j in(('B<C',o,o+2),('Bcal<Ccal',o+1,o+3),('Bcal<avg',o+1,o+4),('B<avg',o,o+4))},n=1000)
json.dump(P,open(OUT,'w'),indent=1);print(P['boot']);print(len(SEG),'library segments')
