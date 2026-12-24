"""Parse Pepco's CREF production-meter readings (FC1171, 27 Sep 2024, Attachment A) and aggregate.
Usage: python3 -I cref_meter.py 211563.txt OUTDIR"""
import re,sys,csv,collections as C,datetime as D,statistics as S
P=re.compile(r'^\s*(70\d{8})\s+(.*?)\s{2,}([\d.,]+)\s+([\d.,]+)\s+(\d+/\d+/\d{4})(?:\s*\(.*?\))?\s+(\d+/\d+/\d{4})\s+(\d+/\d+/\d{4})\s+(-|[\d,]+|\([\d,]+\))\s*$')
rows=[];bad=[];grand=None;printed={}
for page in open(sys.argv[1]).read().split('\f'):
    if 'Attachment A' not in page: continue
    if 'Sum of kWh' in page or 'Row Labels' in page:
        for l in page.split('\n'):
            m=re.match(r'^\s*Grand Total\s+([\d,]+)\s*$',l)
            if m: grand=int(m[1].replace(',',''))
            m=re.match(r'^\s*(70\d{8})\s+(-|[\d,]+|\([\d,]+\))\s*$',l)
            if m: printed[m[1]]=0 if m[2]=='-' else int(re.sub(r'[(),]','',m[2]))
        continue
    for l in page.split('\n'):
        m=P.match(l)
        if m:
            f=lambda s:D.datetime.strptime(s,'%m/%d/%Y').date()
            k=0 if m[8]=='-' else int(re.sub(r'[(),]','',m[8]))*(-1 if '(' in m[8] else 1)
            q=re.search(r'\b(NW|NE|SE|SW)\b',m[2]); rows.append((m[1],q[1] if q else '',float(m[3].replace(',','')),float(m[4].replace(',','')),f(m[5]),f(m[6]),f(m[7]),k))
        elif re.match(r'^\s*70\d{8}',l): bad.append(l)
tot=sum(r[-1] for r in rows)
print('rows',len(rows),'unparsed',len(bad),'installations',len({r[0] for r in rows}),'kWh',tot,'printed grand',grand,'diff',tot-(grand or 0))
by=C.Counter()
for r in rows: by[r[0]]+=r[-1]
print('installations matching printed subtotal',sum(by[k]==v for k,v in printed.items()),'of',len(printed));print([(k,by[k],v) for k,v in printed.items() if by[k]!=v][:12])
for b in bad[:6]: print(b[:250])
# monthly yield: spread each reading over its days
use=C.defaultdict(lambda:[0,0.0,0.0])  # (inst,ym)->days,kwh
meta={}
for i,q,dc,ac,ato,a,b,k in rows:
    meta[i]=(q,dc,ac,ato); n=(b-a).days+1
    if n<20 or n>45 or a<ato or k<=0 or dc<=0: continue
    for d in range(n):
        x=a+D.timedelta(d); u=use[(i,x.year,x.month)]; u[0]+=1;u[1]+=k/n
Y=C.defaultdict(list)
for (i,y,m),(n,k,_) in use.items():
    dim=(D.date(y+(m==12),m%12+1,1)-D.date(y,m,1)).days
    if n==dim:
        v=k/meta[i][1]
        if 5<=v<=220: Y[(y,m)].append((v,k,meta[i][1]))
O=sys.argv[2]
with open(O+'/dc_community_solar_monthly_yield.csv','w',newline='') as g:
    w=csv.writer(g);w.writerow('year month installations dc_kw metered_kwh yield_kwh_per_kwdc median_yield p25_yield p75_yield source_id'.split())
    for (y,m),v in sorted(Y.items()):
        if len(v)<5: continue
        z=sorted(a for a,_,_ in v);q=S.quantiles(z,n=4)
        w.writerow([y,m,len(v),round(sum(c for *_,c in v),1),round(sum(b for _,b,_ in v)),round(sum(b for _,b,_ in v)/sum(c for *_,c in v),1),round(q[1],1),round(q[0],1),round(q[2],1),'C20'])
full=C.defaultdict(dict)
for (y,m),v in Y.items(): pass
cy=C.defaultdict(dict)
for (i,y,m),(n,k,_) in use.items():
    dim=(D.date(y+(m==12),m%12+1,1)-D.date(y,m,1)).days
    if n==dim: cy[(i,y)][m]=k
with open(O+'/dc_community_solar_annual_yield.csv','w',newline='') as g:
    w=csv.writer(g);w.writerow('year group installations dc_kw metered_kwh yield_kwh_per_kwdc median_yield p10_yield p90_yield source_id'.split())
    for y in range(2018,2024):
        T=[(meta[i],sum(d.values())) for (i,yy),d in cy.items() if yy==y and len(d)==12]
        size=lambda c:'under 25 kW' if c<25 else '25 to 100 kW' if c<100 else '100 kW and over'
        G=C.defaultdict(list)
        for (q,dc,ac,ato),k in T:
            for lab in ('all','quadrant '+(q or 'unknown'),'size '+size(dc)): G[lab].append((k/dc,k,dc))
        for lab,v in sorted(G.items()):
            v=[a for a in v if 200<=a[0]<=2200]
            if len(v)<5: continue
            z=[a for a,_,_ in v];q=S.quantiles(z,n=10)
            w.writerow([y,lab,len(v),round(sum(c for *_,c in v),1),round(sum(b for _,b,_ in v)),round(sum(b for _,b,_ in v)/sum(c for *_,c in v)),round(S.median(z)),round(q[0]),round(q[8]),'C20'])
