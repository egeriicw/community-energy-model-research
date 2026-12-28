"""Checker: (a) assessor floor area, (b) federal area, (c) own size regression (OLS, ridge, gamma-type), size-extrapolation bias with bootstrap.
Usage: python3 -I 3_stock_and_regression.py SCRATCH (holds raw/ and u.pkl, k.pkl from step 2)"""
import json,sys,re,numpy as np,pandas as pd
S=sys.argv[1];rd=lambda f:pd.DataFrame(json.load(open(f'{S}/raw/{f}.json')))
c,q,t=rd('cama'),rd('condo'),rd('tax');nz=lambda s:s.astype(str).str.replace(r'\s+',' ',regex=True).str.strip()
for d in(c,q,t):d['K']=nz(d.SSL)
c['a']=pd.to_numeric(c.LIVING_GBA,errors='coerce').fillna(0);q['a']=pd.to_numeric(q.LIVING_GBA,errors='coerce').fillna(0)
L=c.groupby('K').agg(a=('a','sum'),nb=('a','size'),uc0=('USECODE','first'));T=t.drop_duplicates('K').set_index('K')[['USECODE','OWNERNAME','NEWIMPR']];L=L.join(T)
L['uc']=L.USECODE.fillna(L.uc0.astype(str).str.zfill(3));L['own']=L.OWNERNAME.fillna('').str.upper()
print('commercial table: lots',len(L),'area M',L.a.sum()/1e6,'zero-area lots',(L.a<=0).sum())
q['cx']=q.CMPLX_NUM;x=q.groupby([q.K.str.rsplit(' ',n=1).str[0],'cx']).agg(a=('a','sum'),n=('a','size'));print('condo net area M',x.a.sum()/1e6,'complexes',len(x),'5+ units net M',x.a[x.n>=5].sum()/1e6,'gross at .75',x.a[x.n>=5].sum()/.75e6)
F=L[L.own.str.contains(r'^(?:THE )?UNI?TED STATES|GENERAL SERVICES|SMITHSONIAN|NATIONAL GALLERY')&~L.own.str.contains('DISTRICT OF COL')]
print('\nFEDERAL lots',len(F),'area M',F.a.sum()/1e6,'zero-area',(F.a<=0).sum());F=F[F.a>0]
r=(F.a%1000==0)&(F.a>=5e4);print('round thousands >=50k: lots',r.sum(),'area M',F.a[r].sum()/1e6);r2=(F.a%100000==0);print('round 100,000s: lots',r2.sum(),'area M',F.a[r2].sum()/1e6)
print('top shares M',(F.a.sort_values(ascending=False).head(15)/1e6).round(2).tolist());dup=F.a[(F.a>=5e4)&F.a.duplicated(keep='first')];print('repeated identical areas',len(dup),dup.sum()/1e6)
print(F.groupby('own').a.agg(['size','sum']).sort_values('sum',ascending=False).head(12).to_string())
# regression, own specification: use dummies x (1, ln A), vintage, heat (gas seen by Dec-Mar vs summer)
u=pd.read_pickle(S+'/u.pkl');M='JANUARY FEBRUARY MARCH APRIL MAY JUNE JULY AUGUST SEPTEMBER OCTOBER NOVEMBER DECEMBER'.split();G=['NATURALGAS_KBTU_'+m for m in M]
w=(u[[G[i] for i in(11,0,1,2)]].fillna(0).sum(axis=1)-4*u[[G[i] for i in(5,6,7)]].fillna(0).mean(axis=1))/u.A;u['g']=(w>=2).astype(float)
MP={'Office':'Office','Financial Office':'Office','Bank Branch':'Office','Multifamily Housing':'MF','Senior Living Community':'MF','K-12 School':'K12','Hotel':'Hotel','Worship Facility':'Worship','College/University':'Univ','Residence Hall/Dormitory':'Univ','Retail Store':'Retail','Supermarket/Grocery Store':'Retail','Strip Mall':'Retail','Non-Refrigerated Warehouse':'Wh','Self-Storage Facility':'Wh','Distribution Center':'Wh'}
u['f']=u.ty.map(MP).fillna('Other');dc=u.OWNEROFRECORD.fillna('').str.upper().str.contains('DISTRICT OF COL')&~u.f.isin(['K12','MF','Univ']);u.loc[dc,'f']='DCgov'
d=u[(u.REPORTINGYEAR==2024)&(u.A>=1e4)].copy();yb=pd.to_numeric(d.YEARBUILT,errors='coerce');yb=yb.where(yb.between(1750,2026));d['v']=(yb.fillna(yb.median())-1960)/40;d['l']=np.log(d.A)-11;d['y']=np.log(d.kwh/d.A)
fs=sorted(d.f.unique())
def X(z):return np.column_stack([z.v,z.g]+[(z.f==k)*1. for k in fs]+[(z.f==k)*z.l for k in fs])
def fit(z,al=0.):
    A=X(z);P=np.diag([al]*A.shape[1])+1e-8*np.eye(A.shape[1]);b=np.linalg.solve(A.T@A+P,A.T@z.y);p=np.exp(A@b)*z.A;s=(z.kwh.groupby(z.f).sum()/p.groupby(z.f).sum());return b,s
pr=lambda m,z:np.exp(X(z)@m[0])*z.f.map(m[1]).fillna(1).values*z.A
b,s=fit(d);A=X(d);print('\nOLS n',len(d),'R2',1-((d.y-A@b)**2).sum()/((d.y-d.y.mean())**2).sum());print('vintage',b[0],'gas heat',b[1]);print(pd.DataFrame(dict(use=b[2:2+len(fs)],slope=b[2+len(fs):],smear=s.reindex(fs).values),index=fs).round(3).to_string())
def bias(tr,te,al=0.):
    m=fit(tr,al);ta=tr.kwh.groupby(tr.f).sum()/tr.A.groupby(tr.f).sum();return pr(m,te).sum()/te.kwh.sum()-1,(te.f.map(ta)*te.A).sum()/te.kwh.sum()-1
big=d[d.A>=5e4];rng=np.random.default_rng(0)
for nm,te in(('25-50k',d[d.A.between(25000,49999)]),('10-25k',d[d.A.between(10000,24999)]),('10-25k District-owned',d[d.A.between(10000,24999)&(d.f=='DCgov')]),('10-25k not DCgov',d[d.A.between(10000,24999)&(d.f!='DCgov')]),('10-25k MF',d[d.A.between(10000,24999)&(d.f=='MF')]),('25-50k MF',d[d.A.between(25000,49999)&(d.f=='MF')]),('25-50k Office',d[d.A.between(25000,49999)&(d.f=='Office')])):
    z=[bias(big.sample(frac=1,replace=True,random_state=int(rng.integers(1e9))),te.sample(frac=1,replace=True,random_state=int(rng.integers(1e9)))) for _ in range(200)];z=np.array(z)
    print(nm,'n',len(te),'regression bias %.3f, ridge2 %.3f, type avg %.3f'%(bias(big,te)[0],bias(big,te,2.)[0],bias(big,te)[1]),'95%% boot reg [%.2f,%.2f] type [%.2f,%.2f]'%(*np.percentile(z[:,0],[2.5,97.5]),*np.percentile(z[:,1],[2.5,97.5])))
sm=d[d.A<25000];print('10-25k by use');print(sm.f.value_counts().to_string())
# 25-50k as calibration for the small band: fit on 25k+, test 10-25k
for nm,te in(('10-25k from 25k+ fit',sm),):print(nm,bias(d[d.A>=25000],te))
