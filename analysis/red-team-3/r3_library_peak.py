"""Red team 3. Rerun of the unscripted '+16% winter, -2% summer against E-12' and the size of customer solar in the control total.
Usage: python3 -I r3_library_peak.py dir_with_r_*.csv  (E-12 values 550 and 560 MW are the draft's own readings by eye; Schedule R 2,187.6 GWh)"""
import sys,glob,numpy as np,pandas as pd
T=None
for g in glob.glob(sys.argv[1]+'/r_*.csv'):
  h=pd.read_csv(g,nrows=0).columns;c=[v for v in h if v.startswith('out.electricity.total.energy_consumption') and 'intensity' not in v][0]
  z=pd.read_csv(g,usecols=['timestamp',c]);s=pd.Series(z[c].values,index=pd.to_datetime(z.timestamp)-pd.Timedelta(minutes=15));T=s if T is None else T.add(s,fill_value=0)
H=T.resample('h').sum()/1e3;E=H.sum()/1e3;print('library GWh %.0f'%E)
D=H.resample('D').max();w=D.index.month.isin([11,12,1,2,3,4,5]);f=2187.619/E
def top(v,n):return np.sort(v)[-n:].mean()
for n in(1,10):print('top %d days: scaled winter %.0f (%+.0f%% vs 550), summer %.0f (%+.0f%% vs 560)'%(n,top(D[w],n)*f,(top(D[w],n)*f/550-1)*100,top(D[~w],n)*f,(top(D[~w],n)*f/560-1)*100))
print('reading error of 10 MW on 550 is %.1f%%'%(10/550*100))
print('unweighted library error 16%% halved = 8%%; G5 fit error at equal energy, homes, winter: -7.7%%')
mw=312.7-72.7;print('customer solar about %.0f GWh a year at an ASSUMED 1,200 kWh/kW on %.0f MW; share of 2025 city sales (10,251 GWh) %.1f%%'%(mw*1.2,mw,mw*1.2/10251*100))
