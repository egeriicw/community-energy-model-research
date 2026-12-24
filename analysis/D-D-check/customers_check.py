"""Own derivation of customers per feeder from the outage reports (own parser, own rule for major-event days), then tests."""
import re,glob,csv,collections,datetime as dt,statistics as st,json
T="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/txt/";D="/home/user/community-energy-model-research/data/pepco-public/"
rd=lambda f:list(csv.DictReader(open(D+f)))
rep={2020:113215,2021:143833,2022:183722,2023:197190,2024:215555,2025:235373,2026:252331,2019:91463}
nz=lambda f:re.match(r'0*(\d+[A-Z]?)$',f).group(1) if re.match(r'0*(\d+[A-Z]?)$',f) else f
ev=[];
for y,i in rep.items():
    for l in open(glob.glob(T+f"{i}_*.txt")[0],errors='replace'):
        k=l.replace(',','').split()
        if len(k)<10 or not re.fullmatch(r'\d{6,8}',k[0]) or not re.fullmatch(r'\d\d?/\d\d?/\d{4}',k[2] if len(k)>2 else ''): continue
        try: ci,cm,f=int(float(k[-3])),float(k[-2]),nz(k[-1])
        except ValueError: continue
        ev.append((dt.datetime.strptime(k[2],'%m/%d/%Y').date(),ci,cm,f))
print('events parsed',len(ev),'author',len(rd('D/outage_events_by_feeder_2019_2026.csv')))
A=rd('D/feeder_reliability_indices_2019_2026.csv'); I={(int(r['twelve_months_ending'][:4]),nz(r['feeder'])):(r['saifi'],r['saidi_min']) for r in A}
h=lambda s:.5*10**-len(s.split('.')[1]) if '.' in s else .5
def run(y,cut):
    a,b=dt.date(y-1,10,1),dt.date(y,9,30); day=collections.Counter()
    for d,ci,cm,f in ev:
        if a<=d<=b: day[d]+=cm
    X={d for d,c in day.items() if c>cut}; C=collections.Counter();M=collections.Counter()
    for d,ci,cm,f in ev:
        if a<=d<=b and d not in X: C[f]+=ci;M[f]+=cm
    o={}
    for (yy,f),(s,m) in I.items():
        if yy!=y or not C[f]: continue
        S,Q=float(s),float(m)
        if S<=h(s): continue
        lo,hi=C[f]/(S+h(s)),C[f]/(S-h(s)); alt=M[f]/Q if Q>h(m) else None
        o[f]=dict(n=C[f]/S,lo=lo,hi=hi,w=(hi-lo)/(C[f]/S),alt=alt,ci=C[f],s=S,ok=alt is not None and abs(alt/(C[f]/S)-1)<.03+h(m)/Q+(hi-lo)/2/(C[f]/S))
    return X,o
R={}
for y in range(2020,2027):
    best=max(((sum(v['ok'] and v['w']<.1 for v in run(y,c)[1].values()),c) for c in (1e12,8e6,5e6,4e6,3e6,2.5e6,2e6,1.7e6,1.5e6,1.2e6,1e6,8e5)))
    X,o=run(y,best[1]); R[y]=o; print(y,'cut',best[1],'days dropped',sorted(map(str,X)),'feeders',len(o),'tight',sum(v['w']<.1 for v in o.values()),'tight and SAIDI agrees',best[0])
inf={nz(r['feeder']):r for r in rd('D/feeder_customers_inferred.csv')}
dif=[(R[y][f]['n']/float(r[f'c{y}'])-1,f,y) for f,r in inf.items() for y in range(2020,2027) if r[f'c{y}'] and f in R[y]]
a=sorted(abs(x[0]) for x in dif); print('mine v author feeder-years',len(a),'median',st.median(a),'within 5%',sum(x<.05 for x in a),'within 10%',sum(x<.1 for x in a)); print('worst',sorted(dif,key=lambda x:-abs(x[0]))[:15])
mine={f:{y:R[y][f] for y in R if f in R[y] and R[y][f]['ok'] and R[y][f]['w']<.1} for f in inf}
# printed statements
P=rd('A/priority_feeders.csv'); e=[]; print(P[0]); al=[]
for p in P:
    y=int(p['program_year']); f=nz(p['feeder'])
    if not p['customers_served'] or y not in R: continue
    n=float(p['customers_served'])
    if f in R[y] : al.append((abs(R[y][f]['n']/n-1),f,y,n,round(R[y][f]['n']),round(R[y][f]['w'],3),R[y][f]['ok']))
print('priority-table test: all with an index',len(al),'median',st.median(x[0] for x in al),'<1%',sum(x[0]<.01 for x in al),'<5%',sum(x[0]<.05 for x in al)); print(sorted(al,key=lambda x:-x[0])[:14])
z=[x for x in al if x[6]]; print('  accepted by 2-way test',len(z),'median',st.median(x[0] for x in z),'max',max(z)[0])
# biggest single record vs estimate in same 12 months (a feeder cannot lose more than it has)
v=[];
for y in R:
    a,b=dt.date(y-1,10,1),dt.date(y,9,30); mx=collections.Counter()
    for d,ci,cm,f in ev:
        if a<=d<=b: mx[f]=max(mx[f],ci)
    for f,r in inf.items():
        if r[f'c{y}'] and mx[f]: v.append((mx[f]/float(r[f'c{y}']),f,y,mx[f],r[f'c{y}'],r['confidence']))
print('feeder-years',len(v),'record >105% of estimate',sum(x[0]>1.05 for x in v),'>150%',sum(x[0]>1.5 for x in v),'lockouts 95-105%',sum(.95<=x[0]<=1.05 for x in v),'90-95',sum(.90<=x[0]<.95 for x in v)); print(sorted([x for x in v if x[0]>1.05],reverse=True)[:45])
print(collections.Counter(x[5] for x in v if x[0]>1.1))
# low outage feeders: how sensitive
print('table values above 5000 or max/min>2:',[(f,[r[f'c{y}'] for y in range(2020,2027)]) for f,r in inf.items() if r['customers_max'] and (float(r['customers_max'])>5000 or float(r['customers_max'])>2*float(r['customers_min']))])
json.dump({str(y):o for y,o in R.items()},open('/tmp/claude-0/s/105343616819/scratchpad/check-DD/mine.json','w'))
