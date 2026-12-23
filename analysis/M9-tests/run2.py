import sim, numpy as np
from sim import *
md=[load[month==m].max() for m in range(12)]; bl_lcc=(rate*load.sum()+dem*sum(md))*pe
def nob(cl,dur,gen):
    k=P['bkw']; P['bkw']=1e6; s=solve(cl,dur,gen); P['bkw']=k; return s
def show(n,s,cl):
    if 'status' in s: print(n,s['status']); return
    sv=survive(s,cl); fail=dict(s); fail['gen']=0
    x=survive(fail,cl) if s['gen']>1 else sv
    print('%-22s PV%4.0f B%4.0f/%5.0f G%4.0f capex %8.0f NPV %9.0f | P24 %.3f P72 %.3f P96 %.3f | genfail P72 %.3f'%(n,s['pv'],s['bkw'],s['bkwh'],s['gen'],s['capex'],bl_lcc-s['lcc'],(sv>=24).mean(),(sv>=72).mean(),(sv>=96).mean(),(x>=72).mean()),flush=True)
    return s
s0=show('bill-only no batt',nob(t12,0,False),t12)
d1=show('D gen no batt',nob(t12,72,True),t12)
f1=show('F flat gen no batt',nob(flat,72,True),flat)
show('D24 gen no batt',nob(t12,24,True),t12)
g=dict(s0); g['gen']=t12.max()*1.0; g['capex']+=g['gen']*650; g['lcc']+=g['gen']*(650+20*po); show('PV bill-opt + gen=peak',g,t12)
b0=dict(P)
for f in (.7,1.3):
    P.update(bkw=b0['bkw']*f,bkwh=b0['bkwh']*f); show('C batt cost x%.1f'%f,solve(t12,72,False),t12)
P.update(b0)
for f in (.7,1.3):
    P.update(pv=b0['pv']*f); show('C pv cost x%.1f'%f,solve(t12,72,False),t12)
P.update(b0)
show('C critical x1.25',solve(t12*1.25,72,False),t12)
