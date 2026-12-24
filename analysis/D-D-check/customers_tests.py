import csv,json,collections,statistics as st
D="/home/user/community-energy-model-research/data/pepco-public/"
rd=lambda f:list(csv.DictReader(open(D+f)))
inf={r['feeder'].lstrip('0'):r for r in rd('D/feeder_customers_inferred.csv')}
R=json.load(open('/tmp/claude-0/s/105343616819/scratchpad/check-DD/mine.json'))
al=[]
for p in rd('A/priority_feeders.csv'):
    f=p['feeder']; y=int(p['program_year'])
    if p['customers_served'] and f in inf and 2020<=y<=2026:
        v=inf[f][f'c{y}']
        if v: al.append((float(v)/float(p['customers_served'])-1,f,y,p['customers_served'],v,inf[f]['confidence'],p['read_from']))
print('author value v priority table same year',len(al),'median',st.median(abs(x[0]) for x in al),'<1%',sum(abs(x[0])<.01 for x in al),'<5%',sum(abs(x[0])<.05 for x in al));print(sorted(al,key=lambda x:-abs(x[0]))[:10])
# cross-border, same year (12 mo to Sept y v year-end y or y-1)
cb=collections.defaultdict(dict)
for r in rd('A/feeder_cross_border_customers.csv'):
    try: cb[r['feeder']][int(r['year_end'])]=(int(r['dc_customers']),int(r['md_customers']))
    except ValueError: pass
res=[]
for f,d in cb.items():
    if f not in inf: continue
    for y in range(2020,2027):
        v=inf[f][f'c{y}']
        if not v: continue
        for yy in (y,y-1):
            if yy in d:
                dc,md=d[yy]; res.append((float(v)/(dc+md)-1,float(v)/dc-1 if dc else None,f,y,yy,dc,md,v,inf[f]['confidence'])); break
one={}
for r in res: one[r[2]]=r
print('cross-border feeder-years',len(res),'feeders',len(one)); a=[abs(r[0]) for r in res]; b=[abs(r[1]) for r in res if r[1] is not None]
print(' vs DC+MD median',st.median(a),'<5%',sum(x<.05 for x in a),'<10%',sum(x<.1 for x in a),'<20%',sum(x<.2 for x in a),'| vs DC only median',st.median(b))
big=[r for r in res if r[6]>.2*r[5]]; print(' where MD>20% of DC',len(big),'DC+MD median',st.median(abs(r[0]) for r in big),'DC only',st.median(abs(r[1]) for r in big if r[1] is not None))
for c in('high','medium','low (changed or reconfigured)'): 
    x=[abs(r[0]) for r in res if r[-1]==c]; print('  ',c,len(x),st.median(x) if x else None,sum(v<.1 for v in x))
print(sorted(res,key=lambda r:-abs(r[0]))[:12]); print('years',collections.Counter((r[3],r[4]) for r in res)); print('bias',st.median(r[0] for r in res))
# sums
act=[r for r in inf.values() if int(r['last_year_listed'])>=2025]; L=[r for r in act if r['customers_latest']]
print('active',len(act),'est',len(L),'sum latest',sum(int(r['customers_latest']) for r in L),collections.Counter(r['confidence'] for r in L)); print('sum by conf',{c:sum(int(r['customers_latest']) for r in L if r['confidence']==c) for c in {r['confidence'] for r in L}},'latest year',collections.Counter(r['latest_year'] for r in L))
print('missing active feeders',[r['feeder'] for r in act if not r['customers_latest']])
# substation sums vs lane A
M=rd('D/feeder_master.csv'); S=collections.defaultdict(lambda:[0,0,0])
for r in M:
    if r['last_year_in_index'] in('2025','2026') and r['substation_number']:
        s=S[r['substation_number']]; s[2]+=1
        if r['customers_latest']: s[0]+=int(r['customers_latest'])-int(float(r['annual_report_md_customers'] or 0)); s[1]+=1
T={}
for r in rd('A/substation_customers.csv'):
    if r['total']: T.setdefault(r['substation_no'],{})[(r['year'],r['source_id'])]=(int(r['total']))
print('substations'); tot=0
for k,(c,n,m) in sorted(S.items(),key=lambda z:-z[1][0]):
    t=T.get(k); y=max(t) if t else None; print(k,'est DC',c,'feeders',n,'/',m,'lane A',t[y] if t else None,y, round(c/t[y],2) if t and t[y] else '')
print('lane A total latest',sum(v[max(v)] for v in T.values()))
