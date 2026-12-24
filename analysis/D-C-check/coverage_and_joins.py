"""Coverage of the 670 map feeders against other DC feeder lists, and ward/substation joins. Usage: coverage_and_joins.py load_0.csv REPO xborder.csv"""
import csv,sys,re,collections as C
rd=lambda p:list(csv.DictReader(open(p,encoding='utf-8-sig')))
R=[r for r in rd(sys.argv[1]) if r['State']=='DC'];ALL=rd(sys.argv[1]);D=sys.argv[2]+'/data/pepco-public/'
z=lambda s:s.lstrip('0')
M={z(r['FEEDERID']):r for r in R};MD={z(r['FEEDERID']) for r in ALL if r['State']!='DC'}
print('DC',len(M),'4kV',sum(r['Voltage_kV']=='4.33' for r in R),'ids lengths',C.Counter(len(r['FEEDERID']) for r in R),'dup across states',len(set(M)&MD))
xb={z(r['FEEDERID']) for r in rd(sys.argv[3])};print('xborder',len(xb),'in DC',len(xb&set(M)),'in MD rows',len(xb&MD))
num=lambda s:(re.search(r'Sub\.? ?(\d+)',s) or [0,None])[1]
A=[r for r in rd(D+'A/feeder_substation_crosswalk.csv')]
for lab,rows in (('A all',A),('A last_year>=2023',[r for r in A if int(r['last_year'])>=2023])):
    k={z(r['feeder']):r for r in rows};i=set(k)&set(M);print(lab,len(k),'in map DC',len(i),'in map MD',len(set(k)&MD),'neither',len(set(k)-set(M)-MD),'sub agree',sum(num(M[f]['Substation'])==k[f]['substation_no'] for f in i if num(M[f]['Substation'])),'/',sum(1 for f in i if num(M[f]['Substation'])))
    print('  neither, by last year',sorted(C.Counter(k[f]['last_year'] for f in set(k)-set(M)-MD).items()),'4kV-like',sum(len(f)<5 for f in set(k)-set(M)-MD))
    print('  disagree',[(f,M[f]['Substation'],k[f]['substation_no'],k[f]['last_year']) for f in i if num(M[f]['Substation']) and num(M[f]['Substation'])!=k[f]['substation_no']][:30])
F=rd(D+'D/feeder_master.csv');k={z(r['feeder']):r for r in F};i=set(k)&set(M);print('D master',len(k),'in DC map',len(i),'in MD map',len(set(k)&MD),'neither',len(set(k)-set(M)-MD))
rec={f for f in k if (k[f]['last_year_with_outage'] or '0')>='2025'};n=rec-set(M)-MD;print('D recent',len(rec),'in DC',len(rec&set(M)),'MD',len(rec&MD),'neither',len(n),sorted(n)[:60])
c={f for f in i if k[f]['customers_latest']};print('customers join',len(c),sum(float(k[f]['customers_latest']) for f in c),'radial',sum(M[f]['Transformer']!='Network' for f in c))
W={z(r['feeder_id']):r for r in rd(D+'C/map-derived/dc_feeder_ward_shares.csv')}
w=[f for f in i if k[f]['main_ward']];print('ward agree',sum(W[f]['main_ward']==k[f]['main_ward'] for f in w),'/',len(w));w2=[f for f in w if float(W[f]['main_ward_share'])>=.8 and float(k[f]['main_ward_share'] or 0)>=.8];print('  both >=80%',sum(W[f]['main_ward']==k[f]['main_ward'] for f in w2),'/',len(w2))
v=[(z(r['feeder']),r['ward']) for r in rd(D+'A/feeder_ward_from_vegetation_schedules.csv')];vs=C.defaultdict(set);[vs[a].add(b) for a,b in v];u=[f for f in vs if f in W];print('veg ward: main ward in set',sum(W[f]['main_ward'] in vs[f] for f in u),'/',len(u))
u5=[f for f in vs if f in W];print('  veg ward touches >=5% of line',sum(any(float(W[f]['share_ward_'+x])>=.05 for x in vs[f] if x in '12345678') for f in u5))
print('outside DC >5%',sum(float(r['share_outside_dc'])>.05 for r in W.values()),'of which xborder',sum(float(r['share_outside_dc'])>.05 and f in xb for f,r in W.items()),'xborder with <=5% outside',sum(float(W[f]['share_outside_dc'])<=.05 for f in xb&set(W)))
g=C.defaultdict(lambda:[0,0]);
for f,r in M.items():
    p=float(r['Feeder_NormRating_MVA'])-float(r['Feeder_Capacity_MW'])
    if f in c and M[f]['Transformer']!='Network': g['r'][0]+=p;g['r'][1]+=float(k[f]['customers_latest'])
print('radial kW per customer',g['r'][0]*1000/g['r'][1])
