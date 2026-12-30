"""Rebuild the DC library aggregates from the published ResStock 2025.1 and ComStock 2025.3 files and compare with the two workbooks.
Usage: python3 -I library_rebuild.py res.csv.gz com.parquet S1.xlsx S2.xlsx"""
import sys,numpy as np,pandas as pd,openpyxl
rf,cf,x1,x2=sys.argv[1:]
r=pd.read_csv(rf,low_memory=False);r=r[r.weight.notna()] if 'weight' in r else r
print('ResStock models',len(r),'unique',r['bldg_id' if 'bldg_id' in r else r.columns[0]].nunique(),'weight',r.weight.unique()[:3],'dwellings',r.weight.sum())
E='out.electricity.total.energy_consumption..kwh';G='out.natural_gas.total.energy_consumption..kwh'
print('GWh',(r[E]*r.weight).sum()/1e6,'M therms',(r[G]*r.weight).sum()*3412.14/1e5/1e6,'occupied',(r['in.vacancy_status']=='Occupied').sum(),'pumas',r['in.puma'].value_counts().to_dict())
print('weather',r['in.weather_file_city'].unique())
t=r['in.geometry_building_type_acs'];v=r['in.vintage'];h=r['in.hvac_heating_type_and_fuel'].fillna('None');occ=r['in.vacancy_status']=='Occupied'
gas=h.str.startswith('Natural Gas');res=h.str.startswith('Electricity')&~h.str.contains('HP');hp=h.str.contains('HP')
mid=['1940s','1950s','1960s','1970s'];mf549=t.isin(['5 to 9 Unit','10 to 19 Unit','20 to 49 Unit'])
S={'S01':(t=='Single-Family Detached')&(v=='<1940')&gas,'S02':(t=='Single-Family Detached')&(v!='<1940')&gas,'S05':(t=='Single-Family Attached')&(v=='<1940')&gas,'S06':(t=='Single-Family Attached')&v.isin(mid)&gas,
'S20':mf549&v.isin(mid)&gas,'S23':mf549&v.isin(mid)&res,'S27':mf549&v.isin(mid)&hp,'S19':mf549&(v=='<1940')&gas,'S14':t.isin(['2 Unit','3 or 4 Unit'])&(v!='<1940')&gas,'S25':mf549&v.isin(['2000s','2010s'])&res}
w=openpyxl.load_workbook(x1,data_only=True)['PathB_Library'];rows={q[0]:q for q in w.iter_rows(values_only=True) if q[0]}
I=openpyxl.load_workbook(x1,data_only=True)['Use_per_Home'];U={q[0]:q for q in I.iter_rows(values_only=True) if q[0]}
print('segment | models all, occupied | kWh, therms per occupied home (mine) | workbook PathB_Library row | Use_per_Home row')
for k,m in S.items():
  o=m&occ;print(k,m.sum(),o.sum(),round(r[E][o].mean(),1),round(r[G][o].mean()*.0341214,2),'|',[z if not isinstance(z,float) else round(z,2) for z in rows.get(k,[])][:12],'|',[z if not isinstance(z,float) else round(z,1) for z in U.get(k,[])][:14])
c=pd.read_parquet(cf);A='calc.weighted.sqft..ft2';wt=c.weight
print('ComStock rows',len(c),'models',c.bldg_id.nunique(),'area M',c[A].sum()/1e6,'TWh',(c['out.electricity.total.energy_consumption..kwh']*wt).sum()/1e9)
wf=[k for k in c if 'weather_file' in k];print(wf);f=c['in.as_simulated_weather_file_2018']
print('files',f.nunique(),'share DC own file',c[A][f.str.contains('Washington.National')].sum()/c[A].sum())
print('check weight x sqft = weighted sqft',(wt*c['in.sqft..ft2']).sum()/c[A].sum())
B=c['in.comstock_building_type'];mp={'Office':['SmallOffice','MediumOffice','LargeOffice'],'Retail':['RetailStandalone','RetailStripmall','Grocery'],'Hotel':['SmallHotel','LargeHotel'],'K-12 school':['PrimarySchool','SecondarySchool'],'Warehouse':['Warehouse'],'Hospital and health':['Hospital','Outpatient'],'Food service':['FullServiceRestaurant','QuickServiceRestaurant']}
print(B.value_counts().to_dict())
bn={'Under 10,000':(0,1e4),'10,000-25,000':(1e4,2.5e4),'25,000-50,000':(2.5e4,5e4),'50,000 and over':(5e4,1e12)};s=c['in.sqft..ft2'];tot=c['out.electricity.total.energy_consumption..kwh']*wt;gt=c['out.natural_gas.total.energy_consumption..kwh']*wt*.03412
ST=openpyxl.load_workbook(x2,data_only=True)['PathB_Stock'];W={}
hdr=None
for q in ST.iter_rows(min_row=5,max_row=70,values_only=True):
  if q[25] is None or not isinstance(q[24],float) and not isinstance(q[24],int):continue
  z=W.setdefault((q[0],q[1]),[0,0,0,0]);z[0]+=q[23]*q[24];z[1]+=q[23]*q[25];z[2]=q[21]
print('use, band | models, area M, kWh/sq ft, therms/sq ft (mine) | workbook kWh, therms, area M')
for u,l in mp.items():
  for b,(lo,hi) in bn.items():
    m=B.isin(l)&(s>=lo)&(s<hi);z=W.get((u,b))
    print(u,b,c.bldg_id[m].nunique(),round(c[A][m].sum()/1e6,3),round(tot[m].sum()/c[A][m].sum(),3),round(gt[m].sum()/c[A][m].sum(),4),'|',z and [round(z[0],3),round(z[1],4),round(z[2]/1e6,3)])
# what retail is made of
for l in mp['Retail']:
  for b,(lo,hi) in bn.items():
    m=(B==l)&(s>=lo)&(s<hi)
    if m.any():print('retail',l,b,c.bldg_id[m].nunique(),round(c[A][m].sum()/1e6,2),round(tot[m].sum()/c[A][m].sum(),1))
