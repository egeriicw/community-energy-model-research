"""Independent re-read of DDOT permit work text; feeder counts by permit; ward agreement by group and against chance."""
import json,glob,re,csv,collections,random
D='/tmp/claude-0/s/105343616819/scratchpad/data-E/';R='/home/user/community-energy-model-research/data/pepco-public/'
raw={}
for f in sorted(glob.glob(D+'raw/tops/*.json')):
    for r in json.load(open(f)): raw.setdefault(r['TrackingNumber'],[]).append(r)
print('permit records',sum(map(len,raw.values())),'permits',len(raw))
T=list(csv.DictReader(open(R+'E/feeder_locations_from_ddot_permits.csv')))
W={r['feeder_id']:r for r in csv.DictReader(open(R+'C/map-derived/dc_feeder_ward_shares.csv'))}
feeds={r['feeder'] for r in T}; print('rows',len(T),'feeders',len(feeds),'not on map',len(feeds-set(W)))
# permits per feeder from raw
KW=re.compile(r'(?:FEEDERS?|FDRS?|DC\s?PLUG)[^0-9]{0,12}((?:#?\s*\d{3,5}(?!\d)[\s,&/;]*(?:AND\s*)?)+)')
P=collections.defaultdict(set);L=collections.defaultdict(set)
for k,rs in raw.items():
    for r in rs:
        for m in KW.finditer((r['WorkDetail'] or '').upper()):
            for n in re.findall(r'\d{3,5}(?!\d)',m[1]):
                n=n.zfill(5)
                if n in feeds: P[n].add(k); L[n].add(r['WorkLocationFullAddress'])
print('feeders found again',len(P)); h=collections.Counter(min(len(v),6) for v in P.values()); print('permits per feeder (6=6+)',sorted(h.items()))
print('one permit:',h[1],'of which on map',sum(1 for k,v in P.items() if len(v)==1 and k in W)); print('locations per feeder =1:',sum(1 for v in L.values() if len(v)==1),'top permits share',sum(sorted((len(v) for v in L.values()),reverse=True)[:10]),sum(len(v) for v in L.values()))
print('feeders ever on a single-feeder permit',len({r['feeder'] for r in T if r['fewest_feeders_named_in_one_permit']=='1'}))
# ward agreement
def ok(f,w): return float(W[f].get(f'share_ward_{w}',0) or 0)>0
t=[r for r in T if r['feeder'] in W and r['ward'].isdigit()]
print('ward test',len(t),sum(ok(r['feeder'],r['ward']) for r in t)/len(t)); by=collections.defaultdict(list)
for r in t: by[r['feeder']].append(ok(r['feeder'],r['ward']))
print('feeder level: feeders',len(by),'all ok',sum(all(v) for v in by.values()),'mean of feeder rates',round(sum(sum(v)/len(v) for v in by.values())/len(by),3))
one=[r for r in t if len(P[r['feeder']])==1]; print('one-permit feeders rows',len(one),'ok',sum(ok(r['feeder'],r['ward']) for r in one))
random.seed(1); w=[r['ward'] for r in t]; s=[]
for _ in range(300):
    random.shuffle(w); s.append(sum(ok(r['feeder'],x) for r,x in zip(t,w))/len(t))
print('chance agreement, wards shuffled',round(sum(s)/len(s),3)); print('wards crossed per tested feeder',collections.Counter(sum(1 for k in range(1,9) if ok(f,k)) for f in by))
print('mis',collections.Counter((r['feeder'],r['ward']) for r in t if not ok(r['feeder'],r['ward'])))
print('ward blanks',sum(not r['ward'].isdigit() for r in T))
# sample 25 rows vs raw
random.seed(7); bad=0
for r in random.sample(T,25):
    q=[x for x in raw.get(int(r['example_permit_tracking_no'])) or raw.get(r['example_permit_tracking_no'],[]) if x['WorkLocationFullAddress']==r['location']]
    txt=(q[0]['WorkDetail'] or '').upper() if q else ''; good=bool(q) and r['feeder'].lstrip('0') in txt and str(q[0]['Ward'])==r['ward']
    bad+=not good
    if not good: print('CHECK',r['feeder'],r['location'],r['ward'],q and q[0]['Ward'],r['feeder'].lstrip('0') in txt)
print('sample of 25, bad',bad)
# feeders missed: any 5-digit known number elsewhere in Pepco text
known=set(W); miss=collections.defaultdict(set)
for k,rs in raw.items():
    for r in rs:
        for n in re.findall(r'(?<!\d)(1[4-5]\d{3})(?!\d)',(r['WorkDetail'] or '')):
            if n in known and n not in feeds: miss[n].add(k)
print('mapped feeders named in work text but not extracted',len(miss),list(miss.items())[:5])
