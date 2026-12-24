import re,csv,glob
R="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/";OUT="/home/user/community-energy-model-research/data/pepco-public/D/"
rows=[];chk=[]
for fid in (202767,211522,219988,229766,239662,249984):
    t=open(glob.glob(f"{R}txt/{fid}_*.txt")[0]).read(); mode=None;cl=None;cols=[];nh=0
    tot={};S={}
    for l in t.split('\n'):
        h=re.findall(r'\b([A-Z][a-z]{2}-\d\d)\b',l)
        if len(h)>=3:
            nh+=1
            if fid==229766 and nh>3: break
            cols=h; pos=[m.end() for m in re.finditer(r'\b[A-Z][a-z]{2}-\d\d\b',l)]; mode='usd' if 'dollars' in l.lower() or '$' in l else 'customers' if 'umber' in l else mode
        if re.search('Number of customers',l): mode='customers'
        if re.search('Total dollars',l): mode='usd'
        s=re.sub(r'\s+',' ',l.strip())
        m=re.match(r'(Residential Non Low Income|Residential Low Income|Low Income|SCI|LCI|Ward \d|Not Available|TOTAL)\b(.*)$',s,re.I)
        if not m or not cols: continue
        if fid==229766 and nh==3 and m.group(1).startswith('Res'): continue  # repeated title row after page break
        v=re.findall(r'\(?-(?=\s|$)|[\d,]+(?:\.\d+)?',m.group(2)); v=[0 if x=='-' else float(x.replace(',','')) for x in v]
        if fid==229766 and len(cols)==12: cols=cols[:9]; pos=pos[:9]
        if fid==229766: v=v[:9] if len(v)==12 else v
        if not v: continue
        if len(v)!=len(cols):
            tail=l[l.index(m.group(1).split()[-1])+len(m.group(1).split()[-1]):] if m.group(1).split()[-1] in l else l; off=len(l)-len(tail)
            ends=[off+q.end() for q in re.finditer(r'(?<!\S)-(?!\S)|[\d,]+(?:\.\d+)?',tail)]
            nv=[0]*len(cols)
            for e,x in zip(ends,v): nv[min(range(len(cols)),key=lambda i:abs(pos[i]-e))]=x
            v=nv
        n=m.group(1)
        if n.startswith('Ward') or n=='Not Available': w=n
        elif n.upper()=='TOTAL': tot[mode]=v; continue
        else: cl=n; w='All'
        for c,x in zip(cols,v): rows.append([c,cl.replace('Residential ',''),w,mode,x,f'D-{fid}'])
        if w=='All': S[(mode,cl)]=[v,[0]*len(v)]
        else: S[(mode,cl)][1]=[a+b for a,b in zip(S[(mode,cl)][1],v)]
    bad=[(k,a,b) for k,(a,b) in S.items() if any(abs(x-y)>max(2,.001*x) for x,y in zip(a,b))]
    print(fid,cols,len(S),'class totals vs ward sums mismatching:',bad[:4])
D={}
for r in rows: D[tuple(r[:4])]=r
print("overlap rows dropped",len(rows)-len(D)); rows=list(D.values())
w=csv.writer(open(OUT+"payment_plans_by_ward_monthly.csv","w")); w.writerow("month,customer_class,ward,measure,value,source_id".split(',')); w.writerows(rows); print(len(rows))
