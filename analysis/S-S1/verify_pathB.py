"""S1 step 4: recompute Path B outside the workbook. Usage: python3 -I verify_pathB.py recalculated.xlsx inputs.json pathB_inputs.json from_S2.json
Reads only the prepared inputs and default assumptions; no calculated cell is used until the comparison. Allowed difference 0.1% on values, 0.1 point on errors."""
import sys,json,numpy as np,openpyxl
W=openpyxl.load_workbook(sys.argv[1],data_only=True);D,P,X2=(json.load(open(p)) for p in sys.argv[2:5]);X2=X2['A']
T=['SFD','SFA','MF2-4','MF5-49','MF50+'];V=['pre-1940','1940-79','1980-99','2000 on'];H=['Gas','Resistance','Heat pump','Other/none'];A=D['acs'];e=lambda t,i:A[t][f'E{i:03d}']
# --- Census counts by type, age and fuel for 2025 (raking to convergence)
al=np.array([e('b25024',2)+e('b25024',10)+e('b25024',11),e('b25024',3),e('b25024',4)+e('b25024',5),sum(e('b25024',i) for i in(6,7,8)),e('b25024',9)])
occ=np.array([sum(e('b25032',i) for i in ix) for ix in((3,14,11,12,22,23),(4,15),(5,6,16,17),(7,8,9,18,19,20),(10,21))])/al
dw=D['pep']['2025'];ty=al/al.sum()*dw;M4=np.zeros((4,4));G=[0,0,1,2,3]
for k,v in enumerate((3,3,2,1,1,0)):
  for g,js in enumerate(((0,5),(1,),(2,3),(4,))):M4[g,v]+=sum(e('b25127',b+7*k+j) for b in(4,47) for j in js)
M4=M4/M4.sum(1,keepdims=True)*np.array([ty[0]+ty[1],ty[2],ty[3],ty[4]])[:,None]
f=np.array([e('b25040',2),e('b25040',4)*.59,e('b25040',4)*.41,0]);f[3]=e('b25040',1)-f.sum();f=f/f.sum()*dw;X=np.zeros((5,4,4))
for t,v,h,n in D['seed']:X[T.index(t),V.index(v),H.index(h)]=n
for _ in range(400):
  gs=np.array([X[[i for i in range(5) if G[i]==g]].sum((0,2)) for g in range(4)]);X*=np.array([M4[G[t]]/gs[G[t]] for t in range(5)])[:,:,None];X*=f/X.sum((0,1));X*=(ty/X.sum((1,2)))[:,None,None]
m=[u for _,u in D['mma']];mt=np.array([0,0,m[0],m[1]+.3*m[2],.7*m[2]])/sum(m)*D['class']['MMA|2025|customers_average'];w=np.array([1,1,.5,.1]);Q=np.zeros_like(X)
for t in(2,3,4):
  for hs,sh in(((0,3),.75),((1,2),.25)):q=X[t][:,hs]*w[:,None];Q[t][:,hs]=mt[t]*sh*q/q.sum()
# --- per-dwelling use, both stocks
vr=np.array([D['vac'][k] for k in('e_heat','e_cool','e_wh','e_oth','g_heat','g_wh','g_oth')]).round(4);wt=P['fact']['weight'];rows=[]
RC={k:{(c[0],c[1]):c for c in P['recs'][k]['cells']} for k in('SA','DC')};RG={k:{c[0]:c[2] for c in P['recs'][k]['gas']} for k in('SA','DC')};t4=lambda t:'MF5+' if t in('MF5-49','MF50+') else t
for s,b in zip(D['seg'],P['seg']):
  ix=[(T.index(t),V.index(v),H.index(s['fuel'])) for t in s['types'] for v in s['vs']];n=sum(X[i] for i in ix);o=sum(X[i]*occ[i[0]] for i in ix);u=np.array(s['mean'][:7]);z=[]
  for d_,o_ in((n,o),(b['n_all']*wt,b['n_occ']*wt)):q=u*(o_+(d_-o_)*vr)/d_;z.append((d_,o_,q[0],q[1],q[2]+q[3],q[4],q[5]+q[6]))
  eh=int(s['fuel'] in('Resistance','Heat pump'));av=lambda k,j:np.mean([RC[k][(t4(t),eh)][j] for t in s['types']]);ga=lambda k:np.mean([RG[k][t4(t)] if s['fuel']=='Gas' else RC[k][(t4(t),eh)][6] for t in s['types']])
  rows.append((*z[0],*z[1],eh,int(s['types'][0] in('MF5-49','MF50+')),int(s['fuel']=='Gas'),sum(Q[i] for i in ix)/n,av('SA',3),ga('SA'),av('SA',4),av('SA',5),s['mean'][8]))
Z=np.array(rows);now,lib=Z[:,:7],Z[:,7:14];eh,big,gas=(Z[:,j].astype(bool) for j in(14,15,16));mm=Z[:,17];rE,rG,rH,rC=Z[:,18:22].T;sq=Z[:,22]
# --- factors
cal=D['dd_cal']['2018'];ddb=D['dd_bill'];mul=lambda y:(ddb[y][1]/cal[1],ddb[y][4]/cal[4]);hom={**D['pep'],**P['pep']};on={'2018':1,'2022':1,'2024':.98,'2025':.74};solar={y:P['solar'][y]*on[y] for y in on}
gasT={y:D['gas'][y]*D['heat'][y]*10 for y in on};bs=lambda y:lib if y=='2018' else now
Ek=lambda b,h,c:b[:,2]*h+b[:,3]*c+b[:,4];Gk=lambda b,h:b[:,5]*h+b[:,6];F={}
for y in on:
  b=bs(y);h,c=mul(y);d=b[:,0];ue=(d*Ek(b,h,c)).sum()/d.sum();ug=(d*Gk(b,h)).sum()/d.sum();cE=(D['eia'][y][0]+solar[y])*1e6
  re=(b[:,1]*rE).sum()/d.sum();rg=(b[:,1]*rG).sum()/d.sum();F[y]=dict(kE=cE/(ue*hom[y]),kG=gasT[y]/(ug*hom[y]),rkE=cE/(re*hom[y]),rkG=gasT[y]/(rg*hom[y]),aE=D['eia'][y][0]*1e6/D['eia'][y][1],aG=gasT[y]/P['gascust'][y])
assert not [r for r in W['Assumptions'].iter_rows(values_only=True) if str(r[0]).startswith('Path B: scale gas') and r[1]!=0]
# --- tests: [uncalibrated, calibrated, RECS, RECS scaled, citywide]
out={};wm=lambda v,w_:(v*w_).sum()/w_.sum()
def put(k,meas,u,r,a,y,fuel='E'):out[k]=[x/meas-1 for x in(u,u*F[y]['k'+fuel],r,r*F[y]['rk'+fuel],a)]
s18=solar['2018']*1e6;ae=D['ae']['2018'];c=D['class'];b=lib;h,cc=mul('2018');U=Ek(b,h,cc);indiv=b[:,0]*(1-mm);nR=D['eia']['2018'][1]
rk,rn=c['R|2018|kwh'],c['R|2018|customers_average'];so=s18/rn
es=(indiv*eh).sum()/indiv.sum();q_=ae[0]/rn;ex=max(0,es-q_)/(1-q_);mx=lambda v:(1-ex)*wm(v,indiv*~eh)+ex*wm(v,indiv*eh);print('share of ordinary-rate customers heating with electricity %.3f'%ex) # like mix
put('an',(rk-ae[1])/(rn-ae[0])+so,mx(U),mx(rE),F['2018']['aE'],'2018');put('ae',ae[1]/ae[0]+so,wm(U,indiv*eh),wm(rE,indiv*eh),F['2018']['aE'],'2018')
put('b',c['MMA|2018|kwh']/c['MMA|2018|customers_average'],wm(U,b[:,0]*big),wm(rE,b[:,0]*big),F['2018']['aE'],'2018')
y='2024';b=now;h,cc=mul(y);bn=D['bench'];ue,ug,re,rg=(wm(v,b[:,0]*big) for v in(Ek(b,h,cc),Gk(b,h),rE,rG));sf=wm(sq,b[:,0]*big)/.75;meas=(bn[1]*3.41214+bn[2]*100)/bn[3];K=lambda a,g:((a+600)*3.41214+g*100)/sf/meas-1;k=F[y]
out['c']=[K(ue,ug),K(ue*k['kE'],ug*k['kG']),K(re,rg),K(re*k['rkE'],rg*k['rkG']),(k['aE']*3.41214+gasT[y]/D['eia'][y][1]*100)/X2['sfM']/meas-1]
ks=np.array([r[0] for r in P['pct']]),np.array([r[1] for r in P['pct']]);med=dict((r[0],r[1]) for r in P['pct'])[50];rmed=dict((r[0],r[1]) for r in P['recs']['SA']['pct'])[50]
smp,dis=(np.array([r[j] for r in P['dist']],float) for j in(2,4));wd=dis.sum()/rn;cu=np.cumsum(smp/smp.sum()*(1-wd)+dis/dis.sum()*wd) # discount customers are a full count, the others a sample
def median_use(cu):
  i=int(np.searchsorted(cu,.5));top=[r[1] for r in P['dist']];return 12*(top[i-1]+100*(.5-cu[i-1])/(cu[i]-cu[i-1]))
nrm=np.mean([D['dd_cal'][str(q)][1] for q in range(1991,2021)])/cal[1];g4=(now[:,0]*~big*gas).sum()
S=W['PathB_Score'];lab={};sect=''
for r in range(1,S.max_row+1):
  v=str(S.cell(r,1).value)
  if v[:1]=='(' and S.cell(r,2).value==1:lab[v[:3]+('e' if 'All-electric' in v else '')]=r
for r in W['Inputs'].iter_rows(values_only=True):
  if r[0]=='Residential, heating or cooling':N,wgh=r[1]/12,r[2] # Washington Gas compliance filing: bills a year and normal-weather therms
mix=lambda a,z:(a*g4+z*(N-g4))/N;gm=lambda v,q:wm(v,now[:,0]*q*gas);u=Gk(now,nrm);put('e',wgh/N,mix(gm(u,~big),gm(u,big)),mix(gm(rG,~big),gm(rG,big)),F['2024']['aG'],'2024','G')
k=F['2022'];g4=P['b400'];wn=now[:,0]*(1-mm);wo=now[:,1]*(1-mm);f4=lambda t,w_,x:np.interp(x,g4['grid'],(np.array(g4[t])*w_[:,None]).sum(0)/wn.sum());m4=sum(a[1]/a[0] for a in P['blk'])
out['d']=[v/m4-1 for v in(f4('adj',wn,1),f4('adj',wn,k['kE']),f4('SA',wo,1),f4('SA',wo,k['rkE']),min(4800,k['aE']))]
# months, 2018: library month on the calendar, December 2017 by degree days, billed 47% this month and 53% last
mo=np.array(P['months']);mo=np.c_[mo[:,1],mo[:,2],mo[:,0]-mo[:,1]-mo[:,2]] # heating, cooling, other
tot=mo.sum(0);b=lib;scl=hom['2018']/b[:,0].sum()/1e6;Rh,Rc,Rb=((b[:,0]*b[:,j]).sum()*scl for j in(2,3,4));dd=np.array(P['mdd']['2018']);days=np.array([31,31,28,31,30,31,30,31,31,30,31,30,31])
lm=np.r_[mo[11,2]/tot[2]*Rb+dd[0,0]/cal[1]*Rh+dd[0,1]/cal[4]*Rc,mo[:,0]/tot[0]*Rh+mo[:,1]/tot[1]*Rc+mo[:,2]/tot[2]*Rb]
rs=lambda v:(b[:,1]*v).sum()*scl;rm=rs(rE-rH-rC)*days/365+rs(rH)*dd[:,0]/dd[1:,0].sum()+rs(rC)*dd[:,1]/dd[1:,1].sum()
bill=np.array(P['bill']['2018'])+np.array(P['msol']['2018']);lag=lambda v:.47*v[1:]+.53*v[:-1];mae=lambda v:np.abs(v/bill-1).mean();k=F['2018']
out['f']=[mae(lag(lm)),mae(lag(lm)*k['kE']),mae(lag(rm)),mae(lag(rm)*k['rkE']),mae(D['eia']['2018'][0]*lag(days)/365)]
worst=0
print('factors 2025: electricity %.4f, gas %.4f; 2018 %.4f, 2024 %.4f and %.4f'%(F['2025']['kE'],F['2025']['kG'],F['2018']['kE'],F['2024']['kE'],F['2024']['kG']))
for k,l in(('an','(a)'),('ae','(a)e'),('b','(b)'),('c','(c)'),('d','(d)'),('e','(e)'),('f','(f)')):
  wb=[S.cell(lab[l],j).value for j in range(10,15)];dif=max(abs(a-b_) for a,b_ in zip(out[k],wb));worst=max(worst,dif);print(l.ljust(5),' '.join('%+.4f'%x for x in out[k]),'| largest difference %.5f'%dif)
sc=np.array([(np.abs(out['an'])+np.abs(out['ae']))/2]+[np.abs(out[k]) for k in'bcdef']).mean(0);T5=np.array([(np.abs(out['an'])+np.abs(out['ae']))/2]+[np.abs(out[k]) for k in'bcdef']);import itertools;wn_={}
for k_ in range(3,7):
  for t in itertools.combinations(range(6),k_):b_=int(np.argmin(T5[list(t)].mean(0)));wn_[b_]=wn_.get(b_,0)+1
print('best method over every set of 3 to 6 tests:',{['unscaled','scaled','RECS','RECS scaled','citywide'][a]:n for a,n in sorted(wn_.items())})
print('average, six tests',' '.join('%.4f'%x for x in sc))
B=W['PathB_Stock'];r0=[r for r in range(1,40) if B.cell(r,1).value=='S01'][0];h,cc=mul('2025');mine=np.c_[now[:,0],Ek(now,h,cc)*F['2025']['kE'],Gk(now,h)];wb=np.array([[B.cell(r0+i,j).value for j in(10,31,33)] for i in range(len(Z))],float)
df=np.abs(mine-wb).max(0);print('41 segments, largest difference: dwellings %.3f, kWh per home %.3f, therms per home %.4f'%tuple(df));fb=[r for r in B.iter_rows(min_row=5,max_row=12,values_only=True) if str(r[0]).startswith('FACTOR')][0]
Bn=W['PathB_Bands'];row={}
for r in Bn.iter_rows(values_only=True):row.setdefault(str(r[0]),r)
up=lambda x:max(1.15,np.ceil(x**1.5/.05-1e-6)*.05);eE=[1/F[y]['kE'] for y in('2018','2022','2024')];bk=[('City total, NOT scaled',up(max(max(a,1/a) for a in eE)))]
nok=sum(abs(b_-row[l][6])>1e-6 for l,b_ in bk);print('city band',bk[0][1],row[bk[0][0]][6])
ok=nok==0 and worst<.001 and df[0]<1 and df[1]<5 and df[2]<1 and abs(fb[4]-F['2025']['kE'])<.001 and abs(fb[5]-F['2025']['kG'])<.001;print('PATH B AGREES' if ok else 'PATH B DIFFERS');sys.exit(0 if ok else 1)
