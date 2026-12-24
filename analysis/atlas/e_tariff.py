"""Atlas table e: rates by schedule and rider with effective dates, one layout. python3 -I e_tariff.py"""
import pandas as pd
ROOT='/home/user/community-energy-model-research/data/pepco-public/'; OUT=ROOT+'atlas/'
R=lambda p:pd.read_csv(ROOT+p); cols=['part','schedule','charge','season','unit','effective_from','effective_to','value','check','status','source_id','source']
d=R('E/tariff_distribution_rates_2010_2026.csv').sort_values('effective_from'); d['effective_to']=d.groupby(['schedule','charge','season']).effective_from.shift(-1)
d['part']='distribution'; d['check']=d.second_copy_check.fillna('single copy'); d['status']=['provisional: rates under review after the March 2026 court ruling' if x>='2025' else '' for x in d.effective_from]
r=R('E/tariff_riders_2000_2026.csv').sort_values('effective_from'); r['effective_to']=r.groupby(['rider','applies_to_schedule']).effective_from.shift(-1)
r=r.assign(part='rider: '+r.rider,schedule=r.applies_to_schedule,charge='per kWh',season='all year',unit='$/kWh',value=r.value_usd_per_kwh,check='seen in '+r.n_filings_showing_value.astype(str)+' filing(s)',status='',source=r.source_document.astype(str)+' p.'+r.pdf_page.astype(str))
g=R('E/sos_generation_rates_2014_2027.csv'); g=g.assign(part='standard offer generation',season='',effective_from=g.period_start,effective_to=g.period_end+' (last month)',check=['copies disagree: check before use' if x else 'agrees' for x in g.filings_disagreeing],status='',source=g.source_document_and_page)
t=R('E/sos_transmission_rates_2015_2026.csv').sort_values('page_effective_date'); t['effective_to']=t.groupby(['schedule','charge','season']).page_effective_date.shift(-1)
t=t.assign(part='standard offer transmission',effective_from=t.page_effective_date,check=['copies disagree: check before use' if x else 'agrees' for x in t.filings_disagreeing],status='',source=t.source_document_and_page)
credit=pd.DataFrame([['monthly billing credit','R','per customer','all year','$/month','2025-01-01','',v,'read from the tariff by the checker; start date to be confirmed','provisional; sign: reduces the bill','DE Check','findings/DE-pepco-web-pjm-and-maps.md'] if 0 else None for v in []],columns=cols)
X=pd.concat([x[cols] for x in(d,r,g,t)]); X.to_csv(OUT+'tariff_table.csv',index=False)
print(len(X),X.part.str.split(':').str[0].value_counts().to_dict()); print(X.check.str.contains('disagree').sum(), X.duplicated(['part','schedule','charge','season','effective_from']).sum())
q=X[(X.schedule.isin(['R']))&X.effective_to.isna()&X.part.isin(['distribution','standard offer transmission'])]; print(q[['part','charge','season','unit','effective_from','value']].to_string())
# worked R bill, distribution only, 600 kWh summer month
b=d[d.schedule=='R']
def rate(c,s,when): 
    x=b[(b.charge==c)&(b.season==s)&(b.effective_from<=when)]; return x.value.iloc[-1]
for w in('2014-07-01','2018-07-01','2023-07-01','2025-07-01','2026-07-01'):
    print(w,[round(rate('customer charge','all year',w)+min(k,400)*rate('energy, first 400 kWh','all year',w)+max(k-400,0)*rate('energy, above first block','summer',w),2) for k in(250,600,1200)])
