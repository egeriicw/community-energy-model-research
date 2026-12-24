"""Monthly market monitoring, AMI, DLC events, EV by ward/quarter, quarterly interconnection."""
import re,glob,csv,json
R="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/";O="/home/user/community-energy-model-research/data/pepco-public/D/"
T=lambda i:open(glob.glob(f"{R}txt/{i}_*.txt")[0],errors='replace').read()
n=lambda s:float(s.replace(',',''))
M={m:i+1 for i,m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
def W(f,h,r):
    w=csv.writer(open(O+f,"w"));w.writerow(h);w.writerows(r);print(f,len(r))
t=T(252326);k=-1;out={};bad=[]
names=['customers','mwh','mw_demand']
for l in t.split('\n'):
    m=re.match(r'\s*([A-Z][a-z]{2})-(\d\d)\s+(.*)$',l)
    if not m or m.group(1) not in M: continue
    d=f"20{m.group(2)}-{M[m.group(1)]:02d}"
    if d=='2020-01': k+=1
    if k<0 or k>2: continue
    v=[n(x) for x in re.findall(r'(?<![\d.,])[\d,]+(?:\.\d+)?(?!%)',re.sub(r'[\d.]+%',' ',m.group(3)))]
    out[(names[k],d)]=v
rows=[]
for (nm,d),v in sorted(out.items()):
    # strip bare shares: expected order res sup, res sos, res tot,[shares], nonres sup, sos, tot,[shares], tot...
    best=None
    for i in range(0,len(v)-2):
        pass
    trip=[(i,v[i:i+3]) for i in range(len(v)-2) if abs(v[i]+v[i+1]-v[i+2])<=max(1.5,.0005*v[i+2]) and v[i+2]>105 and not abs(v[i+2]-100)<1]
    tr=[]; last=-1
    for i,x in trip:
        if i>last: tr.append(x); last=i+2
    if len(tr)<3 and len(v)==9: tr=[v[:3],v[3:6],v[6:]]
    if len(tr)<3: bad.append((nm,d,v)); continue
    a,b,c=tr[:3]
    if abs(a[2]+b[2]-c[2])>max(2,.001*c[2]): bad.append((nm,d,'sum',a,b,c))
    for cl,x in zip(('residential','non_residential','total'),(a,b,c)):
        for s,y in zip(('competitive_supplier','standard_offer_service','all'),x): rows.append([d,nm,cl,s,y,'D-252326'])
print('market months',len(out),'problems',len(bad),bad[:6]); W("customers_sales_demand_monthly_2020_2026.csv","month,measure,customer_class,supply,value,source_id".split(','),rows)
p=json.load(open(R+"pepco.json"))
ami=[]
for f in sorted(p,key=lambda f:f['rDate']):
    if 'PEPAMIR' in f['docketNumber']:
        t=T(f['filingId']); g=lambda s:(re.search(s+r'[^\d\n]*?([\d,]{3,})',t) or [0,''])[1].replace(',','')
        q=re.search(r'AS\s+OF\s+([A-Za-z]+ \d+(?:st|th)?,? \d{4})',t,re.I)
        ami.append([q.group(1) if q else '',f['rDate'][:10],g('Number of Activated AMI Meters'),g('Number of Non-Activated AMI Meters'),g('Number of Installed AMI Meters'),g('Number of non-AMI meters'),g('Total Number of Meters'),g('Residential meters'),g('Non-Residential meters'),f"D-{f['filingId']}"])
for a in ami:
    a[5]=int(a[6])-int(a[4])
    if a[8]=='' and a[7]: a[8]=a[5]-int(a[7])
W("ami_meters_quarterly.csv","as_of,filed,activated_ami,non_activated_ami,installed_ami,non_ami,total_meters,non_ami_residential,non_ami_nonresidential,source_id".split(','),ami)
for i in (201588,219516,238584):
    t=T(i);print(i); print('\n'.join(re.sub(r'  +','  ',l)[:190] for l in t.split('\n') if re.search(r'\d{1,2}/\d{1,2}/20\d\d|event|PJM|active|kW|MW',l))[:3800])
