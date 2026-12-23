"""ResStock DC baseline by release. Usage: python3 -I lib.py <rs_dir>"""
import sys,os,pandas as pd
D=sys.argv[1]
for f in ['r25_18.csv.gz','r25_12.csv.gz','r24_18.csv','r24_tmy.csv','r22_18.csv','r22_12.csv']:
  try:r=pd.read_csv(f'{D}/{f}',low_memory=False)
  except Exception as e:print(f,e);continue
  e=[c for c in r if c.startswith('out.electricity.total.energy_consumption') and 'intensity' not in c][0]
  w=r['weight'];v=r['in.vacancy_status'] if 'in.vacancy_status' in r else r['in.occupants'].map(lambda q:'Vacant' if str(q)=='0' else 'Occupied')
  O=v=='Occupied';b=r['in.geometry_building_type_recs'];E=r[e]*w
  print('\n##',f,'n',len(r),'weights',w.min().round(2),w.max().round(2),'dwell %.0f occ %.0f vac %.0f GWh %.0f kWh %.0f occ %.0f vac %.0f'%(w.sum(),w[O].sum(),w[~O].sum(),E.sum()/1e6,E.sum()/w.sum(),E[O].sum()/w[O].sum(),E[~O].sum()/max(w[~O].sum(),1)),'|',e)
  t=pd.DataFrame({'dw':w.groupby(b).sum(),'occ':w[O].groupby(b[O]).sum(),'kWh':E.groupby(b).sum()/w.groupby(b).sum(),'GWh':E.groupby(b).sum()/1e6});print(t.round(0).to_string())
  c=[q for q in r if q.startswith('out.electricity.') and 'energy_consumption' in q and 'intensity' not in q and 'savings' not in q]
  u=((r[c].multiply(w,axis=0)).sum()/1e6).round(1);print('GWh end uses',{k.split('.')[2]:x for k,x in u[u.abs()>1].sort_values(ascending=False).items()})
  if f=='r25_18.csv.gz':
    print([q for q in r if any(s in q for s in('tenure','shared','hvac_has','common','corridor','ev','units_repre','county','puma'))][:40])
    print(r[[q for q in r if q in('in.units_represented','in.sqft','in.geometry_building_number_units_mf')]].describe())
