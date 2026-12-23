"""Leave-one-place-out test of annual and monthly electricity for benchmarked buildings, model vs naive baselines.
Usage: python3 -I s4_place_holdout.py bench.json com0.parquet DC_upgrade0.csv.gz
bench.json = DC GIS Environment_Energy_WebMercator layer 45 (see analysis/M5-tests/dl.py)."""
import sys,json,warnings,numpy as np,pandas as pd;warnings.filterwarnings('ignore')
from sklearn.linear_model import RidgeCV
from sklearn.ensemble import HistGradientBoostingRegressor as HGB
M=['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER'];E=['ELECTRICITYUSE_KBTU_'+m for m in M]
d=pd.DataFrame(json.load(open(sys.argv[1])))
for c in E+['REPORTEDBUILDINGGROSSFLOORAREA','YEARBUILT','DISTRSTEAM_KBTU','DISTRHOTWATER_KBTU','DISTRCHILLEDWATER_KBTU']:d[c]=pd.to_numeric(d[c],errors='coerce')
d['A']=d.REPORTEDBUILDINGGROSSFLOORAREA;d['T']=d.PRIMARYPROPERTYTYPE_EPACALC
def yr(y):
  x=d[(d.REPORTINGYEAR==y)&d.A.gt(0)].drop_duplicates('PID');x=x[x[E].gt(0).all(axis=1)&x['T'].notna()].copy();x['el']=x[E].sum(axis=1)/3.412;x['eui']=x.el/x.A
  return x[x.eui.between(.3,117)&(x['T']!='Wastewater Treatment Plant')]
TR,TE=yr(2023),yr(2024)
z=TE[TE.PID.isin(TR.PID)].copy();print('n 2023',len(TR),'2024',len(TE))
vc=TR['T'].value_counts();keep=set(vc[vc>=15].index)
for q in(TR,TE):q['T2']=q['T'].where(q['T'].isin(keep),'Other');q['PO']=q.POSTALCODE.astype(str).str[:5];q['W']=q.WARD.fillna('NA').astype(str);q['yb']=q.YEARBUILT.fillna(q.YEARBUILT.median());q['lA']=np.log(q.A)
c=pd.read_parquet(sys.argv[2],columns=['in.comstock_building_type','calc.weighted.sqft..ft2','weight','out.electricity.total.energy_consumption..kwh'])
c['k']=c.weight*c['out.electricity.total.energy_consumption..kwh'];g=c.groupby('in.comstock_building_type')[['k','calc.weighted.sqft..ft2']].sum();ce=(g.k/g['calc.weighted.sqft..ft2']).to_dict()
r=pd.read_csv(sys.argv[3],low_memory=False);r=r[r['in.geometry_building_type_recs'].str.contains('5\\+')]
ec=[q for q in r if q.startswith('out.electricity.total.energy_consumption') and 'intensity' not in q][0]
sq=[q for q in r if q.startswith('in.sqft')][0]
mf=(r[ec]*r.weight).sum()/(pd.to_numeric(r[sq],errors='coerce')*r.weight).sum()
print('library kWh/sqft',{k:round(v,1) for k,v in ce.items()},'apartments',round(mf,1))
def lib(q):
  A=q.A;off=np.where(A>=100000,ce['LargeOffice'],np.where(A>=25000,ce['MediumOffice'],ce['SmallOffice']))
  m={'Multifamily Housing':mf,'Residence Hall/Dormitory':mf,'Hotel':ce['LargeHotel'],'K-12 School':ce['PrimarySchool'],'Medical Office':ce['Outpatient'],'Hospital (General Medical & Surgical)':ce['Hospital'],'Retail Store':ce['RetailStandalone'],'Supermarket/Grocery Store':ce['Grocery'],'Non-Refrigerated Warehouse':ce['Warehouse']}
  e=q['T'].map(m);return np.where(q['T'].eq('Office')|e.isna(),off,e)
def X(q,cols):return pd.concat([q[['lA','yb']].assign(yb=lambda s:(s.yb-1960)/40,lA=lambda s:s.lA-11)]+[pd.DataFrame({'t_'+k:(q.T2==k).astype(float) for k in cols},index=q.index)]+[pd.DataFrame({'a_'+k:(q.T2==k)*(q.lA-11) for k in cols},index=q.index)],axis=1).astype(float).values
cols=sorted(set(TR.T2))
def pred(tr,te,kind):
  if kind=='flat':return np.full(len(te),tr.el.sum()/tr.A.sum())*te.A.values
  if kind=='library':return lib(te)*te.A.values
  if kind=='type':
    e=tr.groupby('T2')[['el','A']].sum();e=e.el/e.A;return te.T2.map(e).fillna(tr.el.sum()/tr.A.sum()).values*te.A.values
  m=RidgeCV(np.logspace(-2,3,12)) if kind=='size_reg' else HGB(max_iter=150,learning_rate=.05,max_leaf_nodes=8,min_samples_leaf=20,random_state=0)
  y=np.log(tr.eui.values);m.fit(X(tr,cols),y);p=np.exp(m.predict(X(tr,cols)))*tr.A.values
  g=pd.DataFrame(dict(t=tr.T2.values,a=tr.el.values,p=p)).groupby('t').sum();f=(g.a/g.p)        # energy-weighted retransformation, by type
  return np.exp(m.predict(X(te,cols)))*te.A.values*te.T2.map(f).fillna(1).values
def run(TR,TE,by,mask=lambda q:slice(None),ming=20):
  TR,TE=TR[mask(TR)],TE[mask(TE)];res={}
  for k in('flat','library','type','size_reg','gbm'):
    p=np.zeros(len(TE));mo=np.zeros((len(TE),12))
    for w in TE[by].unique():
      te=(TE[by]==w).values;tr=TR[TR[by]!=w];p[te]=pred(tr,TE[te],k)
      s=tr.groupby('T2')[E].sum();s=s.div(s.sum(axis=1),axis=0);al=tr[E].sum()/tr[E].sum().sum();mo[te]=p[te][:,None]*np.array([s.loc[t].values if (t in s.index and k!='flat') else al.values for t in TE[te].T2])
    G=TE[by].values;ns=pd.Series(G).value_counts();gs=[g for g in ns.index if ns[g]>=ming]
    e=np.array([p[G==g].sum()/TE.el.values[G==g].sum()-1 for g in gs]);A=TE[E].values/3.412
    em=np.array([np.abs(mo[G==g].sum(0)/A[G==g].sum(0)-1).mean() for g in gs]);res[k]=(e,em)
    print(f'{by:3s} {k:9s} groups {len(gs)} annual: median {np.median(abs(e)):.3f} mean {abs(e).mean():.3f} p90 {np.quantile(abs(e),.9):.3f} bias {e.mean():+.3f} | monthly: median {np.median(em):.3f} p90 {np.quantile(em,.9):.3f}')
  rng=np.random.default_rng(0)
  for a in('library','type'):
    for b in('size_reg','gbm'):
      D=abs(res[a][0])-abs(res[b][0]);bs=[rng.choice(D,len(D)).mean() for _ in range(4000)];print(f'   {b} vs {a}: mean error lower by {D.mean():+.3f} (90% interval {np.quantile(bs,.05):+.3f} to {np.quantile(bs,.95):+.3f}); better in {int((D>0).sum())} of {len(D)}')
print('=== same year 2024, place held out');run(TE,TE,'PO');run(TE,TE,'W')
print('=== trained on 2023, tested on 2024, place held out');run(TR,TE,'PO')
print('=== apartments only, 2024');run(TE,TE,'PO',lambda q:(q['T']=='Multifamily Housing').values,15)
print('=== persistence for the measured buildings, zip totals 2023 -> 2024')
j=TE.merge(TR[['PID','el']],on='PID',suffixes=('','_ly'));g=j.groupby('PO')[['el','el_ly']].sum()[j.PO.value_counts()>=20];e=(g.el_ly/g.el-1).abs();print('median %.3f p90 %.3f'%(e.median(),e.quantile(.9)))
print('=== size transfer: train >=50k sqft, test 10-50k (2024)');b,s=TE[TE.A>=50000],TE[TE.A.between(10000,50000)]
for k in('flat','library','type','size_reg','gbm'):print(' ',k,'%+.3f'%(pred(b,s,k).sum()/s.el.sum()-1),'n',len(s))
nm=TE[~TE['T'].isin(['Multifamily Housing'])];print('2024 benchmarked GWh all %.0f, non-apartment %.0f'%(TE.el.sum()/1e6,nm.el.sum()/1e6))
raw=d[d.REPORTINGYEAR==2024];print('2024 records with district steam or hot water',int(((raw.DISTRSTEAM_KBTU.fillna(0)>0)|(raw.DISTRHOTWATER_KBTU.fillna(0)>0)).sum()),'chilled',int((raw.DISTRCHILLEDWATER_KBTU.fillna(0)>0).sum()))
