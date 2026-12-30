"""Rescore workbook S1 Path B with separate code, straight from the ResStock file where the test year is 2018, and try like-for-like versions of the tests.
Usage: python3 -I rescore_s1.py res.csv.gz S1.xlsx REPO recs2020.csv"""
import warnings;warnings.filterwarnings("ignore")
import sys,csv,json,math,numpy as np,pandas as pd,openpyxl
from statistics import NormalDist
rf,x1,REPO,rc=sys.argv[1:5];K=3412.14/1e5
I=json.load(open(REPO+'/analysis/S-S1/inputs.json'));P=json.load(open(REPO+'/analysis/S-S1/pathB_inputs.json'));C=I['class']
W=openpyxl.load_workbook(x1,data_only=True);S=W['PathB_Score']
wb={r:[S.cell(r,j).value for j in range(10,16)] for r in(62,63,66,67,69,72,75,78,87,88,89,90,91,92,93,94)}
r=pd.read_csv(rf,low_memory=False).dropna(subset=['weight']);u=r['in.geometry_building_type_acs'];h=r['in.hvac_heating_type_and_fuel'].fillna('None')
v=lambda n:pd.to_numeric(r.get(f'out.{n}.energy_consumption..kwh',pd.Series(0.,r.index))).fillna(0)
r['E']=v('electricity.total');r['H']=sum(v('electricity.'+k) for k in('heating','heating_fans_pumps','heating_hp_bkup','heating_hp_bkup_fa'));r['Cc']=v('electricity.cooling')+v('electricity.cooling_fans_pumps');r['B']=r.E-r.H-r.Cc
r['G']=v('natural_gas.total')*K;r['GH']=v('natural_gas.heating')*K;r['sq']=r['in.sqft..ft2'].astype(float)
r['big']=u.str.contains('5 to|10 to|20 to|50 or');r['eh']=h.str.startswith('Electricity');r['gh']=h.str.startswith('Natural');w=float(r.weight.iloc[0])
dd=P['mdd'];cal=I['dd_cal']['2018'];bl=I['dd_bill']
def use(y):
  a,b=bl[y][1]/cal[1],bl[y][4]/cal[4];return r.H*a+r.Cc*b+r.B
# chance that a library home is behind a master meter: Pepco count over library flats by size class, for weighting (a)
mm=C['MMA|2018|customers_average'];pm=np.where(r.big,mm/(w*r.big.sum()),0);iw=1-pm
U=use('2018');hom=P['pep']['2018'];sol=P['solar']['2018']*1e6;kE=(I['eia']['2018'][0]*1e6+sol)/(U.mean()*hom)
print('2018: library kWh a home %.0f, homes %d, factor %.4f (workbook %.4f)'%(U.mean(),hom,kE,S['C19'].value));m=lambda x,q:float((x*q).sum()/q.sum())
ae=I['ae']['2018'];R=C['R|2018|kwh'];n=C['R|2018|customers_average'];so=sol/n;mn=(R-ae[1])/(n-ae[0])+so;ma=ae[1]/ae[0]+so
an,aa=m(U,iw*~r.eh),m(U,iw*r.eh)
f=lambda x,y:'raw %+.3f scaled %+.3f'%(x/y-1,x*kE/y-1)
print('(a) no electric heat',f(an,mn),'| workbook',wb[62][:2]);print('(a) all-electric    ',f(aa,ma),'| workbook',wb[63][:2])
share=float((iw*r.eh).sum()/iw.sum());ex=max(0,share*n-ae[0])/(n-ae[0]);bm=an*(1-ex)+aa*ex
print('   library electric-heat share of metered homes %.2f; all-electric rate share %.2f; so %.0f%% of the other customers heat with electricity; like for like'%(share,ae[0]/n,100*ex),f(bm,mn))
mb=C['MMA|2018|kwh']/C['MMA|2018|customers_average'];bg=m(U,1.*r.big);print('(b) 2018',f(bg,mb),'| workbook',wb[66][:2],'| no electric heat',round(m(U,1.*(r.big&~r.eh))),'electric',round(m(U,1.*(r.big&r.eh))))
for s in(.02,.25,.40):
  q=m(U,1.*(r.big&~r.eh))*(1-s)+m(U,1.*(r.big&r.eh))*s;print('   electric-heat share %.2f, plus 600 kWh common areas: raw %+.3f scaled %+.3f'%(s,(q+600)/mb-1,(q*kE+600)/mb-1))
print('(b) as scored plus 600 common areas: raw %+.3f scaled %+.3f'%((bg+600)/mb-1,(bg*kE+600)/mb-1))
wt=(n-ae[0])*mn*(an*kE/mn-1)+ae[0]*ma*(aa*kE/ma-1)+C['MMA|2018|kwh']*(bg*kE/mb-1);print('   the three scaled errors, weighted by sales, add to %.1f%% of sales: they cannot all be wrong the same way'%(100*wt/(R+C['MMA|2018|kwh'])))
# (c) from the segment sheet: 2024 mix
st=W['PathB_Stock'];print('(c) workbook',wb[69][:2],'measured per flat kWh, therms',S['C70'].value,S['C71'].value)
b=I['bench'];meas=(b[1]*3.41214+b[2]*100)/b[3];e24,g24=S['D70'].value-600,S['D71'].value;e24c,g24c=S['E70'].value-600,S['E71'].value;sf=((S['D70'].value*3.41214+g24*100)/S['D69'].value)
for ca,ng in((600,.75),(300,.70),(1500,.85),(600,sf*.75/1014),(1500,sf*.75/1014)):
  z=[((a+ca)*3.41214+g*100)/(sf*.75/ng)/meas-1 for a,g in((e24,g24),(e24c,g24c))];print('   common %d net-to-gross %.2f raw %+.3f scaled %+.3f'%(ca,ng,*z))
print('   gross sq ft a flat implied',sf,'against 1,014 in the benchmarked data')
x=bl['2024'][1]/cal[1];gg=float((r.GH*x+r.G-r.GH)[r.big&r.gh].mean());g0=float((r.GH*x+r.G-r.GH)[r.big&~r.gh].mean());el0=float(use('2024')[r.big&r.gh].mean());el1=float(use('2024')[r.big&~r.gh].mean());sg=float(r[r.big].gh.mean())
print('   library 5+ flats, 2024 weather: gas-heated %.0f therms, others %.0f; share gas-heated %.2f'%(gg,g0,sg))
for s in(.78,):
  e=el0*s+el1*(1-s)+600;g=gg*s+g0*(1-s);print('   if 78%% gas-heated: kWh %.0f therms %.0f total %+.3f; electricity %+.3f gas %+.3f'%(e,g,(e*3.41214+g*100)/sf/meas-1,e/S['C70'].value-1,g/S['C71'].value-1))
# (d) 2017-18 table and the whole-class block table (B06), 2021 and 2022
q=np.percentile(r.E,50);print('(d) workbook',wb[72][:2],'library median %.0f'%q,'measured %.0f'%S['C72'].value)
N=NormalDist().cdf;Z={(int(a['year']),int(a['month']),a['determinant']):float(a['value']) for a in csv.DictReader(open(REPO+'/data/pepco-public/B/billing_determinants_blocks_rad_2021_2022.csv')) if a['rate_schedule']=='R'}
lim=lambda mu,s,k:math.exp(mu+s*s/2)*N((math.log(k)-mu-s*s)/s)+k*(1-N((math.log(k)-mu)/s))
days=[31,31,28,31,30,31,30,31,31,30,31,30,31];D22=np.array(dd['2022'])
def months(k): # billed month = 47% this month, 53% last
  cm=[(r.H*D22[i,0]/cal[1]+r.Cc*D22[i,1]/cal[4]+r.B*days[i]/365)*k for i in range(13)];return [.47*cm[i]+.53*cm[i-1] for i in range(1,13)]
def wmed(x,q):
  i=np.argsort(x.values);c=np.cumsum(q[i])/q.sum();return float(x.values[i][np.searchsorted(c,.5)])
k22=S['D19'].value;fr=[];
for lab,k in(('raw',1),('scaled',k22)):
  L=months(k);o=[]
  for i in range(12):
    c=Z[2022,i+1,'Customers'];t=(Z[2022,i+1,'1st 400 kWh']+Z[2022,i+1,'Excess kWh'])/c;f1=Z[2022,i+1,'1st 400 kWh']/c;lo,hi=.05,3
    for _ in range(60):
      s=(lo+hi)/2
      if lim(math.log(t)-s*s/2,s,400)>f1:lo=s
      else:hi=s
    med=math.exp(math.log(t)-s*s/2);l=L[i];o.append((t,f1,med,m(l,iw),m(l.clip(upper=400),iw),wmed(l,iw)))
  o=np.array(o).sum(0);sl=P['solar']['2022']*1e6/C['R|2022|customers_average'];print('(d) redone on B06, 2022,',lab,': kWh a customer %.0f (plus solar %.0f) library %.0f | first-400 block measured %.0f library %.0f (%+.3f) | median by lognormal fit %.0f library %.0f (%+.3f; with solar share added %+.3f)'%(o[0],sl,o[3],o[1],o[4],o[4]/o[1]-1,o[2],o[5],o[5]/o[2]-1,o[5]/(o[2]*(1+sl/o[0]))-1))
s8=I['class']['R|2018|kwh']/n;print('   2017-18 sample mean a month 757; class average 2018 %.0f'%(s8/12))
# (e)
print('(e) workbook',wb[75][:2],'gas-heated 1-4 unit homes, library 2018 %.0f therms; EIA factor 2024 %.3f'%(r.G[r.gh&~r.big].mean(),S['E21'].value))
gm=I['gas']['2024']*I['heat']['2024']*10;print('   if the group-metered share (28%%) is taken out of EIA gas and flats left out of the library: see Path A factor 1-4 units %.2f'%W['Results']['B21'].value)
Tn=['a','b','c','d','e','f'];A=np.array([wb[k] for k in(87,88,89,90,91,92)],float) if wb[92][5] is not None else np.array([[z if z is not None else np.nan for z in wb[k]] for k in(87,88,89,90,91,92)],float)
print('averages, six tests, [raw, scaled, RECS SA, RECS SA scaled, citywide, RECS DC]',np.nanmean(A,0).round(4),'electricity four',np.nanmean(A[[0,1,3,5]],0).round(4),'five without c',np.nanmean(A[[0,1,3,4,5]],0).round(4),'tests without f for RECS DC',np.nanmean(A[:5],0).round(4),'a,b,d',np.nanmean(A[[0,1,3]],0).round(4))
z=pd.read_csv(rc,usecols=['state_postal','TYPEHUQ','NWEIGHT']);print('RECS DC sample',(z.state_postal=='DC').sum(),z[z.state_postal=='DC'].TYPEHUQ.value_counts().to_dict())
import itertools
nm=['raw','scaled','RECS','RECS scaled','city'];win={}
for kk in range(3,7):
  for t in itertools.combinations(range(6),kk):
    a=np.nanmean(A[list(t)][:,:5],0);win[nm[int(np.argmin(a))]]=win.get(nm[int(np.argmin(a))],0)+1
print('best method over every subset of 3 to 6 tests:',win)
