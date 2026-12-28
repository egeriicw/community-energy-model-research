"""S1 step 3: check the recalculated workbook. Usage: python3 -I verify_workbook.py recalculated.xlsx inputs.json
1. No formula errors, every formula has a value. 2. Independent recomputation of units and energy in numpy (default assumptions), without reading any calculated cell."""
import sys,json,numpy as np,openpyxl
F=openpyxl.load_workbook(sys.argv[1]);W=openpyxl.load_workbook(sys.argv[1],data_only=True);D=json.load(open(sys.argv[2]));nf=bad=0
for s in F:
  for row in s.iter_rows():
    for c in row:
      if isinstance(c.value,str) and c.value.startswith('='):
        nf+=1;v=W[s.title][c.coordinate].value
        if v is None or (isinstance(v,str) and v.startswith(('#','Err:'))):bad+=1;print('BAD',s.title,c.coordinate,c.value[:80],v)
print('formulas',nf,'errors or empty',bad)
T=['SFD','SFA','MF2-4','MF5-49','MF50+'];V=['pre-1940','1940-79','1980-99','2000 on'];H=['Gas','Resistance','Heat pump','Other/none'];A=D['acs'];e=lambda t,i:A[t][f'E{i:03d}']
al=np.array([e('b25024',2)+e('b25024',10)+e('b25024',11),e('b25024',3),e('b25024',4)+e('b25024',5),sum(e('b25024',i) for i in(6,7,8)),e('b25024',9)])
oc=np.array([sum(e('b25032',i) for i in ix) for ix in((3,14,11,12,22,23),(4,15),(5,6,16,17),(7,8,9,18,19,20),(10,21))]);occ=oc/al
dw=D['pep']['2025'];ty=al/al.sum()*dw
B=np.zeros((4,4))
for k,v in enumerate((3,3,2,1,1,0)):
  for g,js in enumerate(((0,5),(1,),(2,3),(4,))):B[g,v]+=sum(e('b25127',b+7*k+j) for b in(4,47) for j in js)
G=[0,0,1,2,3];gt=np.array([ty[0]+ty[1],ty[2],ty[3],ty[4]]);B=B/B.sum(1,keepdims=True)*gt[:,None]
f=np.array([e('b25040',2),e('b25040',4)*.59,e('b25040',4)*.41,0]);f[3]=e('b25040',1)-f.sum();f=f/f.sum()*dw
X=np.zeros((5,4,4))
for t,v,h,n in D['seed']:X[T.index(t),V.index(v),H.index(h)]=n
for _ in range(400):
  gs=np.array([X[[i for i in range(5) if G[i]==g]].sum((0,2)) for g in range(4)]);X*=np.array([B[G[t]]/gs[G[t]] for t in range(5)])[:,:,None]
  X*=f/X.sum((0,1));X*=(ty/X.sum((1,2)))[:,None,None]
m=[u for _,u in D['mma']];tot=sum(m);mt=np.array([0,0,m[0],m[1]+.3*m[2],.7*m[2]])/tot*D['class']['MMA|2025|customers_average'];w=np.array([1,1,.5,.1]);M=np.zeros_like(X)
for t in(2,3,4):
  for hs,sh in(((0,3),.75),((1,2),.25)):
    q=X[t][:,hs]*w[:,None];M[t][:,hs]=mt[t]*sh*q/q.sum()
hd=D['dd_bill']['2025'][1]/D['dd_cal']['2018'][1];cd=D['dd_bill']['2025'][4]/D['dd_cal']['2018'][4]
vr=np.array([D['vac'][k] for k in('e_heat','e_cool','e_wh','e_oth','g_heat','g_wh','g_oth')]).round(4);wx=np.array([hd,cd,1,1,hd,1,1]);R=[];K=[]
for s in D['seg']:
  ix=[(T.index(t),V.index(v),H.index(s['fuel'])) for t in s['types'] for v in s['vs']];n=sum(X[i] for i in ix);o=sum(X[i]*occ[i[0]] for i in ix);mm=sum(M[i] for i in ix)
  u=np.array(s['mean'][:7])*wx*(o+(n-o)*vr)/n;R.append((n,mm,*u));K.append(s['types'][0] in('MF5-49','MF50+'))
R=np.array(R);K=np.array(K);c=D['class'];ek=R[:,2:6].sum(1);gk=R[:,6:9].sum(1);sol=.74*D['solar']['2025']*1e6
kR=(c['R|2025|kwh']+sol)/((R[:,0]-R[:,1])*ek).sum();kM=c['MMA|2025|kwh']/(R[:,1]*ek).sum()
wr=84793166+677620+1703534;wa=999179+29674103+3929848;gc=D['gas']['2025']*D['heat']['2025']*10;ws=wa/(wa+wr);g5=gc*(ws+(1-ws)*.075);ga=R[:,0]*gk;k5=min(1.5,g5/ga[K].sum());k1=(gc-g5)/ga[~K].sum()
E=(R[:,0]-R[:,1])*kR*ek/1000;Q=ga*np.where(K,k5,k1)
print('independent factors: R %.4f MMA %.4f gas 1-4 %.4f; gas 5+ all over library %.4f, on flats %.2f, block %.3f million therms'%(kR,kM,k1,g5/ga[K].sum(),k5,(g5-k5*ga[K].sum())/1e6))
r=W['Results'];b_=[r.cell(i,8).value for i in range(1,120) if r.cell(i,1).value=='Block'][0];print('workbook block %.3f million therms'%(b_/1e6));a=[i for i in range(1,120) if r.cell(i,1).value=='S01'][0];w_=np.array([[r.cell(a+i,j).value for j in(5,6,7,8)] for i in range(len(R))],float)
d=np.abs(w_-np.c_[R[:,0],R[:,1],E,Q]);print('largest difference from workbook, 41 segments: dwellings %.3f, master-metered %.3f, MWh %.3f, therms %.3f'%tuple(d.max(0)))
k=W['Checks']
for i in range(5,60):
  if str(k.cell(i,6).value).startswith('GAP'):print('GAP:',k.cell(i,1).value,'|',k.cell(i,6).value)
from collections import Counter;print(Counter((k.cell(i,7).value,str(k.cell(i,6).value)[:5]) for i in range(5,56) if k.cell(i,7).value in('Test','Fitted','Identity')))
# overlap line for 2024, independently: 5+ share of Schedule R use at 2024 degree days x billed plus solar, less solar in proportion
h4=D['dd_bill']['2024'][1]/D['dd_cal']['2018'][1];c4=D['dd_bill']['2024'][4]/D['dd_cal']['2018'][4];e4=R[:,2:6]*np.array([h4/hd,c4/cd,1,1]);u4=(R[:,0]-R[:,1])*e4.sum(1);sh=u4[K].sum()/u4.sum()
cb=W['Combine'];v=[cb.cell(i,2).value for i in range(1,60) if str(cb.cell(i,1).value).startswith('Individually metered flats')][0]
print('overlap line 2024 GWh: independent %.3f workbook %.3f'%(sh*c['R|2024|kwh']/1e6,v))
