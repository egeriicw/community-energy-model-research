"""EIA-861M and EIA-861 residential customers and sales, DC. Usage: python3 -I eia.py <eia_dir>"""
import sys,zipfile,io,pandas as pd
D=sys.argv[1]
x=pd.read_excel(D+'/861m.xlsx',sheet_name='Monthly-States',header=[0,1,2]);x.columns=['|'.join(str(a) for a in c if 'Unnamed' not in str(a)) for c in x.columns]
s=[c for c in x if c.endswith('State')][0];d=x[x[s]=='DC'];y=d['Year'].astype(int)
st=[c for c in d if 'Status' in c][0]
n=lambda c:pd.to_numeric(d[c],errors='coerce')
o=pd.DataFrame({'months':y.groupby(y).size(),'cust':n('RESIDENTIAL|Customers|Count').groupby(y).mean(),'GWh':n('RESIDENTIAL|Sales|Megawatthours').groupby(y).sum()/1e3,'status':d[st].groupby(y).agg(lambda v:'/'.join(sorted(set(map(str,v)))))})
o['kWh']=o.GWh*1e6/o.cust;print(o.loc[2015:].round(0).to_string())
for yr in (2018,2023,2024,2025):
  for p in 'af':
    try:z=zipfile.ZipFile(f'{D}/{p}861{yr}.zip');break
    except Exception:pass
  nm=[a for a in z.namelist() if a.startswith('Sales_Ult_Cust_%d.'%yr)][0]
  q=pd.read_excel(io.BytesIO(z.read(nm)),header=[0,1,2]);q.columns=['|'.join(str(a) for a in c if 'Unnamed' not in str(a)) for c in q.columns]
  sc=[c for c in q if c.endswith('State')][0];q=q[q[sc]=='DC'];k=[c for c in q if 'RESIDENTIAL' in c];
  q['part']=q[[c for c in q if c.endswith('Part')][0]];nmc=[c for c in q if 'Utility Name' in c][0]
  for c in k:q[c]=pd.to_numeric(q[c],errors='coerce')
  g=q.groupby('part')[k].sum();print(yr,nm);print(g.round(0).to_string());print(q[q[nmc].str.contains('Potomac|Pepco',na=False)][[nmc,'part']+k].to_string())
