import pyarrow.parquet as pq,pandas as pd
f=pq.ParquetFile('data/com0.parquet');n=f.schema_arrow.names
w=[x for x in n if any(k in x.lower() for k in('weather','epw','station','as_simulated','simulation'))];print(w)
c=['bldg_id','weight','in.sqft..ft2','calc.weighted.sqft..ft2']+[x for x in n if x in('in.comstock_building_type','in.heating_fuel','applicability')]+[x for x in w if 'weather' in x or 'epw' in x]
d=pq.read_table('data/com0.parquet',columns=c).to_pandas();d.to_pickle('data/com.pkl');print(d.shape,d.bldg_id.nunique());print(d.iloc[0])
for x in c[4:]: print(d.groupby(x)['calc.weighted.sqft..ft2'].sum().sort_values(ascending=False).head(6))
