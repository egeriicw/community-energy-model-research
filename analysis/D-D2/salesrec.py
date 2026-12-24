import csv,collections,itertools,statistics as st
R='/home/user/community-energy-model-research/data/pepco-public/'
M=collections.defaultdict(dict)
for x in csv.DictReader(open(R+'D/customers_sales_demand_monthly_2020_2026.csv')):
    if x['measure']=='mwh': M[x['month']][x['customer_class'],x['supply']]=float(x['value'] or 0)/1e3
B=collections.defaultdict(dict)
for x in csv.DictReader(open(R+'B/monthly_sales_actual_weather_corrected_2018_2023.csv')):
    if x['series']=='Actual Sales': B[f"{x['year']}-{int(x['month']):02d}"][x['class_code']]=float(x['kwh'])/1e6
D=collections.defaultdict(dict)
for x in csv.DictReader(open(R+'B/rad_customers_2016_2026_and_delivery_sales_2021_2026.csv')):
    if x['measure'].endswith('kwh') and x['month'].isdigit(): D[f"{x['year']}-{int(x['month']):02d}"][x['measure']]=float(x['value'] or 0)/1e6
ks=[k for k in sorted(M) if k in B]
print(len(ks),ks[0],ks[-1])
def cor(a,b): return st.correlation(a,b)
res=lambda k:B[k]['DCRES']+B[k]['DCRAD']+B[k]['DCRTM']
for lag in(0,1):
    p=[(M[b]['residential','all'],res(a)) for a,b in (zip(ks,ks[lag:]))]
    print('lag',lag,'res corr',cor(*zip(*p)))
    p=[(M[b]['total','all'],B[a]['DC_TOTAL']) for a,b in (zip(ks,ks[lag:]))]
    print('   total corr',cor(*zip(*p)))
for y in('2020','2021','2022','2023'):
    q=[k for k in ks if k[:4]==y]
    print(y,len(q),'mkt',round(sum(M[k]['total','all'] for k in q),1),'billed',round(sum(B[k]['DC_TOTAL'] for k in q),1),'res gap',round(sum(res(k)-M[k]['residential','all'] for k in q),1),'nonres gap',round(sum(B[k]['DC_TOTAL']-res(k)-M[k]['non_residential','all'] for k in q),1))
print('monthly nonres gap',[round(B[k]['DC_TOTAL']-res(k)-M[k]['non_residential','all'],1) for k in ks])
cl=['DCMMA','DCGSND','DCGSLV','GS3A','TEMP','DCTN','DCGTLV','DCMGTLV','DCGT3A','DCGT3B','DCMET','DCSL','DCTS']
nr={k:B[k]['DC_TOTAL']-res(k) for k in ks}
out=[]
for r in range(0,9):
    for c in itertools.combinations(cl,r):
        e=[nr[k]-sum(B[k][i] for i in c)-M[k]['non_residential','all'] for k in ks]
        out.append((sum(abs(x) for x in e)/len(e),st.mean(e),st.pstdev(e),c))
out.sort(key=lambda z:z[0])
for o in out[:14]: print([round(x,1) for x in o[:3]],o[3])
print('--- D series'); 
for y in ('2021','2022','2023','2024','2025'):
    q=[k for k in D if k[:4]==y]; print(y,len(q),round(sum(sum(D[k].values()) for k in q),1),{m:round(sum(D[k].get(m,0) for k in q)) for m in D[q[0]]})
