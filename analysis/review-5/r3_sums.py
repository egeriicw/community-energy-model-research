"""Review 5: home factor arithmetic, use per flat, AE share, substation shortfall, tariff ladder"""
import pandas as pd, numpy as np
R='/home/user/community-energy-model-research/data/pepco-public/';A=R+'atlas/'
print('home units',324762.2+51736)
print('library x factors GWh: .90',.90*2943,' .76',.76*9205*376497/1e6,' .80',.80*9205*376497/1e6,' .83',.83*9205*376497/1e6,' billed 2025',2488)
c=pd.read_csv(A+'class_table_annual.csv'); g=lambda y,s,m:c[(c.year==y)&(c.schedule_or_class==s)&(c.measure==m)].value.iloc[0]
for y in range(2015,2026):
    try: print(y,'R',round(g(y,'R','kwh')/g(y,'R','customers_average')),'MMA',round(g(y,'MMA','kwh')/g(y,'MMA','customers_average')),'MMA GWh',round(g(y,'MMA','kwh')/1e6))
    except Exception as ex: print(y,ex)
print(c[(c.year==2025)&(c.measure=='kwh')].value.sum()/1e9)
m=pd.read_csv(A+'class_table_monthly.csv',low_memory=False); e=m[(m.level=='EIA sector')&m.month.str.startswith('2025')]; print(e.groupby(['code','measure']).value.agg(['size','sum']))
b=pd.read_csv(R+'B/monthly_billing_determinants_2009_2023.csv'); print(b.columns.tolist()); print(b.iloc[:,:].head(3))
t=pd.read_csv(A+'tariff_table.csv'); x=t[(t.schedule=='R')&(t.part=='distribution')]; print(x.sort_values(['effective_from','charge','season']).tail(24).to_string())
print(t[t.schedule.isin(['MGT LV'])&(t.part=='distribution')].tail(8).to_string())
