# Test N: rake the 1,259 DC library homes to an ILLUSTRATIVE rowhouse neighbourhood. Compares IPF, GREG, bounded entropy.
import numpy as np,pandas as pd
from scipy.optimize import minimize
m=pd.read_parquet('data/meta.parquet').reset_index(); n=len(m)
ty=m['in.geometry_building_type_recs'].map({'Multi-Family with 5+ Units':'MF5','Single-Family Attached':'SFA','Single-Family Detached':'SFD','Multi-Family with 2 - 4 Units':'MF2'})
v=m['in.vintage'].map(lambda x:'pre50' if x in('<1940','1940s') else '50-79' if x in('1950s','1960s','1970s') else '80+')
f=(m['in.heating_fuel']=='Electricity').map({True:'elec',False:'other'})
a=m['in.geometry_floor_area'].map(lambda x:'<1000' if x in('0-499','500-749','750-999') else '1000-1499' if x=='1000-1499' else '1500-2499' if x in('1500-1999','2000-2499') else '2500+')
N=5000
M=[(ty,{'SFA':.60,'MF5':.15,'MF2':.15,'SFD':.10}),(v,{'pre50':.75,'50-79':.15,'80+':.10}),(f,{'elec':.20,'other':.80}),(a,{'<1000':.25,'1000-1499':.30,'1500-2499':.35,'2500+':.10})]
print({k:round(float((s==k).mean()),3) for s,t in M for k in t})
d=np.full(n,N/n)
def ipf(d,tol=1e-6):
    w=d.copy()
    for it in range(1000):
        e=max(abs(w[(s==k).values].sum()/(N*p)-1) for s,t in M for k,p in t.items())
        if e<tol: break
        for s,t in M:
            for k,p in t.items(): i=(s==k).values; w[i]*=N*p/w[i].sum()
    return w,it
X=np.column_stack([np.ones(n)]+[(s==k).values.astype(float) for s,t in M for k in list(t)[1:]]); T=np.array([N]+[N*p for s,t in M for p in list(t.values())[1:]])
lam=np.linalg.solve((X*d[:,None]).T@X,T-d@X); g=d*(1+X@lam)
def bent(L,U,it=3000):
    l=np.zeros(X.shape[1])
    for _ in range(it):
        r=np.exp(np.clip(X@l,-30,30)); w=d*np.clip(r,L,U); act=(r>L)&(r<U); res=T-w@X
        if abs(res).max()<1e-6: return w
        J=(X*(w*act)[:,None]).T@X+1e-9*np.eye(len(l)); l=l+.5*np.linalg.solve(J,res)
    return None
E_=m['out.electricity.total.energy_consumption..kwh'].astype(float).values
def rep(nm,w):
    q=w[w>0]; o=np.sort(w)[::-1]
    print(nm,'neff %.0f'%(w.sum()**2/(w**2).sum()),'deff %.2f'%(n*(w**2).sum()/w.sum()**2),'max/mean %.1f'%(w.max()/w.mean()),'min ratio %.2f'%(w.min()/d[0]),'neg',(w<0).sum(),'top1%% share %.2f'%(o[:13].sum()/w.sum()),'top10%% %.2f'%(o[:126].sum()/w.sum()),'mean kWh %.0f'%(w@E_/w.sum()),'vacant %.3f'%(w@(m['in.vacancy_status']=='Vacant')/w.sum()))
rep('base',d); w,it=ipf(d); print('iters',it); rep('ipf',w); rep('greg',g)
for U in (5,4,3,2.5): 
    b=bent(.1,U); print('bounded',U,'infeasible/none' if b is None else ''); b is not None and rep('  ',b)
seg=(ty=='SFA')&(v=='pre50')&(f=='other'); s=w[seg.values]; print('SFA pre50 non-elec: samples',seg.sum(),'share',s.sum()/N,'neff',s.sum()**2/(s**2).sum())
seg=(ty=='SFA')&(v=='pre50'); s=w[seg.values]; print('SFA pre50: samples',seg.sum(),'share',s.sum()/N,'neff',s.sum()**2/(s**2).sum())
# joint not controlled: elec share among pre50 SFA in library and after
i=((ty=='SFA')&(v=='pre50')).values; e=(f=='elec').values; print('elec share in pre50 SFA before/after',(i&e).sum()/i.sum(), w[i&e].sum()/w[i].sum())
np.save('data/w_ipf.npy',w); np.save('data/w_greg.npy',g)
