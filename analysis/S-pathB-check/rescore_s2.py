"""Rescore workbook S2 Path B from its measured segments with separately built library values, then test other set-ups.
Usage: python3 -I rescore_s2.py com.parquet res.csv.gz S2.xlsx EIA_DIR RAWDIR"""
import sys,io,runpy,tempfile,numpy as np,pandas as pd,openpyxl
cf,rf,x2,EIA,RAW=sys.argv[1:6]
KB=3.412;W=openpyxl.load_workbook(x2,data_only=True)
BN=['Under 10,000','10,000-25,000','25,000-50,000','50,000 and over'];band=lambda a:BN[int(np.searchsorted([1e4,2.5e4,5e4],a,'right'))]
MP={'SmallOffice':'Office','MediumOffice':'Office','LargeOffice':'Office','RetailStandalone':'Retail','RetailStripmall':'Retail','Grocery':'Retail','SmallHotel':'Hotel','LargeHotel':'Hotel','PrimarySchool':'K-12 school','SecondarySchool':'K-12 school','Warehouse':'Warehouse','Hospital':'Hospital and health','Outpatient':'Hospital and health','FullServiceRestaurant':'Food service','QuickServiceRestaurant':'Food service'}
c=pd.read_parquet(cf,columns=['bldg_id','weight','in.comstock_building_type','in.sqft..ft2','calc.weighted.sqft..ft2','out.electricity.total.energy_consumption..kwh','out.natural_gas.total.energy_consumption..kwh'])
c.columns=['id','w','t','s','A','e','g'];c['e']*=c.w;c['g']*=c.w*KB/100;c['use']=c.t.map(MP);c['band']=c.s.map(band)
c.loc[(c.use=='Food service')&(c.s>=2.5e4),'band']=BN[1]
L=c.groupby(['use','band'])[['A','e','g']].sum();kl={k:v.e/v.A for k,v in L.iterrows()};gl={k:v.g/v.A for k,v in L.iterrows()}
r=pd.read_csv(rf,low_memory=False).dropna(subset=['weight']);UB={'5 to 9 Unit':BN[0],'10 to 19 Unit':BN[1],'20 to 49 Unit':BN[2],'50 or more Unit':BN[3]};r['b']=r['in.geometry_building_type_acs'].map(UB);r=r[r.b.notna()];r['A']=r['in.sqft..ft2'].astype(float);r['e']=r['out.electricity.total.energy_consumption..kwh'];r['g']=r['out.natural_gas.total.energy_consumption..kwh']*KB/100
for b,q in r.groupby('b'):kl['Multifamily',b]=q.e.sum()/q.A.sum();gl['Multifamily',b]=q.g.sum()/q.A.sum()
print('ResStock 5+ units: models',len(r),'mean sq ft in the home',r.A.mean(),'kWh a home',r.e.mean())
def cb(t):
  o={}
  for x in openpyxl.load_workbook(f'{EIA}/{t}.xlsx',data_only=True).worksheets[0].iter_rows(values_only=True):
    if x[0] and str(x[0]).strip() not in o:o[str(x[0]).strip()]=x
  return o
c14=cb('c14');CN={'Office':'Office','K-12 school':'Education','College/university':'Education','Hospital and health':'Health care','Hotel':'Lodging','Retail':'Mercantile','Food service':'Food service','Worship':'Religious worship','Warehouse':'Warehouse and storage','District government':'Public order and safety','Federal':'Federal','Other and mixed use':'Public assembly'}
sv={u:c14[n][2] for u,n in CN.items()}
# workbook: measured segments and local floor area (both from the v1.1-checked layer)
M={};
for q in W['PathB_Score'].iter_rows(min_row=15,max_row=39,values_only=True):M[q[0],q[1]]=dict(n=q[3],A=q[4],e=q[5],g=q[6])
LA={}
for q in W['PathB_Stock'].iter_rows(min_row=5,max_row=70,values_only=True):LA[q[0],q[1]]=q[20]
for u in('College/university','Worship','District government','Other and mixed use'):
  for b in BN:kl[u,b]=sv[u]
for b in BN:kl['Federal',b]=kl['Office',b]
Bc=dict(kl);Sc={k:(kl[k] if k[0]=='Multifamily' else sv[k[0]]) for k in LA}
com=W['PathB_Stock']['B95'].value;mma=W['PathB_Stock']['B96'].value;res=W['PathB_Stock']['B99'].value;CT=com+mma+res
raw=lambda K:sum(LA[k]*K[k] for k in LA)
fB,fS,av=CT/raw(Bc),CT/raw(Sc),CT/sum(LA.values())
print('control GWh',CT/1e6,'raw B',raw(Bc)/1e6,'factors B %.4f survey %.4f average %.3f'%(fB,fS,av),'2018 factor',(8236225030+mma+res)/raw(Bc))
mod=[k for k in M if k[0] in set(MP.values())];al=list(M)
def sc(K,ks):
  t=sum(M[k]['e'] for k in ks);p={k:K(k)*M[k]['A'] for k in ks};er=[p[k]/M[k]['e']-1 for k in ks]
  return 'total %+.3f  energy-weighted %.3f  plain mean of segments %.3f  median %.3f'%(sum(p.values())/t-1,sum(abs(p[k]-M[k]['e']) for k in ks)/t,np.mean(np.abs(er)),np.median(np.abs(er)))
for n,ks in(('ComStock types, 12',mod),('All, 25',al)):
  print(n,'| office 50k+ share of energy %.2f'%(M['Office',BN[3]]['e']/sum(M[k]['e'] for k in ks)))
  for l,K in(('Path B raw',lambda k:Bc[k]),('Path B cal',lambda k:Bc[k]*fB),('survey raw',lambda k:Sc[k]),('survey cal',lambda k:Sc[k]*fS),('average',lambda k:av)):print('  ',l.ljust(12),sc(K,ks))
ko=[k for k in mod if k!=('Office',BN[3])];print('ComStock types without large offices');[print('  ',l,sc(K,ko)) for l,K in(('Path B raw',lambda k:Bc[k]),('Path B cal',lambda k:Bc[k]*fB),('survey raw',lambda k:Sc[k]),('survey cal',lambda k:Sc[k]*fS),('average',lambda k:av))]
for u in dict.fromkeys(k[0] for k in al):
  ks=[k for k in M if k[0]==u];m=sum(M[k]['e'] for k in ks);a=sum(Bc[k]*M[k]['A'] for k in ks);print('  ',u,'raw %+.3f cal %+.3f survey %+.3f'%(a/m-1,a*fB/m-1,sum(Sc[k]*M[k]['A'] for k in ks)/m-1))
# better rivals: average outside apartments; local floor area
nR=sum(v for k,v in LA.items() if k[0]!='Multifamily');mfB=sum(LA[k]*kl[k] for k in LA if k[0]=='Multifamily')
a2=(CT-mfB)/nR;print('average outside apartments, library apartments taken out: %.2f'%a2,sc(lambda k:a2,mod));a3=(CT-2188e6)/nR;print('same, Path A apartments: %.2f'%a3,sc(lambda k:a3,mod))
# gas
gm=sum(M[k]['g'] for k in mod);gb=sum(gl[k]*M[k]['A'] for k in mod);print('gas types raw %+.3f weighted %.3f'%(gb/gm-1,sum(abs(gl[k]*M[k]['A']-M[k]['g']) for k in mod)/gm))
# share of Path B electricity and area in scored segments
sB=raw(Bc);print('Path B electricity by evidence: scored ComStock types %.3f, scored other %.3f, apartments scored %.3f, never scored %.3f'%tuple(sum(LA[k]*Bc[k] for k in LA if f(k))/sB for f in(lambda k:k in mod,lambda k:k in al and k not in mod and k[0]!='Multifamily',lambda k:k in al and k[0]=='Multifamily',lambda k:k not in al)))
mt=set(MP.values());print('ComStock types: share of Path B kWh under 25,000 sq ft (unscored): %.3f'%(sum(LA[k]*Bc[k] for k in LA if k[0] in mt and k[1] in BN[:2])/sum(LA[k]*Bc[k] for k in LA if k[0] in mt)))
# apartments like for like: in-home area is 0.75 of gross, common areas 600 kWh a flat over 1,014 gross sq ft
K2={k:(v*.75+600/1014 if k[0]=='Multifamily' else v) for k,v in Bc.items()};mk=[k for k in M if k[0]=='Multifamily'];f2=CT/raw(K2);print('apartments, gross-area basis, no common areas: ',sc(lambda k:Bc[k]*.75,mk));print('  with common areas',sc(lambda k:K2[k],mk),'factor then %.3f'%f2);print('  ComStock types at that factor',sc(lambda k:K2[k]*f2,mod),'| all',sc(lambda k:K2[k]*f2,al))
# calibrating modelled types only: what is left after survey-filled and proxied types are taken at a given level
fx=lambda u:sum(LA[k]*Bc[k] for k in LA if k[0]==u)
A={};
for q in W['PathB_Stock'].iter_rows(min_row=122,max_row=134,values_only=True):A[q[0]]=(q[4]*1e6 if q[4]<1e6 else q[4])
mm=[u for u in A if u in mt];oth=[u for u in A if u not in mt]
b_=sum(fx(u) for u in mm)
print('modelled raw GWh',b_/1e6,'| factor if others held at raw library/survey %.3f'%((CT-sum(fx(u) for u in oth))/b_),'| if others held at Path A values %.3f'%((CT-sum(A[u] for u in oth))/b_),'| Path A own estimate of the modelled types over raw %.3f'%(sum(A[u] for u in mm)/b_))
for l,f in(('others raw',(CT-sum(fx(u) for u in oth))/b_),('others at Path A',(CT-sum(A[u] for u in oth))/b_)):print('  ',l,sc(lambda k:Bc[k]*f,mod))
# same-year test: benchmarking 2018 and later, same screens as the builder, 50,000 sq ft and over
if RAW!='-':
  import os;d=os.path.dirname(os.path.abspath(__file__))+'/../S-S2/2_aggregate.py';sys.argv=['x',RAW,cf,rf,tempfile.mkdtemp()+'/a.json'];so=sys.stdout;sys.stdout=io.StringIO();G=runpy.run_path(d);sys.stdout=so
  b=G['b'];b=b[b.why==''];b['band']=b.A.map(band)
  assert b.REPORTINGYEAR.max()<=2024
  for y in range(2018,2025):
    q=b[(b.REPORTINGYEAR==y)&b.use.isin(mt)&(b.band==BN[3])].groupby('use')[['A','kwh','th']].agg(['sum','size']);o=[]
    for u in('Office','K-12 school','Hospital and health','Hotel','Retail','Warehouse'):
      if u in q.index and q.loc[u,('A','size')]>=5:o.append('%s n%d %.2f lib %+.0f%% svy %+.0f%%'%(u[:8],q.loc[u,('A','size')],q.loc[u,('kwh','sum')]/q.loc[u,('A','sum')],100*(kl[u,BN[3]]*q.loc[u,('A','sum')]/q.loc[u,('kwh','sum')]-1),100*(sv[u]*q.loc[u,('A','sum')]/q.loc[u,('kwh','sum')]-1)))
    uu=[u for u in q.index if q.loc[u,('A','size')]>=5];T=sum(q.loc[u,('kwh','sum')] for u in uu);print(y,'total library %+.3f survey %+.3f'%(sum(kl[u,BN[3]]*q.loc[u,('A','sum')] for u in uu)/T-1,sum(sv[u]*q.loc[u,('A','sum')] for u in uu)/T-1),'weighted %.3f %.3f'%(sum(abs(kl[u,BN[3]]*q.loc[u,('A','sum')]-q.loc[u,('kwh','sum')]) for u in uu)/T,sum(abs(sv[u]*q.loc[u,('A','sum')]-q.loc[u,('kwh','sum')]) for u in uu)/T),'; '.join(o))
  # same offices in 2018/19 and 2024
  p=b[b.use=='Office'].pivot_table(index='PID',columns='REPORTINGYEAR',values='kwh');z=p[[2018,2024]].dropna();print('same offices 2018 and 2024: n',len(z),'2024 over 2018 %.3f'%(z[2024].sum()/z[2018].sum()));z=p[[2019,2024]].dropna();print('2019:',len(z),'%.3f'%(z[2024].sum()/z[2019].sum()))
  o=b[(b.REPORTINGYEAR==2024)&(b.use=='Office')];print('office 2024: distinct dc districts chilled water area share',float((o.A*(o.dc>0)).sum()/o.A.sum()),'steam',float((o.A*(o.dh>0)).sum()/o.A.sum()))
