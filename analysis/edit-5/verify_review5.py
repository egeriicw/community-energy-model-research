"""Edit 5: independent rerun of review 5's unchecked figures. python3 -I analysis/edit-5/verify_review5.py
Own code, not a copy of analysis/review-5. feeder_table.csv and substation_table.csv are local only (.gitignore)."""
import csv, math, random, statistics as st
from collections import defaultdict
R='/home/user/community-energy-model-research/data/pepco-public/'
rd=lambda p:list(csv.DictReader(open(R+p,encoding='utf-8-sig')))
f=lambda x:float(x) if x not in('',None) else None
# --- 1. G10 rivals. Peaks and customers from the PUBLIC long table; transformer capacity from the PUBLIC FERC file
L={}
for r in rd('atlas/substation_long.csv'):
    if r['voltage_class']=='13 kV': L[(r['substation_no'],r['year'],r['measure'])]=f(r['value'])
print('measures',sorted({k[2] for k in L}))
def peak(s,y): return next((L[k] for k in ((s,y,m) for m in {k[2] for k in L} if 'peak' in m) if k in L),None)
S=[s for s in sorted({k[0] for k in L}) if (peak(s,'2025') or 0)>5 and (L.get((s,'2025','customers_residential')) or 0)>0]
Y={s:peak(s,'2025') for s in S}
Rc={s:L[(s,'2025','customers_residential')] for s in S}; Cc={s:L[(s,'2025','customers_commercial')] for s in S}
cap=defaultdict(float)
rows=[r for r in rd('E/ferc_form1_substations_2019_2020.csv') if r['report_year']=='2020' and r['function'].lower().startswith('dist') and 13<=(f(r['secondary_kv']) or 0)<=14]
for r in rows: cap[r['substation_no']]+=f(r['capacity_mva']) or 0
nf=defaultdict(int); name={}
for r in rd('atlas/feeder_table.csv'):
    if r['status'].startswith('active') and r['voltage_class']=='13 kV': nf[r['substation_no']]+=1; name[r['substation_no']]=r['substation_name']
def solve(A,b):                      # normal equations, Gaussian elimination
    n=len(A[0]); M=[[sum(a[i]*a[j] for a in A) for j in range(n)]+[sum(a[i]*y for a,y in zip(A,b))] for i in range(n)]
    for i in range(n):
        p=max(range(i,n),key=lambda k:abs(M[k][i])); M[i],M[p]=M[p],M[i]
        for k in range(n):
            if k!=i:
                q=M[k][i]/M[i][i]; M[k]=[a-q*c for a,c in zip(M[k],M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]
def loo(X,keys):
    out={}
    for s in keys:
        k=[t for t in keys if t!=s]; b=solve([X[t] for t in k],[Y[t] for t in k]); out[s]=abs(sum(u*v for u,v in zip(b,X[s]))/Y[s]-1)*100
    return out
rules={'average':{s:[1] for s in S},'customers+const':{s:[1,Rc[s],Cc[s]] for s in S},'customers, no const':{s:[Rc[s],Cc[s]] for s in S},
 'transformer capacity x factor':{s:[cap[s]] for s in S if cap.get(s)},'13 kV feeders x factor':{s:[nf[s]] for s in S}}
Eall={}
for lab,drop in {'all':set(),'without Harvard and Naval Research Lab':{'13','168'}}.items():
    print('---',lab)
    for k,X in rules.items():
        ks=[s for s in S if s in X and s not in drop]; e=loo(X,ks); print(f'  {k:32s} n={len(ks)} median {st.median(e.values()):.1f} mean {st.mean(e.values()):.1f}')
        if not drop: Eall[k]=e
ly=[abs(peak(s,'2024')/Y[s]-1)*100 for s in S]; print('last year median',round(st.median(ly),1))
random.seed(5)
def gain(a,b):
    ks=[s for s in Eall[a] if s in Eall[b]]; d=sorted(st.median(Eall[a][s] for s in B)-st.median(Eall[b][s] for s in B) for B in ([random.choice(ks) for _ in ks] for _ in range(5000))); return round(d[250],1),round(d[4750],1)
print('90% interval, average minus customers',gain('average','customers+const'),'; customers minus feeders',gain('customers+const','13 kV feeders x factor'))
print('capacity by substation',{s:cap.get(s) for s in S})
# --- 2. Peak moves over a year above 20% (transfer candidates)
print('moves 2024-25 >20%',{(s,name.get(s)):(peak(s,'2024'),Y[s]) for s in S if abs(Y[s]/peak(s,'2024')-1)>.2})
# --- 3. Loss share of the gap to Brattle 2024 (Q5a Check: site 1,839 MW; Brattle about 2,110-2,140)
for x in(1.0467,1.057): print('loss factor',x,'closes',[round(1839*(x-1)/(g-1839),2) for g in(2110,2115,2140)])
# --- 4. Two use blocks: three curves matching January 2022
b={r['determinant']:f(r['value']) for r in rd('B/billing_determinants_blocks_rad_2021_2022.csv') if r['rate_schedule']=='R' and r['year']=='2022' and r['month']=='1'}
C=b['Customers']; m=b['Total kWh']/C; c4=b['1st 400 kWh']/C; print('Jan 2022 mean',round(m),'mean capped at 400',round(c4), 'determinants',list(b))
Phi=lambda z:.5*math.erfc(-z/math.sqrt(2))
def ln(m,c):
    a,z=.05,3
    for _ in range(80):
        s=(a+z)/2; mu=math.log(m)-s*s/2; q=(math.log(400)-mu)/s; e=m*Phi(q-s)+400*(1-Phi(q)); a,z=(s,z) if e>c else (a,s)
    return 1-Phi(q)
def gam(m,c):
    def parts(k):
        t=m/k; n=4000; h=400/n; g=lambda x:math.exp((k-1)*math.log(x)-x/t-k*math.log(t)-math.lgamma(k))
        xs=[(i+.5)*h for i in range(n)]; p=[g(x)*h for x in xs]; F=sum(p); return sum(x*q for x,q in zip(xs,p))+400*(1-F),1-F
    a,z=1.0,10
    for _ in range(50):
        k=(a+z)/2; e,t=parts(k); a,z=(k,z) if e<c else (a,k)
    return t
print('share of homes above 400 kWh: lognormal',round(ln(m,c4),3),'gamma',round(gam(m,c4),3),'10% zero + lognormal',round(.9*ln(m/.9,c4/.9),3))
# --- 5. Heating, enrolment, tariff
q={(r['class_code'],r['month']):r for r in rd('B/load_research_2014_residential_apartments.csv')}
print('2014 classes',sorted({k[0] for k in q})); print('Jan peak kW per customer',{k[0]:(r['coincident_peak_kw_per_customer'],r['system_peak_time']) for k,r in q.items() if k[1]=='1'})
dv=defaultdict(float)
for r in rd('D/dlc_devices_by_substation_quarterly.csv'): dv[r['quarter']]+=sum(f(r[c]) or 0 for c in('devices_50pct','devices_75pct','devices_100pct'))
print('devices',dict(dv))
t=[r for r in rd('atlas/tariff_table.csv') if r['schedule']=='R' and r['part']=='distribution' and r['effective_from']=='2025-01-01']; v={(r['charge'],r['season']):f(r['value']) for r in t}
g=v[('customer charge','all year')]+400*v[('energy, first 400 kWh','all year')]; su,wi=(g+214*v[('energy, above first block',s)] for s in('summer','winter')); print('ladder 614 kWh',round(wi,2),round(su,2),round((5*su+7*wi)/12,2))
gap=sorted({(r['period_start'],r['period_end']) for r in rd('E/sos_generation_rates_2014_2027.csv') if r['schedule']=='R' and r['charge'].startswith('energy, above')}); print('R supply periods',gap)
# --- 6. Units and class totals
print('home factor GWh',[round(x*9205*376497/1e6) for x in(.76,.80,.83)])
a={(r['year'],r['schedule_or_class'],r['measure']):f(r['value']) for r in rd('atlas/class_table_annual.csv')}
for s in('R','MMA'): print(s,'2025 kWh per customer',round(a[('2025',s,'kwh')]/a[('2025',s,'customers_average')]),'GWh',round(a[('2025',s,'kwh')]/1e6))
rs=sum(v for (s,y,mm),v in L.items() if y=='2025' and mm=='customers_residential'); print('13 kV residential sum',rs,'R customers',a[('2025','R','customers_average')],'enrolled share',round(23354/a[('2025','R','customers_average')],3))
mb=[r for r in rd('B/monthly_billing_determinants_2009_2023.csv') if r['metric']=='customers' and r['year']=='2017']; av=defaultdict(list)
for r in mb: av[r['rate_schedule']].append(f(r['value']))
print({k:round(st.mean(x)) for k,x in av.items() if 'Resid' in k or 'Master' in k})
print('curve / EIA 2025',round(9960.7/10237.9,3))
