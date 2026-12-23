import duckdb,time,glob
c=duckdb.connect(); fs=sorted(glob.glob('ts/*.parquet'))
cols=c.sql(f"describe select * from '{fs[0]}'").fetchall(); print(len(cols),"cols"); names=[x[0] for x in cols]
print(c.sql(f"select count(*) from '{fs[0]}'").limit(1).fetchall())
el=[n for n in names if 'electricity' in n and n.endswith('energy_consumption')]; print(len(el),el[:4])
eu=[n for n in names if 'energy_consumption' in n and 'intensity' not in n]
print([n for n in names if 'total' in n][:12], names[:5])
t=time.time(); c.sql("create table a as select timestamp,"+",".join(f'sum("{n}") "{n}"' for n in eu)+" from read_parquet('ts/*.parquet',union_by_name=true) group by 1 order by 1"); print("agg all end uses 100 homes s",round(time.time()-t,2))
tot=[n for n in eu if 'electricity.total' in n][0]
t=time.time(); print(c.sql(f"select max(s) from (select timestamp,sum(\"{tot}\") s from read_parquet('ts/*.parquet',union_by_name=true) group by 1)").limit(1).fetchall(),"one col s",round(time.time()-t,2))
key=[n for n in eu if n.startswith('out.electricity') or n.startswith('out.natural_gas')]
t=time.time(); c.sql("copy (select bldg_id,date_trunc('hour',timestamp - interval 15 minute) h,"+",".join(f'sum("{n}")::float "{n}"' for n in key)+" from read_parquet('ts/*.parquet',union_by_name=true) group by 1,2 order by 1,2) to 'hourly.parquet' (format parquet, compression zstd)"); print(len(key),"cols hourly slim s",round(time.time()-t,2))
import os; print("MB",os.path.getsize('hourly.parquet')/1e6)
key4=[tot]
c.sql(f"copy (select bldg_id,timestamp,\"{tot}\"::float t from read_parquet('ts/*.parquet',union_by_name=true) order by 1,2) to 'tot15.parquet' (format parquet, compression zstd)"); print("15min total MB",os.path.getsize('tot15.parquet')/1e6)
