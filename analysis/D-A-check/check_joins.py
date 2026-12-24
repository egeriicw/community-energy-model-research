"""usage: python3 -I check_joins.py DATA_ROOT : joins of lane A to lanes C and D, identifier stability"""
import csv,re,sys,collections as C,statistics as st
P=sys.argv[1]; rd=lambda n:list(csv.DictReader(open(f'{P}/{n}.csv')))
z=lambda f:f.lstrip('0')
a={r['feeder']:r for r in rd('A/feeder_substation_crosswalk')}
raw=rd('D/feeder_master');dm={z(r['feeder']):r for r in raw};print('D rows',len(raw),'unique',len(dm))
cr=rd('C/map-derived/dc_feeders_2026');c={z(r['feeder_id']):r for r in cr};print('C rows',len(cr),'unique',len(c), 'A',len(a))
def no(s):
    m=re.search(r'(?:Sub\.|Sta\.)\s*(\w+)',s); return m.group(1) if m else s
print(C.Counter(r['substation'] for r in cr).most_common(60))
def cmp(n,x,y,fx,fy):
    k=set(x)&set(y);ok=[f for f in k if fx(x[f])==fy(y[f])];bl=[f for f in k if not fy(y[f]) or not fx(x[f])]
    print(n,'common',len(k),'agree',len(ok),'blank',len(bl),'only left',len(set(x)-set(y)),'only right',len(set(y)-set(x)))
    mm=sorted((f,fx(x[f]),x[f].get('status',''),x[f].get('last_year',''),fy(y[f])) for f in k if f not in ok and f not in bl);print('   mismatches',len(mm),mm[:70])
    return k
cmp('A-D',a,dm,lambda r:r['substation_no'],lambda r:r['substation_number'])
cmp('A-C',a,c,lambda r:r['substation_no'],lambda r:no(r['substation']))
cmp('D-C',dm,c,lambda r:r['substation_number'],lambda r:no(r['substation']))
only=set(a)-set(c);print('A not in C by status/last year',C.Counter((a[f]['last_year']>='2023',len(re.sub(r"\D",'',f))) for f in only))
print('  A-only recent',sorted(f for f in only if a[f]['last_year']>='2023'))
print('  C-only', sorted(set(c)-set(a))[:80]); print('  C not in A or D',len(set(c)-set(a)-set(dm)),' union A,D,C',len(set(a)|set(dm)|set(c)))
print('  suffix A',[f for f in a if re.search('[A-Z]',f)],'C',[f for f in c if re.search('[A-Z]',f)],'D',[f for f in dm if re.search('[A-Z]',f)])
for s in C.Counter(r['status'] for r in a.values()): 
    k=[f for f in a if a[f]['status']==s and f in c]; print('  status',s,len([f for f in a if a[f]['status']==s]),'in C',len(k),'agree',sum(a[f]['substation_no']==no(c[f]['substation']) for f in k))
r25=[f for f in a if a[f]['last_year']>='2023'];print('A last_year>=2023',len(r25),'in C',sum(f in c for f in r25))
# stability across years from evidence (excluding equipment-team lists)
e=C.defaultdict(lambda:C.defaultdict(set))
for r in rd('A/feeder_substation_evidence'):
    if r['evidence']!='equipment-team list': e[r['feeder']][r['report_or_data_year']].add(r['substation_no'])
m=[f for f in e if len(e[f])>=2];s=[f for f in m if len(set.union(*e[f].values()))==1];lg=[f for f in e if e[f] and int(max(e[f]))-int(min(e[f]))>=5]
print('feeders with 2+ years',len(m),'one substation',len(s),'5+yr span',len(lg)); print('  not single:',[(f,{y:sorted(v) for y,v in sorted(e[f].items())}) for f in m if f not in s])
# 2025 peak vs current map rating
pk={r['substation_no']:float(r['peak_mva']) for r in rd('A/substation_peak_history') if r['source_id']=='ACR2026' and r['year']=='2025' }
fc={(r['substation_no'],r['year']):float(r['forecast_mva']) for r in rd('A/substation_peak_forecast') if r['source_id']=='ACR2026'}
for r in rd('C/map-derived/dc_substations_2026'):
    n=no(r['substation']); 
    if n in pk and '4kV' not in r['substation']: R=float(r['substation_normal_rating_mva'] or 0); print(r['substation'],R,'2025 peak',pk[n],f'{100*pk[n]/R:.0f}%' if R else '','map peak',r['implied_substation_peak_mw'],'2026/27 fc',fc.get((n,'2026')),fc.get((n,'2027')),'2035',fc.get((n,'2035')))
print('sum map rated',sum(float(r['feeder_normal_rating_mva'] or 0) for r in cr))
# customers A vs D
x=[(float(r['annual_report_dc_customers']or 0)+float(r['annual_report_md_customers'] or 0),float(r['customers_latest'])) for r in raw if r['annual_report_dc_customers'] and r['customers_latest']]
print('customers printed v inferred',len(x),'within 5%',sum(abs(q/p-1)<=.05 for p,q in x if p),'10%',sum(abs(q/p-1)<=.1 for p,q in x if p))
# peaks restated / customers restated
for n,col in (('A/substation_peak_history','peak_mva'),('A/substation_customers','total')):
    d=C.defaultdict(set);k=C.Counter()
    for r in rd(n): d[r['substation_no'],r['note'],r['year']].add(r[col]);k[r['substation_no'],r['note'],r['year']]+=1
    print(n,'in 2+ reports',sum(v>1 for v in k.values()),'restated',[(q,v) for q,v in d.items() if len(v)>1], 'notes',{(q[0],q[1]) for q in d if q[1]})
