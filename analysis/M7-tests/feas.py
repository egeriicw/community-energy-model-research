# Why does weight-only calibration to EIA 2018 fail? LP feasibility + minimum misfit; billing-month lag; n_eff of extreme solutions.
import re
src=open('run/city.py').read().split("if __name__")[0]; exec(src)
def lag(Mx,al): # al=share of sales reported on billing-month basis; billing month = half this month, half previous (triangular approx.)
    prev=np.roll(Mx,1,axis=1); return (1-al/2)*Mx+al/2*prev
sets={'count only':D[:,:1],'count+type':D[:,:4],'count+type+vint+fuel':D}
def misfit(Dm,Mx,lo,hi): # minimise largest monthly % error
    s=abs(Dm).max(0); q=w0[0]; p=Dm.shape[1]
    Ae=np.column_stack([(Dm/s).T*q,np.zeros(p)]); be=(w0@Dm)/s
    G=(Mx/1e3*q/Y).T; Au=np.vstack([np.column_stack([G,-np.ones(12)]),np.column_stack([-G,-np.ones(12)])]); bu=np.r_[np.ones(12),-np.ones(12)]
    r=linprog(np.r_[np.zeros(n),1],A_ub=Au,b_ub=bu,A_eq=Ae,b_eq=be,bounds=[(lo,hi)]*n+[(0,None)]); 
    if r.status: return None,None
    return r.fun*100,neff(r.x[:n])
for al in(0,.5,1):
    Mx=lag(Mt,al); print('billing-lag share',al,'raw ratio',np.round(Y/(w0@Mx/1e3),2),'CV of ratio %.3f'%np.std(Y/(w0@Mx/1e3)))
    for k,Dm in sets.items():
        print('  ',k,{b:tuple(None if z is None else round(float(z),1) for z in misfit(Dm,Mx,*b)) for b in((.5,2),(.2,5),(0,None))},flush=True)
# with dwelling total free
for al in (0,1):
    Mx=lag(Mt,al); q=w0[0]; G=(Mx/1e3*q/Y).T; Au=np.vstack([np.column_stack([G,-np.ones(12)]),np.column_stack([-G,-np.ones(12)])]); bu=np.r_[np.ones(12),-np.ones(12)]
    r=linprog(np.r_[np.zeros(n),1],A_ub=Au,b_ub=bu,bounds=[(.2,5)]*n+[(0,None)]); print('no margins, lag',al,'max month err %.1f%%'%(100*r.fun),'dwellings',round(r.x[:n].sum()*q))
# neff of the extreme-peak solutions (library totals, .2-5)
A=np.column_stack([D,Mt/1e3]).T; T=np.r_[TD,L]; s=abs(A).max(1); Ae=A/s[:,None]*w0[0]; be=T/s
x=w0@Tt/1e3
for S in(win,summ):
    h=np.where(S)[0][x[S].argmax()]
    for sg in(-1,1):
        r=linprog(sg*Tt[:,h]*w0[0]/1e3,A_eq=Ae,b_eq=be,bounds=(.2,5)); y=r.x*w0[0]@Tt/1e3; print('hour',h,sg,'load %.0f'%(sg*r.fun),'season peak %.0f'%y[S].max(),'neff %.0f'%neff(r.x),'max month err',abs(y@O/L-1).max())
# milder: random log-normal weight sets re-raked to margins and months -> typical spread
rng=np.random.default_rng(3); o=[]
for sd in(.5,1.):
    P=[]
    for j in range(200):
        w=cal(L,w0*np.exp(rng.normal(0,sd,n)-sd*sd/2),.1,10)
        if w is not None: y=w@Tt/1e3; P.append((y[win].max(),y[summ].max(),neff(w)))
    P=np.array(P); print('random start sd',sd,'n',len(P),'winter p2.5-97.5',np.percentile(P[:,0],[2.5,97.5]).round(),'summer',np.percentile(P[:,1],[2.5,97.5]).round(),'neff',P[:,2].mean().round())
