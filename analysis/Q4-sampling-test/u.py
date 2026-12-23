import sys,numpy as np,pandas as pd
D=sys.argv[1]; m=pd.read_parquet(D+'/meta.parquet').reset_index(); A=np.load(D+'/ts.npz')['a']; N=len(A); rng=np.random.default_rng(2)
prof=A.mean(0);P=prof.max();E=prof.sum()
ty=m['in.geometry_building_type_recs'].astype(str); v=m['in.vintage'].astype(str); el=(m['in.heating_fuel'].astype(str)=='Electricity').astype(int)
fa=m['in.geometry_floor_area'].astype(str); a4=fa.map(lambda x:0 if x in('0-499','500-749','750-999') else 1 if x=='1000-1499' else 2 if x in('1500-1999','2000-2499') else 3)
k=ty+'|'+el.astype(str)+'|'+a4.astype(str)
def pools(k): 
    d={g:np.array(i) for g,i in k.groupby(k).indices.items()}; return [d[x] for x in k]
pk=pools(k)
for lab,mask in (('pre50 row',(ty=='Single-Family Attached')&v.isin(['<1940','1940s'])),('post80 MF',ty.str.contains('5+',regex=False)&v.isin(['1980s','1990s','2000s','2010s']))):
    ix=np.where(mask)[0]; a=[];p=[]
    for _ in range(1000):
        t=rng.choice(ix,75);T=A[t].mean(0);s=A[[rng.choice(pk[i]) for i in t]].mean(0);a.append(s.sum()/T.sum()-1);p.append(s.max()/T.max()-1)
    print(lab,'key type/fuel/area (no vintage): med ann %.3f pk %.3f p90|ann| %.2f p90|pk| %.2f'%(np.median(a),np.median(p),np.quantile(np.abs(a),.9),np.quantile(np.abs(p),.9)))
# 1,000-home neighbourhood when library offers u unique samples
for u in(10,40,100,200):
    r=[]
    for _ in range(1000):
        s=rng.choice(N,u,replace=False);q=np.bincount(rng.choice(s,1000),minlength=N)@A/1000;r.append(q.max()/P-1)
    print('1000 homes from',u,'unique: 95% within',round(100*np.quantile(np.abs(r),.95)))
c=pd.read_parquet(D+'/com.parquet',columns=['bldg_id','weight','in.sqft..ft2','calc.weighted.sqft..ft2','in.nhgis_tract_gisjoin','in.comstock_building_type','in.heating_fuel','out.electricity.total.energy_consumption_intensity..kwh_per_ft2']).reset_index(drop=True)
print(len(c),'unique',c.bldg_id.nunique(),'per tract',c.groupby('in.nhgis_tract_gisjoin').bldg_id.nunique().describe().to_dict())
y=c.iloc[:,-1].astype(float).values;w=c['calc.weighted.sqft..ft2'].astype(float).values
for kk in(c['in.comstock_building_type'].astype(str),c['in.comstock_building_type'].astype(str)+c['in.heating_fuel'].astype(str)):
    g=pd.factorize(kk)[0];mu=np.bincount(g,w*y)/np.bincount(g,w);yb=(w*y).sum()/w.sum();print(g.max()+1,'R2',round(1-(w*(y-mu[g])**2).sum()/(w*(y-yb)**2).sum(),2),'uniq<6:',(c.groupby(kk.values).bldg_id.nunique()<6).sum())
