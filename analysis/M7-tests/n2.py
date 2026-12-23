src=open('run/neigh.py').read().split("E_=m[")[0]; exec(src)
import itertools
z=np.load('data/ts.npz'); A=z['a'][:,0].astype(float); w,_=ipf(d)
c=pd.crosstab([ty,v],[f,a]); ct=pd.Series(list(zip(ty,v,f,a))).value_counts(); print('cells 96, occupied',len(ct),'cells with <7',(ct<7).sum(),'cells 1',(ct==1).sum())
W=np.isin(np.arange(8760)//730,[0,1,2,10,11])
for nm,q in(('library mix',d),('ipf',w),('greg',g)):
    y=q@A/N; print(nm,'annual %.0f'%y.sum(),'winter kW/home %.2f'%y[W].max(),'summer %.2f'%y[~W].max())
rng=np.random.default_rng(1); P=[];S=[];E=[]; y=w@A/N
for _ in range(500):
    i=rng.integers(0,n,n); k=np.bincount(i,minlength=n); u,_=None,None
    try: u,_=ipf(np.where(k>0,k*d,1e-12))
    except Exception: continue
    x=u@A/N; P.append(x[W].max()/y[W].max()-1);S.append(x[~W].max()/y[~W].max()-1);E.append(x.sum()/y.sum()-1)
print('bootstrap 95% half-range winter/summer/annual',[np.round(np.quantile(np.abs(np.array(q)),.95),3) for q in(P,S,E)],len(P))
i=((ty=='SFA')&(v=='pre50')).values
print('hot cell elec',[(k,int(((ty==k)&(f=='elec')).sum())) for k in('SFA','MF5','MF2','SFD')])
