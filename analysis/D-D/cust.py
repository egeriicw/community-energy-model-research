"""Infer customers per feeder: customers = sum(customers interrupted)/SAIFI = sum(customer minutes)/SAIDI.
Interval arithmetic on published rounding; event days that the utility excludes (major event days) found per year."""
import json,csv,collections,datetime,re,statistics as st,sys
R="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/";OUT="/home/user/community-energy-model-research/data/pepco-public/D/"
def norm(f):
    m=re.match(r'\d+',f); return m.group(0).zfill(5)+f[m.end():] if m else f
E=list(csv.DictReader(open(OUT+"outage_events_by_feeder_2019_2026.csv")))
seen=set();ev=[]
for e in E:
    e['f']=norm(e['feeder']); e['d']=datetime.datetime.strptime(e['date'],"%m/%d/%Y").date(); e['ci']=int(e['customers_affected']); e['cm']=float(e['customer_minutes']); ev.append(e)
print(len(ev),sorted(collections.Counter(e['d'].year for e in ev).items()))
idx=json.load(open(R+"feeder_idx.json"))
pick={'D-113215':2020,'D-143833':2021,'D-183722':2022,'D-197190':2023,'D-215555':2024,'D-235373':2025,'D-252331':2026}
I={}
for r in idx:
    if r[-1] in pick: I[(pick[r[-1]],norm(r[2]))]=r[3:7]
def dec(s): return 0.5*10**-(len(s.split('.')[1]) if '.' in s else 0)
def est(y,X):
    a,b=datetime.date(y-1,10,1),datetime.date(y,9,30)
    ci=collections.Counter();cm=collections.Counter()
    for e in ev:
        if a<=e['d']<=b and e['d'] not in X: ci[e['f']]+=e['ci']; cm[e['f']]+=e['cm']
    o={}
    for (yy,f),(s,sd,c,sp) in I.items():
        if yy!=y or not ci[f]: continue
        S,D=float(s),float(sd); 
        if S<=dec(s) or D<=dec(sd): continue
        l1,h1=ci[f]/(S+dec(s)),ci[f]/(S-dec(s)); l2,h2=cm[f]*.995/(D+dec(sd)),cm[f]*1.005/(D-dec(sd))
        o[f]=(ci[f],cm[f],S,D,l1,h1,l2,h2, max(l1,l2)<=min(h1,h2)*1.002)
    return o
def score(o): return sum(1 for v in o.values() if v[8] and (v[5]-v[4])<.1*v[4])
res={}
for y in range(2020,2027):
    a,b=datetime.date(y-1,10,1),datetime.date(y,9,30); X=set(); best=score(est(y,X)); base=best
    days=collections.Counter()
    for e in ev:
        if a<=e['d']<=b: days[e['d']]+=e['cm']
    for _ in range(12):
        c=[(score(est(y,X|{d})),d) for d,_ in days.most_common(40) if d not in X]
        s,d=max(c)
        if s<best+2: break
        X.add(d);best=s
    o=est(y,X);res[y]=o
    print(y,'listed',sum(1 for k in I if k[0]==y),'estimable',len(o),'agree&tight before',base,'after',best,'excluded days',sorted(map(str,X)))
json.dump({y:o for y,o in res.items()},open(R+"cust.json","w"))
F=collections.defaultdict(dict)
for y,o in res.items():
    for f,v in o.items():
        if v[8]:
            lo,hi=max(v[4],v[6]*.995),min(v[5],v[7]*1.005)
            if (v[5]-v[4])<.1*v[4] or (hi-lo)<.1*lo: F[f][y]=(v[0]/v[2] if (v[5]-v[4])<=(hi-lo)*1.5 else (lo+hi)/2,lo,hi)
allf=sorted({k[1] for k in I}); mx=collections.Counter()
for e in ev: mx[e['f']]=max(mx[e['f']],e['ci'])
rows=[];cv=[]
for f in allf:
    d=F.get(f,{}); ys=sorted(d); v=[d[y][0] for y in ys]
    listed=[k[0] for k in I if k[1]==f]
    med=st.median(v) if v else None; spread=(max(v)-min(v))/med if len(v)>1 else None
    if spread is not None: cv.append(spread)
    conf='' if not v else 'high' if len(v)>1 and spread<.1 else 'medium' if len(v)==1 or spread<.3 else 'low (changed or reconfigured)'
    rows.append([f,ys[-1] if v else '',round(v[-1]) if v else '',round(med) if v else '',round(min(v)) if v else '',round(max(v)) if v else '',len(v),conf,mx[f],min(listed),max(listed)]+[round(d[y][0]) if y in d else '' for y in range(2020,2027)])
w=csv.writer(open(OUT+"feeder_customers_inferred.csv","w")); w.writerow("feeder,latest_year,customers_latest,customers_median,customers_min,customers_max,n_years_estimated,confidence,max_customers_in_one_outage_record,first_year_listed,last_year_listed,c2020,c2021,c2022,c2023,c2024,c2025,c2026".split(',')); w.writerows(rows)
print(len(allf),'feeders; estimated',sum(1 for r in rows if r[6]),collections.Counter(r[7] for r in rows)); 
print('spread quantiles (multi-year)',len(cv),[round(x,3) for x in st.quantiles(cv,n=10)])
print('sum latest, still listed 2025/26',sum(r[2] for r in rows if r[2]!='' and r[10]>=2025),sum(1 for r in rows if r[2]!='' and r[10]>=2025),'of',sum(1 for r in rows if r[10]>=2025))
print('max single record exceeds est by >10%:',[(r[0],r[2],r[8]) for r in rows if r[2]!='' and r[8]>1.1*r[5]][:20])
for r in rows[60:75]: print(r)
w=csv.writer(open(OUT+"feeder_reliability_indices_2019_2026.csv","w")); w.writerow("feeder,twelve_months_ending,saifi,saidi_min,caidi_min,spc,source_id".split(','))
S9=set(); pick['D-91463']=2019; sid={v:k for k,v in pick.items()}
for r in idx:
    if r[-1] in pick: 0 if (norm(r[2]),r[-1]) in S9 or S9.add((norm(r[2]),r[-1])) else w.writerow([norm(r[2]),f"{pick[r[-1]]}-09-30",*r[3:7],r[-1]])
print('---- SPC cross-check')
import itertools
best={r[0]:r for r in rows}; third=collections.defaultdict(dict)
for y in range(2021,2027):
    P=[]
    for f,d in F.items():
        k=I.get((y,f))
        if y in d and k and k[3] and float(k[3])>.002: P.append((d[y][0]*float(k[0]),d[y][0]*float(k[1]),float(k[3]),f))
    if len(P)<15: continue
    # weighted least squares on spc = a*CI + b*CM (relative error), one trim round
    def fit(P):
        a11=sum(x*x/z/z for x,m,z,f in P);a12=sum(x*m/z/z for x,m,z,f in P);a22=sum(m*m/z/z for x,m,z,f in P);b1=sum(x/z for x,m,z,f in P);b2=sum(m/z for x,m,z,f in P);D=a11*a22-a12*a12
        return (b1*a22-b2*a12)/D,(a11*b2-a12*b1)/D
    Q=P
    for _ in range(4):
        a,b=fit(Q); Q=[p for p in P if abs((a*p[0]+b*p[1])/p[2]-1)<.1] or P
    er=sorted(abs((a*x+b*m)/z-1) for x,m,z,f in P)
    N=[]
    for (yy,f),k in I.items():
        if yy==y and k[3] and float(k[3])>.0005 and float(k[0])>0:
            n=float(k[3])/(a*float(k[0])+b*float(k[1])); third[f][y]=n; N.append(n)
    print(y,len(P),'a',a,'b',b,'kept',len(Q),'median rel err',round(st.median(er),4),'90th',round(er[int(.9*len(er))],3),'n third',len(N),'sum',round(sum(N)))
cmpr=[]
new=[]
for f in allf:
    t=third.get(f,{}); r=best[f]
    if r[6] and t: cmpr.append(st.median(t.values())/r[3]-1)
    if not r[6] and t: new.append((f,round(st.median(t.values())),sorted(t)))
print('third vs first median rel diff quantiles',[round(x,3) for x in st.quantiles(cmpr,n=10)],len(cmpr)); print('only SPC route',len(new),new[:40])
json.dump(third,open(R+"third.json","w"))
