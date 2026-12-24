"""Independent recomputation of the atlas headline numbers. Reads lane inputs, not the atlas scripts. python3 -I check1_headline.py"""
import pandas as pd, numpy as np, re
P='/home/user/community-energy-model-research/data/pepco-public/'
r=lambda f,**k:pd.read_csv(P+f,**k); n=lambda s:pd.to_numeric(s,errors='coerce')
print('== energy 2025')
b=r('B2/annual_billing_determinants_2018_2025.csv'); b=b[b.year_label.astype(str)=='2025']; print(b[['rate_schedule','line','value']].to_string())
k=b[b.line.str.contains('kwh',case=False)&b.line.str.contains('annual',case=False)].value.astype(float).sum()/1e6
mc=b[b.line.str.contains('minimum',case=False)&b.rate_schedule.str.contains('Res|MMA|R$')]; print('kWh printed',k,'plus imputed 30kWh/cust-month',30*mc.value.astype(float).sum()/1e6)
e=r('E/eia861m_pepco_dc_monthly_sales_customers.csv'); print(e.columns.tolist()); print(e.head(3).to_string())
d=r('B/rad_customers_2016_2026_and_delivery_sales_2021_2026.csv'); print(d.columns.tolist()); print(d.head(3).to_string())
print('== map')
m=r('C/map-derived/dc_feeders_2026.csv',dtype={'feeder_id':str}); s=r('C/map-derived/dc_substations_2026.csv')
print(m.groupby('supply_type').implied_feeder_peak_mw.agg(['size','sum']), m.implied_feeder_peak_mw.sum())
print('rating-spare==implied', (m.feeder_normal_rating_mva-m.feeder_available_capacity_mw-m.implied_feeder_peak_mw).abs().max())
print('active gen filled',m.active_gen_kw_heatmap.notna().sum(),'gen>0',(m.active_gen_kw_heatmap>0).sum(),'gen>peak',(m.active_gen_kw_heatmap/1000>m.implied_feeder_peak_mw).sum())
h=m[m.solar_hosting_capacity_kw.notna()]; print('hosting',len(h),h.solar_hosting_capacity_kw.sum(),h.active_gen_kw_hosting.sum())
pk=r('A/substation_peak_history.csv',dtype=str); fc=r('A/substation_peak_forecast.csv',dtype=str)
pk['no']=pk.substation_no+pk.note.fillna('').str.contains('4').map({True:'x',False:''}); 
print(pk[(pk.source_id=='ACR2026')&(pk.year=='2025')][['substation_no','note','peak_mva']].T.to_string())
c=[]
for q in s.itertuples():
    no=re.search(r'Sub\.? ?(\d+)',q.substation)
    if not no or q.voltage_kv==4.33: continue
    no=no.group(1); f=lambda t,col,y:t[(t.source_id=='ACR2026')&(t.substation_no==no)&(t.year==str(y))&~t.note.fillna('').str.contains(r'^4|4 ?kV|4KV')][col].astype(float).max()
    p25=f(pk,'peak_mva',2025); p24=f(pk,'peak_mva',2024); f27=f(fc,'forecast_mva',2027); f35=f(fc,'forecast_mva',2035)
    fs=m[m.substation==q.substation]
    c.append(dict(sub_=q.substation,no=no,rating=q.substation_normal_rating_mva,p24=p24,p25=p25,f27=f27,f35=f35,map=q.implied_substation_peak_mw,feedersum=fs.implied_feeder_peak_mw.sum(),radialsum=fs[fs.supply_type=='radial'].implied_feeder_peak_mw.sum(),n=len(fs),nrad=(fs.supply_type=='radial').sum()))
C=pd.DataFrame(c); C['p25/r']=C.p25/C.rating*100; C['f35/r']=C.f35/C.rating*100; C['map/p25']=100*(C["map"]/C.p25-1); C['fsum/p25']=100*(C.feedersum/C.p25-1); C['f27/p25']=100*(C.f27/C.p25-1);C['p24/p25']=100*(C.p24/C.p25-1)
print(C.round(1).to_string())
bad=['168','25','230','13']; ok=C[(C.p25>1)&~C.no.isin(bad)]; al=C[C.p25>1]
for nm,t in(('21 usable',ok),('all with load',al)):
    for col in('map/p25','fsum/p25','f27/p25','p24/p25'): x=t[col]; print(nm,len(x),col,'medabs',round(x.abs().median(),1),'sd',round(x.std(),1),'rms',round(np.sqrt((x**2).mean()),1),'range',round(x.min(),1),round(x.max(),1))
print('all-radial subs: direct test of a radial group'); print(C[(C.nrad==C.n)|(C.nrad>=8)][['sub_','n','nrad','radialsum','feedersum','p24','p25','fsum/p25']].round(1).to_string())
C.to_pickle('/tmp/claude-0/s/105343616819/scratchpad/atlas-check/C.pkl')
