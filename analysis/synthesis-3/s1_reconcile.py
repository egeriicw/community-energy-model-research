"""Dwelling-count and use-per-home reconciliation. Public inputs only.
Usage: python3 -I s1_reconcile.py eia.xlsx DC_upgrade0.csv.gz
Pepco figures: FC1176 filing (attachId 209145), Exhibit PEPCO (K)-1, Tables 10.1a, 10.1b (PDF pp. 2084-2085)."""
import sys,pandas as pd
x=pd.read_excel(sys.argv[1],sheet_name='Monthly-States',header=[0,1,2]);x.columns=['|'.join(str(a) for a in c if 'Unnamed' not in str(a)) for c in x.columns]
s=[c for c in x if c.endswith('State')][0];d=x[x[s]=='DC'];n=lambda c:pd.to_numeric(d[c]);y=d['Year'].astype(int)
S=(n('RESIDENTIAL|Sales|Megawatthours')/1e3).groupby(y).sum();C=n('RESIDENTIAL|Customers|Count').groupby(y).mean()
R={2017:(267548,54758,2130071,301200),2018:(273633,54416,2187619,295032),2019:(281192,54029,2206376,284482),2020:(289503,53583,2262395,278947),2021:(297377,53193,2292238,265832),2022:(305510,52647,2263894,256006)}
r=pd.read_csv(sys.argv[2],low_memory=False);w=r.weight;e=[c for c in r if c.startswith('out.electricity.total.energy_consumption') and 'intensity' not in c][0];o=r['in.vacancy_status']=='Occupied'
L=w.sum();O=w[o].sum();E=(r[e]*w).sum()/1e6
print('library dwellings %.0f occupied %.0f vacant %.0f GWh %.0f'%(L,O,L-O,E))
print('year EIAcust SchedR EIA-R  MMAunits billed_units | EIA GWh  R+MMA GWh ratio | EIA kWh/customer  EIA kWh/billed unit')
for k,(a,m,ra,ma) in R.items():print(k,round(C[k]),a,round(C[k]-a),m,a+m,'|',round(S[k]),round((ra+ma)/1e3),round((ra+ma)/1e3/S[k],3),'|',round(S[k]*1e6/C[k]),round(S[k]*1e6/(a+m)))
a,m,_,_=R[2018];print('2018: library all - billed units %.0f (%.1f%%); occupied - billed %.0f (%.1f%%)'%(L-a-m,(L/(a+m)-1)*100,O-a-m,(O/(a+m)-1)*100))
print('identity occupied-MMA vs Sched R: %.1f%%; all dwellings-MMA vs Sched R: %.1f%%'%(((O-m)/a-1)*100,((L-m)/a-1)*100))
print('kWh per dwelling: library all %.0f, occupied %.0f; EIA 2018 per billed unit %.0f -> library/billed %.3f; totals %.3f'%(E*1e6/L,(r[e]*w)[o].sum()/O,S[2018]*1e6/(a+m),E*1e6/L/(S[2018]*1e6/(a+m)),E/S[2018]))
u25=C[2025]+51735;print('2025 billed units (EIA customers + forecast MMA units) %.0f; kWh/unit actual %.0f'%(u25,S[2025]*1e6/u25))
bt=r['in.geometry_building_type_recs'];print((w.groupby([bt,r['in.vacancy_status']]).sum()).round(0))
