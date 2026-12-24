"""Community solar metered output: own look at source pages, totals, meter meaning, coverage, yield."""
import csv,re,glob,collections,statistics as st,random
T="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/txt/";D="/home/user/community-energy-model-research/data/pepco-public/"
P=open(glob.glob(T+'206954_*.txt')[0]).read().replace('‐','-').split('\f')
R=list(csv.DictReader(open(D+'D/community_solar_monthly_output_2018_2023.csv')))
g=lambda s:float(s) if s else 0.
print('rows',len(R),'sites',len({r['installation_no'] for r in R}),'site kWh',round(sum(g(r['site_meter_kwh']) for r in R)),'Pepco kWh',round(sum(g(r['pepco_meter_kwh']) for r in R)))
print('variance flag',collections.Counter(r['matches_printed_variance'] for r in R),'dup site-month',sum(v>1 for v in collections.Counter((r['installation_no'],r['billing_month']) for r in R).values()))
b=[(g(r['site_meter_kwh']),g(r['pepco_meter_kwh'])) for r in R]
print('both>0',sum(x>0 and y>0 for x,y in b),'site only',sum(x>0 and y<=0 for x,y in b),'pepco only',sum(x<=0 and y>0 for x,y in b),'both 0',sum(x<=0 and y<=0 for x,y in b),'negative',sum(x<0 or y<0 for x,y in b))
rt=[y/x for x,y in b if x>0 and y>0]; print('ratio pepco/site quantiles',[round(q,2) for q in st.quantiles(rt,n=10)],'within 5%',sum(abs(q-1)<.05 for q in rt),len(rt))
S=collections.defaultdict(lambda:[0,0])
for r in R: S[r['installation_no']][0]+=g(r['pepco_meter_kwh']);S[r['installation_no']][1]+=g(r['site_meter_kwh'])
r_=[v[0]/v[1] for v in S.values() if v[1]>0]; print('site-total ratio quantiles',[round(q,2) for q in st.quantiles(r_,n=10)])
m=collections.Counter(int(r['billing_month'][5:]) for r in R if r['billing_month']); 
print('seasonal mean Pepco kWh/kWac by month',{k:round(st.median([g(r['pepco_meter_kwh'])/float(r['ac_kw_from_interconnection_list']) for r in R if r['ac_kw_from_interconnection_list'] and r['billing_month'][5:]==f'{k:02d}' and g(r['pepco_meter_kwh'])>0])) for k in range(1,13)})
Y=collections.defaultdict(dict)
for r in R:
    if r['ac_kw_from_interconnection_list'] and g(r['pepco_meter_kwh'])>0: Y[(r['installation_no'],r['billing_month'][:4],float(r['ac_kw_from_interconnection_list']))][r['billing_month']]=g(r['pepco_meter_kwh'])
f=sorted(sum(v.values())/k[2] for k,v in Y.items() if len(v)==12); print('full Pepco-meter site-years',len(f),[round(q) for q in st.quantiles(f,n=10)],'sites',len({k[0] for k,v in Y.items() if len(v)==12}),'implausible >1700 or <600',sum(x>1700 or x<600 for x in f))
fa=collections.defaultdict(list)
for k,v in Y.items():
    if len(v)==12: fa[k[1]].append(sum(v.values())/k[2])
print({y:(len(v),round(st.median(v))) for y,v in fa.items()})
for p in (82,83,95,277,459): print('---- page',p); print('\n'.join(re.sub(r'\b\d{1,5} (?=[A-Z0-9])','# ',l)[:200] for l in P[p-1].split('\n') if l.strip())[:1500])
