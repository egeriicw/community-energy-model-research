import random, statistics as st
H=['S17','S20','W08','W18']
# residential library: per dwelling: base, cool, eheat (electric heat+fan kWh), heat demand (kWh thermal), sample load factor multipliers for base by hour
base_shape={'S17':1.2,'S20':1.6,'W08':1.3,'W18':1.7}
idio=[ {'S17':.6,'S20':1.3,'W08':1.4,'W18':.7}, {'S17':1.4,'S20':.8,'W08':.6,'W18':1.3},
       {'S17':1.1,'S20':1.0,'W08':1.2,'W18':1.0}, {'S17':.9,'S20':.9,'W08':.8,'W18':1.0}]
cool_f={'S17':1.0,'S20':.85,'W08':0,'W18':0}; heat_f={'S17':0,'S20':0,'W08':1.0,'W18':.8}
FLHc=800; FLHh=1600   # equivalent full-load hours
size=[.75,.9,1.1,1.25]
def seg(b,c,e,q): return [dict(b=b*s,c=c*s,e=e*s,q=q*s,i=i) for s,i in zip(size,idio)]
lib={ 'RowOld-gas':seg(5000,1600,400,14000),'RowOld-elec':seg(5000,1600,7000,14000),
      'RowNew-gas':seg(5500,1800,300,7500),
      'Walk-gas':seg(2800,1000,150,5000),'Walk-elec':seg(2800,1000,3300,5000),
      'Mid-elec':seg(3000,1200,1800,3000)}
def kw(d,h,fb=1,fc=1,fh=1): return fb*d['b']/8760*base_shape[h]*d['i'][h]+fc*d['c']/FLHc*cool_f[h]+fh*d['e']/FLHh*heat_f[h]
# commercial per ksf: annual kWh base,cool,heat ; kW at hours
com={'Retail':dict(ksf=8,b=9000,c=2500,e=700,k={'S17':3.4,'S20':2.4,'W08':1.6,'W18':2.0},q=4000),
     'Office':dict(ksf=40,b=9500,c=2600,e=1400,k={'S17':3.3,'S20':1.7,'W08':2.9,'W18':2.3},q=4500),
     'Hall':dict(ksf=30,b=7000,c=2000,e=0,k={'S17':2.4,'S20':1.4,'W08':1.6,'W18':1.7},q=9000)}
common=dict(kwh_per_unit=600)   # MF common area, flat
def draw(rng,walk_p=.6,one=False,rows=(9,1,2)):
    L=[]
    def pick(s,n):
        if one: return [lib[s][0]]*n
        return [rng.choice(lib[s]) for _ in range(n)]
    L+=[('g',x) for x in pick('RowOld-gas',rows[0])]+[('e',x) for x in pick('RowOld-elec',rows[1])]+[('g',x) for x in pick('RowNew-gas',rows[2])]
    for b in range(3):
        g=rng.random()<walk_p
        L+=[('g' if g else 'e',x) for x in pick('Walk-gas' if g else 'Walk-elec',10)]
    L+=[('e',x) for x in pick('Mid-elec',60)]
    return L
units_mf=90
def res(L,f=(1,1,1)):
    e=[sum(x[k] for _,x in L) for k in 'bce']; e[0]+=units_mf*common['kwh_per_unit']
    p={h:sum(kw(x,h,*f) for _,x in L)+f[0]*units_mf*common['kwh_per_unit']/8760 for h in H}
    return e,p
def comm(f=1): 
    e=[sum(v['ksf']*v[k] for v in com.values()) for k in 'bce']; p={h:f*sum(v['ksf']*v['k'][h] for v in com.values()) for h in H}; return e,p

rng=random.Random(1); N=4000
runs=[draw(rng) for _ in range(N)]
q=lambda a,p: sorted(a)[int(p*(len(a)-1))]
R=[res(L) for L in runs]
m=[st.mean(r[0][i] for r in R) for i in range(3)]
print('raw res b,c,e',[round(x) for x in m],round(sum(m)),'5-95',[round(q([sum(r[0]) for r in R],p)) for p in(.05,.95)])
ce,cp0=comm(); print('com',ce,round(sum(ce)),{h:round(v,1) for h,v in cp0.items()})
raw={h:st.mean(r[1][h] for r in R)+cp0[h] for h in H}; print('raw tot',{h:round(v,1) for h,v in raw.items()},{h:round(st.mean(r[1][h] for r in R),1) for h in H})
Sh,Su,W=99500,236000,294000
fcom=(1012000-20000)/sum(ce)
def fit(e):
    fb=Sh/(e[0]/4); return fb,(Su-fb*e[0]/3)/e[1],(W-fb*e[0]*5/12)/e[2]
F=[fit(r[0]) for r in R]; K=[(sum(t=='e' for t,_ in L)-61)//10 for L in runs]
print('raw seasons',{'W':round(m[0]*5/12+m[2]),'Sh':round(m[0]/4),'Su':round(m[0]/3+m[1])},'raw heat',round(m[2]))
print('mean factors',fit(m),'fcom',fcom,'res meter',Sh+Su+W)
ok=[i for i in range(N) if all(.8<=x<=1.25 for x in F[i])]
print('accepted',len(ok)/N)
r2=random.Random(2)
def add(L,share,cop,scop):
    k=0;e=0
    for t,x in L:
        if t=='g' and r2.random()<share: k+=x['q']/FLHh/cop; e+=x['q']/scop
    return k,e
for k in range(4):
    I=[i for i in range(N) if K[i]==k]
    T=[res(runs[i],F[i])[1]['W08']+fcom*cp0['W08'] for i in I]
    print('k elec walkups',k,'n%',round(100*len(I)/N),'fac',[round(st.mean(F[i][j] for i in I),2) for j in range(3)],'gas homes',41-10*k,'W08 base',round(st.mean(T)),'add30',round(st.mean(add(runs[i],.3,2,3)[0] for i in I),1),'add100',round(st.mean(add(runs[i],1,2,3)[0] for i in I)), 'acc',round(100*sum(i in set(ok) for i in I[:400])/len(I[:400])))
tot={h:[] for h in H}
for i in ok:
    p=res(runs[i],F[i])[1]
    for h in H: tot[h].append(p[h]+fcom*cp0[h])
for h in H: print('BASE',h,round(st.mean(tot[h])),[round(q(tot[h],p)) for p in(.05,.5,.95)],'res',round(st.mean(tot[h])-fcom*cp0[h]),'com',round(fcom*cp0[h]))
for nm,sh,cop,sc in(('low',.15,2.5,3.2),('mid',.3,2,3),('high',.6,1.6,2.6),('full',1,2,3)):
    A=[add(runs[i],sh,cop,sc) for i in ok]; t=[a[0]+b for a,b in zip(A,tot['W08'])]
    print(nm,'homes',round(st.mean(sh*(41-10*K[i]) for i in ok),1),'add kW',round(st.mean(a[0] for a in A)),[round(q([a[0] for a in A],p)) for p in(.05,.95)],'MWh',round(st.mean(a[1] for a in A)/1000),'W08',round(st.mean(t)),[round(q(t,p)) for p in(.05,.95)])
# duplicate office, hidden by scaling
com['Office']['ksf']=80; e2,p2=comm(); f2=992000/sum(e2); print('dup: E',round(sum(e2)),'f',round(f2,2),{h:'%+.0f%%'%(100*(f2*p2[h]/(fcom*cp0[h])-1)) for h in H}); com['Office']['ksf']=40
com['Hall']['ksf']=0; e2,p2=comm(); print('omit hall',round(992000/sum(e2),2),'raw',sum(e2)/sum(ce)-1); com['Hall']['ksf']=30
o=[draw(r2,.6,True) for _ in range(800)]
O=[res(L)[1] for L in o]; print('one arch res raw',{h:'%+.0f%%'%(100*(st.mean(x[h] for x in O)/st.mean(r[1][h] for r in R)-1)) for h in H})
def m1(j): 
    out=[]
    for i in range(400):
        L=[(t,lib[[k for k in lib if any(x is y for y in lib[k])][0]][j]) for t,x in runs[i]]
        f=fit(res(L)[0]); out.append((res(L,f)[1],res(runs[i],F[i])[1]))
    return {h:'%+.0f%%'%(100*(st.mean(a[h] for a,b in out)/st.mean(b[h] for a,b in out)-1)) for h in H}
for j in range(4): print('one sample',j,'after meter fit',m1(j))
d=lib['RowOld-gas'][0]; print('A',d,{h:round(kw(d,h),2) for h in H}); 
print('sum of individual maxima vs coincident', round(st.mean(sum(max(kw(x,h) for h in H) for _,x in L) for L in runs[:500])), round(st.mean(max(r[1].values()) for r in R[:500])))
