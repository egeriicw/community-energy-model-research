import csv,math
D='/home/user/community-energy-model-research/data/pepco-public/B/'
from statistics import NormalDist as N
Ph=N().cdf
B={(int(r['year']),int(r['month']),r['determinant']):float(r['value']) for r in csv.DictReader(open(D+'billing_determinants_blocks_rad_2021_2022.csv')) if r['rate_schedule']=='R'}
def lim(mu,s,k): return math.exp(mu+s*s/2)*Ph((math.log(k)-mu-s*s)/s)+k*(1-Ph((math.log(k)-mu)/s))
print('2022 month mean, E[min(X,400)], implied sigma, implied median, share<=400')
for y in (2021,2022):
  for m in range(1,13):
    c=B[y,m,'Customers'];f=B[y,m,'1st 400 kWh']/c;t=f+B[y,m,'Excess kWh']/c
    lo,hi=.05,3
    for _ in range(60):
        s=(lo+hi)/2
        if lim(math.log(t)-s*s/2,s,400)>f: lo=s
        else: hi=s
    mu=math.log(t)-s*s/2; print(y,m,round(t),round(f),round(s,2),round(math.exp(mu)),round(Ph((math.log(400)-mu)/s),2),'RAD/nonRAD avg',round(B[y,m,'RAD kWh']/B[y,m,'RAD Customers']),round(B[y,m,'Non-RAD kWh']/B[y,m,'Non-RAD Customers']))
