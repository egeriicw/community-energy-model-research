"""Red team 3. Published ComStock 2025.3 upgrades 15 ('HP Boiler, Electric Backup') and 55 ('LED Lighting + Variable Speed HP RTU or HP Boilers') as a source for boiler-replacement COP, DC models.
Usage: python3 -I r5_boilers.py com0.parquet com15.parquet com55.parquet"""
import sys,pandas as pd
A='calc.weighted.sqft..ft2';eh='out.electricity.heating.energy_consumption..kwh';gh='out.natural_gas.heating.energy_consumption..kwh';dh='out.district_heating.heating.energy_consumption..kwh';li='out.electricity.interior_lighting.energy_consumption..kwh'
c=['bldg_id','weight','in.sqft..ft2',A,eh,gh,dh,li,'in.heating_fuel','in.hvac_system_type','in.hvac_heat_type']
a=pd.read_parquet(sys.argv[1],columns=c);T=a[A].sum();w=a.groupby('bldg_id').weight.sum();ar=a.groupby('bldg_id')[A].sum();u=a.drop_duplicates('bldg_id').set_index('bldg_id')
print('area by heat type',(a.groupby('in.hvac_heat_type')[A].sum()/T).round(2).to_dict())
for nm,f in(('15',sys.argv[2]),('55',sys.argv[3])):
  b=pd.read_parquet(f,columns=['bldg_id','applicability',eh,gh,dh,li]);b=b[b.applicability.astype(str).str.lower().eq('true')].drop_duplicates('bldg_id').set_index('bldg_id')
  j=u.join(b,rsuffix='_u',how='inner');W=w[j.index];print('upgrade',nm,'models',len(j),'area share %.2f'%(ar[j.index].sum()/T))
  j['boil']=j['in.hvac_system_type'].astype(str).str.contains('oiler')|j['in.hvac_heat_type'].astype(str).str.contains('oiler')
  for lab,m in(('gas boiler systems',(j[gh]>0)&j.boil),('other gas',(j[gh]>0)&~j.boil)):
    q=j[m];v=W[q.index]
    if len(q):
      dg=((q[gh]-q[gh+'_u'])*v).sum();de=((q[eh+'_u']-q[eh])*v).sum();print('  %s: %d models, gas heating cut %.0f%%, gas kWh avoided per added electric heating kWh %.2f, implied annual COP at 80%% boiler efficiency %.2f; lighting change %.0f%%'%(lab,len(q),dg/(q[gh]*v).sum()*100,dg/de,.8*dg/de,((q[li+'_u']*v).sum()/(q[li]*v).sum()-1)*100))
