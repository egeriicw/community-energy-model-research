import csv,collections,re,statistics as st,datetime as dt
D="/home/user/community-energy-model-research/data/pepco-public/"
rd=lambda f:list(csv.DictReader(open(D+f)))
M={m:i+1 for i,m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}
def nd(s):
    m=re.search(r'(\d{1,2})-([A-Za-z]{3})',s)
    if m: return (M[m[2].lower()],int(m[1]))
    m=re.search(r'([A-Z][a-z]{2})[a-z]* (\d{1,2})',s)
    return (M.get(m[1].lower()),int(m[2])) if m else s
P=rd('D/outage_places_by_feeder_2022_2026.csv')
S=collections.defaultdict(set)
for r in P: S[r['feeder']].add((r['year'],nd(r['date']),r['ward']))
Wd={f:collections.Counter(w for *_,w in s) for f,s in S.items()}
n=[len(s) for s in S.values()]; print('feeders',len(S),'located rows',len(P),'distinct feeder-days',sum(n),'median',st.median(n),'one',sum(x==1 for x in n),'<=2',sum(x<=2 for x in n),'>=5',sum(x>=5 for x in n),'multiward',sum(len(c)>1 for c in Wd.values()),'multi among >=3',sum(len(Wd[f])>1 for f in S if len(S[f])>=3),'/',sum(x>=3 for x in n),'multi among >=5',sum(len(Wd[f])>1 for f in S if len(S[f])>=5),'/',sum(x>=5 for x in n))
X={r['feeder']:r for r in rd('D/feeder_ward_crosswalk_from_outages.csv')}
print('file rows',len(X),'n=1 in file',sum(r['n_outages']=='1' for r in X.values()))
ms={f:c.most_common(2) for f,c in Wd.items()}; print('main ward flips after de-dup',[(f,X[f]['main_ward'],ms[f]) for f in X if ms[f][0][0]!=X[f]['main_ward']],'ties',sum(len(m)>1 and m[0][1]==m[1][1] for m in ms.values()))
E=collections.defaultdict(collections.Counter)
for r in rd('E/feeder_locations_from_ddot_permits.csv'):
    if r['fewest_feeders_named_in_one_permit']=='1' and r['ward']: E[r['feeder'].zfill(5)][r['ward']]+=int(r['permits'])
c=[(f,X[f]['main_ward'],dict(E[f]),X[f]['n_outages']) for f in X if f in E]
print('permits (single-feeder) compare',len(c),'same main',sum(max(e,key=e.get)==w for _,w,e,_ in c),'ward among permits',sum(w in e for _,w,e,_ in c)); d=[x for x in c if sum(x[2].values())>=3]
print(' with >=3 permits',len(d),'same main',sum(max(e,key=e.get)==w for _,w,e,_ in d),'multi-ward by permits',sum(len(e)>1 for _,_,e,_ in d)); print([x for x in d if x[1] not in x[2]][:12])
allE=[e for e in E.values() if sum(e.values())>=5]; print('permit feeders >=5 permits',len(allE),'in >1 ward',sum(len(e)>1 for e in allE),'main share<80%',sum(max(e.values())/sum(e.values())<.8 for e in allE))
print('single-letter dates undecodable',sum(isinstance(nd(r['date']),str) for r in P),'filed-date rows',sum('filed' in r['date'] for r in P))
F=rd('D/feeder_master.csv'); a=[r for r in F if r['last_year_in_index'] in('2025','2026')]
print('master active',len(a),'ward src',collections.Counter(r['ward_source'] for r in a),'sub',sum(bool(r['substation_name'] or r['substation_number']) for r in a),'cust',sum(bool(r['customers_latest']) for r in a),'check',collections.Counter(r['number_check_vs_lane_a'] for r in F),'dup feeders',len(F)-len({r['feeder'] for r in F}))
print('differ',[(r['feeder'],r['substation_name'],r['substation_number']) for r in F if r['number_check_vs_lane_a']=='differ'])
