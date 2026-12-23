import pandas as pd,numpy as np
pd.set_option('display.width',200)
D='/tmp/claude-0/s/105343616819/scratchpad/check-M4/data/'
E='out.electricity.total.energy_consumption.kwh'
m={w:pd.read_parquet(D+w+'.meta.parquet') for w in('amy2018','tmy3')}
for w in m: m[w]=m[w].reset_index().set_index('bldg_id')
a,b=m['amy2018'],m['tmy3'];print(a.shape,b.shape,[c for c in a.columns if c in('weight','in.sqft')],a.weight.unique()[:3])
j=a.index.intersection(b.index);ic=[c for c in a.columns if c.startswith('in.')and c in b.columns];print('same ids',len(j),'differing',[c for c in ic if (a.loc[j,c].astype(str)!=b.loc[j,c].astype(str)).any()])
w=a.weight.iloc[0]
for k in m: print(k,'GWh',(m[k][E]*m[k].weight).sum()/1e6)
S={}
for k in m:
    T=0
    for t in ['multi-family_with_2_-_4_units','multi-family_with_5plus_units','single-family_attached','single-family_detached']:
        x=pd.read_csv(D+f'{k}.{t}.csv',usecols=lambda c:c=='timestamp' or c.startswith('out.electricity.total.energy_consumption'));c=[c for c in x if c.startswith('out.') and 'intensity' not in c][0]
        T=T+x[c].values
    print(k,x.timestamp.iloc[0],x.timestamp.iloc[-1],c)
    h=pd.Series(T.reshape(-1,4).sum(1)/1e3,index=pd.date_range('2018',periods=8760,freq='h'))
    q=pd.Series(T*4/1e3,index=pd.date_range('2018',periods=35040,freq='15min'))
    for n,mo in(('S',[6,7,8,9]),('W',[12,1,2])):
        s=h[h.index.month.isin(mo)];qq=q[q.index.month.isin(mo)];print(k,n,'hr pk',s.max(),s.idxmax(),'15min',qq.max(),'top5',[(str(i),round(v)) for i,v in s.nlargest(5).items()], 'mean top10 daily',s.resample('D').max().nlargest(10).mean())
    print(k,'annual',h.sum()/1e3)
    S[k]=h
i=pd.read_parquet(D+'ind15.parquet');i.columns=i.columns.astype(int);print(i.index[0],i.index[-1])
H=i.values.astype(float).T.reshape(len(i.columns),-1,4).sum(2);ids=i.columns;a=a.loc[ids];a=pd.DataFrame({c:a[c].to_numpy(dtype=object) for c in a},index=ids);a[E]=a[E].astype(float)
t=pd.date_range('2018',periods=8760,freq='h');su=np.isin(t.month,[6,7,8,9]);wi=np.isin(t.month,[12,1,2])
g=H.mean(0);print('group MW',g[su].max()*w*len(ids)/1e3,g[wi].max()*w*len(ids)/1e3,t[su][g[su].argmax()],t[wi][g[wi].argmax()])
print('coinc winter',g[wi].max()/H[:,wi].max(1).mean(),'summer',g[su].max()/H[:,su].max(1).mean())
rng=np.random.default_rng(7)
def boot(H,ns,R=500):
  f=H.mean(0);A,Sx,Wx=f.sum(),f[su].max(),f[wi].max()
  for n in ns:
    r=[]
    for _ in range(R):
        q=H[rng.integers(0,len(H),n)].mean(0);r.append((q.sum()/A-1,q[su].max()/Sx-1,q[wi].max()/Wx-1))
    r=np.array(r)*100;print(n,'lo',np.percentile(r,2.5,0).round(0),'hi',np.percentile(r,97.5,0).round(0),'med',np.median(r,0).round(1),'P(over)',(r>0).mean(0).round(2))

s=(a['in.geometry_building_type_recs']=='Single-Family Attached').values.astype(bool)
print('SFA',s.sum(),s.sum()*w,(a[E][s]).sum()*w/1e6,'types',a['in.geometry_building_type_recs'].value_counts(normalize=True).to_dict())
gg=H[s].mean(0);print('SFA peaks MW',gg[su].max()*s.sum()*w/1e3,gg[wi].max()*s.sum()*w/1e3)
o=(s&(a['in.vintage']=='<1940')&(a['in.vacancy_status']=='Occupied')).values.astype(bool);y=H[o];f=y.mean(0)
print('pre40 occ SFA',o.sum(),'own pk hr',y.max(1).mean(),'group',f.max(),t[f.argmax()],'ratio',y.max(1).mean()/f.max(),'own 15min',(i.values.T[o].max(1)*4).mean(),'heat',a['in.heating_fuel'][o].value_counts().to_dict())
print('annual CV gas-heated only',H[o].sum(1).std()/H[o].sum(1).mean())
k=list(ids).index(306963);r=a.iloc[k]
print('306963',H[k].sum(),'own hr pk',H[k].max(),'summer sys',H[k][su][g[su].argmax()],'15m',i[306963].max()*4,'own MW',H[k].max()*w/1e3,'summer own',H[k][su].max())
for c in a.columns:
    if any(z in c for z in('setpoint','sqft','floor_area','infiltration','vintage','puma','county','tenure','climate','duct','heating_fuel','hvac_heating','hvac_cooling','building_type')) and c.startswith('in.'): print(c,r[c])
for c in a.columns:
    if c.startswith('out.') and isinstance(r[c],(int,float,np.floating)) and r[c]>100 and 'consumption.kwh' in c or 'peak' in c or 'out.load' in c: print(c,r[c])
q=a['in.puma'].astype(str);n=q==str(r['in.puma']);print('puma homes',n.sum(),q.value_counts().to_dict())
print('of kind',(n&s&(a['in.vintage']=='<1940')&(a['in.heating_fuel']=='Natural Gas')).sum())

G='out.natural_gas.total.energy_consumption.kwh'
for k in m:
  for c in m[k].columns:
    if c.startswith('out.') and c.endswith('consumption.kwh') and any(z in c for z in ('electricity.heating.','electricity.cooling.','natural_gas.heating.','natural_gas.total')): print(k,c,round(float(m[k][c].astype(float).sum()*w/1e6),1))
g2=H[s];print('SFA done')
occ=(a['in.vacancy_status']=='Occupied').values.astype(bool)
print('heat fuel',a['in.heating_fuel'].value_counts(normalize=True).to_dict())
top=a[E].astype(float)
# SE formula check
print('CV annual',top.std()/top.mean())
