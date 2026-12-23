import pandas as pd
b=pd.read_pickle('data/com.pkl')
for u in (55,60):
    x=pd.read_parquet(f'data/u{u}.parquet',columns=['bldg_id','applicability','in.heating_fuel','in.comstock_building_type','calc.weighted.sqft..ft2'])
    A='calc.weighted.sqft..ft2';a=x.applicability.astype(str).str.lower().eq('true');print(u,x[a].bldg_id.nunique(),round(x[a][A].sum()/x[A].sum(),3))
    print((x[a].groupby('in.heating_fuel')[A].sum()/x.groupby('in.heating_fuel')[A].sum()).round(2).to_dict()); print((x[a].groupby('in.comstock_building_type')[A].sum()/x.groupby('in.comstock_building_type')[A].sum()).round(2).to_dict())
