import pandas as pd,glob,sys
d=sys.argv[1]; k='out.electricity.total.energy_consumption..kwh'; o=0
for f in glob.glob(d+'/r_*.csv'):
  if 1:
    x=pd.read_csv(f,usecols=['timestamp',k]); t=pd.to_datetime(x.timestamp)-pd.Timedelta(minutes=15); o=x[k].groupby(t.dt.floor('h')).sum()+o
o=o[o.index.year==2018]
for n,m in(('summer Jun-Oct',[6,7,8,9,10]),('winter Nov-May',[11,12,1,2,3,4,5])):
  z=o[o.index.month.isin(m)]; print(n,'total GWh',round(z.sum()/1e6)); g=z.groupby(z.index.hour)
  print(' max MW by hour-ending 1..24 (EST)',[round(v/1e3) for v in g.max()]); print(' sum GWh',[round(v/1e6) for v in g.sum()])
