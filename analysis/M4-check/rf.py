import pandas as pd,numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OrdinalEncoder
from sklearn.model_selection import KFold
D='/tmp/claude-0/s/105343616819/scratchpad/check-M4/data/'
a=pd.read_parquet(D+'amy2018.meta.parquet').reset_index().set_index('bldg_id')
i=pd.read_parquet(D+'ind15.parquet');i.columns=i.columns.astype(int);H=i.values.astype(float).T.reshape(1265,-1,4).sum(2);a=a.loc[i.columns]
t=pd.date_range('2018',periods=8760,freq='h');g=H.mean(0);su=np.isin(t.month,[6,7,8,9]);wi=np.isin(t.month,[12,1,2])
S=np.argsort(g*su)[-10:];W=np.argsort(g*wi)[-10:]
print('winter hrs',sorted(map(str,t[W])));print('SFA at system summer hr MW',H[(a['in.geometry_building_type_recs']=='Single-Family Attached').to_numpy(dtype=bool)][:,S[-1]].sum()*.2523016)
Y={'annual':H.sum(1),'summer':H[:,S].mean(1),'winter':H[:,W].mean(1),'gas':a['out.natural_gas.total.energy_consumption.kwh'].to_numpy(dtype=float)}
grp={'heat sys+fuel':['heating_fuel','hvac_heating_type_and_fuel','hvac_heating_efficiency'],'cool':['hvac_cooling_type','hvac_cooling_efficiency'],'area':['sqft'],'type':['geometry_building_type_recs'],'vintage':['vintage'],'water heat':['water_heater_fuel','water_heater_efficiency'],'infil':['infiltration'],'insul/win':['insulation_wall','insulation_ceiling','insulation_roof','windows','window_areas','geometry_foundation_type'],'setpts':['heating_setpoint','heating_setpoint_offset_magnitude','cooling_setpoint','cooling_setpoint_offset_magnitude'],'occ':['occupants','usage_level','plug_load_diversity','vacancy_status'],'ducts':['duct_leakage_and_insulation'],'appl':['clothes_dryer','cooking_range'],'light':['lighting']}
def enc(s,y,tr):
    v=s.astype(str);n=pd.to_numeric(v.str.extract(r'^(\d+\.?\d*)')[0],errors='coerce')
    if n.notna().mean()>.95:return n.fillna(0).values
    v=v.values;q=pd.Series(y[tr]).groupby(v[tr]).agg(['mean','count']);m=y[tr].mean();e=(q['mean']*q['count']+5*m)/(q['count']+5);return pd.Series(v).map(e).fillna(m).values
rng=np.random.default_rng(3)
gas=(a['in.heating_fuel']=='Natural Gas').to_numpy(dtype=bool)
def go(nm,y,mask):
    A=a[mask];y=y[mask];imp={k:[] for k in grp};r2=[]
    for r in range(2):
        for tr,te in KFold(5,shuffle=True,random_state=10+r).split(y):
            X=pd.DataFrame({c:enc(A['in.'+c],y,tr) for k in grp for c in grp[k]})
            m=RandomForestRegressor(300,min_samples_leaf=2,max_features=.4,n_jobs=-1,random_state=1).fit(X.iloc[tr],y[tr]);v=y[te].var();b=1-((m.predict(X.iloc[te])-y[te])**2).mean()/v;r2.append(b)
            for k,c in grp.items():
                d=[]
                for _ in range(3):
                    Z=X.iloc[te].copy();Z[c]=Z[c].values[rng.permutation(len(te))];d.append(b-1+((m.predict(Z)-y[te])**2).mean()/v)
                imp[k].append(np.mean(d))
    print(nm,mask.sum(),'R2',round(np.mean(r2),2),sorted([(round(np.mean(v),3),k) for k,v in imp.items()],reverse=True)[:9],flush=True)
al=np.ones(len(a),bool)
for n,y in Y.items(): go(n,y,al)
go('gas use, gas-heated only',Y['gas'],gas)
el=(a['in.heating_fuel']=='Electricity').to_numpy(dtype=bool)
go('winter, elec-heated only',Y['winter'],el);go('annual, elec-heated only',Y['annual'],el)
