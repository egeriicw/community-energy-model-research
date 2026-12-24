"""Atlas table c: customers, kWh, billed kW and revenue by month, by rate schedule and class. python3 -I c_classes.py"""
import pandas as pd, numpy as np, openpyxl
ROOT='/home/user/community-energy-model-research/data/pepco-public/'; OUT=ROOT+'atlas/'
EIA='/tmp/claude-0/s/105343616819/scratchpad/check-DB/eia/'  # hs2010.xlsx, hs1990.xlsx: www.eia.gov EIA-861M state history
R=lambda p,**k:pd.read_csv(ROOT+p,**k); rows=[]
def add(ym,level,code,measure,val,unit,status,basis,src,grade,note=''):
    if val==val and val is not None: rows.append((ym,level,code,measure,val,unit,status,basis,src,grade,note))
ym=lambda y,m:f'{int(y)}-{int(m):02d}'
S={'Pepco DC Residential Svc':'R','Pepco DC Master Metered Account':'MMA','Pepco DC GS Non-Demand':'GS ND','Pepco DC GS-Low Voltage':'GS LV','Pepco DC GS-Primary Svc':'GS 3A','Pepco DC Time Meter Med GS-Low Voltage':'MGT LV','Pepco DC Time Meter GS-Low Voltage':'GT LV','Pepco DC Time Meter GS-Primary Svc':'GT 3A','Pepco DC Time Meter GS-High Voltage':'GT 3B','Pepco DC Rapid Transit Svc':'RT','Pepco DC Street Lights':'SL','Pepco DC Unmetered Street Lighting':'SL','Pepco DC Metered Street Lights':'SL','Pepco DC Traffic Signal SVC':'TS','Pepco DC Telecommunications Network Svc':'TN','Pepco DC Temporary or Supplementary Svc':'TEMP','Total Retail':'ALL','Total Residential':'RESIDENTIAL (R+MMA)','Total Commercial':'COMMERCIAL'}
D={'Pepco DC Residential All Electric Svc':'R: all-electric (AE)','Pepco DC Time Meter Residential Svc':'R: time-metered','Pepco DC Residential R-PIV':'R: vehicle rate'}
RAD={'Total RAD':'R: discount (RAD), all','Pepco DC Residential All Electric Svc - RAD':'R: discount, all-electric','Pepco DC Residential Svc - RAD':'R: discount, other'}
b=R('B/monthly_billing_determinants_2009_2023.csv'); unit={'customers':'customers','kwh':'kWh','kw':'billed kW'}
z=b[b.section=='Rate Schedule'].copy(); z['code']=z.rate_schedule.map(S)
# GT 3B has one customer: folded into GT 3A so one customer's use is not shown on its own row
z['code']=z.code.replace({'GT 3B':'GT 3A+3B','GT 3A':'GT 3A+3B'})
g=z.groupby(['year','month','metric','code']).value.sum().reset_index()
for r in g.itertuples():
    if r.value==0: continue   # zero = schedule not in force or blank in source
    add(ym(r.year,r.month),'class' if r.code in('ALL','COMMERCIAL','RESIDENTIAL (R+MMA)') else 'schedule',r.code,r.metric,r.value,unit[r.metric],'actual','billing month','B07','A','MMA counts dwelling units' if r.code=='MMA' and r.metric=='customers' else '')
z=b[(b.section=='Detailed Residential Class')]
for r in z.itertuples():
    if r.rate_schedule in D and r.value: add(ym(r.year,r.month),'sub-schedule',D[r.rate_schedule],r.metric,r.value,unit[r.metric],'actual','billing month','B07','A','not a count of electric homes after 2017' if 'AE' in D[r.rate_schedule] else '')
for r in b[b.section=='Residential Aid Discount Subpopulation'].itertuples():
    if r.value: add(ym(r.year,r.month),'sub-schedule',RAD[r.rate_schedule],r.metric,r.value,unit[r.metric],'actual','billing month','B07','A')
# non-electric R by subtraction where the source has a dash
p=z[z.metric=='kwh'].pivot_table(index=['year','month'],columns='rate_schedule',values='value',aggfunc='sum')
for (y,m),r in p.iterrows():
    v=r['Total Detailed Residential']-sum(r[k] for k in D); add(ym(y,m),'sub-schedule','R: standard (by subtraction)','kwh',v,'kWh','derived','billing month','B07','B','total less all-electric, time-metered and vehicle')
# blocks 2021-22
k=R('B/billing_determinants_blocks_rad_2021_2022.csv')
for r in k[(k.rate_schedule.isin(['R','MMA']))&k.determinant.isin(['1st 400 kWh','Excess kWh'])].itertuples(): add(ym(r.year,r.month),'schedule',r.rate_schedule,'kwh_first_400' if '400' in r.determinant else 'kwh_above_400',float(r.value),'kWh','actual','billing month','B06','A')
# 2025-26 customers and revenue by schedule
c=R('B/monthly_customers_and_billed_revenue_2025_2026.csv'); CUST={(r.year,r.month,r.rate_schedule):r.value for r in c.itertuples() if r.metric=='customers'}; c['code']=c.rate_schedule.replace({'GT 3B':'GT 3A+3B','GT 3A':'GT 3A+3B'}); c=c.groupby(['year','month','metric','code']).value.sum().reset_index()
for r in c.itertuples():
    cu=r.metric=='customers'; add(ym(r.year,r.month),'schedule',r.code,'customers' if cu else 'distribution_revenue',r.value,'customers' if cu else 'USD','actual','billing month','B08','A','MMA counts dwelling units' if r.code=='MMA' and cu else '')
# 2023-07 on: per-customer use x customers, where a customer count exists
a=R('B/monthly_average_use_by_class_2017_2026.csv'); a=a[~a.rate_schedule.isin(['GT 3A','GT 3B'])]
for r in a.itertuples():
    t=(int(r.year),int(r.month))
    if t<(2023,7): continue
    per=r.metric=='kwh_per_customer'; add(ym(*t),'schedule',r.rate_schedule,'kwh_per_customer' if per else 'billed_kw_per_customer',r.value,'kWh per customer' if per else 'kW per customer','actual','billing month','B10','B')
    n=CUST.get((t[0],t[1],r.rate_schedule))
    if n: add(ym(*t),'schedule',r.rate_schedule,'kwh' if per else 'kw',round(n*r.value),'kWh' if per else 'billed kW','derived','billing month','B10 x B08','B','per-customer use times customers')
# class sales to April 2026
q=R('B/rad_customers_2016_2026_and_delivery_sales_2021_2026.csv').drop_duplicates(['year','month','measure'],keep='last') # the source prints December 2022 again under January 2023; the second January row is the right one
q0=q
mp={'residential_non_rad_kwh':'RESIDENTIAL (R+MMA) other than RAD','rad_kwh':'R: discount (RAD), all','small_commercial_kwh':'SMALL COMMERCIAL','large_commercial_kwh':'LARGE COMMERCIAL'}
for r in q.itertuples():
    t=(int(r.year),int(r.month))
    if r.measure in mp and t>=(2021,1): add(ym(*t),'class' if 'COMM' in mp[r.measure] else 'sub-schedule',mp[r.measure],'kwh',r.value,'kWh','actual','same months as EIA','B13','A','residential includes MMA (inferred from match with EIA)')
    if r.measure=='rad_customers' and t>=(2023,7): add(ym(*t),'sub-schedule','R: discount (RAD), all','customers',r.value,'customers','actual','billing month','B13','B')
# weather-corrected totals
w=R('B/monthly_sales_actual_weather_corrected_2018_2023.csv'); w=w[w.series=='Weather Corrected Sales']; W={'DC_TOTAL':'ALL','DCRES':'R: other than RAD','DCRAD':'R: discount (RAD), all','DCMMA':'MMA'}
for r in w.itertuples():
    if r.class_code in W: add(ym(r.year,r.month),'class' if r.class_code=='DC_TOTAL' else 'sub-schedule',W[r.class_code],'kwh_weather_corrected',r.kwh,'kWh','derived by Pepco','billing month','B19','A')
# forecast
l=R('C/lrp_billing_determinants_forecast_2025_2026.csv'); LM={'Res':'R','MMA':'MMA','GSND':'GS ND','GSLV':'GS LV','GS3A':'GS 3A','MGTLV':'MGT LV','GTLV':'GT LV','GT3A':'GT 3A+3B','GT3B':'GT 3A+3B','RT':'RT','SL':'SL','SL_Unmetered':'SL','TS':'TS','TN':'TN','TEMP':'TEMP'}
l['code']=l.tariff_class.map(LM); l=l.groupby(['year','month','measure','code']).value.sum().reset_index()
for r in l.itertuples(): add(ym(r.year,r.month),'schedule',r.code,{'sales':'kwh','customers':'customers','billed_demand':'kw'}[r.measure],r.value*(1 if r.measure=='customers' else 1000),{'sales':'kWh','customers':'customers','billed_demand':'billed kW'}[r.measure],'FORECAST','calendar basis not stated','C27','C')
# market monitoring
d=R('D/customers_sales_demand_monthly_2020_2026.csv')
for r in d.itertuples(): add(r.month,'market report',f'{r.customer_class} / {r.supply}',{'customers':'customers','mwh':'kwh','mw_demand':'capacity_mw'}[r.measure],r.value*(1000 if r.measure=='mwh' else 1),{'customers':'customers','mwh':'kWh','mw_demand':'MW'}[r.measure],'actual, incomplete','not stated','D11','C' if r.customer_class!='residential' else 'B','leaves out customers billed separately by their supplier (about 1.0-1.2 TWh a year)' if r.customer_class!='residential' else 'R and RAD only; no MMA')
# EIA
def eia(y,m,sec,meas,val,unit,src,status='actual'): add(ym(y,m),'EIA sector',sec,meas,val,unit,status,'mixed billing months (inferred)',src,'A' if y<2026 else 'B')
for f,sh in(('hs2010.xlsx','Monthly-States'),('hs1990.xlsx','Monthly')):
    for r in openpyxl.load_workbook(EIA+f,read_only=True,data_only=True)[sh].iter_rows(values_only=True):
        if r[2]!='DC' or int(r[0])<2009: continue
        t=21 if '2010' in f else 25; y,m=int(r[0]),int(r[1])
        for i,n in((4,'residential'),(8,'commercial'),(12,'industrial'),(16,'transportation'),(t-1,'total')):
            for o,me,u,k_ in((0,'revenue','USD',1000),(1,'kwh','kWh',1000),(2,'customers','customers',1)):
                try: v=float(r[i+o])
                except (TypeError,ValueError): continue
                eia(y,m,n,me,v*k_,u,'EIA-861M, all DC')
e=R('E/eia861m_pepco_dc_monthly_sales_customers.csv'); e['part']=e.part.fillna('A'); 
last=max(int(x[0][:4])*12+int(x[0][5:]) for x in rows if x[8]=='EIA-861M, all DC')
g=e.pivot_table(index=['year','month','sector','measure'],columns='part',values='value',aggfunc='sum')
for (y,m,sec,me),r in g.iterrows():
    if y<2020: continue
    if 'C' in r and r['C']==r['C']:
        if me=='Revenue': v=(r['A']+r['C'])*1000; note='bundled plus delivery only: supplier energy charges missing'
        else: v=(r['A']+r['C'])*(1000 if me=='Sales' else 1); note=''
        add(ym(y,m),'EIA sector (Pepco)',sec,{'Sales':'kwh','Customers':'customers','Revenue':'revenue'}[me],v,{'Sales':'kWh','Customers':'customers','Revenue':'USD'}[me],'actual','mixed billing months (inferred)','E-861M bundled + delivery','A',note)
T=pd.DataFrame(rows,columns=['month','level','code','measure','value','unit','status','time_basis','source_id','grade','note'])
if __name__=='__main__':
    T['value']=T.value.round(2); 
    dup=T.duplicated(['month','level','code','measure','status','source_id']).sum(); print('dups',dup,len(T))
    T.sort_values(['level','code','measure','month','source_id']).to_csv(OUT+'class_table_monthly.csv',index=False)
    T['y']=T.month.str[:4].astype(int)
    q=lambda l,c,m,src=None:T[(T.level==l)&(T.code==c)&(T.measure==m)&((T.source_id==src) if src else True)].groupby('y').value
    rec=pd.DataFrame({'B07 billed':q('class','ALL','kwh','B07').sum(),'n07':q('class','ALL','kwh','B07').size(),'EIA DC':q('EIA sector','total','kwh').sum(),'nE':q('EIA sector','total','kwh').size(),'EIA Pepco':q('EIA sector (Pepco)','total','kwh').sum(),'market':q('market report','total / all','kwh').sum(),'res R+MMA':q('class','RESIDENTIAL (R+MMA)','kwh').sum(),'R':q('schedule','R','kwh','B07').sum(),'EIA res':q('EIA sector','residential','kwh').sum(),'mkt res':q('market report','residential / all','kwh').sum(),'R cust':q('schedule','R','customers','B07').mean()*1e6,'EIA res cust':q('EIA sector','residential','customers').mean()*1e6,'R cust B08':q('schedule','R','customers','B08').mean()*1e6})/1e6
    bb=q0; rec['B13 all']=bb[bb.measure.str.endswith('kwh')].groupby('year').value.sum()/1e6
    for x in('n07','nE'): rec[x]*=1e6
    print(rec.round(1).to_string())
