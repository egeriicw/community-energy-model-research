import csv,collections
D='/home/user/community-energy-model-research/data/pepco-public/'
rd=lambda f:list(csv.DictReader(open(D+f)))
A=collections.defaultdict(dict)
for r in rd('D/customers_sales_demand_monthly_2020_2026.csv'):
    if r['measure']=='mwh' and r['supply']=='all': A[r['month'][:4]][r['customer_class']]=A[r['month'][:4]].get(r['customer_class'],0)+float(r['value'])/1e3
B=collections.defaultdict(dict)
for r in rd('B/annual_class_sales_customers_2014_2023.csv'): B[r['year']][r['rate_schedule']]=float(r['kwh'])/1e6 if r['kwh'] else 0
W=collections.defaultdict(lambda:collections.defaultdict(float))
for r in rd('B/monthly_sales_actual_weather_corrected_2018_2023.csv'): W[(r['series'],r['year'])][r['class_code']]+=float(r['kwh'])/1e6
E=collections.defaultdict(lambda:collections.defaultdict(float))
for r in rd('E/eia861_pepco_dc_2020_2025.csv'):
    if 'Sales' in r['measure'] and r['column']=='Megawatthours': E[r['year']][(r['sheet'],r['part'],r['service_type'],r['measure'].split(' /')[0])]+=float(r['value'] or 0)/1e3
EM=collections.defaultdict(lambda:collections.defaultdict(float))
for r in rd('E/eia861m_pepco_dc_monthly_sales_customers.csv'):
    if r['measure']=='Sales': EM[r['year']][(r['sector'],r['service_type'])]+=float(r['value'] or 0)/1e3
for y in sorted(A): print(y,'market report',{k:round(v) for k,v in A[y].items()},'| rate-case',round(sum(v for k,v in B[y].items() if k.lower()!='total')) if B[y] else '')
print(B['2023']); print({k:{a:round(b) for a,b in v.items()} for k,v in W.items() if k[1] in('2022',)})
for y in sorted(E): print(y,{k:round(v) for k,v in E[y].items()})
for y in sorted(EM): print(y,{k:round(v) for k,v in EM[y].items()})
print('--- EIA bundled+delivery v market report v rate case total')
for y in sorted(E): print(y,round(E[y][('States','A','Bundled','TOTAL')]+E[y][('States','C','Delivery','TOTAL')]),round(A[y]['total']),round(W[('Actual Sales',y)]['DC_TOTAL']) if ('Actual Sales',y) in W else '')
import itertools
m={};k={}
for r in rd('D/customers_sales_demand_monthly_2020_2026.csv'):
    if r['measure']=='mwh' and r['supply']=='all': k[(r['month'],r['customer_class'])]=float(r['value'])/1e3
for r in rd('B/monthly_sales_actual_weather_corrected_2018_2023.csv'):
    if r['series']=='Actual Sales': m[(f"{r['year']}-{int(r['month']):02d}",r['class_code'])]=float(r['kwh'])/1e6
ms=sorted({a for a,b in m if (a,'total') in k}); C=['DCMMA','DCGSND','DCGSLV','DCGTLV','DCMGTLV','DCGT3A','DCGT3B','DCMET','DCSL','DCTS','DCTN','TEMP']
print('months',ms[0],ms[-1],len(ms))
for nm,cs in(('RES',['DCRES','DCRAD']),('RES+MMA',['DCRES','DCRAD','DCMMA'])):
    print(nm,'sum model',round(sum(m.get((x,c),0) for x in ms for c in cs)),'market res',round(sum(k[(x,'residential')] for x in ms)))
res=[]
for n in range(6,13):
    for s in itertools.combinations(C,n):
        d=[sum(m.get((x,c),0) for c in s)-k[(x,'non_residential')] for x in ms]; res.append((sum(z*z for z in d)**.5/len(ms)**.5,round(sum(d)),sorted(set(C)-set(s))))
for r in sorted(res,key=lambda z:z[0])[:5]: print(r)
print('gap by month (rate case total - market total, GWh)',[(x,round(m[(x,'DC_TOTAL')]-k[(x,'total')])) for x in ms])
