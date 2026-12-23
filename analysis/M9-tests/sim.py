import numpy as np, time, json
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
rng=np.random.default_rng(1)
H=8760; h=np.arange(H); hod=h%24; doy=h//24; dow=doy%7
# synthetic weather (illustrative, DC-like)
Tday=56+21*np.sin(2*np.pi*(doy-110)/365)
noise=np.zeros(365)
for d in range(1,365): noise[d]=.7*noise[d-1]+rng.normal(0,5)
T=Tday+noise[doy]+8*np.sin(2*np.pi*(hod-9)/24)
# solar: clear-sky geometry lat 38.9, tilted ~10deg approximated by horizontal x seasonal; daily clearness
lat=np.radians(38.9); dec=np.radians(23.45*np.sin(2*np.pi*(284+doy+1)/365)); ha=np.radians(15*(hod+.5-12))
tilt=np.radians(10)
cosz=np.sin(lat-tilt)*np.sin(dec)+np.cos(lat-tilt)*np.cos(dec)*np.cos(ha)
clr=np.clip(cosz,0,None)
k=np.zeros(365); z=0
for d in range(365):
    z=.4*z+rng.normal(0,.9); k[d]=1/(1+np.exp(-(z+.6)))
k=.1+.9*k
pv=clr*k[doy]; pv*=1300/pv.sum()
# buildings: area ft2, EUI kWh/ft2 
B={'Recreation center':(25000,12.),'Library':(15000,12.),'Clinic':(5000,16.)}
occ={'Recreation center':((hod>=8)&(hod<21)),'Library':((hod>=9)&(hod<20)&(dow<6)),'Clinic':((hod>=8)&(hod<18)&(dow<5))}
share=dict(cool=.20,heat=.20,vent=.12,light=.18,plug=.20,refr=.05,dhw=.05)
def shape(e,o):
    o=o.astype(float)
    if e=='cool': return np.clip(T-65,0,None)*(.35+.65*o)
    if e=='heat': return np.clip(58-T,0,None)*(.5+.5*o)
    if e=='vent': return .3+.7*o
    if e=='light': return .12+.88*o
    if e=='plug': return .3+.7*o
    if e=='refr': return np.ones(H)
    if e=='dhw': return .1+.9*o
L={}
for b,(a,eui) in B.items():
    for e,s in share.items():
        x=shape(e,occ[b]); L[b,e]=x/x.sum()*a*eui*s
load=sum(L.values())
# tier rules: fraction of each end use kept in outage. (T1,T2) ; hubs run 24h so occupancy-shaped uses use flat 24-h avg level x fraction
rule={('Recreation center'):dict(cool=(0,.5),heat=(.15,.35),vent=(0,.4),light=(.08,.25),plug=(.05,.25),refr=(1,0),dhw=(0,.5)),
 'Library':dict(cool=(0,0),heat=(.15,0),vent=(0,0),light=(.05,0),plug=(.05,0),refr=(0,0),dhw=(0,0)),
 'Clinic':dict(cool=(0,.8),heat=(.15,.65),vent=(0,.8),light=(.1,.6),plug=(.1,.6),refr=(1,0),dhw=(0,1))}
def crit(t):
    c=np.zeros(H)
    for b in B:
        for e in share: 
            f=rule[b][e]; c+=L[b,e]*(f[0] if t==1 else sum(f))
    return c
t1=crit(1); t12=crit(2); flat=.5*load
P=dict(pv=2208.,pvom=20.,bkw=968.,bkwh=253.,bfix=222115.,gen=650.,genom=20.)
rate=.13; dem=12.; exp_=.05
r=.0624;g=.0166;gom=.025;N=25
pwf=lambda g:sum(((1+g)/(1+r))**y for y in range(1,N+1))
pe,po=pwf(g),pwf(gom); bom=.025
eta=np.sqrt(.899); PVMAX=300
month=np.minimum(doy//30.42,11).astype(int)
gal_kwh=1/(.322*40.7); tank=500
def solve(cl,dur,gen=False,nst=60,fuel=tank):
    # vars: PV,BkW,BkWh,G, demand12, grid,ch,dis,cur/exp,soc ; outage blocks
    n0=4+12; iG,iC,iD,iX,iS=[n0+j*H for j in range(5)]; nv=n0+5*H
    starts=np.linspace(0,H-1-dur,nst).astype(int) if dur else []
    if dur: 
        # stress: add start hours before the highest net critical load windows
        c0=np.convolve(cl-pv*150,np.ones(dur),'valid'); top=[]
        o=np.argsort(-c0)
        for s in o:
            if all(abs(s-q)>72 for q in top): top.append(int(s))
            if len(top)==25: break
        starts=np.unique(np.r_[starts,top])
    ob=[]; 
    for s in starts: ob.append((s,nv)); nv+=4*dur   # och,odis,ogen,osoc
    c=np.zeros(nv)
    c[0]=P['pv']+P['pvom']*po; c[1]=P['bkw']*(1+bom*po); c[2]=P['bkwh']*(1+bom*po); c[3]=(P['gen']+P['genom']*po)
    c[4:16]=dem*pe; c[iG:iG+H]=rate*pe; c[iX:iX+H]=-exp_*pe
    R=[];C=[];V=[];b=[];Re=[];Ce=[];Ve=[];be=[]
    nr=0;ne=0
    def eq(rows): pass
    a=np.arange(H)
    def addE(col,val,row=a): Re.append(row);Ce.append(np.broadcast_to(col,row.shape));Ve.append(np.broadcast_to(val,row.shape).astype(float))
    def addU(row,col,val): R.append(row);C.append(np.broadcast_to(col,row.shape));V.append(np.broadcast_to(val,row.shape).astype(float))
    # balance pv+grid+dis = load+ch+export
    addE(0,pv);addE(iG+a,1);addE(iD+a,1);addE(iC+a,-1);addE(iX+a,-1);be.append(load);ne+=H
    # soc cyclic
    rr=ne+a;addE(iS+a,1,rr);addE(iS+(a-1)%H,-1,rr);addE(iC+a,-eta,rr);addE(iD+a,1/eta,rr);be.append(np.zeros(H));ne+=H
    addU(nr+a,iG+a,1);addU(nr+a,4+month,-1);b.append(np.zeros(H));nr+=H
    addU(nr+a,iX+a,1);addU(nr+a,0,-pv);b.append(np.zeros(H));nr+=H
    addU(nr+a,iC+a,1);addU(nr+a,iD+a,1);addU(nr+a,1,-1);b.append(np.zeros(H));nr+=H
    addU(nr+a,iS+a,1);addU(nr+a,2,-1);b.append(np.zeros(H));nr+=H
    addU(nr+a,iS+a,-1);addU(nr+a,2,.2);b.append(np.zeros(H));nr+=H
    d=np.arange(dur)
    for s,o in ob:
        t=s+d;och,od,og,os=o+d,o+dur+d,o+2*dur+d,o+3*dur+d
        addU(nr+d,0,-pv[t]);addU(nr+d,od,-1);addU(nr+d,og,-1);addU(nr+d,och,1);b.append(-cl[t]);nr+=dur
        addE(os,1,ne+d);addE(os[1:]-1,-1,ne+d[1:]);addE(np.array([iS+(s-1)%H]),-1,np.array([ne]));addE(och,-eta,ne+d);addE(od,1/eta,ne+d);be.append(np.zeros(dur));ne+=dur
        for lhs,cap in ((od,1),(og,3)): addU(nr+d,lhs,1);addU(nr+d,cap,-1);b.append(np.zeros(dur));nr+=dur
        addU(nr+d,och,1);addU(nr+d,1,-1);b.append(np.zeros(dur));nr+=dur
        addU(nr+d,os,1);addU(nr+d,2,-1);b.append(np.zeros(dur));nr+=dur
        addU(nr+np.zeros(dur,int),og,gal_kwh);b.append(np.array([float(fuel)]));nr+=1
    A=coo_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),(nr,nv)).tocsr()
    AE=coo_matrix((np.concatenate(Ve),(np.concatenate(Re),np.concatenate(Ce))),(ne,nv)).tocsr()
    bd=[(0,PVMAX),(0,None),(0,None),(0,None if gen else 0)]+[(0,None)]*(nv-4)
    res=linprog(c,A,np.concatenate(b),AE,np.concatenate(be),bd,method='highs')
    if res.status!=0: return dict(status=res.message)
    x=res.x
    cap=x[0]*P['pv']+(x[1]*P['bkw']+x[2]*P['bkwh']+(P['bfix'] if x[1]>1 else 0))+x[3]*P['gen']
    fixed=(P['bfix']*(1+bom*po) if x[1]>1 else 0)
    bill=rate*x[iG:iG+H].sum()+dem*x[4:16].sum()-exp_*x[iX:iX+H].sum()
    return dict(pv=x[0],bkw=x[1],bkwh=x[2],gen=x[3],capex=cap,lcc=res.fun+fixed,bill=bill,soc=np.roll(x[iS:iS+H],1),n=len(starts))
def survive(s,cl,fuel=tank,eps=1e-3):
    """REopt-style: start in every hour; count hours until first unmet"""
    out=np.zeros(H); net=cl-s['pv']*pv
    for i in range(H):
        soc=s['soc'][i];f=fuel;n=0
        while n<240:
            q=net[(i+n)%H]
            if q<0: soc=min(s['bkwh'],soc+min(-q,s['bkw'])*eta)
            else:
                gg=min(q,s['gen'],f/gal_kwh);f-=gg*gal_kwh;q-=gg
                if q>eps*10:
                    if q>s['bkw']+.05 or q/eta>soc+.05: break
                    soc=max(0,soc-q/eta)
            n+=1
        out[i]=n
    return out
if __name__=='__main__':
    bl_bill=None
    mw=lambda x:x/1000
    print('load MWh',mw(load.sum()),'peak',load.max(),{b:round(sum(L[b,e] for e in share).sum()) for b in B})
    for n,c in(('T1',t1),('T1+T2',t12),('flat50',flat)): 
        w=np.convolve(c,np.ones(72),'valid'); print(n,'MWh %.1f peak %.1f avg %.1f max72h kWh %.0f mean72h %.0f'%(mw(c.sum()),c.max(),c.mean(),w.max(),w.mean()))
        for b in B: print('  ',b,round(sum(L[b,e]*(rule[b][e][0] if n=='T1' else sum(rule[b][e])) for e in share).mean(),1))
    md=[load[month==m].max() for m in range(12)]; bl=rate*load.sum()+dem*sum(md); bl_lcc=bl*pe
    print('baseline bill',bl,'lcc',bl_lcc,'pwf',pe,po)
    res={}
    for name,cl,dur,gen in [('0 bill-only',t12,0,False),('A flat50 24h',flat,24,False),('B tiers 24h',t12,24,False),('C tiers 72h noGen',t12,72,False),('D tiers 72h gen',t12,72,True),('E T1 72h noGen',t1,72,False),('F flat50 72h gen',flat,72,True),('G flat50 72h noGen',flat,72,False)]:
        t=time.time(); s=solve(cl,dur,gen)
        if 'status' in s: print(name,s);continue
        sv=survive(s,cl); 
        print('%-20s PV%5.0f B%5.0f/%6.0f G%5.0f capex %8.0f NPV %9.0f bill %7.0f | P24 %.2f P72 %.2f P96 %.2f med %d n%d t%.0f'%(name,s['pv'],s['bkw'],s['bkwh'],s['gen'],s['capex'],bl_lcc-s['lcc'],s['bill'],(sv>=24).mean(),(sv>=72).mean(),(sv>=96).mean(),np.median(sv),s['n'],time.time()-t),flush=True)
        for k_ in (1.1,1.25):
            v=survive(s,cl*k_); print('      critical x%.2f: P24 %.2f P72 %.2f'%(k_,(v>=24).mean(),(v>=72).mean()))
        res[name]={a:(float(b) if np.isscalar(b) else None) for a,b in s.items()}
        if name.startswith('C') or name.startswith('D'):
            mo=[(sv[month==m]>=96).mean() for m in range(12)]; print('      P96 by month',np.round(mo,2))
