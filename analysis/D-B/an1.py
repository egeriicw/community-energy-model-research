import csv,collections,sys
D='/home/user/community-energy-model-research/data/pepco-public/B/monthly_billing_determinants_2009_2023.csv'
c=collections.Counter();v=collections.defaultdict(float)
for r in csv.DictReader(open(D)):
    c[r['metric'],r['section'],r['rate_schedule']]+=1
    v[r['metric'],r['section'],r['rate_schedule'],int(r['year']),int(r['month'])]=float(r['value'])
for k,n in c.items(): print(k,n)
S='Detailed Residential Class'
sec=[k[1] for k in c]
def s(me,l,y): return sum(x for (a,b,cc,yy,m),x in v.items() if a==me and cc==l and yy==y)
for y in range(2009,2023):
    row=[y]
    for l in ('Pepco DC Residential All Electric Svc','Pepco DC Residential Service','Pepco DC Residential All Electric Svc - RAD','Pepco DC Residential Svc - RAD','Pepco DC Master Metered Account'):
        cu=s('customers',l,y);k=s('kwh',l,y); row+= [round(cu/12),round(k/cu*12) if cu else 0]
    print(row)
print('sec check: AE+Res+TM+PIV vs total 2022', s('customers','Total Detailed Residential',2022), s('customers','Pepco DC Residential Svc',2022))
print([ (m, round(v['kwh',S,'Pepco DC Residential All Electric Svc',2022,m]/max(1,v['customers',S,'Pepco DC Residential All Electric Svc',2022,m]))) for m in range(1,13)])
print([ (m, round(v['kwh',S,'Pepco DC Residential Service',2022,m]/max(1,v['customers',S,'Pepco DC Residential Service',2022,m]))) for m in range(1,13)])
