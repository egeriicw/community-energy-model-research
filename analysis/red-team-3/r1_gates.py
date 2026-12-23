"""Red team 3. Extra questions on G1, G2, G4, the targeting gate and neighbourhood size. 2022-2024 benchmarking only; 2025 records are only counted.
Usage: python3 -I r1_gates.py s4_place_holdout.py bench.json com0.parquet DC_upgrade0.csv.gz"""
import sys
src=open(sys.argv[1]).read().split("print('=== same year 2024")[0]
sys.argv=[sys.argv[0]]+sys.argv[2:]
exec(src)
rng=np.random.default_rng(1)
def full(TR,TE,by,ming=20,mask=None,kinds=('flat','library','type','size_reg','gbm')):
  if mask:TR,TE=TR[mask(TR)],TE[mask(TE)]
  G=TE[by].values;ns=pd.Series(G).value_counts();gs=[g for g in ns.index if ns[g]>=ming];o={}
  A=TE[E].values/3.412
  for k in kinds:
    p=np.zeros(len(TE));mo=np.zeros((len(TE),12))
    for w in TE[by].unique():
      te=(TE[by]==w).values;tr=TR[TR[by]!=w];p[te]=pred(tr,TE[te],k)
      s=tr.groupby('T2')[E].sum();s=s.div(s.sum(axis=1),axis=0);al=tr[E].sum()/tr[E].sum().sum();mo[te]=p[te][:,None]*np.array([s.loc[t].values if (t in s.index and k!='flat') else al.values for t in TE[te].T2])
    o[k]=(np.array([p[G==g].sum()/TE.el.values[G==g].sum()-1 for g in gs]),np.array([np.abs(mo[G==g].sum(0)/A[G==g].sum(0)-1).mean() for g in gs]))
  return gs,ns,o
def ci(D):b=[rng.choice(D,len(D)).mean() for _ in range(4000)];return D.mean(),np.quantile(b,.05),np.quantile(b,.95)
print('== G1 as written, 2023->2024: annual and MONTHLY mean error and 90% interval of gain')
gs,ns,o=full(TR,TE,'PO')
for k,v in o.items():print('  %-9s annual mean %.3f | monthly mean %.3f median %.3f'%(k,abs(v[0]).mean(),v[1].mean(),np.median(v[1])))
for r in('flat','library','type'):
  print('  size_reg gain vs %-8s annual %+.3f (%+.3f to %+.3f) | monthly %+.3f (%+.3f to %+.3f)'%((r,)+ci(abs(o[r][0])-abs(o['size_reg'][0]))+ci(o[r][1]-o['size_reg'][1])))
print('== error by number of buildings in the zip');n=np.array([ns[g] for g in gs]);e=abs(o['size_reg'][0])
print('  zip sizes',sorted(n))
for a,b in((20,49),(50,110),(111,999)):
  m=(n>=a)&(n<=b);print('  %d-%d buildings: %d zips, size_reg mean %.3f max %.3f'%(a,b,m.sum(),e[m].mean(),e[m].max()))
print('== random groups of 20 (not places), size_reg, 10 folds');
f=rng.integers(0,10,len(TE));p=np.zeros(len(TE));pid=dict(zip(TE.PID,f))
for k in range(10):
  te=f==k;p[te]=pred(TR[~TR.PID.isin(TE.PID[te])],TE[te],'size_reg')
for m in(20,50,111):
  q=[(lambda i:abs(p[i].sum()/TE.el.values[i].sum()-1))(rng.choice(len(TE),m,replace=False)) for _ in range(4000)];print('  n=%d median %.3f p90 %.3f'%(m,np.median(q),np.quantile(q,.9)))
print('== G2: who is in the 10-50k group');s=TE[TE.A.between(10000,50000)];print('  n',len(s),'under 25k',int((s.A<25000).sum()),'kWh share under 25k %.3f'%(s[s.A<25000].el.sum()/s.el.sum()))
b=TE[TE.A>=50000]
for k in('type','library','size_reg'):
  pr=pred(b,s,k);print('  %-8s bias all %+.3f; under 25k %+.3f; 25-50k %+.3f'%(k,pr.sum()/s.el.sum()-1,pr[(s.A<25000).values].sum()/s[s.A<25000].el.sum()-1,pr[(s.A>=25000).values].sum()/s[s.A>=25000].el.sum()-1))
print('== G4: would a method worse than the regression pass? apartments, 2024, rivals');gs2,ns2,o2=full(TE,TE,'PO',15,lambda q:(q['T']=='Multifamily Housing').values,('library','type','size_reg'))
for k,v in o2.items():print('  %-8s mean %.3f'%(k,abs(v[0]).mean()))
print('== Targeting gate dry run: list from 2023, excess kWh in 2024, buildings in both years')
J=TE.merge(TR[['PID','el','A','T2','lA','yb']],on='PID',suffixes=('','_p'))
def kf(D,k):
  p=np.zeros(len(D));f=np.random.default_rng(0).integers(0,10,len(D))
  for i in range(10):p[f==i]=pred(D[f!=i],D[f==i],k)
  return p
TRj=TR[TR.PID.isin(J.PID)].set_index('PID').loc[J.PID].reset_index()
truth=(J.el.values-kf(J,'size_reg')).clip(min=0)
for N in(50,100,260):
  big=np.argsort(-TRj.A.values)[:N];use=np.argsort(-TRj.el.values)[:N];row={'largest area':big,'most kWh':use}
  for k in('size_reg','type','flat'):row['excess by '+k]=np.argsort(-(TRj.el.values-kf(TRj,k)))[:N]
  print('  list of',N,{a:round(truth[i].sum()/truth.sum(),2) for a,i in row.items()})
print('== coverage: benchmarked shares');print('  2024 non-apartment GWh %.0f apartment GWh %.0f'%(nm.el.sum()/1e6 if 'nm' in globals() else TE[TE['T']!='Multifamily Housing'].el.sum()/1e6,TE[TE['T']=='Multifamily Housing'].el.sum()/1e6))
print('== 2025 records: COUNTS ONLY')
G=[c for c in d.columns if c.startswith('NATURALGASUSE_THERMS_')];G=[c for c in G if any(c.endswith(m) for m in M)];print('  gas month fields',len(G))
for y in(2022,2023,2024,2025):
  x=d[d.REPORTINGYEAR==y];ge=x[G].apply(pd.to_numeric,errors='coerce') if G else None
  print(' ',y,'records',len(x),'12 electricity months filled',int(x[E].notna().all(axis=1).sum()),'and >0',int((x[E]>0).all(axis=1).sum()),'any gas month>0',int((ge>0).any(axis=1).sum()) if G else None,'area filled',int((x.A>0).sum()),'status',x.get('REPORTSTATUS',pd.Series(dtype=str)).value_counts().head(4).to_dict())
