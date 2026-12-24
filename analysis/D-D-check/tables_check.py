"""Random rows of each parsed table looked up in the source text; every number in the row must be on one source line with the key."""
import csv,glob,random,re,collections
random.seed(20261224)
T="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/txt/";D="/home/user/community-energy-model-research/data/pepco-public/D/"
rd=lambda f:list(csv.DictReader(open(D+f))); c={}
def L(s):
    if s not in c: c[s]=[re.sub(r'\s+',' ',re.sub(r'(?<=\d),(?=\d)','',re.sub(r'(?<=\s)-(?=\s+[-\d($]|\s*$)','0',l))) for l in open(glob.glob(T+s[2:]+'_*.txt')[0],errors='replace')]
    return c[s]
def toks(l): return [t.strip('$()%') for t in l.split()]
def has(l,v):
    v=str(v)
    if v=='' : return True
    for t in toks(l):
        if t==v: return True
        try:
            if abs(float(t)-float(v))<1e-6: return True
        except ValueError: pass
    return False
def test(name,rows,key,vals,k=40):
    s=[rows[0],rows[-1]]+random.sample(rows,min(k,len(rows)-2)); bad=[]
    for r in s:
        if not any(all(x.lower() in l.lower() for x in key(r)) and all(has(l,r[v]) for v in vals) for l in L(r['source_id'])): bad.append({**r})
    print(name,'checked',len(s),'not matched',len(bad)); [print('    ',b) for b in bad[:5]]
R=rd('outage_events_by_feeder_2019_2026.csv'); test('events',R,lambda r:[r['event_id'],r['feeder'],r['date'],r['begin_time'],r['cause'][:10]],['customers_affected','customer_minutes','duration_min'],60)
R=rd('feeder_reliability_indices_2019_2026.csv'); test('indices',R,lambda r:[r['feeder'].lstrip('0')],['saifi','saidi_min','caidi_min','spc'],60)
R=[r for r in rd('dlc_devices_by_feeder_quarterly.csv') if r['feeder']!='UNKNOWN']; test('dlc feeder',R,lambda r:[r['substation'],r['feeder'].lstrip('0')],['devices_50pct','devices_75pct','devices_100pct'],60)
R=rd('dlc_devices_by_substation_quarterly.csv'); test('dlc sub',R,lambda r:[r['substation']],['devices_50pct','devices_75pct','devices_100pct'])
R=rd('der_additions_by_ward_substation_quarterly.csv'); test('der',R,lambda r:[r['area']] if r['area_type']!='substation' else [r['area'][:12]],['mw_added_in_quarter','number_added_in_quarter','number_added_year_to_date'],60)
R=rd('pv_peak_reduction_by_substation_annual.csv'); test('pv',R,lambda r:[r['area'][:14]],['peak_reduction_mw'])
R=rd('customers_sales_demand_monthly_2020_2026.csv'); mm='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(); test('market',R,lambda r:[mm[int(r['month'][5:])-1]+'-'+r['month'][2:4]],['value'],60)
R=rd('arrearage_disconnection_monthly_2023_2026.csv'); ks=[k for k in R[0] if k not in('year','month','source_id')]
LR=[dict(source_id=r['source_id'],v=r[k],k=k,m=r['month'],y=r['year']) for r in R for k in ks if r[k]!='']; test('arrears',LR,lambda r:[],['v'],60); print('   blanks',collections.Counter(k for r in R for k in ks if r[k]==''))
R=rd('payment_plans_by_ward_monthly.csv'); test('payment',R,lambda r:[r['ward'] if r['ward']!='All' else ''],['value'],60)
R=rd('ami_meters_quarterly.csv'); 
for k in('activated_ami','installed_ami','total_meters'): test('ami '+k,R,lambda r:[],[k],10)
R=rd('interconnected_solar_by_quadrant_monthly.csv'); print('intercon by date',[(m,sum(int(r['systems_listed']) for r in R if r['list_filed_month']==m),round(sum(float(r['kw_ac']) for r in R if r['list_filed_month']==m)/1000,1)) for m in sorted({r['list_filed_month'] for r in R})])
# device totals
R=rd('dlc_devices_by_feeder_quarterly.csv');S=rd('dlc_devices_by_substation_quarterly.csv')
for q in sorted({r['quarter'] for r in R}):
    f=lambda X:(sum(int(r[k]) for r in X if r['quarter']==q for k in('devices_50pct','devices_75pct','devices_100pct')),round(sum(float(r['est_shed_kw']) for r in X if r['quarter']==q)/1000,2))
    print(q,'feeder',f(R),'substation',f(S),'dup keys',sum(v>1 for v in collections.Counter((r['substation'],r['feeder']) for r in R if r['quarter']==q).values()))
