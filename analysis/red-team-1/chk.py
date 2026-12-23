import pandas as pd,glob,sys
d=sys.argv[1]
def load(p):
    out=None; hr=None
    for f in sorted(glob.glob(d+'/'+p)):
        h=pd.read_csv(f,nrows=0).columns
        c=[x for x in h if any(x.startswith('out.%s.total.energy_consumption'%k) for k in('electricity','natural_gas')) ]
        c+= [x for x in h if x.startswith('out.electricity.heating.energy') or x.startswith('out.natural_gas.heating.energy')]
        x=pd.read_csv(f,usecols=['timestamp']+c); t=pd.to_datetime(x.timestamp)-pd.Timedelta(minutes=15)
        x=x.drop(columns='timestamp'); x.columns=[q.split('..')[0].replace('.kwh','') for q in x.columns]
        m=x.groupby(t.dt.month).sum()/1e6
        print(f.split('/')[-1], m.sum().round(1).to_dict())
        out=m if out is None else out.add(m,fill_value=0)
        g=x.groupby(t.dt.floor('h')).sum(); hr=g if hr is None else hr.add(g,fill_value=0)
    return out,hr
r,rh=load('r_*.csv'); c,ch=load('c_*.csv')
e={}
import openpyxl
ws=openpyxl.load_workbook(d+'/s.xlsx',read_only=True,data_only=True)['Monthly-States']
for q in ws.iter_rows(values_only=True):
  if q[2]=='DC' and q[0]==2018: e[q[1]]=(q[5]/1e3,(q[9]+q[13])/1e3)
E=pd.DataFrame(e,index=['EIA_res','EIA_com']).T.sort_index()
k='out.electricity.total.energy_consumption'
T=E.assign(lib_res=r[k],lib_com=c[k]); T['res_ratio']=T.lib_res/T.EIA_res; T['com_ratio']=T.lib_com/T.EIA_com
print(T.round(2)); print(T.sum().round(0)); s=T.sum(); print(s.lib_res/s.EIA_res,s.lib_com/s.EIA_com)
for n,l,col in(('N3010DC2',r,'res'),('N3020DC2',c,'com')):
    g=pd.read_excel(d+'/'+n+'.xls',sheet_name=1,skiprows=2); g.columns=['d','v']; g['d']=pd.to_datetime(g.d); g=g[g.d.dt.year==2018]
    gv=g.set_index(g.d.dt.month).v*1.036*293.071/1000  # MMcf -> GWh
    q=[x for x in l.columns if 'natural_gas.total' in x][0]
    G=pd.DataFrame({'EIA_gas_GWh':gv,'lib':l[q]}); G['ratio']=G.lib/G.EIA_gas_GWh; print(n,'\n',G.round(2),'\n',G.sum().round(0), G.lib.sum()/G.EIA_gas_GWh.sum())
for n,h in(('res',rh),('com',ch),('both',rh.add(ch))):
    z=h[k]/1e3; print(n,'summer',z[z.index.month.isin([6,7,8,9])].max().round(0),z[z.index.month.isin([6,7,8,9])].idxmax(),'winter',z[z.index.month.isin([12,1,2])].max().round(0),z[z.index.month.isin([12,1,2])].idxmax())
