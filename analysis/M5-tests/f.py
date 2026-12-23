import sys;sys.path.insert(0,'code')
from lib import *
# hold-out by group of multi-year fit, temperature-range check, heat signature share, coverage by type vs assessor
d=load();print('Jan mean T',{y:DD[y]['tm'][0].round(1) for y in DD});print('Dec',{y:DD[y]['tm'][11].round(1) for y in DD})
# 2-yr pooled? test: Jan overprediction by heat share
R=pd.read_pickle('data/elfit.pkl');Rm=R[R['T']=='Multifamily Housing'];hs=(Rm.heat/Rm.el)
print('MF buildings elec heating share >15%:',(hs>.15).mean().round(3),'n',len(Rm))
Q=pd.read_pickle('data/gasfit.pkl');g=set(Q.PID)
print('of which with no reported gas',(~Rm[hs>.15].PID.isin(g)).mean().round(2),'vs others',(~Rm[hs<=.15].PID.isin(g)).mean().round(2))
# gas year-ahead test
for y0,y1 in((2022,2023),(2023,2024)):
  a=d[d.REPORTINGYEAR==y0].drop_duplicates('PID').set_index('PID');b=d[d.REPORTINGYEAR==y1].drop_duplicates('PID').set_index('PID')
  I=[i for i in a.index.intersection(b.index) if a.loc[i,G].notna().all() and b.loc[i,G].notna().all() and .5<a.loc[i,'ga']/max(a.loc[i,'A'],1)<300]
  P=np.array([pred(fit(a.loc[i,G].values,y0,'g'),y1) for i in I]);S=a.loc[I,G].values.astype(float);A=b.loc[I,G].values.astype(float)
  ok=(A.sum(1)/S.sum(1)<2)&(A.sum(1)/S.sum(1)>.5);P,S,A=P[ok],S[ok],A[ok]
  cv=lambda X:np.median(np.sqrt(((A-X)**2).mean(1))/A.mean(1));ag=lambda X:np.sqrt(((A.sum(0)-X.sum(0))**2).mean())/A.sum(0).mean()
  print('gas',y0,y1,len(P),'median',cv(P).round(3),cv(S).round(3),'agg',ag(P).round(3),ag(S).round(3),'bias',round(P.sum()/A.sum()-1,3),round(S.sum()/A.sum()-1,3))
