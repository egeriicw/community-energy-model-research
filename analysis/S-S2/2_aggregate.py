"""Screen, join and aggregate DC data for workbook S2; fit the size regression.
Usage: python3 -I 2_aggregate.py RAWDIR COMSTOCK_META.parquet RESSTOCK_META.csv.gz OUT.json
Writes segment aggregates and coefficients only; no building rows leave the scratch folder.
Base year 2024. The 2025 benchmarking energy fields are the locked test set and are not read."""
import sys,json,re,warnings,numpy as np,pandas as pd
warnings.filterwarnings('ignore')
from sklearn.linear_model import RidgeCV,Ridge
RAW,COM,RES,OUT=sys.argv[1:5];R={};KB=3.412
M=['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER']
E=['ELECTRICITYUSE_KBTU_'+m for m in M];G=['NATURALGAS_KBTU_'+m for m in M]
rd=lambda f:pd.DataFrame(json.load(open(f'{RAW}/{f}')))
nz=lambda s:s.astype(str).str.replace(r'\s+',' ',regex=True).str.strip()
b,l25,cam,con,its,gsa=map(rd,['bench_2018_2024.json','bench_2025_no_energy.json','cama_com.json','cama_condo.json','itspe.json','gsa.json'])
num=[c for c in b.columns if c.endswith(('KBTU','KWH','THERMS','AREA','YEARBUILT','_FT')) or '_KBTU_' in c]
for c in num:b[c]=pd.to_numeric(b[c],errors='coerce')
for c in('TAXRECORDFLOORAREA','REPORTEDBUILDINGGROSSFLOORAREA'):l25[c]=pd.to_numeric(l25[c],errors='coerce')
cam['LIVING_GBA']=pd.to_numeric(cam.LIVING_GBA,errors='coerce').fillna(0);con['LIVING_GBA']=pd.to_numeric(con.LIVING_GBA,errors='coerce').fillna(0)
USES=['Office','Multifamily','K-12 school','College/university','Hospital and health','Hotel','Retail','Food service','Worship','Warehouse','District government','Federal','Other and mixed use']
BANDS=['Under 10,000','10,000-25,000','25,000-50,000','50,000 and over']
band=lambda a:BANDS[0] if a<1e4 else BANDS[1] if a<2.5e4 else BANDS[2] if a<5e4 else BANDS[3]
FED=r'^(THE )?UNI?TED STATES (OF AMERICA|GOVERNMENT|POSTAL)|GENERAL SERVICES ADMIN|^U ?S A$|SMITHSONIAN|^NATIONAL GALLERY';DIST=r'^(THE )?(GOVERNMENT OF THE )?DISTRICT OF COL(UMBIA|UBMIA)|& DISTRICT OF COL|AND DISTRICT OF COL'
UNI=r'GEORGETOWN UNIV|GEORGETOWN COLLEGE|GEORGE WASHINGTON UNIV|HOWARD UNIV|AMERICAN UNIVERSITY|CATHOLIC UNIVERSITY|GALLAUDET|TRINITY (WASH|COLL)|JOHNS? HOPKINS UNIV|UNIVERSITY OF THE DISTRICT'
# ---------- benchmarking: screens
own=b.OWNEROFRECORD.fillna('').str.upper();nm=b.PROPERTYNAME.fillna('');ty=b.PRIMARYPROPERTYTYPE_EPACALC.fillna(b.PRIMARYPROPERTYTYPE_SELFSELECT).fillna('')
INFRA=['Wastewater Treatment Plant','Drinking Water Treatment & Distribution','Other - Utility','Energy/Power Station']
MAP={'Office':'Office','Financial Office':'Office','Bank Branch':'Office','Multifamily Housing':'Multifamily','Senior Living Community':'Multifamily','K-12 School':'K-12 school','Pre-school/Daycare':'K-12 school','College/University':'College/university','Residence Hall/Dormitory':'College/university','Hotel':'Hotel','Hospital (General Medical & Surgical)':'Hospital and health','Other/Specialty Hospital':'Hospital and health','Medical Office':'Hospital and health','Urgent Care/Clinic/Other Outpatient':'Hospital and health','Outpatient Rehabilitation/Physical Therapy':'Hospital and health','Residential Care Facility':'Hospital and health','Ambulatory Surgical Center':'Hospital and health',
'Retail Store':'Retail','Supermarket/Grocery Store':'Retail','Strip Mall':'Retail','Enclosed Mall':'Retail','Other - Mall':'Retail','Wholesale Club/Supercenter':'Retail','Food Sales':'Retail','Convenience Store without Gas Station':'Retail','Restaurant':'Food service','Food Service':'Food service','Other - Restaurant/Bar':'Food service','Bar/Nightclub':'Food service','Fast Food Restaurant':'Food service','Worship Facility':'Worship','Non-Refrigerated Warehouse':'Warehouse','Refrigerated Warehouse':'Warehouse','Self-Storage Facility':'Warehouse','Distribution Center':'Warehouse','Manufacturing/Industrial Plant':'Warehouse'}
b['use']=ty.map(MAP).fillna('Other and mixed use')
b.loc[ty.isin(['Mixed Use Property','College/University'])&nm.str.contains(r'universit|foggy bottom|mount vernon campus|georgetown law|milken|theological|wcl ',case=False),'use']='College/university'
dg=own.str.contains(DIST)&~own.str.contains('HOUSING AUTH')&~b.use.isin(['K-12 school','Multifamily','College/university']);b.loc[dg,'use']='District government'
b['A']=b.REPORTEDBUILDINGGROSSFLOORAREA
z=lambda c:b[c].fillna(0)
b['kwh']=b.ELECTRICITYUSE_GRID_KWH;b['pv']=z('ELECTRICITYUSE_RENEWABLE_KWH');b['th']=z('NATURALGASUSE_THERMS');b['oil']=z('FUELOILANDDIESELFUELUSEKBTU')
b['dh']=z('DISTRSTEAM_KBTU')+z('DISTRHOTWATER_KBTU');b['dc']=z('DISTRCHILLEDWATER_KBTU')
b['eui']=(b.kwh*KB+b.pv*KB+b.th*100+b.oil+b.dh+b.dc)/b.A;ee=b.kwh*KB/b.A;ge=b.th*100/b.A
b['pa']=b.PMPARENTPROPERTYID.fillna('');b['pm']=b.PMPROPERTYID.fillna('')
REASON=[('No data expected or filed (exempt, or no report received)',b.REPORTSTATUS.isin(["Exempt from this year's disclosure",'No Report Received'])),
('Report incomplete (status)',b.REPORTSTATUS.eq('Incomplete Report')),
('No floor area reported',~(b.A>0)),
('Any month of electricity missing or zero',~(b[E].gt(0).all(axis=1)&(b.kwh>0))),
('Electricity intensity outside 1-400 kBtu/sq ft',~ee.between(1,400)),
('Gas intensity over 300 kBtu/sq ft',ge>300),
('Water, wastewater or utility plant, not a building',ty.isin(INFRA))]
b['why']='';
for r,m in REASON:b.loc[m&(b.why==''),'why']=r
# child whose parent property also reports usable data in the same year is dropped (parent replaces children)
for y,g in b[b.why==''].groupby('REPORTINGYEAR'):
    par=set(g.pm);ch=g[(g.pa!='')&(g.pa!=g.pm)&g.pa.isin(par)];b.loc[ch.index,'why']='Child of a parent record that is counted'
    d=g[(g.why=='')&g.duplicated(['SSL','A','kwh'])];b.loc[d.index,'why']='Duplicate of another record'
lab=[r for r,_ in REASON]+['Child of a parent record that is counted','Duplicate of another record']
R['screen']={str(y):dict(records=int(len(g)),usable=int((g.why=='').sum()),usable_gwh=float(g[g.why==''].kwh.sum()/1e6),**{k:int((g.why==k).sum()) for k in lab}) for y,g in b.groupby('REPORTINGYEAR')}
R['screen_labels']=lab
R['usable_by_band']={str(y):{k:int(v) for k,v in g[g.why==''].A.map(band).value_counts().items()} for y,g in b.groupby('REPORTINGYEAR')}
R['status2025']={k:int(v) for k,v in l25.REPORTSTATUS.value_counts().items()}
u=b[(b.why=='')&(b.REPORTINGYEAR==2024)].copy();u['src']=2024
lots=lambda s:[x for x in (re.sub(r'\s+',' ',p).strip() for p in str(s).split(';')) if x and x!='None']
used=set(k for s in u.SSL for k in lots(s))
for y in(2023,2022):
    g=b[(b.why=='')&(b.REPORTINGYEAR==y)&~b.PID.isin(u.PID)];g=g[[not(set(lots(s))&used) for s in g.SSL]].copy()
    p=g.pa[(g.pa!='')];g=g[~g.pa.isin(set(u.pm))|(g.pa=='')]
    g['src']=y;u=pd.concat([u,g]);used|=set(k for s in g.SSL for k in lots(s))
u['heat']='N'
wg=(u[[G[11],G[0],G[1],G[2]]].fillna(0).sum(axis=1)-4*u[[G[5],G[6],G[7]]].fillna(0).mean(axis=1))/u.A;nog=u[G].fillna(0).sum(axis=1)==0
u.loc[(wg>=2)|(nog&(ge.loc[u.index]>10))|(u.oil/u.A>=5),'heat']='G';u.loc[u.dh/u.A>=5,'heat']='D'
# ---------- assessor stock, by tax lot
its['K']=nz(its.SSL);its['SQ']=its.K.str.rsplit(' ',n=1).str[0];O=its.set_index('K')
cam['K']=nz(cam.SSL);L=cam.groupby('K').agg(a=('LIVING_GBA','sum'),nb=('BLDG_NUM','size'),units=('NUM_UNITS',lambda s:pd.to_numeric(s,errors='coerce').sum()),ayb=('AYB',lambda s:pd.to_numeric(s,errors='coerce').replace(0,np.nan).median()),uc=('USECODE','first'))
L=L.join(O[['USECODE','OWNERNAME','NEWIMPR','SQ']]);L['uc']=L.USECODE.fillna(L.uc.fillna(0).astype(int).astype(str).str.zfill(3));L['own']=L.OWNERNAME.fillna('').str.upper().str.strip();L['SQ']=L.SQ.fillna(pd.Series(L.index,index=L.index).str.rsplit(' ',n=1).str[0])
inv=L[L.uc.isin(['216','217','016','017'])].copy()
SKIP=['001','011','012','013','014','015','018','019','023','024','025','063','214','216','217','016','017','064','091','092','093','094','095','096','191','192','193','194','195','196','117']
sk=L[L.uc.isin(SKIP)];R['skipped']={k:[int(v.a.size),float(v.a.sum())] for k,v in sk.groupby('uc')}
L=L[~L.uc.isin(SKIP)].copy()
st=set(k for s in b.SSL[ty.eq('Stadium (Open)')] for k in re.split(r'\s*;\s*',re.sub(r'\s+',' ',str(s))));j=L.index.isin(st);R['stadiums_removed']=[int(j.sum())];L=L[~j]
CODE={**{k:'Office' for k in('051','052','053','056','057','058','059','061')},**{k:'Multifamily' for k in('021','022','026','027','028','029','126','127')},**{k:'Hotel' for k in('031','032','033','035','037','039')},'036':'College/university','038':'College/university',**{k:'Retail' for k in('041','042','043','044','046','047','048','049')},**{k:'Food service' for k in('045','067','068')},**{k:'Warehouse' for k in('071','073','074','075','076','078','079')},'081':'Worship','082':'Hospital and health','088':'Hospital and health','083':'K-12 school'}
L['use']=L.uc.map(CODE).fillna('Other and mixed use');R['codemap']=CODE
PT=its.drop_duplicates('USECODE').set_index('USECODE').PROPTYPE.to_dict()
uni=L.own.str.contains(UNI);L.loc[uni&L.uc.isin(['083','089','084','036','081','086','087','034','029','052','051','059']),'use']='College/university'
fed=L.own.str.contains(FED)&~L.own.str.contains(DIST);L.loc[fed,'use']='Federal'
dg=L.own.str.contains(DIST)&~L.own.str.contains('HOUSING AUTH')&~L.use.isin(['K-12 school','Multifamily','College/university']);L.loc[dg,'use']='District government'
# commercial condominium units: combine units of one square and use into one property
cc=L.uc.isin(['048','056','057','058']);# many commercial condominium units carry the whole building's area: count each repeated large value once per square
q=L[cc].assign(dup=lambda d:d.duplicated(['SQ','a'])&(d.a>=20000));R['condo_repeat']=[int(q.dup.sum()),float(q.a[q.dup].sum())]
g=q.assign(a=q.a.where(~q.dup,0)).groupby(['SQ','use']).agg(a=('a','sum'),nb=('nb','size'),units=('units','sum'),ayb=('ayb','median'),uc=('uc','first'),own=('own','first'),NEWIMPR=('NEWIMPR','sum'));R['comm_condo_units']=int(cc.sum())
g=g.reset_index();g.index=['CC '+s+' '+x for s,x in zip(g.SQ,g.use)];L=pd.concat([L[~cc],g])
# area: assessor; else benchmarking list's tax-record or reported area; else improvement value
R['zero_area_lots']=int((L.a<=0).sum())
tx={}
for d in(b[b.REPORTINGYEAR>=2022],l25):
    for s,a,r in zip(d.SSL,d.TAXRECORDFLOORAREA,d.REPORTEDBUILDINGGROSSFLOORAREA):
        q=lots(s);v=r if r and r>0 else a
        if len(q)==1 and v and v>0:tx[q[0]]=v
m=L.a<=0;L['asrc']='assessor';f=pd.Series(L.index,index=L.index).map(tx);L.loc[m&f.notna(),'asrc']='benchmark list';L.loc[m&f.notna(),'a']=f
ok=(L.a>1000)&(L.NEWIMPR>1e5);v=(L[ok].NEWIMPR/L[ok].a).groupby(L[ok].use).median();m=(L.a<=0)&(L.NEWIMPR>1e5);L.loc[m,'a']=L[m].NEWIMPR/L[m].use.map(v);L.loc[m,'asrc']='improvement value'
R['area_source']={k:[int(x.a.size),float(x.a.sum())] for k,x in L[L.a>0].groupby('asrc')}
R['zero_left']=int((L.a<=0).sum());L=L[L.a>0]
# residential condominium buildings: complexes of 5+ units, plus condominium units held in the commercial table
con['K']=nz(con.SSL);con['SQ']=con.K.str.rsplit(' ',n=1).str[0];con['lot']=pd.to_numeric(con.K.str.rsplit(' ',n=1).str[1],errors='coerce')
X=con.groupby(['SQ','CMPLX_NUM']).agg(net=('LIVING_GBA','sum'),units=('K','size'),lo=('lot','min'),hi=('lot','max'),ayb=('AYB',lambda s:pd.to_numeric(s,errors='coerce').replace(0,np.nan).median())).reset_index()
add={};loose={}
for k,a in zip(inv.index,inv.a):
    sq,lt=k.rsplit(' ',1);lt=pd.to_numeric(lt,errors='coerce');q=X[X.SQ==sq]
    if len(q):
        d=np.minimum((q.lo-lt).abs(),(q.hi-lt).abs()).where((lt<q.lo)|(lt>q.hi),0);i=d.idxmin();p=add.setdefault(i,[0,0])
    else:p=loose.setdefault(sq,[0,0])
    p[0]+=a;p[1]+=1
for i,(a,n) in add.items():X.loc[i,'net']+=a;X.loc[i,'units']+=n
X=pd.concat([X,pd.DataFrame([dict(SQ=s,CMPLX_NUM=-1,net=a,units=n) for s,(a,n) in loose.items()])],ignore_index=True)
small=X[X.units<5];R['condo_small']=[int(len(small)),int(small.units.sum()),float(small.net.sum())];X=X[(X.units>=5)&(X.net>0)].copy();R['condo_all']=[int(len(X)),int(X.units.sum()),float(X.net.sum())]
# ---------- which assessor properties the benchmarked records cover
cov=np.zeros(len(L),bool);pos={k:i for i,k in enumerate(L.index)};lk=[];xused=set();rat=[];hit=dict(lot=0,condo=0,none=0);areaL=L.a.values;own_i={}
for i,(o,s) in enumerate(zip(L.own,L.SQ)):own_i.setdefault((o,s),[]).append(i)
u['cu']=0.;u['ca']=0.
for ix,r in u.reset_index(drop=True).iterrows():
    ks=lots(r.SSL);idx=[pos[k] for k in ks if k in pos];a=0;un=0
    if idx:
        hit['lot']+=1;a=areaL[idx].sum();un=L.units.values[idx].sum()
        if r.A>1.5*a and r.A>5e4:   # campus or multi-lot property: same owner, same square
            for i in list(idx):
                for j in own_i.get((L.own.values[i],L.SQ.values[i]),[]):
                    if L.own.values[i] and j not in idx and a+areaL[j]<=1.2*r.A and not cov[j]:idx.append(j);a+=areaL[j];un+=L.units.values[j]
        cov[idx]=True
    else:
        sq=[k.rsplit(' ',1)[0] for k in ks];q=X[X.SQ.isin(sq)&~X.index.isin(xused)]
        if len(q) and r.use in('Multifamily','Other and mixed use','Hotel','Office'):
            e=(q.net/r.A);q=q[(e>.4)&(e<1.3)]
            if len(q):i=(np.log(q.net/r.A/.8)).abs().idxmin();xused.add(i);un=X.units[i];a=X.net[i];rat.append((X.net[i],r.A));hit['condo']+=1
            else:hit['none']+=1
        else:hit['none']+=1
        if a==0:   # last resort: an uncovered lot in the same square with nearly the same area
            c=[i for i in np.flatnonzero(L.SQ.isin(sq).values&~cov) if .7<areaL[i]/r.A<1.4]
            if c:i=min(c,key=lambda i:abs(np.log(areaL[i]/r.A)));cov[i]=True;a=areaL[i];un=L.units.values[i];hit['none']-=1;hit['square and area']=hit.get('square and area',0)+1
    lk.append((un,a))
u['cu']=[p[0] for p in lk];u['ca']=[p[1] for p in lk]
uv=u.OWNEROFRECORD.fillna('').str.upper()+' '+u.PROPERTYNAME.fillna('').str.upper()
KEYS=dict(GEORGETOWN=r'GEORGETOWN (UNIV|COLL)',GW=r'GEORGE WASHINGTON UNIV',HOWARD=r'HOWARD UNIV',AU=r'AMERICAN UNIVERSITY',CUA=r'CATHOLIC UNIV',GALL='GALLAUDET',TRIN=r'TRINITY (WASH|COLL)',UDC='UNIVERSITY OF THE DISTRICT')
cl=0;ca=0
big=u[u.A>5e5]
for k,rx in KEYS.items():
    if (uv.loc[big.index].str.contains(rx)|((k=='GW')&big.PROPERTYNAME.fillna('').str.contains('Foggy Bottom'))).any():
        j=L.own.str.contains(rx).values&~cov&(L.use=='College/university').values;cl+=int(j.sum());ca+=float(areaL[j].sum());cov|=j
R['campus_lots']=[cl,ca];R['match']=hit;R['unmatched']=[int((u.ca==0).sum()),float(u.A[u.ca==0].sum()),float(u.kwh[u.ca==0].sum())]
rat=np.array(rat);NG=float(rat[:,0].sum()/rat[:,1].sum());R['net_to_gross']=[NG,len(rat)]
X['a']=X.net/NG
R['cov_assessor']=[int(cov.sum()),float(areaL[cov].sum())+float(X.a[X.index.isin(xused)].sum())]
R['assessor_total']=[int(len(L)+len(X)),float(L.a.sum()+X.a.sum())]
U=pd.concat([L[~cov][['a','use','nb','units','ayb','asrc']],X[~X.index.isin(xused)].assign(use='Multifamily',nb=1,asrc='condominium units')[['a','use','nb','units','ayb','asrc']]],ignore_index=True)
R['assessor_by_use']={k:[int(len(g)),float(g.a.sum())] for k,g in pd.concat([L[['a','use']],X.assign(use='Multifamily')[['a','use']]]).groupby('use')}
fd=pd.concat([L[['a','use']]]);fd=fd[fd.use=='Federal'];R['federal_assessor']=[int(len(fd)),float(fd.a.sum())]
gs=gsa[gsa.REAL_PROPERTY_ASSET_TYPE=='BUILDING'].copy();gs['q']=pd.to_numeric(gs.BUILDING_RENTABLE_SQUARE_FEET,errors='coerce');R['gsa']={k:[int(g.q.gt(0).sum()),float(g.q.sum())] for k,g in gs.groupby('OWNED_OR_LEASED')}
# ---------- regression on 2024 usable records of 10,000+ sq ft
u['band']=u.A.map(band);U['band']=U.a.map(band);u['lA']=np.log(u.A)-11;U['lA']=np.log(U.a)-11
u['yb']=((u.YEARBUILT.where(u.YEARBUILT.between(1750,2026))).fillna(u.YEARBUILT[u.YEARBUILT.between(1750,2026)].median())-1960)/40
U['yb']=((U.ayb.where(U.ayb.between(1750,2026))).fillna(U.ayb[U.ayb.between(1750,2026)].median())-1960)/40
F=u[(u.src==2024)&(u.A>=1e4)].copy();vc=F.use.value_counts();KEEP=[x for x in USES if vc.get(x,0)>=15];R['fit_n']={k:int(v) for k,v in vc.items()};R['fit_uses']=KEEP
F['fu']=F.use.where(F.use.isin(KEEP),'Pooled');cols=sorted(set(F.fu))
def XM(q,gas):
    d=[q.lA.values,q.yb.values]+([] if gas else [(q.heat=='G').values.astype(float)])
    return np.array(d+[(q.fu==k).values.astype(float) for k in cols]+[(q.fu==k).values*q.lA.values for k in cols]).T
def fitm(q,y,w,gas):
    A=XM(q,gas);m=RidgeCV(np.logspace(-2,3,12)).fit(A,y);p=np.exp(m.predict(A));g=pd.DataFrame(dict(t=q.fu.values,a=np.exp(y)*w,p=p*w)).groupby('t').sum();return m,(g.a/g.p).to_dict()
def pr(m,s,q,gas):return np.exp(m.predict(XM(q,gas)))*q.fu.map(s).fillna(1).values
def stats(q,yv,gas):
    y=np.log(yv);rng=np.random.default_rng(1);f=rng.integers(0,10,len(q));o=np.zeros(len(q))
    for i in range(10):
        m,s=fitm(q[f!=i],y[f!=i],q.A.values[f!=i],gas);o[f==i]=pr(m,s,q[f==i],gas)
    m,s=fitm(q,y,q.A.values,gas);fit=m.predict(XM(q,gas))
    out=dict(n=int(len(q)),alpha=float(m.alpha_),r2_log=float(1-((y-fit)**2).sum()/((y-y.mean())**2).sum()),r2_log_cv=float(1-((y-np.log(o))**2).sum()/((y-y.mean())**2).sum()),median_abs_err_cv=float(np.median(abs(o/yv-1))),total_bias_cv=float((o*q.A).sum()/(yv*q.A).sum()-1))
    big=(q.A>=5e4).values;m2,s2=fitm(q[big],y[big],q.A.values[big],gas)
    ta=(yv*q.A)[big].groupby(q.fu[big]).sum()/q.A[big].groupby(q.fu[big]).sum()
    for nmz,lo,hi in(('25-50k',2.5e4,5e4),('10-25k',1e4,2.5e4)):
        t=((q.A>=lo)&(q.A<hi)).values;act=(yv*q.A)[t].sum();out['size_'+nmz]=dict(n=int(t.sum()),reg_bias=float((pr(m2,s2,q[t],gas)*q.A[t]).sum()/act-1),type_bias=float((q.fu[t].map(ta).fillna(0)*q.A[t]).sum()/act-1))
    co=dict(intercept=float(m.intercept_),lnA=float(m.coef_[0]),vintage=float(m.coef_[1]),gasheat=0. if gas else float(m.coef_[2]))
    o0=2 if gas else 3
    for i,k in enumerate(cols):co[k]=dict(use=float(m.coef_[o0+i]),slope=float(m.coef_[o0+len(cols)+i]),smear=float(s[k]))
    return m,s,out,co
me,se,R['stat_e'],R['coef_e']=stats(F,F.kwh/F.A,False)
FG=F[(F.heat=='G')&(F.th/F.A>.01)];mg,sg,R['stat_g'],R['coef_g']=stats(FG,FG.th/FG.A,True)
R['pooled_uses']=[x for x in USES if x not in KEEP]
# gas intensity of records with no combustion heat seen
n0=u[u.heat!='G'];R['gas_nonheat']=float(n0.th.sum()/n0.A.sum())
R['district']=dict(n=int((u.heat=='D').sum()),area=float(u.A[u.heat=='D'].sum()),kbtu=float(u.dh[u.heat=='D'].sum()),n_chilled=int((u.dc>0).sum()),n_oil=int((u.oil>0).sum()),oil=float(u.oil.sum()),pv=float(u.pv.sum()),n_pv=int((u.pv>0).sum()))
# ---------- library intensities (ComStock DC, ResStock 5+ unit)
c=pd.read_parquet(COM);w=c.weight;sf=c['calc.weighted.sqft..ft2'];kc=[x for x in c if x.startswith('out.electricity.total.energy_consumption..kwh')][0];gc=[x for x in c if x.startswith('out.natural_gas.total.energy_consumption..kwh')][0]
CT={'Office':['LargeOffice','MediumOffice','SmallOffice'],'K-12 school':['PrimarySchool','SecondarySchool'],'Hospital and health':['Hospital','Outpatient'],'Hotel':['LargeHotel','SmallHotel'],'Retail':['RetailStandalone','RetailStripmall','Grocery'],'Food service':['FullServiceRestaurant','QuickServiceRestaurant'],'Warehouse':['Warehouse']}
hf=[x for x in c if x in('in.heating_fuel','in.comstock_heating_fuel')];hf=hf[0] if hf else None;R['library']={};bt='in.comstock_building_type'
for k,v in CT.items():
    q=c[bt].isin(v);r={}
    isg=c[hf].astype(str).str.contains('Gas') if hf else (c[gc]>0)
    r['kwh_all']=float((c[kc]*w)[q].sum()/sf[q].sum());r['n']=int(q.sum())
    for nmz,h in(('G',isg),('N',~isg)):
        s=q&h;r['kwh_'+nmz]=float((c[kc]*w)[s].sum()/sf[s].sum()) if s.sum()>=5 else r['kwh_all']
    s=q&isg;r['th_G']=float((c[gc]*w)[s].sum()/sf[s].sum()*KB/100);R['library'][k]=r
dq=c[hf].astype(str).str.contains('District');R['comstock_district']=dict(share=float(sf[dq].sum()/sf.sum()),kbtu_sf=float((c[[x for x in c if x.startswith('out.district_heating.total.energy_consumption..kwh')][0]]*w)[dq].sum()/sf[dq].sum()*KB) if [x for x in c if x.startswith('out.district_heating.total.energy_consumption..kwh')] else None,cols=[x for x in c if 'district_heating.total' in x][:3])
r=pd.read_csv(RES,low_memory=False);r=r[r['in.geometry_building_type_recs'].str.contains(r'5\+')];ec=[q for q in r if q.startswith('out.electricity.total.energy_consumption') and 'intensity' not in q][0];gx=[q for q in r if q.startswith('out.natural_gas.total.energy_consumption') and 'intensity' not in q][0];sq=pd.to_numeric(r[[q for q in r if q.startswith('in.sqft')][0]],errors='coerce');isg=r['in.heating_fuel'].eq('Natural Gas')
f=lambda x,s,k=1:float((x*r.weight)[s].sum()/(sq*r.weight)[s].sum()*k);al=isg|True;R['library']['Multifamily']=dict(kwh_all=f(r[ec],al),kwh_G=f(r[ec],isg),kwh_N=f(r[ec],~isg),th_G=f(r[gx],isg,KB/100),n=int(len(r)))
# ---------- test of the rule actually used under 25,000 sq ft: middle of regression, type average and library (correction 5)
SURV={'College/university':9.4,'Worship':4.9,'District government':13.9,'Other and mixed use':12.1} # CBECS 2018 table C14 means, as on the workbook's Inputs, for uses the library does not model
def mid3(tr,te):
    m,s0=fitm(tr,np.log(tr.kwh/tr.A),tr.A.values,False);ta=tr.kwh.groupby(tr.fu).sum()/tr.A.groupby(tr.fu).sum()
    p=pd.DataFrame(dict(r=pr(m,s0,te,False),t=te.fu.map(ta).values,l=te.use.map(lambda k:R['library'][k]['kwh_all'] if k in R['library'] else SURV.get(k)).values.astype(float)))
    act=te.kwh.sum();return [float((v*te.A.values).sum()/act-1) for v in(p.r,p.t,p.l,p.median(axis=1))]
bg=F[F.A>=5e4];R['mid3']={}
for nmz,te in(('10-25k',F[F.A<2.5e4]),('10-25k District-owned',F[(F.A<2.5e4)&(F.use=='District government')]),('10-25k other owners',F[(F.A<2.5e4)&(F.use!='District government')])):
    rs=np.random.RandomState(1);bt=np.array([mid3(bg.sample(frac=1,replace=True,random_state=rs),te.sample(frac=1,replace=True,random_state=rs)) for _ in range(200)])
    R['mid3'][nmz]=dict(n=int(len(te)),bias=dict(zip(('regression','type average','library','middle'),mid3(bg,te))),low=[float(x) for x in np.percentile(bt,2.5,axis=0)],high=[float(x) for x in np.percentile(bt,97.5,axis=0)])
# ---------- small-cell rules
n=u.groupby(['use','band']).size();bad=[k for k in n.index if n[k]<5];mk=[(a,z) in bad for a,z in zip(u.use,u.band)];d=u[mk]
R['small_measured']=dict(records=int(len(d)),kwh=float(d.kwh.sum()),area=float(d.A.sum()),cells=len(bad))
U=pd.concat([U,pd.DataFrame(dict(a=d.A,use=d.use,nb=1,units=d.cu,ayb=d.YEARBUILT,asrc='benchmark record, cell under five',band=d.band,lA=d.lA,yb=d.yb))],ignore_index=True);u=u[~np.array(mk)]
n=U.groupby(['use','band']).size();bad=[k for k in n.index if n[k]<5 and k[0]!='Other and mixed use'];mk=np.array([(a,z) in bad for a,z in zip(U.use,U.band)]);R['small_unmeasured']=dict(properties=int(mk.sum()),area=float(U.a[mk].sum()),cells=len(bad));U.loc[mk,'use']='Other and mixed use'
u['fr']=u.heat.map({'G':'G','N':'N','D':'N'})
SEG=[]
for us in USES:
    for bd in BANDS:
        q=u[(u.use==us)&(u.band==bd)];v=U[(U.use==us)&(U.band==bd)]
        if not len(q) and not len(v):continue
        ng=(q.fr=='G').sum();fr=['G','N'] if ng>=5 and len(q)-ng>=5 else ['A']
        for h in fr:
            s=q if h=='A' else q[q.fr==h];e=s.eui
            SEG.append(dict(use=us,band=bd,fuel=h,n=int(len(s)),A=float(s.A.sum()),kwh=float(s.kwh.sum()),th=float(s.th.sum()),dh=float(s.dh.sum()),dc=float(s.dc.sum()),oil=float(s.oil.sum()),pv=float(s.pv.sum()),nG=int((s.fr=='G').sum()),AG=float(s.A[s.fr=='G'].sum()),n_old=int((s.src!=2024).sum()),kwh_old=float(s.kwh[s.src!=2024].sum()),q1=float(e.quantile(.25)) if len(s) else None,q2=float(e.median()) if len(s) else None,q3=float(e.quantile(.75)) if len(s) else None))
R['seg']=SEG
R['unm']=[dict(use=k[0],band=k[1],n=int(len(g)),bldg=int(g.nb.sum()),A=float(g.a.sum()),lA=float((g.lA*g.a).sum()/g.a.sum()),yb=float((g.yb*g.a).sum()/g.a.sum()),A_imp=float(g.a[g.asrc=='improvement value'].sum())) for k,g in U.groupby(['use','band'])]
# dwelling units behind benchmarked apartment records, scaled for blank counts
m=u[u.use=='Multifamily'];h=m[(m.cu>=5)&(m.A/m.cu).between(300,3000)];R['mf_units']=dict(known_records=int(len(h)),known_units=float(h.cu.sum()),known_area=float(h.A.sum()),area=float(m.A.sum()),records=int(len(m)))
m=U[U.use=='Multifamily'];h=m[(m.units>=2)&(m.a/m.units).between(300,3000)];R['mf_units_unm']=dict(known_n=int(len(h)),known_units=float(h.units.sum()),known_area=float(h.a.sum()),area=float(m.a.sum()),n=int(len(m)))
g=u.groupby('use');R['use_heat']={k:dict(n=int(len(q)),nG=int((q.fr=='G').sum()),A=float(q.A.sum()),AG=float(q.A[q.fr=='G'].sum()),thG=float(q.th[q.fr=='G'].sum())) for k,q in g}
# building-level prediction for a check on the segment-average shortcut (electricity, fitted uses, gas-heat share from benchmarked records)
T=U.copy();T['fu']=T.use.where(T.use.isin(KEEP),'Pooled');T['heat']='G';a=pr(me,se,T,False);T['heat']='N';z0=pr(me,se,T,False);sh=(u.A*(u.fr=='G')).groupby(u.use).sum()/u.A.groupby(u.use).sum();s=T.use.map(sh).fillna(.5);T['p']=(a*s+z0*(1-s))*T.a;R['bldg_pred']={f'{k[0]}|{k[1]}':float(v) for k,v in T.groupby(['use','band']).p.sum().items()}
R['measured_total']=dict(n=int(len(u)),A=float(u.A.sum()),kwh=float(u.kwh.sum()),th=float(u.th.sum()));R['vintage_note']='(year-1960)/40'
R['codes']=[dict(code=k,name=PT.get(k,''),use=v) for k,v in sorted(CODE.items())];ot=sorted(set(L.uc)-set(CODE));R['codes']+=[dict(code=k,name=PT.get(k,''),use='Other and mixed use') for k in ot]
R['skip_names']={k:PT.get(k,'') for k in SKIP}
# saved file: no counts under five inside a segment (other fuels merged to one kBtu figure; sub-counts dropped)
R['carried']={str(y):dict(n=int((u.src==y).sum()),A=float(u.A[u.src==y].sum()),kwh=float(u.kwh[u.src==y].sum()),th=float(u.th[u.src==y].sum())) for y in(2023,2022)};R['n_old']=int(sum(x['n_old'] for x in SEG));R['kwh_old']=float(sum(x['kwh_old'] for x in SEG));SV=dict(R);SV['seg']=[{**{k:v for k,v in x.items() if k not in('nG','AG','n_old','kwh_old','dh','dc','oil','pv')},'other_kbtu':x['dh']+x['dc']+x['oil']+x['pv']*KB} for x in SEG]
json.dump(SV,open(OUT,'w'),indent=1)
for k in R:
    if k not in('seg','unm','codes','codemap','coef_e','coef_g','bldg_pred','skip_names','skipped'):print(k,R[k])
pd.set_option('display.width',250);pd.set_option('display.max_rows',200)
s=pd.DataFrame(SEG);s['eui']=(s.kwh*KB+s.th*100+s.dh+s.dc+s.oil+s.pv*KB)/s.A;s['A']/=1e6;s['kwh']/=1e6;s['th']/=1e6;print(s[['use','band','fuel','n','A','kwh','th','dh','nG','n_old','q1','q2','q3','eui']].round(2).to_string());x=pd.DataFrame(R['unm']);x['A']/=1e6;x['A_imp']/=1e6;print(x.round(2).to_string())
top=L[~cov].sort_values('a',ascending=False).head(40)[['a','use','uc','own','asrc']];print(top.to_string())
