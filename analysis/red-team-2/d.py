import pandas as pd
d=pd.read_pickle('data/com.pkl');d['fuel']=d['in.heating_fuel'].astype(str);d['t']=d['in.comstock_building_type'].astype(str)
d['s']=pd.cut(d['in.sqft..ft2'],[0,24999.99,99999.99,1e12],labels=['<25','25-100','100+']).astype(str);A='calc.weighted.sqft..ft2'
d['dc']=d['in.as_simulated_weather_file_2018'].astype(str).str.contains('724050');tot=d[A].sum()
for keys in (['t','fuel','s'],['t','s'],['t','fuel'],['t']):
    g=d.groupby(keys);x=pd.DataFrame({'n':g.bldg_id.nunique(),'ndc':d[d.dc].groupby(keys).bldg_id.nunique(),'a':g[A].sum()}).fillna(0)
    print(keys,'cells',len(x),'>=7 all',(x.n>=7).sum(),'>=7 DC wx',(x.ndc>=7).sum(),'area share pass DC wx %.2f'%(x.a[x.ndc>=7].sum()/tot))
g=d.groupby('t');print(pd.DataFrame({'n':g.bldg_id.nunique(),'ndc':d[d.dc].groupby('t').bldg_id.nunique(),'share':(g[A].sum()/tot).round(3),'dcshare':(d[d.dc].groupby('t')[A].sum()/g[A].sum()).round(2)}))
lo=d[d.t=='LargeOffice'];print('large office unique',lo.bldg_id.nunique(),'eff n by area',lo.groupby('bldg_id')[A].sum().pipe(lambda v:v.sum()**2/(v**2).sum()));q=lo[lo.dc].groupby('bldg_id')[A].sum();print('DC wx',len(q),q.sum()**2/(q**2).sum())
