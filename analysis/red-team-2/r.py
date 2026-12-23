import pandas as pd,tarfile,io,gzip,numpy as np
raw=open('data/r/DC_upgrade0.csv.gz','rb').read();b=gzip.decompress(raw)
try: t=tarfile.open(fileobj=io.BytesIO(b));b=t.extractfile(t.next()).read()
except Exception as e: pass
r=pd.read_csv(io.BytesIO(b),low_memory=False);w=r.weight
print(len(r),w.sum(), r.groupby('in.vacancy_status').weight.sum())
bt=r['in.geometry_building_type_recs'];print(bt.value_counts())
v=r['in.vintage'];pre=v.isin(['<1940','1940s']);print('pre50 SFA',(pre&(bt=='Single-Family Attached')).sum())
f=r['in.heating_fuel'].eq('Electricity');print('elec heat',f.mean(), f[r['in.vacancy_status']=='Occupied'].mean())
e=[c for c in r if c.startswith('out.electricity.total.energy_consumption') and 'intensity' not in c][0];print(e)
o=r['in.vacancy_status']=='Occupied';T=(r[e]*w).sum()/1e6
print('TWh',T/1e3,'vacant GWh',(r[e]*w)[~o].sum()/1e6,'per occ',(r[e]*w)[o].sum()/w[o].sum(),'per vac',(r[e]*w)[~o].sum()/w[~o].sum(),'per all',(r[e]*w).sum()/w.sum())
occ=w[o].sum();print('identity: occ-51409',occ-51409,(occ-51409)/274613-1,'needed mm',occ-274613)
