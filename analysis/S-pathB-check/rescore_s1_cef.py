"""Tests (a) with the workbook's master-meter assumption, (c), (e), (f), and the citywide error: separate code. Segment dwelling counts come from the workbook (checked at v1.1); use per home from the ResStock file.
Usage: python3 -I rescore_s1_cef.py res.csv.gz S1.xlsx REPO recs2020.csv"""
import sys,json,warnings,numpy as np,pandas as pd,openpyxl
warnings.filterwarnings('ignore');rf,x1,REPO,rc=sys.argv[1:5];K=3412.14/1e5
I=json.load(open(REPO+'/analysis/S-S1/inputs.json'));P=json.load(open(REPO+'/analysis/S-S1/pathB_inputs.json'));W=openpyxl.load_workbook(x1,data_only=True);S=W['PathB_Score'];C=I['class']
r=pd.read_csv(rf,low_memory=False).dropna(subset=['weight']).copy();TY={'Single-Family Detached':'SFD','Single-Family Attached':'SFA','2 Unit':'MF2-4','3 or 4 Unit':'MF2-4','50 or more Unit':'MF50+'}
VT={'<1940':'pre-1940','1980s':'1980-99','1990s':'1980-99','2000s':'2000 on','2010s':'2000 on'};h=r['in.hvac_heating_type_and_fuel'].fillna('None')
d=pd.DataFrame({'t':r['in.geometry_building_type_acs'].map(lambda x:TY.get(x,'MF5-49')),'v':r['in.vintage'].map(lambda x:VT.get(x,'1940-79')),'f':np.where(h.str.startswith('Natural'),'Gas',np.where(h.str.contains('HP'),'Heat pump',np.where(h.str.startswith('Electricity'),'Resistance','Other/none')))})
v=lambda n:pd.to_numeric(r[f'out.{n}.energy_consumption..kwh']).fillna(0) if f'out.{n}.energy_consumption..kwh' in r else 0
d['E']=v('electricity.total');d['H']=sum(v('electricity.'+k) for k in('heating','heating_fans_pumps','heating_hp_bkup','heating_hp_bkup_fa'));d['C']=v('electricity.cooling')+v('electricity.cooling_fans_pumps');d['G']=v('natural_gas.total')*K;d['GH']=v('natural_gas.heating')*K;d['sq']=r['in.sqft..ft2'].astype(float);d['occ']=r['in.vacancy_status']=='Occupied'
T=W['PathB_Stock'];r0=[q for q in range(1,40) if T.cell(q,1).value=='S01'][0];d['now']=0.;hd=[T.cell(r0-1,j).value for j in range(1,20)];seg=[]
for i,s in enumerate(I['seg']):
  m=d.t.isin(s['types'])&d.v.isin(s['vs'])&(d.f==s['fuel']);n=T.cell(r0+i,10).value;d.loc[m,'now']=n/m.sum();d.loc[m,'s']=i;mm=T.cell(r0+i,9).value;d.loc[m,'mm']=mm
print(hd);print('homes',d.now.sum(),'mm column mean',d.mm.mean())
w=P['fact']['weight'];cal=I['dd_cal']['2018'];bl=I['dd_bill'];big=d.t.isin(['MF5-49','MF50+']);eh=d.f.isin(['Resistance','Heat pump']);gas=d.f=='Gas'
E=lambda a,b:d.H*a+d.C*b+d.E-d.H-d.C;m=lambda x,q:float((x*q).sum()/q.sum());ml=lambda y:(bl[y][1]/cal[1],bl[y][4]/cal[4])
Gk=lambda a:d.GH*a+d.G-d.GH;gT=lambda y:I['gas'][y]*I['heat'][y]*10;on={'2018':1,'2022':1,'2024':.98,'2025':.74};hom={**I['pep'],**P['pep']}
for y in on:
  q=pd.Series(1.,d.index) if y=='2018' else d.now;kE=(I['eia'][y][0]+P['solar'][y]*on[y])*1e6/(m(E(*ml(y)),q)*hom[y]);kG=gT(y)/(m(Gk(ml(y)[0]),q)*hom[y]);print(y,'electricity factor %.3f gas %.3f citywide error %+.3f %+.3f'%(kE,kG,1/kE-1,1/kG-1));on[y]=(kE,kG)
n18,a18=C['R|2018|customers_average'],I['ae']['2018'];so=P['solar']['2018']*1e6/n18;U=E(*ml('2018'));iw=1-d.mm
for l,q,me in(('no electric heat',iw*~eh,(C['R|2018|kwh']-a18[1])/(n18-a18[0])+so),('electric',iw*eh,a18[1]/a18[0]+so)):print('(a)',l,'raw %+.3f scaled %+.3f'%(m(U,q)/me-1,m(U,q)*on['2018'][0]/me-1))
s=float((iw*eh).sum()/iw.sum());x=(s*n18-a18[0])/(n18-a18[0]);mx=m(U,iw*~eh)*(1-x)+m(U,iw*eh)*x;me=(C['R|2018|kwh']-a18[1])/(n18-a18[0])+so;print('(a) other customers, with the %.0f%% of them the library heats with electricity: raw %+.3f scaled %+.3f'%(100*x,mx/me-1,mx*on['2018'][0]/me-1))
q=d.now*big;b=I['bench'];me=(b[1]*3.41214+b[2]*100)/b[3];e,g,sf=m(E(*ml('2024')),q),m(Gk(ml('2024')[0]),q),m(d.sq,q)/.75
for l,ke,kg in(('raw',1,1),('scaled',*on['2024'])):print('(c)',l,'%+.3f'%(((e*ke+600)*3.41214+g*kg*100)/sf/me-1),'| electricity alone per sq ft %+.3f, gas alone %+.3f'%((e*ke+600)/sf/(b[1]/b[3])-1,g*kg/sf/(b[2]/b[3])-1))
nr=np.mean([I['dd_cal'][str(z)][1] for z in range(1991,2021)])/cal[1];g=Gk(nr);sm=d[gas&~big].now.sum()
for z in W['Inputs'].iter_rows(values_only=True):
  if z[0]=='Residential, heating or cooling':N,wg=z[1]/12,z[2]
a,bb=m(g,d.now*(gas&~big)),m(g,d.now*(gas&big));u=(a*sm+bb*(N-sm))/N
print('(e) accounts %d gas-heated 1-4 unit homes %d; per home %.0f, per flat %.0f; measured %.0f; raw %+.3f scaled %+.3f'%(N,sm,a,bb,wg/N,u/(wg/N)-1,u*on['2024'][1]/(wg/N)-1))
# what factor a consultant gets if master-metered apartment gas is taken out of the control (Washington Gas classes, 87.2 and 34.6 million therms)
G24=gT('2024');res=G24*87.2/121.8;l1=float((Gk(ml('2024')[0])*d.now*~big).sum());print('   EIA 2024 %.1f M therms; without group-metered %.1f; library 1-4 unit gas %.1f; library all %.1f; factor for 1-4 units if 7.5%% of the rest is in flats %.2f; (e) then %+.3f'%(G24/1e6,res/1e6,l1/1e6,float((Gk(ml('2024')[0])*d.now).sum())/1e6,res*.925/l1,u*res*.925/l1/(wg/N)-1))
dd=np.array(P['mdd']['2018']);days=np.array([31,31,28,31,30,31,30,31,31,30,31,30,31]);sc=hom['2018']/len(d)/1e6;mo=np.array(P['months']);tot=mo.sum(0);ot=mo[:,0]-mo[:,1]-mo[:,2]
H,Cc,B=d.H.sum()*sc,d.C.sum()*sc,(d.E-d.H-d.C).sum()*sc;L=np.r_[ot[11]/ot.sum()*B+dd[0,0]/cal[1]*H,mo[:,1]/tot[1]*H+mo[:,2]/tot[2]*Cc+ot/ot.sum()*B];bill=np.array(P['bill']['2018'])+np.array(P['msol']['2018']);q=.47*L[1:]+.53*L[:-1]
print('(f) raw %.3f scaled %.3f shape only %.3f'%(np.abs(q/bill-1).mean(),np.abs(q*on['2018'][0]/bill-1).mean(),np.abs(q/q.sum()*bill.sum()/bill-1).mean()))
# RECS rivals built again: South Atlantic and DC sample, (b) and scaled DC
R=pd.read_csv(rc,usecols=['state_postal','DIVISION','TYPEHUQ','FUELHEAT','NWEIGHT','KWH']);z=R[(R.state_postal=='DC')];big5=z[z.TYPEHUQ==5];print('RECS DC: mean kWh all %.0f, 5+ units %.0f, n %d; relative standard error of the 5+ mean about %.1f%%'%(np.average(z.KWH,weights=z.NWEIGHT),np.average(big5.KWH,weights=big5.NWEIGHT),len(big5),100*big5.KWH.std()/big5.KWH.mean()/len(big5)**.5))
print('RECS DC with occupied homes 2018: citywide GWh %.0f against %.0f'%(np.average(z.KWH,weights=z.NWEIGHT)*hom['2018']*.9/1e6,I['eia']['2018'][0]+P['solar']['2018']))
