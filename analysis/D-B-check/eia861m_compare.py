import csv,openpyxl,statistics as st
D='/home/user/community-energy-model-research/data/pepco-public/B/'
K={}
for r in csv.DictReader(open(D+'monthly_billing_determinants_2009_2023.csv')):
    if r['section']=='Rate Schedule': K[int(r['year']),int(r['month']),r['metric'],r['rate_schedule']]=float(r['value'])
E={}
for f,s in (('eia/hs2010.xlsx','Monthly-States'),('eia/hs1990.xlsx','Monthly')):
    for r in openpyxl.load_workbook(f,read_only=True,data_only=True)[s].iter_rows(values_only=True):
        if r[2]=='DC': E[int(r[0]),int(r[1])]=dict(res=r[5],com=r[9],tr=r[17],tot=(r[21] if '2010' in f else r[25]),rc=r[6],st=r[3])
print(E[2009,1],E[2022,7])
import collections
A=collections.defaultdict(list);rows=[]
for (y,m),e in sorted(E.items()):
    if (y,m,'kwh','Total Retail') not in K: continue
    b=K[y,m,'kwh','Total Retail']/1e3; br=K[y,m,'kwh','Total Residential']/1e3; r=K[y,m,'kwh','Pepco DC Residential Svc']/1e3
    A[y].append((b,e['tot'],br,e['res'],r,K[y,m,'customers','Total Residential'],e['rc'],K[y,m,'customers','Pepco DC Residential Svc']))
    rows.append((y,m,b/e['tot']-1,br/e['res']-1,r/e['res']-1))
for y,v in A.items():
    s=[sum(x[i] for x in v) for i in range(8)]
    rr=[x for x in rows if x[0]==y]
    print(y,len(v),'tot %.0f eia %.0f %+.2f%%'%(s[0]/1e3,s[1]/1e3,100*(s[0]/s[1]-1)),'res+mma %+.2f%% R only %+.2f%%'%(100*(s[2]/s[3]-1),100*(s[4]/s[3]-1)),'worst mo tot %+.1f%% res %+.1f%%'%(100*max((x[2] for x in rr),key=abs),100*max((x[3] for x in rr),key=abs)),'cust B07 r+mma %.0f R %.0f EIA %.0f'%(s[5]/len(v),s[7]/len(v),s[6]/len(v)))
for i,n in ((2,'total'),(3,'res')):
    q=sorted(abs(x[i]) for x in rows);print(n,'months',len(q),'median abs',q[len(q)//2],'p90',q[int(.9*len(q))],'max',q[-1],'within0.5%',sum(z<.005 for z in q),'within5%',sum(z<.05 for z in q))
print([(x[0],x[1],round(100*x[2],1),round(100*x[3],1)) for x in sorted(rows,key=lambda x:-abs(x[2]))[:25]])
print([(x[0],x[1],round(100*x[3],1)) for x in sorted(rows,key=lambda x:-abs(x[3]))[:15]])
