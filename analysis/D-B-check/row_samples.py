import csv,re,random
random.seed(11)
exec(open('chk.py').read().split('files=')[0])
random.seed(11)
def lines(k,vals):
    p=P[k[0]][k[1]-1]
    for l in p.split('\n'):
        if any(re.search(r'(?<![\d,.])'+re.escape(v)+r'(?![\d,])',l) for v in vals): yield re.sub(' {2,}',' ',l)[:330]
for f,c,n in (('annual_class_sales_customers_2014_2023','kwh',4),('billing_determinants_blocks_rad_2021_2022','value',7),('class_peak_demands_2018_2021','kw_at_power_supply',7),('monthly_average_use_by_class_2017_2026','value',7),('monthly_sales_actual_weather_corrected_2018_2023','kwh',7),('rad_customers_2016_2026_and_delivery_sales_2021_2026','value',7),('substation_peak_load_by_ward_2017_2032','peak_mva',7)):
    R=[r for r in csv.DictReader(open(D+f+'.csv')) if r[c] not in('0','')]
    print('#####',f)
    for r in [R[0],R[-1]]+random.sample(R,n):
        v=float(r[c]); t=[f'{int(v):,}'] if v==int(v) and '.' not in r[c] else [r[c]]
        L=list(lines((r['source_id'],int(r['source_page'])),t)); print(list(r.values())); [print('    ',x) for x in L[:2]]
