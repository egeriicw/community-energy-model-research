import csv,collections
B='/home/user/community-energy-model-research/data/pepco-public/'
r=list(csv.DictReader(open(B+'B2/master_metered_accounts_units_and_usage.csv')))
n=len(r);k=lambda x:int(x['avg_monthly_kwh_per_unit'])
c=collections.Counter()
for x in r: c['<100' if k(x)<100 else str(k(x))]+=1
d=list(csv.DictReader(open(B+'B2/master_metered_units_by_usage_band_2014_2016.csv')))
for y in('2014','2015','2016'):
    e=0
    for z in d:
        if z['year']==y and z['avg_monthly_kwh_per_unit'][0]!='>': e+=abs(100*c[z['avg_monthly_kwh_per_unit']]/n-float(z['percent_of_units']))
    print(y,'abs diff of account shares vs printed',round(e,1),'<100 accounts',100*c['<100']/n)
m=list(csv.DictReader(open(B+'B/monthly_billing_determinants_2009_2023.csv')))
l=list(csv.DictReader(open(B+'B2/large_customer_monthly_kwh_2016.csv')))
M='jan feb mar apr may jun jul aug sep oct nov dec'.split()
for c1,nm in(('GT-LV','Pepco DC Time Meter GS-Low Voltage'),('GT-3A','Pepco DC Time Meter GS-Primary Svc')):
    for i,mo in enumerate(M,1):
        a=sum(float(x['kwh_'+mo] or 0) for x in l if x['rate_schedule']==c1)
        b=[float(x['value']) for x in m if x['year']=='2016' and x['month']==str(i) and x['metric']=='kwh' and x['section']=='Rate Schedule' and x['rate_schedule']==nm][0]
        cu=[x['value'] for x in m if x['year']=='2016' and x['month']==str(i) and x['metric']=='customers' and x['section']=='Rate Schedule' and x['rate_schedule']==nm][0]
        na=sum(1 for x in l if x['rate_schedule']==c1 and x['kwh_'+mo]!='')
        print(c1,mo,round(a/1e6,1),round(b/1e6,1),round(a/b,3),na,cu)
