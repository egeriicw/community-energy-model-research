import sys,numpy as np,pandas as pd
D=sys.argv[1]; m=pd.read_parquet(D+'/meta.parquet').reset_index(); z=np.load(D+'/ts.npz'); A=z['a']; assert (z['ids']==m.bldg_id).all()
e=m['out.electricity.total.energy_consumption.kwh'].astype(float).values
print('annual check',np.abs(A.sum(1)/e-1).max())
rng=np.random.default_rng(1); N=len(A)
prof=A.mean(0); P=prof.max(); E=prof.sum(); h=prof.argmax(); print('peak hr idx',h,pd.Timestamp('2018-01-01')+pd.Timedelta(hours=int(h)),P)
s=prof[24*151:24*273]; print('summer peak/ann',s.max()/P)
for n in [10,25,50,100,250,500,1000]:
    r=[];p=[]
    for _ in range(1000):
        i=rng.integers(0,N,n); q=np.bincount(i,minlength=N)@A/n; r.append(q.sum()/E-1);p.append(q.max()/P-1)
    r=np.array(r);p=np.array(p)
    print(n,'ann95 %.0f'%(100*np.quantile(abs(r),.95)),'peak95 %.0f'%(100*np.quantile(abs(p),.95)),'bias %.0f'%(100*p.mean()))
def cod(*c): return pd.Series(list(zip(*c))).astype(str)
ty=m['in.geometry_building_type_recs'].astype(str); v=m['in.vintage'].astype(str); hf=m['in.heating_fuel'].astype(str); el=(hf=='Electricity').astype(int)
fa=m['in.geometry_floor_area'].astype(str); H=m['out.load.heating.energy_delivered.kbtu'].astype(float).values
v3=v.map(lambda x:'a' if x in('<1940','1940s') else('b' if x in('1950s','1960s','1970s') else 'c'))
a4=fa.map(lambda x:0 if x in('0-499','500-749','750-999') else 1 if x=='1000-1499' else 2 if x in('1500-1999','2000-2499') else 3)
a4b=pd.qcut(m['in.sqft'].astype(float),4,labels=False,duplicates='drop')
def r2(k,y):
    g=pd.factorize(k)[0];K=g.max()+1;mu=np.bincount(g,y)/np.bincount(g);R=1-((y-mu[g])**2).sum()/((y-y.mean())**2).sum();return K,round(1-(1-R)*(N-1)/(N-K),2)
for nm,k in dict(type=cod(ty),tv3=cod(ty,v3),tf=cod(ty,el),tfa=cod(ty,el,a4),tfa_q=cod(ty,el,a4b),tfav=cod(ty,el,a4,v3),tfav9=cod(ty,el,a4,v)).items(): print(nm,r2(k,e),r2(k,H), 'segs<10:',(k.value_counts()<10).sum())
def grp(mask,n,lab,nd=1000):
    ix=np.where(mask)[0]; un_a=[];un_p=[];ma=[];mp=[]
    for _ in range(nd):
        t=rng.choice(ix,n);T=A[t].mean(0); s=A[rng.choice(ix,n)].mean(0)
        un_a.append(E/T.sum()-1);un_p.append(P/T.max()-1);ma.append(s.sum()/T.sum()-1);mp.append(s.max()/T.max()-1)
    print(lab,len(ix),'cityavg ann %.2f pk %.2f'%(np.median(un_a),np.median(un_p)),'matched med ann %.3f pk %.3f'%(np.median(ma),np.median(mp)),'p90|pk| %.2f'%np.quantile(np.abs(mp),.9))
grp((ty=='Single-Family Attached')&v.isin(['<1940','1940s']),75,'pre50 row')
grp(ty.str.contains('5+',regex=False)&v.isin(['1980s','1990s','2000s','2010s']),75,'post80 MF')
for mask,l in(((ty=='Single-Family Attached')&v.isin(['<1940','1940s']),'row'),(ty.str.contains('5+',regex=False)&(el==1),'MFel'),((ty=='Single-Family Detached')&(el==0),'SFD')):
    ix=np.where(mask)[0]; S=A[ix].mean(0); o=ix[np.argsort(abs(e[ix]-np.median(e[ix])))][:9]; print(l,'single-home peak ratio',np.round(A[o].max(1)/S.max(),1))
