"""Spot checks of LRP, interconnection and community-solar tables. Usage: PDFTXTDIR REPO"""
import re,sys,csv,random,collections as C
P,R=sys.argv[1:3];D=R+'/data/pepco-public/C/';random.seed(11)
L=list(csv.DictReader(open(D+'lrp_billing_determinants_forecast_2025_2026.csv')))
pg=[p for p in open(P+'/225482.txt').read().split('\f') if 'Exhibit 5' in p]
sig={'sales':0,'customers':0,'billed_demand':0};bad=[]
rows=[l for p in pg for l in p.split('\n') if re.match(r'^\s*(20\d\d|####)\s+\d+\s',l)]
G=C.defaultdict(list)
for r in L: G[(r['measure'],r['year'],int(r['month']))].append(r)
for k in G:
    want=[round(float(r['value'])*(1000 if k[0]=='billed_demand' else 1)) for r in G[k]]
    hit=[l for l in rows if [round(float(x.replace(',',''))) for x in re.findall(r'[\d,]+(?:\.\d+)?',l.split(None,2)[2])][:len(want)]==want and int(l.split()[1])==k[2]]
    if hit: sig[k[0]]+=1
    else: bad.append(k)
print('LRP rows of 72 found verbatim',sig,'missing',bad[:4])
for l in [l for p in pg for l in p.split('\n') if re.search(r'Year\s+Month|MW|kW|GSLV',l)][:8]: print('  hdr',re.sub(r'\s+',' ',l)[:200])
n=k=0;ac=dc=0;sm=C.Counter();ad=C.Counter();lev=C.Counter()
for l in open(P+'/253168.txt'):
    m=re.search(r'^\s*(.+?)\s{2,}Washington\s+DC\s+(.*)$',l,re.I)
    if not m: continue
    n+=1;t=re.split(r'\s{2,}|\s(?=\d)',m[2].strip());nums=[float(x.replace(',','')) for x in re.findall(r'(?<![\w.])\d[\d,]*\.?\d*(?![\w])',m[2])]
    if nums: k+=1;ad[re.sub(r'\W+',' ',m[1]).upper()]+=1
print('interconnection lines w/ Washington DC',n,'with numbers',k,'distinct addresses',len(ad),'addresses repeated',sum(v>1 for v in ad.values()))
A=list(csv.DictReader(open(D+'dc_interconnection_approvals_summary.csv')));print(list(A[0]),{c:round(sum(float(r[c] or 0) for r in A),1) for c in A[0] if re.match(r'^[\d.]+$',A[0][c] or 'x')})
