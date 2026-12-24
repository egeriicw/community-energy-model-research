"""Atlas table d: every public ward series on one key, plus zip codes. Run after a_feeders.py. python3 -I d_places.py
Ward households: DC GIS layer 'ACS 5-Year Housing Characteristics of DC Wards' (2020-24 ACS, 2022 wards)."""
import pandas as pd, json, re
ROOT='/home/user/community-energy-model-research/data/pepco-public/'; OUT=ROOT+'atlas/'
R=lambda p,**k:pd.read_csv(ROOT+p,**k); rows=[]
def add(w,per,m,v,u,src,g,basis,terms='',note=''):
    if v==v: rows.append(('ward',str(w),per,m,round(float(v),4),u,src,g,basis,terms,note))
num=lambda s:pd.to_numeric(s,errors='coerce')
for f in json.load(open('/home/user/community-energy-model-research/data/pepco-public/atlas/ward_housing_acs_2020_2024.json'))['features']:
    a=f['attributes']; w=re.search(r'\d',a['NAMELSAD']).group()
    for k,m in (('DP04_0001E','housing_units'),('DP04_0002E','households'),('DP04_0046E','owner_households'),('DP04_0065E','households_heating_with_electricity'),('DP04_0013E','homes_in_buildings_of_20_plus')): add(w,'2020-2024',m,a[k],'count','ACS via DC GIS','A','where people live')
    add(w,'2020-2024','single_family_homes',a['DP04_0007E']+a['DP04_0008E'],'count','ACS via DC GIS','A','where people live')
c=R('B2/customers_by_substation_and_ward_2019_2025.csv')
for (y,w),g in c.groupby(['year','ward']):
    for k in('residential','commercial'): add(w,str(y),f'customers_{k}_on_substations_in_ward',g[f'{k}_customers'].sum(),'count','ACR/B2-13','A','site of the substation, not the customer')
p=R('B/substation_peak_load_by_ward_2017_2032.csv'); print(p.columns.tolist())
f=pd.read_csv(OUT+'feeder_table.csv',dtype=str,keep_default_na=False); f=f[f.status.str.startswith('active')|f.status.str.startswith('probably')]
sh=[f'map_share_ward_{i}' for i in range(1,9)]
for c_ in sh+['map_forecast_2027_peak_mw','dlc_devices_2026q3']: f[c_]=num(f[c_])
f['maj']=f.map_forecast_2027_peak_mw
m=f[f[sh].notna().any(axis=1)].copy(); m[sh]=m[sh].fillna(0); print('mapped',len(m),'share sum',m[sh].sum(axis=1).describe()[['min','max']].tolist())
def W(row): # ward weights
    if row[sh].notna().any(): s=row[sh].fillna(0).astype(float); return {i+1:s.iloc[i]/s.sum() for i in range(8)} if s.sum() else {}
    return {int(row.main_ward):1.0} if row.main_ward else {}
WT={r.feeder:W(r) for _,r in f.iterrows()}; N5={r.feeder_5digit:r.feeder for r in f.itertuples()}
S={i:{} for i in range(1,9)}
def spread(name,key,val):
    for w,x in WT.get(key,{}).items(): S[w][name]=S[w].get(name,0)+x*val
for r in f.itertuples():
    if r.maj==r.maj: spread('mw',r.feeder,r.maj); spread(r.network_or_radial+'_mw',r.feeder,r.maj)
    spread('n',r.feeder,1)
    if r.network_or_radial: spread('n_'+r.network_or_radial,r.feeder,1)
    if r.dlc_devices_2026q3==r.dlc_devices_2026q3: spread('dlc',r.feeder,r.dlc_devices_2026q3)
o=R('D/outage_events_by_feeder_2019_2026.csv',dtype={'feeder':str}); o['y']=pd.to_datetime(o.date,errors='coerce').dt.year; o['k']=o.feeder.str.zfill(5).map(N5)
O={i:{} for i in range(1,9)}; tot=o.groupby('y').customer_minutes.sum(); pl={}
for (y,k),v in o.dropna(subset=['k']).groupby(['y','k']).customer_minutes.sum().items():
    for w,x in WT.get(k,{}).items(): O[w][y]=O[w].get(y,0)+x*v
    if WT.get(k): pl[y]=pl.get(y,0)+v
print('outage minutes placed',{int(y):round(pl[y]/tot[y],3) for y in pl})
for w in range(1,9):
    s=S[w]; T='yes (map lines and loads)'
    add(w,'2026','feeder_equivalents_in_ward',s['n'],'count','C1;A;D','B','share of feeder length in the ward',T)
    add(w,'2027 forecast','feeder_peaks_added_up',s['mw'],'MW','C1','C','share of feeder length; feeders do not peak together; 670 mapped feeders',T,'an upper-side sum, not a ward peak')
    add(w,'2027 forecast','share_of_load_on_network_feeders',s.get('network_mw',0)/s['mw'],'share','C1','C','share of feeder length',T)
    add(w,'2026Q3','load_control_devices_on_known_feeders',s.get('dlc',0),'count','D-DLC;C1','B','share of feeder length; counts under 10 per feeder left out',T)
    for y in range(2019,2026): add(w,str(y),'outage_customer_minutes',O[w].get(y,0),'minutes','D outage logs;C1','C','share of feeder length; major storms included',T)
q=R('D/payment_plans_by_ward_monthly.csv'); mon=lambda s:pd.to_datetime(s,format='%b-%y').strftime('%Y-%m')
for r in q.itertuples():
    if r.ward.startswith('Ward') and r.customer_class in('Low Income','Non Low Income'): add(r.ward[-1],mon(r.month),f"payment_plans_{'low_income' if r.customer_class=='Low Income' else 'other'}_{r.measure}",r.value,'count' if r.measure=='customers' else 'USD','D payment plans','A','customer address')
e=R('C/ev_registrations_by_ward.csv')
for r in e.itertuples():
    if str(r.ward).isdigit(): add(r.ward,r.period,'registered_evs',r.registered_evs,'count','C12','A','vehicle address')
k=R('C/ev_public_charging_kwh_by_ward.csv')
for (w,per),v in k.groupby(['ward','period']).kwh.sum().items(): add(w,per,'pepco_public_charger_kwh',v,'kWh','C12','B','charger site','','Ward 5 has none reported; one printed total was corrected by the survey')
d=R('D/der_additions_by_ward_substation_quarterly.csv'); d=d[d.area_type=='ward']
for r in d.itertuples():
    n=r.resource.replace(' ','_').lower()
    add(r.area[-1],r.quarter,f'{n}_added_mw',r.mw_added_in_quarter,'MW','D-DER','A','system address'); 
    if r.number_added_in_quarter==r.number_added_in_quarter: add(r.area[-1],r.quarter,f'{n}_added_count',r.number_added_in_quarter,'count','D-DER','A','system address')
X=pd.DataFrame(rows,columns=['geography','area','period','measure','value','unit','source_id','grade','how_placed','source_terms_unread','note'])
# zip
z=R('D/senior_disabled_credit_customers_by_zip_2025.csv'); h=R('E/customers_by_zip_from_outage_map.csv'); h=h[(h.window_start>='2024-01-01')&(h.state=='DC')]; zr=[]
cm={str(k):v for k,v in h.groupby('zip').customers_max.max().items()}; cm={re.split(r'\s+',k)[0]:v for k,v in cm.items()}
for r in z.itertuples():
    zr.append(('zip',str(r.zip_code),'2025','senior_or_disabled_credit_customers',r.customers,'count','D-231328','A','customer address','',''))
    if str(r.zip_code) in cm: zr.append(('zip',str(r.zip_code),'2025','credit_customers_per_1000_customers',round(1000*r.customers/cm[str(r.zip_code)]/5)*5,'per 1,000, rounded to 5','D-231328;E-OUTZIP','C','customer address','yes','denominator from the outage map is held back; zip may be grouped with small neighbouring zips'))
X=pd.concat([X,pd.DataFrame(zr,columns=X.columns)]); X.to_csv(OUT+'place_table_long.csv',index=False)
L=X[X.geography=='ward']; g=lambda m,p=None,f='sum':(L[(L.measure==m)&(L.period.str.contains(p) if p else True)].groupby('area').value.agg(f))
w=pd.DataFrame({'households':g('households'),'housing_units':g('housing_units'),'single_family_homes':g('single_family_homes'),'electric_heat_households':g('households_heating_with_electricity'),
 'customers_on_substations_in_ward_2025':L[(L.period=='2025')&L.measure.str.startswith('customers_')].groupby('area').value.sum(),
 'feeder_equivalents':g('feeder_equivalents_in_ward'),'feeder_peaks_added_mw_2027f':g('feeder_peaks_added_up'),'network_share_of_load':g('share_of_load_on_network_feeders'),
 'load_control_devices':g('load_control_devices_on_known_feeders'),'nem_solar_systems_added_2023q4_2026q3':g('nem_solar_added_count'),'nem_solar_mw_added_2023q4_2026q3':g('nem_solar_added_mw'),'community_solar_mw_added_2023q4_2026q3':g('cref_solar_added_mw'),
 'registered_evs_2026_06':g('registered_evs','2026-06'),'payment_plan_customers_2026_09':L[(L.period=='2026-09')&L.measure.str.match('payment_plans_.*customers')].groupby('area').value.sum(),
 'outage_customer_minutes_2022_2025':g('outage_customer_minutes','202[2-5]')})
w['load_control_per_1000_households']=1000*w.load_control_devices/w.households; w['load_control_per_1000_single_family']=1000*w.load_control_devices/w.single_family_homes; w['solar_added_per_1000_single_family']=1000*w.nem_solar_systems_added_2023q4_2026q3/w.single_family_homes
w['payment_plans_per_1000_households']=1000*w.payment_plan_customers_2026_09/w.households; w['outage_minutes_per_household_per_year']=w.outage_customer_minutes_2022_2025/4/w.households; w['evs_per_1000_households']=1000*w.registered_evs_2026_06/w.households
w['source_terms_unread']='yes: feeder_, network_, load_control_, outage_ columns'
w.round(3).to_csv(OUT+'ward_summary.csv',index_label='ward'); print(w.drop(columns='source_terms_unread').T.round(2).to_string()); print(w.select_dtypes('number').sum().round(1).to_string()); print(len(X), X[X.geography=='zip'].measure.value_counts())
