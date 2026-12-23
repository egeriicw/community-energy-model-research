import sys,numpy as np,pandas as pd
D=sys.argv[1]; c=pd.read_parquet(D+'/com.parquet',columns=['bldg_id','in.nhgis_tract_gisjoin','in.as_simulated_nhgis_tract_gisjoin'])
for t in c.columns[1:]: print(t,c.groupby(t).bldg_id.nunique().median(),c[t].nunique())
d=c.drop_duplicates('bldg_id'); print('dedup',d.groupby('in.nhgis_tract_gisjoin').size().median(),d['in.nhgis_tract_gisjoin'].nunique())
m=pd.read_parquet(D+'/meta.parquet').reset_index(); A=np.load(D+'/ts.npz')['a']; N=len(A); E=A.mean(0).sum();P=A.mean(0).max()
ty=m['in.geometry_building_type_recs'].astype(str); v=m['in.vintage'].astype(str); el=(m['in.heating_fuel'].astype(str)=='Electricity').astype(int).astype(str)
fa=m['in.geometry_floor_area'].astype(str); a4=fa.map(lambda x:0 if x in('0-499','500-749','750-999') else 1 if x=='1000-1499' else 2 if x in('1500-1999','2000-2499') else 3).astype(str)
q4=pd.cut(m['in.sqft'].astype(float),[0,750,1000,1500,1e9],labels=False).astype(str)
v3=v.map(lambda x:'a' if x in('<1940','1940s') else('b' if x in('1950s','1960s','1970s') else 'c'))
keys={'type×fuel×area':ty+el+a4,'type×fuel×area(alt bands)':ty+el+q4,'type×vint3':ty+v3,'type×fuel×area×vint3':ty+el+a4+v3}
T={'pre50 row':(ty=='Single-Family Attached')&(v3=='a'),'post80 MF':ty.str.contains('5+',regex=False)&(v3=='c')}
for l,mask in T.items():
  ix=np.where(mask)[0]; print(l,len(ix),'elec share',(el[ix]=='1').mean(),'vs type share',(el[ty==ty[ix[0]]]=='1').mean())
  for kn,k in keys.items():
    rng=np.random.default_rng(5); d=k.groupby(k).indices; a=[];p=[];u=[];up=[]
    for _ in range(2000):
        t=rng.choice(ix,75);X=A[t].mean(0);s=A[[rng.choice(d[k[i]]) for i in t]].mean(0);a.append(s.sum()/X.sum()-1);p.append(s.max()/X.max()-1);up.append(P/X.max()-1)
    print('  ',kn,'med ann %.3f pk %.3f | median abs pk %.2f  unmatched med pk %.2f median abs %.2f'%(np.median(a),np.median(p),np.median(np.abs(p)),np.median(up),np.median(np.abs(up))))
