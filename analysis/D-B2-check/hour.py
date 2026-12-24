import csv,collections
R='/home/user/community-energy-model-research/data/pepco-public/'
d=collections.defaultdict(float);h=collections.defaultdict(dict)
for r in csv.DictReader(open(R+'B2/residential_and_mma_kwh_by_hour_2014_2016.csv')):
    d[r['class'],r['year'],r['season']]+=float(r['kwh']);h[r['class'],r['year'],r['season']][int(r['hour_ending'])]=float(r['kwh'])
for k in sorted(d): v=h[k];print(k,round(d[k]/1e6,1),'ratio max/min',round(max(v.values())/min(v.values()),2),'peak hr',max(v,key=v.get),'n',len(v))
rows=list(csv.DictReader(open(R+'B/monthly_billing_determinants_2009_2023.csv')))
print(rows[0].keys());print(rows[0])
