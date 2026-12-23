from sim import *
for b in B:
    print(b,'normal avg kW %.1f'%(sum(L[b,e] for e in share).mean()),'T1 %.1f'%sum(L[b,e]*rule[b][e][0] for e in share).mean(),'T2 %.1f'%sum(L[b,e]*rule[b][e][1] for e in share).mean())
for n,c in(('T1',t1),('T12',t12),('flat',flat)): print(n,c.sum()/load.sum(),c.max())
for cl,dur,gen in((t12,72,False),(flat,72,False),(t12,72,True)):
    s=solve(cl,dur,gen); sv=survive(s,cl)
    st=np.linspace(0,H-1-dur,60).astype(int); c0=np.convolve(cl-pv*150,np.ones(dur),'valid'); top=[]
    for q in np.argsort(-c0):
        if all(abs(q-w)>72 for w in top): top.append(int(q))
        if len(top)==25: break
    st=np.unique(np.r_[st,top]); print('design starts min hours',sv[st].min(),'P72 all',(sv>=72).mean(), 'winter(DJF)',(sv[(month<2)|(month==11)]>=72).mean())
ec=t12.sum()/8760*72; m=pwf(gom)*.1
print(ec,m,{v:round(v*ec*m) for v in(1,31,100,300)},'ice24',3*13878*m,'fema',148*300*3*m,'be',76503/ec/m,715107/ec/m)
