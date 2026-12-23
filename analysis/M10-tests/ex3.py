import numpy as np
bills=4007591;N=bills/12
F=np.array([543.872111,691.875522,587.449659,599.393278])*1e6
r=np.array([.01982,.01982,.05659,.03952]); e=np.array([.00047,.00047,.00133,.00093]); p0=r-e
def q(s,w): return np.array([min(s,400)*5,min(w,400)*7,max(s-400,0)*5,max(w-400,0)*7.])
S=[('A',200,240),('RAD',620,670),('C',760,240),('D',360,1200),('E',1960,1240)]
raw=np.array([130,15,100,60,50])*1e3; cal=np.array([114090,16997,104016,49966,48913.])
X=np.array([q(s,w) for _,s,w in S])
for nm,w in (('raw',raw),('count',raw*N/raw.sum())):
    print(nm,w.round(),w.sum()/N-1,(w@X)/F-1,(w@X).sum()/F.sum()-1)
k=F.sum()/((raw*N/raw.sum())@X).sum()
Xk=np.array([q(s*k,w*k) for _,s,w in S]);w=raw*N/raw.sum();print('kwh k',k,(w@Xk)/F-1)
print('cal',cal.sum(),(cal@X)/F-1,(cal@X).sum()/F.sum()-1, N)
R0=bills*18.09+F@p0; vol=F@p0; cut=1-6*bills/vol; p1=p0*cut
print('R0',R0,'vol',vol,'cut',cut,p1,(p1+e).round(5),'breakeven')
sh=(592906059)  # total all-in
b0=X@p0+18.09*12;b1=X@p1+24.09*12
print('model class rev',cal@b0,cal@b0/R0-1,cal@b1/R0-1)
nonrad=(569378729-(R0-203963*18.09-  (16997*X[1])@p0))/ (569378729/.24860); print('nonbase',nonrad)
oth=np.array([nonrad,.17791,nonrad,nonrad,nonrad])
inc=[45000,24000,95000,40000,170000]
for i,(n,s,ww) in enumerate(S):
    k=X[i].sum();d0,d1=(0,0) if n=='RAD' else (b0[i],b1[i]); t0=d0+oth[i]*k
    print(n,s,ww,k,cal[i]/N,round(d0/12,2),round(d1/12,2),round((d1-d0)/12,2),round((d1/d0-1)*100,1) if d0 else 0,round(t0/12,2),round((d1-d0)/t0*100,1) , t0/inc[i]*100,(t0+d1-d0)/inc[i]*100)
print('RAD credit change/yr',(b1[1]-b0[1])*16997,b0[1]*16997,b0[1]/12,b1[1]/12)
print('avg cust',R0/bills); 
fl=(6*12)/(p0-p1); print('be flat first block monthly', 6/(p0[0]-p1[0]))
# breakeven constant use
from scipy.optimize import brentq
g=lambda m:(q(m,m)@(p1-p0))+72
print('breakeven',brentq(g,1,3000))
# electrification segment C: therms
th=600;hp=th*.8*29.3/2.8/7; xc=q(760,240+hp)
print('hp kwh/mo',hp,hp*7)
for nm,p,c in(('p',p0,18.09),('n',p1,24.09)):
    a=X[2]@p+c*12+nonrad*X[2].sum(); b=xc@p+c*12+nonrad*xc.sum(); print(nm,a,b,b-a,(xc-X[2])@p)
gas=19.05*12+th*(.7320+.60); print('gas',gas,19.05*12,th*1.332)
# RAP
