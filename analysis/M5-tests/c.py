import sys;sys.path.insert(0,'code')
from lib import *
from sklearn.model_selection import KFold
from sklearn.ensemble import HistGradientBoostingRegressor as HGB, RandomForestRegressor as RF
from sklearn.linear_model import RidgeCV
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.compose import make_column_transformer
from sklearn.pipeline import make_pipeline
pd.set_option('display.width',200)
R=pd.read_pickle('data/elfit.pkl')
t=R.groupby('T').agg(n=('el','size'),GWh=('el',lambda s:s.sum()/3.412e6),b=('base','sum'),h=('heat','sum'),c=('cool','sum'),el=('el','sum'),r2=('r2','median'),cv=('cv','median'))
for k in 'bhc':t[k]=t[k]/t.el
print(t.drop(columns='el').sort_values('GWh',ascending=False).head(9).round(3).to_string())
# weather-model test pre-covid
d=load()
for y0,y1 in((2018,2019),(2022,2023),(2023,2024)):
  a=d[d.REPORTINGYEAR==y0].drop_duplicates('PID').set_index('PID');b=d[d.REPORTINGYEAR==y1].drop_duplicates('PID').set_index('PID')
  I=[i for i in a.index.intersection(b.index) if (a.loc[i,E]>0).all() and (b.loc[i,E]>0).all() and 1<a.loc[i,'el']/max(a.loc[i,'A'],1)<400]
  P=np.array([pred(fit(a.loc[i,E].values,y0),y1) for i in I]);S=a.loc[I,E].values.astype(float);A=b.loc[I,E].values.astype(float)
  ok=(A.sum(1)/S.sum(1)<2)&(A.sum(1)/S.sum(1)>.5);P,S,A=P[ok],S[ok],A[ok]
  cv=lambda X:np.median(np.sqrt(((A-X)**2).mean(1))/A.mean(1));ag=lambda X:np.sqrt(((A.sum(0)-X.sum(0))**2).mean())/A.sum(0).mean()
  Pc=P*(A.sum(1)/P.sum(1))[:,None];Sc=S*(A.sum(1)/S.sum(1))[:,None]
  print(y0,y1,len(P),'median bldg CV model',cv(P).round(3),'naive',cv(S).round(3),'| annual-true-up model',cv(Pc).round(3),'naive',cv(Sc).round(3),'| agg model',ag(P).round(3),'naive',ag(S).round(3),'annual bias',round(P.sum()/A.sum()-1,3),round(S.sum()/A.sum()-1,3))
# prediction
c=pd.DataFrame(json.load(open('data/camacom.json')));n=lambda s:s.astype(str).str.replace(r'\s+',' ',regex=True).str.strip()
c['K']=n(c.SSL);d['K']=n(d.SSL)
c=c.sort_values('LIVING_GBA',ascending=False);g=c.groupby('K').agg(gba=('LIVING_GBA','sum'),use=('USECODE','first'),ayb=('AYB','first'),eyb=('EYB','first'),units=('NUM_UNITS','sum'),nb=('BLDG_NUM','size'),wh=('WALL_HGT','first'))
x=d[(d.REPORTINGYEAR==2023)&d.A.gt(0)].drop_duplicates('PID')
x=x[x[E].gt(0).all(axis=1)];print('elec yes',len(x))
x['eui']=x.el/x.A;x=x[x.eui.between(1,400)&x['T'].notna()]
dup=x.K.duplicated(keep=False);print('shared-lot',dup.sum())
x['yb']=x.YEARBUILT;x=x.join(g,on='K');print('n',len(x),'CAMA join',x.gba.gt(0).mean())
vc=x['T'].value_counts();x['T2']=x['T'].where(x['T'].map(vc)>=15,'Other');x['use2']=x.use.fillna(-1).astype(int).astype(str);vu=x.use2.value_counts();x['use2']=x.use2.where(x.use2.map(vu)>=15,'oth')
x['lA']=np.log(x.A);x['lg']=np.log(x.gba.where(x.gba>0));x['ward']=x.WARD.astype(str)
x['yb']=x.yb.fillna(x.yb.median());y=np.log(x.eui).values;x['tax']=x.TAXRECORDFLOORAREA
print('tax area present',x.tax.gt(0).mean())
rng=np.random.default_rng(0)
def feats(z,cat,num):
  X=z[num].copy()
  for k in num:X[k]=X[k].fillna(X[k].median())
  X=X.astype(float);return pd.concat([X,z[cat]],axis=1)
def mk(kind,cat,num):
  pre=make_column_transformer((OneHotEncoder(handle_unknown='ignore',sparse_output=False),cat),(StandardScaler(),num))
  return make_pipeline(pre,RidgeCV(np.logspace(-2,3,12)) if kind=='ols' else HGB(max_iter=150,learning_rate=.05,max_leaf_nodes=8,min_samples_leaf=20) if kind=='gbm' else RF(400,min_samples_leaf=5,n_jobs=-1,random_state=0))
def oof(z,kind,cat,num):
  y=np.log(z.eui).values;o=np.zeros(len(z));X=feats(z,cat,num)
  for tr,te in KFold(10,shuffle=True,random_state=1).split(X):
    m=mk(kind,cat,num).fit(X.iloc[tr],y[tr]);p=m.predict(X.iloc[te])
    f=(z.el.iloc[tr].sum()/(np.exp(m.predict(X.iloc[tr]))*z.A.iloc[tr]).sum()) if False else np.mean(np.exp(y[tr]-m.predict(X.iloc[tr])))
    o[te]=np.exp(p)*f
  return o
def med(z,by):
  o=np.zeros(len(z))
  for tr,te in KFold(10,shuffle=True,random_state=1).split(z):
    q=z.iloc[tr];e=q.groupby(by).apply(lambda s:s.el.sum()/s.A.sum());o[te]=z.iloc[te][by].map(e).fillna(q.el.sum()/q.A.sum())
  return o
def rep(nm,o,z,area=None):
  a=z.el.values;p=o*(z.A if area is None else area).values;e=z.eui.values
  r2=1-((np.log(e)-np.log(o))**2).sum()/((np.log(e)-np.log(e).mean())**2).sum();ape=np.abs(p/a-1)
  s=f"{nm:28s} R2log {r2:.2f} R2eui {1-((e-o)**2).sum()/((e-e.mean())**2).sum():.2f} medAPE {np.median(ape):.2f} within2x {np.mean((p/a<2)&(p/a>.5)):.2f} total {p.sum()/a.sum()-1:+.3f} |"
  for k in (10,50,200,1000):
    v=[];[v.append(abs(p[i].sum()/a[i].sum()-1)) for i in (rng.choice(len(a),k,replace=False) for _ in range(1500))];s+=f" n{k}: {np.median(v):.2f}/{np.quantile(v,.9):.2f}"
  print(s);return p
F=(['T2','ward'],['lA','yb'])
rep('type mean x reported area',med(x,'T2'),x)
P={}
for k in('ols','rf','gbm'):P[k]=rep(k+' reported attrs',oof(x,k,*F),x)
q=x[x.gba.gt(0)&~x.K.duplicated(keep=False)];print('assessor-only subset',len(q))
FA=(['use2','ward'],['lg','ayb','eyb','units','wh'])
z=q.copy();z['eui0']=z.eui
rep('subset gbm reported',oof(q,'gbm',*F),q)
rep('subset gbm assessor feat, rep area',oof(q,'gbm',*FA),q)
# fully assessor: target el/gba
z=q.copy();z['A']=z.gba;z['eui']=z.el/z.gba;z=z[z.eui.between(.5,800)];print(len(z))
rep('fully assessor gbm',oof(z,'gbm',*FA),z);rep('fully assessor use-code mean',med(z,'use2'),z)
# Ward totals & type totals
x['p']=P['gbm'];gg=x.groupby('ward')[['el','p']].sum();print((gg.p/gg.el-1).round(2).to_dict());gg=x.groupby('T2').agg(n=('el','size'),el=('el','sum'),p=('p','sum'));gg['e']=gg.p/gg.el-1;print(gg.sort_values('el',ascending=False).head(10).round(2))
# size extrapolation
big=x[x.A>=50000];sm=x[(x.A<50000)&(x.A>=10000)];print('big',len(big),'small',len(sm))
for k in('ols','rf','gbm'):
  m=mk(k,*F).fit(feats(big,*F),np.log(big.eui));f=np.mean(np.exp(np.log(big.eui)-m.predict(feats(big,*F))));o=np.exp(m.predict(feats(sm,*F)))*f;rep('train>=50k test<50k '+k,pd.Series(o).values,sm)
rep('oof small gbm (all-size)',(x.p/x.A)[sm.index].values,sm)
e=big.groupby('T2').apply(lambda s:s.el.sum()/s.A.sum());rep('type mean from big',sm.T2.map(e).fillna(big.el.sum()/big.A.sum()).values,sm)
print('median eui big/small by type');print(pd.concat([big.groupby('T2').eui.median(),sm.groupby('T2').eui.agg(['median','size'])],axis=1).dropna().sort_values('size',ascending=False).head(6).round(1))
x.to_pickle('data/x.pkl')
