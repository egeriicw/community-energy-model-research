"""Atlas table b: one row per DC substation and voltage. Run after a_feeders.py: python3 -I b_substations.py"""
import pandas as pd, numpy as np, re, collections
ROOT='/home/user/community-energy-model-research/data/pepco-public/'; OUT=ROOT+'atlas/'
s=dict(dtype=str,keep_default_na=False); rd=lambda p:pd.read_csv(ROOT+p,**s); num=lambda x:pd.to_numeric(x,errors='coerce')
NAME={'2':'O Street','7':'Benning','8':'Anacostia','10':'Florida Avenue','12':'Georgetown','13':'Harvard','18':'Southwest','21':'L Street','25':'Champlain','27':'Takoma','28':'G Street','33':'Navy Yard','38':'Harrison','38-5':'Harrison 4 kV (old entry)','40':'North Capitol','48':'53rd Street','52':'Tenth Street','58':'Fort Dupont','61':'Wesley','64':'Congress Heights','70':'Fort Chaplin','71':'Randle Highlands','74':'F Street','77':'Little Falls','89':'Quesada','90':'Veazey (East and West)','92':'Nebraska','93':'Westmoreland','98':'(name not found)','100':'Fort Davis','117':'Ninth Street','124':'22nd Street','126':'12th Street SW','129':'Van Ness','133':'12th & Irving','136':'Alabama Avenue','145':'Palisades','146':'Oliver Street','150':'Twining City','161':'New Jersey Avenue','168':'Naval Research Lab','181':'Chesapeake Street','190':'Fort Slocum','197':'I Street','212':'Northeast','223':'Waterfront','230':'Mt. Vernon','B':'Buzzard Point'}
def vk(note,kv,no): return '4 kV' if ('4' in note and '13' not in note) or kv=='4.33' or no in('145','146','93') else '13 kV'
cu=rd('A/substation_customers.csv'); cu['v']=[vk(a,b,c) for a,b,c in zip(cu.note,cu.kv,cu.substation_no)]
pk=rd('A/substation_peak_history.csv'); pk['v']=[vk(a,'',c) for a,c in zip(pk.note,pk.substation_no)]
fc=rd('A/substation_peak_forecast.csv'); fc['v']=[vk(a,'',c) for a,c in zip(fc.note,fc.substation_no)]
latest=lambda df:df.sort_values('source_id').groupby(['substation_no','v','year']).last().reset_index()
C=latest(cu); P=latest(pk); 
F26=fc[fc.source_id=='ACR2026'].copy()
# ratings printed in filings (whole substation only)
rt=rd('A/substation_summer_ratings_in_project_pages.csv'); rt=rt[(rt.substation_no!='')&~rt.facility_as_printed.str.contains('Group|LVAC|group|after')]
RT={}
for r in rt.sort_values('source_id').itertuples(): RT[r.substation_no]=(float(r.summer_rating_mva),r.source_id)
RT['223']=(216.0,'C14 (filing 106258), firm capacity, 2020')
RT.pop('28',None) or None
RT['28']=(18.0,'ACR2016')
# FERC installed transformer capacity
fe=rd('E/ferc_form1_substations_2019_2020.csv'); fe=fe[(fe.report_year=='2020')&fe.place.str.contains('Washington, DC')&(fe.function=='Distribution')]
FE=collections.defaultdict(float); PRIM={}
for r in fe.itertuples():
    no=r.substation_no.split()[0]; v='4 kV' if float(r.secondary_kv)<5 else '13 kV' if float(r.secondary_kv)<20 else None
    if v and r.capacity_mva: FE[(no,v)]+=float(r.capacity_mva); PRIM[(no,v)]=r.primary_kv
# map (derived values only are written out)
mp=rd('C/map-derived/dc_substations_2026.csv'); MP={}
for r in mp.itertuples():
    m=re.search(r'Sub\.? ?(\d+)',r.substation)
    if m: MP[(m.group(1),'4 kV' if r.voltage_kv=='4.33' else '13 kV')]=r
T=pd.read_csv(OUT+'feeder_table.csv',**s); act=T[T.status.str.startswith('active')]
nm={'"F" Street':'74','"G" Street, SE':'28','"I" Street':'197','"L" Street':'21','"O" Street':'2','12th & Irving':'133','53rd Street, SE':'48','Alabama Avenue':'136','Anacostia 4KV':'8|4 kV','Anacostia 13KV':'8|13 kV','Benning':'7','Buzzard Point':'B','Champlain':'25','Chesapeake Street':'181','Florida Ave.':'10','Fort Chaplin':'70','Fort Davis':'100','Fort Dupont':'58','Fort Slocum':'190','Georgetown 4KV':'12|4 kV','Georgetown 13KV':'12|13 kV','Harrison':'38','Harvard':'13','Little Falls':'77','Mt. Vernon':'230','N.R.L.':'168','Nebraska':'92','New Jersey Ave.':'161','Ninth Street':'117','Northeast':'212','Oliver Street':'146','Palisades':'145','Quesada':'89','Randle Highlands':'71','Southwest':'18','Takoma':'27','Tenth Street':'52','Twelfth St., SW':'126','Twenty-Second St.':'124','Twining City':'150','Van Ness':'129','Veazey East':'90','Veazey West':'90','Waterfront':'223','Wesley':'61','Westmoreland':'93'}
FOURKV={'28','40','48','58','61','64','70','71','89','90','92','93','100','126','145','146','150','181'}
def key(x):
    if '|' in x: return tuple(x.split('|'))
    return (x,'4 kV' if x in FOURKV else '13 kV')
pv=rd('D/pv_peak_reduction_by_substation_annual.csv'); pv=pv[(pv.source_id=='D-236639')&(pv.year=='2025')]; PV=collections.defaultdict(dict); pvmiss=[]
for r in pv.itertuples():
    if r.area=='District': continue
    if r.area in nm: k=key(nm[r.area]); PV[k][r.program]=PV[k].get(r.program,0)+float(r.peak_reduction_mw)
    else: pvmiss.append((r.program,r.area,r.peak_reduction_mw))
der=rd('D/der_additions_by_ward_substation_quarterly.csv'); der=der[der.area_type=='substation'].copy(); der['area']=der.area.str.replace(r'^s\s+','',regex=True).str.replace('\u2010','-')
fix={'Chesapeake Stre':'Chesapeake Street','Georgetown 13K':'Georgetown 13KV','Randle Highland':'Randle Highlands','Twenty-Second S':'Twenty-Second St.'}; der['area']=der.area.replace(fix)
DE=collections.defaultdict(lambda:collections.defaultdict(float))
for r in der.itertuples():
    if r.area in nm and r.mw_added_in_quarter: DE[key(nm[r.area])][r.resource]+=float(r.mw_added_in_quarter)
dn={'12TH & IRVING NE':'133','12TH STREET SW':'126','22ND STREET':'124','53RD STREET':'48','ALABAMA AVENUE':'136','ANACOSTIA':'8|4 kV','ANACOSTIA13':'8|13 kV','BENNING':'7','BUZZARD POINT':'B','CHAMPLAIN':'25','CHESAPEAKE STREET SE':'181','CONGRESS HEIGHTS':'64','FLORIDA AVENUE':'10','FORT CHAPLIN':'70','FORT DAVIS':'100','FORT SLOCUM':'190','G STREET':'28','GEORGETOWN':'12','HARRISON':'38','HARVARD13':'13','LITTLE FALLS':'77','NAVAL RESEARCH':'168','NEBRASKA':'92','NEW JERSEY AVENUE':'161','NINTH STREET':'117','NORTH CAPITAL':'40','NORTHEAST':'212','O STREET':'2','OLIVER STREET':'146','PALISADES':'145','QUESADA':'89','RANDLE HIGHLANDS':'71','SOUTHWEST':'18','TENTH STREET':'52','TWINING CITY':'150','VAN NESS':'129','VEAZEY - EAST':'90','VEAZEY - WEST':'90','WESLEY':'61'}
q=rd('D/dlc_devices_by_substation_quarterly.csv'); q=q[q.quarter=='2026Q3']; DL=collections.defaultdict(int); dlmiss=[]
for r in q.itertuples():
    t=int(r.devices_50pct)+int(r.devices_75pct)+int(r.devices_100pct)
    if r.substation in dn: DL[key(dn[r.substation])]+=t
    else: dlmiss.append((r.substation,t))
ws=rd('C/map-derived/dc_feeder_ward_shares.csv')
WM=collections.defaultdict(lambda:np.zeros(8))
nos={(r.feeder):(r.substation_no,r.voltage_class) for r in act.itertuples()}
for r in ws.itertuples():
    k=nos.get(r.feeder_id.lstrip('0')); 
    if k: WM[k]+=np.array([float(getattr(r,f'share_ward_{i}'))*float(r.line_miles) for i in range(1,9)])
keys=sorted(set(zip(C.substation_no,C.v))|set(zip(P.substation_no,P.v))|{k for k in set(PV)|set(DL)|set(MP)}|{k for k in FE if k[0] in NAME},key=lambda k:(k[1],int(re.sub(r'\D.*','',k[0]) or 999)))
rows=[]
DONT={'168':'forecast-year map peak 24 MW above the filed forecast','25':'map rows stale: measured load is zero since 2025','230':'new substation still filling','13':'before its transfers','8':'zero load'}
for no,v in keys:
    c=C[(C.substation_no==no)&(C.v==v)].set_index('year'); p=P[(P.substation_no==no)&(P.v==v)].set_index('year'); f=F26[(F26.substation_no==no)&(F26.v==v)].set_index('year')
    m=MP.get((no,v)); ft=act[(act.substation_no==no)&(act.voltage_class==v)]
    g=lambda t,y,col:float(t.loc[y,col]) if y in t.index and t.loc[y,col]!='' else np.nan
    pr=PRIM.get((no,v),''); nested= v=='4 kV' and pr.startswith('13')
    row=dict(substation_no=no,substation_name=NAME.get(no,''),voltage_class=v,in_annual_report_table='yes' if len(c) or len(p) else 'no',fed_from='13.8 kV: load and customers already counted in a 13 kV substation (inferred)' if nested else (pr+' kV' if pr else ''),
      ward_of_site=(c.ward_of_substation.iloc[-1] if len(c) else ''),customers_residential_2025=g(c,'2025','residential'),customers_commercial_2025=g(c,'2025','commercial'),customers_total_2025=g(c,'2025','total'),customers_total_2015=g(c,'2015','total'),customers_total_2020=g(c,'2020','total'))
    for y in range(2009,2026): row[f'peak_mva_{y}']=g(p,str(y),'peak_mva')
    for y in range(2026,2036): row[f'forecast_mva_{y}']=g(f,str(y),'forecast_mva')
    p25=row['peak_mva_2025']; f35=row['forecast_mva_2035']
    row['growth_2025_2035_mva']=round(f35-p25,1) if p25==p25 and f35==f35 else np.nan
    cust=row['customers_total_2025']; row['kva_per_customer_2025']=round(1000*p25/cust,2) if cust and cust==cust and p25 else np.nan
    row['residential_share_of_customers_2025']=round(row['customers_residential_2025']/cust,3) if cust and cust==cust else np.nan
    if no in RT and (v=='13 kV' or no=='28'): row['filed_rating_mva'],row['filed_rating_source']=RT[no]
    row['ferc_transformer_capacity_mva_2020']=FE.get((no,v),np.nan)
    if m is not None:
        rate=float(m.substation_normal_rating_mva); ip=float(m.implied_substation_peak_mw)
        row['map_forecast_2027_peak_mw']=round(ip,1); row['map_loading_2027_pct']=round(100*ip/rate)
        row['peak_2025_as_pct_of_map_rating']=round(100*p25/rate) if p25==p25 else np.nan; row['forecast_2035_as_pct_of_map_rating']=round(100*f35/rate) if f35==f35 else np.nan
        row['map_vs_acr2026_forecast_2027_pct']=round(100*(ip/row['forecast_mva_2027']-1),1) if row['forecast_mva_2027'] and row['forecast_mva_2027']==row['forecast_mva_2027'] else np.nan
        row['map_vs_measured_2025_pct']=round(100*(ip/p25-1),1) if p25 and p25==p25 else np.nan
        row['map_check']='do not use: '+DONT[no] if no in DONT else 'usable, about +/-15%, runs high'
        row['source_terms_unread']='map_ columns and columns with map_rating'
    row.update(active_feeders=len(ft),feeders_on_map=int((ft.map_rating_is_public=='yes').sum()),feeders_network=int((ft.network_or_radial=='network').sum()),feeders_radial=int((ft.network_or_radial=='radial').sum()),
      feeders_with_customers=int((ft.customers_method!='').sum()),feeder_customers_sum=int(num(ft.customers).sum()))
    row['feeder_customers_as_pct_of_substation']=round(100*row['feeder_customers_sum']/cust) if cust and cust==cust else np.nan
    w=WM.get((no,v)); 
    if w is not None and w.sum()>0:
        z=w/w.sum(); row['wards_crossed_by_lines']='; '.join(f'W{i+1} {round(100*z[i])}%' for i in np.argsort(-z) if z[i]>=0.05)
    row.update(nem_solar_peak_reduction_mw_2025=round(PV.get((no,v),{}).get('NEM',np.nan),2),community_solar_peak_reduction_mw_2025=round(PV.get((no,v),{}).get('CREF',np.nan),2),
      nem_mw_added_2023q4_2026q3=round(DE[(no,v)].get('NEM solar',np.nan),2) if (no,v) in DE else np.nan,storage_mw_added_2023q4_2026q3=round(DE[(no,v)].get('Storage',np.nan),3) if (no,v) in DE else np.nan,
      dlc_devices_2026q3=DL.get((no,v),np.nan))
    rows.append(row)
B=pd.DataFrame(rows)
if __name__=='__main__':
    B.to_csv(OUT+'substation_table.csv',index=False)
    # long form, every filed vintage collapsed to the latest print
    L=pd.concat([C.assign(measure='customers_'+k,value=C[k])[['substation_no','v','year','measure','value','source_id']] for k in('residential','commercial','total')]+[P.assign(measure='summer_peak_mva',value=P.peak_mva)[['substation_no','v','year','measure','value','source_id']]]+[fc.assign(measure='forecast_mva',value=fc.forecast_mva)[['substation_no','v','year','measure','value','source_id']]])
    L.rename(columns={'v':'voltage_class'}).sort_values(['substation_no','voltage_class','measure','source_id','year']).to_csv(OUT+'substation_long.csv',index=False)
    print(len(B),'pv not placed',pvmiss,'dlc not placed',dlmiss,sum(DL.values()))
    cols=['substation_no','substation_name','voltage_class','fed_from','customers_total_2025','peak_mva_2025','forecast_mva_2035','growth_2025_2035_mva','kva_per_customer_2025','filed_rating_mva','ferc_transformer_capacity_mva_2020','map_loading_2027_pct','peak_2025_as_pct_of_map_rating','forecast_2035_as_pct_of_map_rating','map_vs_measured_2025_pct','map_vs_acr2026_forecast_2027_pct','active_feeders','feeders_network','feeders_with_customers','feeder_customers_as_pct_of_substation','wards_crossed_by_lines','nem_solar_peak_reduction_mw_2025','dlc_devices_2026q3']
    x=B[cols].copy(); x.fed_from=x.fed_from.str[:7]; pd.set_option('display.width',400); print(x.to_string())
    print(B[['customers_residential_2025','customers_commercial_2025','customers_total_2025','peak_mva_2025','forecast_mva_2026','forecast_mva_2035','nem_solar_peak_reduction_mw_2025','community_solar_peak_reduction_mw_2025','feeder_customers_sum','active_feeders']].sum())
    k=B[(B.voltage_class=='13 kV')&~B.substation_no.isin(['168','25','230','13','8'])&B.map_loading_2027_pct.notna()]; print(len(k),k.map_vs_measured_2025_pct.abs().median(),k.map_vs_measured_2025_pct.describe())
