import json,pandas as pd,numpy as np,itertools,warnings
warnings.filterwarnings('ignore')
M=['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER']
E=['ELECTRICITYUSE_KBTU_'+m for m in M];G=['NATURALGAS_KBTU_'+m for m in M]
w=pd.read_csv('data/dca.csv',usecols=[0,1,2,3],dtype={'DATE':str});w=w[w.DATE>='20180101']
w=w[w.ELEMENT.isin(['TMAX','TMIN'])].pivot_table(index='DATE',columns='ELEMENT',values='DATA_VALUE')
w['T']=(w.TMAX+w.TMIN)/2/10*9/5+32;w.index=pd.to_datetime(w.index)
def dd(y):
  t=w['T'][str(y)];mo=t.index.month;b=np.arange(40,81,1)
  H=np.array([[np.maximum(k-t[mo==m],0).mean() for m in range(1,13)] for k in b])
  C=np.array([[np.maximum(t[mo==m]-k,0).mean() for m in range(1,13)] for k in b])
  n=np.array([(mo==m).sum() for m in range(1,13)]);tm=np.array([t[mo==m].mean() for m in range(1,13)])
  return dict(b=b,H=H,C=C,n=n,tm=tm)
DD={y:dd(y) for y in range(2018,2026) if str(y) in w.index.strftime('%Y').unique()}
def fit(kwh,y,fuel='e',step=3):
  """CalTRACK-style billing model; returns dict"""
  D=DD[y];n=D['n'];u=np.asarray(kwh,float)/n;W=np.sqrt(n)
  mu=np.average(u,weights=n);sst=(n*(u-mu)**2).sum();best=dict(kind='flat',p=[mu,0,0],bh=None,bc=None,adj=0,r2=0,fit=np.full(12,mu))
  idx=range(0,len(D['b']),step)
  c=[(h,None) for h in idx]
  if fuel=='e': c+=[(None,k) for k in idx]+[(h,k) for h in idx for k in idx if k>=h]
  for h,k in c:
    X=[np.ones(12)]
    if h is not None:X.append(D['H'][h])
    if k is not None:X.append(D['C'][k])
    if any((x*n).sum()<20 for x in X[1:]):continue
    X=np.array(X).T
    p,*_=np.linalg.lstsq(X*W[:,None],u*W,rcond=None)
    if (p<=0).any():continue
    f=X@p;r2=1-(n*(u-f)**2).sum()/sst if sst>0 else 0;adj=1-(1-r2)*11/(12-X.shape[1])
    if adj>best['adj']:
      q=[p[0],0,0];j=1
      if h is not None:q[1]=p[j];j+=1
      if k is not None:q[2]=p[j]
      best=dict(kind=('H' if h is not None else '')+('C' if k is not None else ''),p=q,bh=h,bc=k,adj=adj,r2=r2,fit=f)
  b=best;b['cv']=np.sqrt((n*(u-b['fit'])**2).sum()/n.sum())/mu
  b['base']=b['p'][0]*n.sum();b['heat']=b['p'][1]*((D['H'][b['bh']]*n).sum() if b['bh'] is not None else 0);b['cool']=b['p'][2]*((D['C'][b['bc']]*n).sum() if b['bc'] is not None else 0)
  b['TH']=D['b'][b['bh']] if b['bh'] is not None else None;b['TC']=D['b'][b['bc']] if b['bc'] is not None else None
  return b
def pred(b,y):
  D=DD[y];f=np.full(12,b['p'][0])
  if b['bh'] is not None:f=f+b['p'][1]*D['H'][b['bh']]
  if b['bc'] is not None:f=f+b['p'][2]*D['C'][b['bc']]
  return f*D['n']
def load():
  d=pd.DataFrame(json.load(open('data/bench.json')))
  for c in ['TAXRECORDFLOORAREA','REPORTEDBUILDINGGROSSFLOORAREA','SITEEUI_KBTU_FT','YEARBUILT','NATURALGASUSE_THERMS','ELECTRICITYUSE_GRID_KWH','ELECTRICITYUSE_RENEWABLE_KWH','DISTRCHILLEDWATER_KBTU','DISTRHOTWATER_KBTU','DISTRSTEAM_KBTU','FUELOILANDDIESELFUELUSEKBTU']+E+G:d[c]=pd.to_numeric(d[c],errors='coerce')
  d['A']=d.REPORTEDBUILDINGGROSSFLOORAREA;d['T']=d.PRIMARYPROPERTYTYPE_EPACALC
  d['el']=d[E].sum(axis=1,min_count=12);d['ga']=d[G].fillna(0).sum(axis=1)
  return d
