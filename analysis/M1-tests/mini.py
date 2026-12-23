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
rng=random.Random(1)
runs=[draw(rng) for _ in range(2000)]
E=[res(L)[0] for L in runs]; P=[res(L)[1] for L in runs]
m=[st.mean(x[i] for x in E) for i in range(3)]
q=lambda a,p: sorted(a)[int(p*(len(a)-1))]
print('res annual b,c,e',[round(x) for x in m],'tot',round(sum(m)))
print('res tot range',[round(q([sum(x) for x in E],p)) for p in(.05,.95)])
for h in H: print(h,'res mean',round(st.mean(p[h] for p in P),1),[round(q([p[h] for p in P],x),1) for x in(.05,.95)],'com',round(comm()[1][h],1))
ce,_=comm(); print('com annual',ce,sum(ce))
sea=dict(W=m[0]*5/12+m[2],Sh=m[0]*3/12,Su=m[0]*4/12+m[1]); print('model res season',{k:round(v) for k,v in sea.items()})
met=dict(W=235000,Sh=94000,Su=219000)
met=dict(W=247000,Sh=95000,Su=219000)
fb=met['Sh']/(m[0]*.25); fh=(met['W']-fb*m[0]*5/12)/m[2]; fc=(met['Su']-fb*m[0]*4/12)/m[1]; print('factors b,c,h',round(fb,3),round(fc,3),round(fh,3),'met tot',sum(met.values()))
metc=1012000; street=20000; fcom=(metc-street)/sum(ce); print('fcom',round(fcom,3))
f=(fb,fc,fh)
PC=[res(L,f)[1] for L in runs]; cp=comm(fcom)[1]
tot={h:[p[h]+cp[h] for p in PC] for h in H}
print('BASELINE'); 
for h in H: print(h,'res',round(st.mean(p[h] for p in PC),1),'com',round(cp[h],1),'tot',round(st.mean(tot[h]),1),[round(q(tot[h],x),1) for x in(.05,.95)])
print('uncal total',{h:round(st.mean(p[h] for p in P)+comm()[1][h],1) for h in H})
# scenario: heat pumps on 30% gas homes + Hall gas heat; COP 3 seasonal, 2.0 design; heat demand scaled by fh? keep 1
def scen(L,rng,share=.3,cop=2.0,scop=3.0,ff=f):
    add={h:0 for h in H}; de=0;n=0
    for t,x in L:
        if t=='g' and rng.random()<share:
            n+=1
            de+=x['q']/scop-x['e']*ff[2]*0
            for h in H: add[h]+=x['q']/FLHh*heat_f[h]/cop
    return add,de,n
r2=random.Random(2)
for sh,cop,sc in((.3,2.0,3.0),(.15,2.5,3.0),(.6,1.6,2.6),(1,2.0,3.0),(1,1.6,2.6)):
    A=[scen(L,r2,sh,cop,sc) for L in runs]
    print('share',sh,cop,'n',round(st.mean(a[2] for a in A),1),'dE',round(st.mean(a[1] for a in A)),{h:(round(st.mean(a[0][h] for a in A),1),round(q([a[0][h] for a in A],.05),1),round(q([a[0][h] for a in A],.95),1)) for h in('W08','W18')},
     'tot W08',round(st.mean(t+a[0]['W08'] for t,a in zip(tot['W08'],A)),1),[round(q([t+a[0]['W08'] for t,a in zip(tot['W08'],A)],x),1) for x in(.05,.95)])
print('n gas homes mean',st.mean(sum(t=='g' for t,_ in L) for L in runs))
# single mistakes, calibrated off (raw model), relative to raw mean
B={h:st.mean(p[h] for p in P)+comm()[1][h] for h in H}; BE=sum(m)+sum(ce)
def rep(name,Ls,fr=lambda:(comm())):
    X=[res(L) for L in Ls]; c=fr(); e=st.mean(sum(x[0]) for x in X)+sum(c[0]); print(name,'E%+.1f%%'%(100*(e/BE-1)),{h:'%+.1f%%'%(100*((st.mean(x[1][h] for x in X)+c[1][h])/B[h]-1)) for h in H})
r=random.Random(3)
def offdup():
    a=com['Office']; k=a['ksf']; a['ksf']=80; c=comm(); a['ksf']=k; return c
rep('dup office',runs,offdup)
rep('walkups all gas',[draw(r,1.0) for _ in range(2000)]); rep('walkups all elec',[draw(r,0) for _ in range(2000)])
rep('one archetype',[draw(r,.6,True) for _ in range(500)])
X=[res(L)[1] for L in [draw(r,.6,True) for _ in range(500)]]
print('res only one-arch',{h:'%+.0f%%'%(100*(st.mean(x[h] for x in X)/st.mean(p[h] for p in P)-1)) for h in H})
def hall0():
    k=com['Hall']['ksf'];com['Hall']['ksf']=0;c=comm();com['Hall']['ksf']=k;return c
rep('omit hall',runs,hall0)
def off(p):
    def g():
        c=comm(); return c[0],{h:c[1][h]*(1+p if h[0]=='S' else 1) for h in H}
    return g
rep('com summer shape +34%',runs,off(.34))
