"""Disconnection/arrearage monthly series (ARDIR) and deferred payment agreements by ward (FC1164)."""
import re,csv,glob,json,collections,datetime
R="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/";OUT="/home/user/community-energy-model-research/data/pepco-public/D/"
p=json.load(open(R+"pepco.json")); num=lambda s:float(re.sub(r'[^\d.]','',s) or 0)
M="January February March April May June July August September October November December".split()
lab=[("the number of residential customers in arrears",None),("the number of residential customers with deferred",None),
("the number of residential customers","residential_customers"),("the number of low income residential customers in arrears",None),("the number of low income residential customers","low_income_customers"),
("the number of residential terminations","residential_terminations"),("the number of low income residential terminations","low_income_terminations"),
("the number of residential service arrearage","residential_restorations"),("the number of low income residential service arrearage","low_income_restorations"),
("the number of disconnection notices issued to residential","residential_disconnect_notices"),("the number of disconnection notices issued to low","low_income_disconnect_notices"),
("the total revenues from residential","residential_revenue_usd"),("the total revenues from low","low_income_revenue_usd")]
D={};src={}
for f in sorted(p,key=lambda f:f['rDate']):
    if not re.search('ARDIR',f['docketNumber']) or not re.search('information on disconnections',f['desc'],re.I): continue
    g=glob.glob(f"{R}txt/{f['filingId']}_*.txt")
    if not g: print('no text',f['filingId'],f['isConfidential']); continue
    t=open(g[0],errors='replace').read(); m=re.search(r'(\d{4}) information on disc',f['desc'],re.I); yr=int(m.group(1)) if m else None
    if not yr: print('no year',f['desc']); continue
    cols=None;ctx='';n=0
    for l in t.split('\n'):
        h=[x for x in re.findall('|'.join(M),l)]
        if len(h)>=6: cols=h; continue
        if not cols: continue
        s=l.strip(); low=re.sub(r'\s+',' ',s.lower())
        for k,_ in (("residential customers in arrears","arr"),("deemed","x")): pass
        if low.startswith('the '): ctx=low
        key=None
        if '# customers in arrears' in low: key=('low_income_' if 'low income' in ctx else 'residential_')+'in_arrears'
        elif '$ customers in arrears' in low: key=('low_income_' if 'low income' in ctx else 'residential_')+'arrears_usd'
        elif low.startswith('# time payment'): key=('low_income_' if 'low income' in ctx else 'residential_')+'payment_plans'
        elif low.startswith('$ time payment'): key=('low_income_' if 'low income' in ctx else 'residential_')+'payment_plans_usd'
        elif low.startswith('# deem'): key=('low_income_' if 'low income' in ctx else 'residential_')+'writeoffs'
        elif low.startswith('$ deem'): key=('low_income_' if 'low income' in ctx else 'residential_')+'writeoffs_usd'
        else:
            for a,b in lab:
                if low.startswith(a): key=b;break
        if not key: continue
        v=re.findall(r'\$?\s?[\d,]*\d(?:\.\d+)?',re.sub(r'^.*?(?:residential customers|customers in arrears|for nonpayment|restorations|\(TPA\)|as Bad Debt|from residential|low income residential customers)','',s,count=1) if not key.endswith('notices') else re.sub(r'^.*customers','',s))
        for c,x in zip(cols,v):
            D[(yr,M.index(c)+1,key)]=num(x); src[(yr,M.index(c)+1)]=f"D-{f['filingId']}"; n+=1
    print(f['rDate'][:10],f['filingId'],yr,n)
keys=sorted({k[2] for k in D}); ms=sorted({k[:2] for k in D})
w=csv.writer(open(OUT+"arrearage_disconnection_monthly_2023_2026.csv","w")); w.writerow(["year","month"]+keys+["source_id"])
for m in ms: w.writerow([*m]+[D.get((*m,k),'') for k in keys]+[src[m]])
print(len(ms),ms[0],ms[-1]); 
for m in ms[::6]: print(m,[(k,D.get((*m,k))) for k in ('residential_customers','low_income_customers','residential_in_arrears','residential_arrears_usd','low_income_in_arrears','residential_terminations','residential_revenue_usd','residential_payment_plans')])
