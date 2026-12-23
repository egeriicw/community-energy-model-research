import pandas as pd,gzip
x=pd.read_excel('data/eia.xlsx',sheet_name='Monthly-States',header=[0,1,2]);
x.columns=['|'.join(str(a) for a in c if 'Unnamed' not in str(a)) for c in x.columns]
print(list(x.columns)[:30]); s=[c for c in x if c.endswith('State')][0]
d=x[x[s]=='DC'].copy(); y=[c for c in d if c.endswith('Year')][0]
num=[c for c in d if ('Sales' in c or 'Customers' in c or 'Megawatt' in c or 'Count' in c)]
print(d.groupby(y)[num].agg('mean').round(0).T.to_string())
d.to_pickle('data/dc.pkl')
