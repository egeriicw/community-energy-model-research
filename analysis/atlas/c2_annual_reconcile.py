"""Atlas table c2: year by schedule: kWh, customers, billed kW, class share of the transmission peak.
Run after c_classes.py. python3 -I c2_annual_reconcile.py. Lane B2 rows were UNCHECKED when this was written."""
import pandas as pd
ROOT='/home/user/community-energy-model-research/data/pepco-public/'; OUT=ROOT+'atlas/'
T=pd.read_csv(OUT+'class_table_monthly.csv',low_memory=False); T['y']=T.month.str[:4].astype(int)
N={'GT-3A':'GT 3A+3B','GT-3B':'GT 3A+3B','Schedule GT-3A':'GT 3A+3B','Schedule GT-3B':'GT 3A+3B','GS-3A':'GS 3A','Schedule GS-3A':'GS 3A','GS-LV':'GS LV','Schedule GS-LV':'GS LV','GT-LV':'GT LV','Schedule GT-LV':'GT LV','MGT-LV':'MGT LV','Schedule MGT-LV':'MGT LV','Schedule GS-ND':'GS ND','GS ND':'GS ND','Residential':'R','Schedule R':'R','MMA':'MMA','MMA - Combined':'MMA','RT':'RT','Schedule RT':'RT','T':'TEMP','Schedule T':'TEMP','TN':'TN','Schedule TN':'TN','TS':'TS','Schedule TS':'TS','SL':'SL','Schedules SL and OL-LED':'SL'}
rows=[]
def add(*a): rows.append(a)
b=T[(T.source_id=='B07')&T.level.isin(['schedule','class'])&T.measure.isin(['kwh','customers','kw'])]
n=b.groupby(['y','code','measure']).value.agg(['sum','mean','size']).reset_index()
for y,c,m,su,me,sz in n.itertuples(index=False):
    if y>=2023: continue
    add(y,c,{'kwh':'kwh','customers':'customers_average','kw':'billed_kw_sum_of_months'}[m],me if m=='customers' else su,'B07','A','' if sz==12 else f'{sz} months only')
a=pd.read_csv(ROOT+'B2/annual_billing_determinants_2018_2025.csv'); a['value']=pd.to_numeric(a.value,errors='coerce'); a['code']=a.rate_schedule.map(N)
print('unmapped',a[a.code.isna()].rate_schedule.unique()); a['year_label']=a.year_label.astype(int)
A={}
for (y,c),g in a.groupby(['year_label','code']):
    k=0
    for r in g.itertuples():
        l=r.line.lower()
        if 'annual' in l and 'kwh' in l: k+=r.value
        elif 'minimum charge' in l and c in('R','MMA'):
            k+=30*r.value
            if y>=2023: add(y,c,'customers_average',r.value/12,'B2-01','B, unchecked','customer-months divided by 12; MMA counts dwelling units')
    A[(y,c)]=k
    if y>=2023: add(y,c,'kwh',k,'B2-01','B, unchecked','adds 30 kWh per customer-month for the minimum charge block' if c in('R','MMA') else '')
p=pd.read_csv(ROOT+'B2/transmission_peak_contribution_by_class_2019_2025.csv')
for (y,c),g in p.assign(code=p.rate_schedule.map(N).fillna('ALL')).groupby(['year_label','code']): add(int(y),c,'kw_at_transmission_peak',g.kw.sum(),'B2-01','B, unchecked','class share of the transmission peak')
for c in T[(T.source_id=='B08')].code.unique():
    q=T[(T.source_id=='B08')&(T.y==2025)&(T.code==c)]
    if c not in('R','MMA'): add(2025,c,'customers_average',q[q.measure=='customers'].value.mean(),'B08','A','')
    add(2025,c,'distribution_revenue_usd',q[q.measure=='distribution_revenue'].value.sum(),'B08','A','billed distribution revenue only')
X=pd.DataFrame(rows,columns=['year','schedule_or_class','measure','value','source_id','grade','note']); X['value']=X.value.round(1)
X.sort_values(['schedule_or_class','measure','year']).to_csv(OUT+'class_table_annual.csv',index=False)
b7={(r.year,r.schedule_or_class):r.value for r in X[(X.source_id=='B07')&(X.measure=='kwh')].itertuples()}
for y in range(2018,2026):
    t=sum(v for k,v in A.items() if k[0]==y)/1e6; print(y,'B2-01 total GWh',round(t,1),'B07',round(b7.get((y,'ALL'),0)/1e6,1),{c:round(100*(v/b7[(y,c)]-1),1) for (yy,c),v in A.items() if yy==y and b7.get((y,c))})
v=X[X.year==2025].pivot_table(index='schedule_or_class',columns='measure',values='value')
tp=v.loc['ALL','kw_at_transmission_peak']; v['LF']=v.kwh/8760/v.kw_at_transmission_peak; v['share_kwh']=v.kwh/v.kwh.sum(); v['share_peak']=v.kw_at_transmission_peak/tp; v['kW_per_cust']=v.kw_at_transmission_peak/v.customers_average; v['share_rev']=v.distribution_revenue_usd/v.distribution_revenue_usd.sum()
print(v.round(3).to_string())
