# Tests C1-C3: calibrate the DC residential library to EIA-861M 2018 residential sales by several routes.
import numpy as np,pandas as pd,openpyxl
from scipy.optimize import linprog
z=np.load('data/ts.npz'); a=z['a'].astype(float); m=pd.read_parquet('data/meta.parquet').reset_index(); assert (z['ids']==m.bldg_id).all(); n=len(m)
Tt,H,K=a[:,0],a[:,1],a[:,2]; B=Tt-H-K; print('min base',B.min(),'annual check',abs(Tt.sum(1)/m['out.electricity.total.energy_consumption..kwh'].astype(float).values-1).max())
w0=np.full(n,m.weight[0]); mon=(pd.Timestamp('2018-01-01')+pd.to_timedelta(np.arange(8760),unit='h')).month.values-1
O=np.eye(12)[mon]; win=np.isin(mon,[0,1,2,10,11]); summ=np.isin(mon,[4,5,6,7,8])
Y=np.zeros(12)
for r in openpyxl.load_workbook('sr.xlsx',read_only=True,data_only=True)['Monthly-States'].iter_rows(values_only=True):
    if r[0]==2018 and r[2]=='DC': Y[int(r[1])-1]=float(r[5])
Mt,Mh,Mk,Mb=[x@O for x in(Tt,H,K,B)]
L=w0@Mt/1e3; print('dwellings',w0.sum(),'lib GWh',L.sum()/1e3,'EIA GWh',Y.sum()/1e3); print('ratio EIA/lib by month',np.round(Y/L,3)); print('heat, cool share by month',np.round(w0@Mh/1e3/L,2),np.round(w0@Mk/1e3/L,2))
ty=m['in.geometry_building_type_recs'].astype(str); v=m['in.vintage'].map(lambda x:'a' if x in('<1940','1940s') else 'b' if x in('1950s','1960s','1970s') else 'c'); f=(m['in.heating_fuel']=='Electricity')
D=np.column_stack([np.ones(n)]+[(ty==k) for k in ty.unique()[1:]]+[(v==k) for k in 'ab']+[f]).astype(float); TD=w0@D
def cal(Ym,d,lo=.2,hi=5,it=400):
    X=np.column_stack([D,Mt/1e3]); sc=np.abs(X).mean(0); X=X/sc; T=np.r_[TD,Ym]/sc; l=np.zeros(X.shape[1]); lm=1e-9
    def F(l): r=np.exp(np.clip(X@l,-40,40)); return d*np.clip(r,lo,hi),(r>lo)&(r<hi)
    w,act=F(l); e=abs((T-w@X)/T).max()
    for _ in range(it):
        if e<1e-7: return w
        J=(X*(w*act)[:,None]).T@X; st=np.linalg.solve(J+1e-8*np.trace(J)/len(l)*np.eye(len(l)),T-w@X); s=1.
        while s>1e-4:
            w2,a2=F(l+s*st); e2=abs((T-w2@X)/T).max()
            if e2<e: break
            s/=2
        else: return None
        l=l+s*st;w,act,e=w2,a2,e2
    return None
neff=lambda w:w.sum()**2/(w**2).sum()
def routes(Ym,wb=w0):
    t,h,k,b=[wb@x/1e3 for x in(Tt,H,K,B)]; mt,mh,mk,mb=[x@O for x in(t,h,k,b)]; R={}
    R['none']=t; R['annual factor']=t*Ym.sum()/mt.sum(); R['monthly factor']=t*(Ym/mt)[mon]
    c=np.clip((Ym-mb)/(mh+mk),.5,2); R['HVAC factor .5-2']=b+(h+k)*c[mon]
    s=np.array([.3*mh,.3*mk,.1*mb])**2; q=(Ym-mt)*s/s.sum(0); R['min-variance']=h*(1+q[0]/mh)[mon]+k*(1+q[1]/mk)[mon]+b*(1+q[2]/mb)[mon]
    w=cal(Ym,wb); R['weights']=None if w is None else w@Tt/1e3
    return R,w,c
if __name__=='__main__':
    R,w,c=routes(Y); print('HVAC factor',np.round(c,2))
    for k_,x in R.items():
        if x is None: print(k_,'NO SOLUTION'); continue
        pw,ps=x[win].max(),x[summ].max(); iw,is_=np.where(win)[0][x[win].argmax()],np.where(summ)[0][x[summ].argmax()]
        print('%-18s ann %.0f GWh  winter %.0f MW @%s  summer %.0f MW @%s  max month err %.1f%%'%(k_,x.sum()/1e3,pw,pd.Timestamp('2018-01-01')+pd.Timedelta(hours=int(iw)),ps,pd.Timestamp('2018-01-01')+pd.Timedelta(hours=int(is_)),100*abs(x@O/Y-1).max()))
    for lo,hi in((.2,5),(.1,10),(0.01,100)):
        w=cal(Y,w0,lo,hi)
        if w is None: print('weights',lo,hi,'none'); continue
        o=np.sort(w)[::-1]; x=w@Tt/1e3; print('weights',lo,hi,'neff %.0f'%neff(w),'top10%% %.2f'%(o[:126].sum()/w.sum()),'at bounds',(w<=w0*lo*1.0001).sum(),(w>=w0*hi*.9999).sum(),'win %.0f sum %.0f'%(x[win].max(),x[summ].max()))
    # C2 identifiability: range of peak over ALL weight sets that match margins and months of the library's own totals and of EIA
    for nm,Ym in(('library totals',L),('EIA totals',Y)):
        for lo,hi in((.5,2),(.2,5)):
            A=np.column_stack([D,Mt/1e3]).T; T=np.r_[TD,Ym]; s=abs(A).max(1); Ae=A/s[:,None]*w0[0]; be=T/s
            out=[]
            for S in(win,summ):
                x=w0@Tt/1e3; hh=np.where(S)[0]; top=hh[np.argsort(-x[hh])[:200]]; bs=(lo,hi)
                r=[linprog(-Tt[:,h]*w0[0]/1e3,A_eq=Ae,b_eq=be,bounds=bs) for h in top[:12]]
                if r[0].status!=0: out.append('infeasible'); continue
                mx=max(-q.fun for q in r)
                c_=np.r_[np.zeros(n),1]; q=linprog(c_,A_ub=np.column_stack([(Tt[:,top].T*w0[0]/1e3),-np.ones(len(top))]),b_ub=np.zeros(len(top)),A_eq=np.column_stack([Ae,np.zeros(len(Ae))]),b_eq=be,bounds=[bs]*n+[(0,None)]); wq=q.x[:n]*w0[0]; act=(wq@Tt/1e3)[S].max()
                out.append('min %.0f (all hours %.0f) max %.0f base %.0f'%(q.fun,act,mx,x[S].max()))
            print(nm,lo,hi,'winter',out[0],'| summer',out[1],flush=True)
    # C3 known-truth
    rng=np.random.default_rng(7); cols=[c for c in m.columns if any(c=='in.'+t for t in('infiltration','heating_setpoint','cooling_setpoint','insulation_wall','hvac_heating_efficiency','hvac_cooling_efficiency','occupants','usage_level','water_heater_fuel','cooking_range','lighting','misc_extra_refrigerator','windows','insulation_ceiling','geometry_stories','plug_load_diversity'))]; print(len(cols),cols)
    def truth_w():
        g=np.zeros(n)
        for c in rng.choice(cols,4,replace=False):
            u=pd.factorize(m[c].astype(str))[0]; g+=rng.normal(0,.5,u.max()+1)[u]
        w=w0*np.exp(np.clip(g,-2,2))
        for _ in range(200):
            for s in(ty.values,v.values,f.values):
                for k in np.unique(s): i=s==k; w[i]*=w0[i].sum()/w[i].sum()
        return w
    res=[]
    for kind in('stock','behaviour','both'):
        for j in range(100):
            wt=w0 if kind=='behaviour' else truth_w(); q=np.ones(3) if kind=='stock' else np.exp(rng.normal(0,[.3,.3,.1]))
            x=(wt@H*q[0]+wt@K*q[1]+wt@B*q[2])/1e3; R,_,_=routes(x@O)
            for k_,y in R.items(): res.append((kind,k_,np.nan if y is None else y[win].max()/x[win].max()-1,np.nan if y is None else y[summ].max()/x[summ].max()-1))
    r=pd.DataFrame(res,columns=['truth','route','w','s']); g=r.assign(w=r.w.abs()*100,s=r.s.abs()*100).groupby(['truth','route'],sort=False)
    print(pd.concat([g.median().add_suffix('_med'),g.quantile(.9).add_suffix('_p90'),r.groupby(['truth','route'],sort=False).w.apply(lambda q:q.isna().sum()).rename('failed')],axis=1).round(1).to_string())
