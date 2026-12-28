"""Checker: (a) bias of the value S2 actually uses under 25,000 sq ft (middle of three), (b) flats against Census, (c) large unmeasured apartment lots.
Usage: python3 -I 4_small_band_and_flats.py SCRATCH"""
import sys,json,re,numpy as np,pandas as pd
from sklearn.linear_model import RidgeCV
S=sys.argv[1];M='JANUARY FEBRUARY MARCH APRIL MAY JUNE JULY AUGUST SEPTEMBER OCTOBER NOVEMBER DECEMBER'.split();G=['NATURALGAS_KBTU_'+m for m in M]
u=pd.read_pickle(S+'/u.pkl');w=(u[[G[i] for i in(11,0,1,2)]].fillna(0).sum(axis=1)-4*u[[G[i] for i in(5,6,7)]].fillna(0).mean(axis=1))/u.A;u['g']=((w>=2)|(pd.to_numeric(u.FUELOILANDDIESELFUELUSEKBTU,errors='coerce').fillna(0)/u.A>=5)).astype(float)
MP={'Office':'Office','Financial Office':'Office','Bank Branch':'Office','Multifamily Housing':'MF','Senior Living Community':'MF','K-12 School':'K12','Pre-school/Daycare':'K12','Hotel':'Hotel','Worship Facility':'Worship','College/University':'Univ','Residence Hall/Dormitory':'Univ','Retail Store':'Retail','Supermarket/Grocery Store':'Retail','Strip Mall':'Retail','Enclosed Mall':'Retail','Other - Mall':'Retail','Non-Refrigerated Warehouse':'Wh','Self-Storage Facility':'Wh','Distribution Center':'Wh'}
LIB=dict(Office=12.28,MF=7.535,K12=14.04,Univ=9.4,Hotel=14.178,Retail=26.524,Worship=4.9,Wh=7.033,DCgov=13.9,Other=12.1)
u['f']=u.ty.map(MP).fillna('Other');o=u.OWNEROFRECORD.fillna('').str.upper();u.loc[o.str.contains('DISTRICT OF COL')&~o.str.contains('HOUSING AUTH')&~u.f.isin(['K12','MF','Univ']),'f']='DCgov'
d=u[(u.REPORTINGYEAR==2024)&(u.A>=1e4)].copy();yb=pd.to_numeric(d.YEARBUILT,errors='coerce');yb=yb.where(yb.between(1750,2026));d['v']=(yb.fillna(yb.median())-1960)/40;d['l']=np.log(d.A)-11;d['e']=d.kwh/d.A
fs=sorted(d.f.unique());X=lambda z:np.column_stack([z.l,z.v,z.g]+[(z.f==k)*1. for k in fs]+[(z.f==k)*z.l for k in fs])
def run(tr,te):
    m=RidgeCV(np.logspace(-2,3,12)).fit(X(tr),np.log(tr.e));p=np.exp(m.predict(X(tr)))*tr.A;s=tr.kwh.groupby(tr.f).sum()/p.groupby(tr.f).sum()
    r=np.exp(m.predict(X(te)))*te.f.map(s).fillna(1);t=te.f.map(tr.kwh.groupby(tr.f).sum()/tr.A.groupby(tr.f).sum());l=te.f.map(LIB);md=pd.concat([r,t,l],axis=1).median(axis=1);T=te.kwh.sum();return [(x*te.A).sum()/T-1 for x in(r,t,l,md)],m
m=run(d,d)[1];print('full fit: alpha',m.alpha_,'intercept',m.intercept_,'lnA,vintage,heat',m.coef_[:3].round(4));print(pd.DataFrame(dict(use=m.coef_[3:3+len(fs)],slope=m.coef_[3+len(fs):]),index=fs).round(3).to_string())
big=d[d.A>=5e4];rs=np.random.RandomState(1)
for nm,te in(('25-50k',d[(d.A>=25e3)&(d.A<5e4)]),('10-25k',d[d.A<25e3]),('10-25k DC gov',d[(d.A<25e3)&(d.f=='DCgov')]),('10-25k rest',d[(d.A<25e3)&(d.f!='DCgov')])):
    b=np.array([run(big.sample(frac=1,replace=True,random_state=rs),te.sample(frac=1,replace=True,random_state=rs))[0] for _ in range(150)]);x=run(big,te)[0]
    print(nm,len(te),' '.join(f'{n} {a:+.0%} [{p:+.0%},{q:+.0%}]' for n,a,p,q in zip(('regression','type avg','library','MIDDLE OF THREE'),x,*np.percentile(b,[2.5,97.5],axis=0))))
# flats
rd=lambda f:pd.DataFrame(json.load(open(f'{S}/raw/{f}.json')));nz=lambda s:s.astype(str).str.replace(r'\s+',' ',regex=True).str.strip()
c,q,t=rd('cama'),rd('condo'),rd('tax')
for z in(c,q,t):z['K']=nz(z.SSL)
c['a']=pd.to_numeric(c.LIVING_GBA,errors='coerce').fillna(0);c['n']=pd.to_numeric(c.NUM_UNITS,errors='coerce').fillna(0)
L=c.groupby('K').agg(a=('a','sum'),n=('n','sum'),nmax=('n','max'),nb=('a','size'),uc0=('USECODE','first')).join(t.drop_duplicates('K').set_index('K')[['USECODE','OWNERNAME']]);L['uc']=L.USECODE.fillna(L.uc0.astype(str).str.zfill(3))
A=L[L.uc.isin(['021','022','026','027','028','029','126','127'])];print('\napartment lots',len(A),'area M',A.a.sum()/1e6,'NUM_UNITS sum',A.n.sum(),'max per lot',A.nmax.sum(),'lots under 5 units',((A.n>0)&(A.n<5)).sum(),A.n[(A.n>0)&(A.n<5)].sum())
print(A.groupby('uc').agg(l=('a','size'),a=('a','sum'),n=('n','sum')).to_string())
x=q.groupby([q.K.str.rsplit(' ',n=1).str[0],'CMPLX_NUM']).size();print('condo units in complexes of 5+',x[x>=5].sum(),'all',x.sum())
mb=A[A.nb>1];r=mb[(mb.n>0)&(mb.nmax*mb.nb==mb.n)&(mb.nmax>1)];print('multi-building lots',len(mb),'units',mb.n.sum(),'of which the same unit count repeated on each building',len(r),r.n.sum(),'-> once',r.nmax.sum())
b=pd.read_pickle(S+'/b.pkl');lots=lambda s:{re.sub(r'\s+',' ',p).strip() for p in str(s).split(';')};use=set().union(*map(lots,u.SSL));anyb=set().union(*map(lots,b[b.REPORTINGYEAR>=2022].SSL))
B=A[(A.a>=5e4)&~A.index.isin(use)];i=B.index.isin(anyb);print('apartment lots 50k+ with no usable record:',len(B),B.a.sum()/1e6,'listed 2022-24 but unusable',i.sum(),B.a[i].sum()/1e6,'never listed',(~i).sum(),B.a[~i].sum()/1e6)
