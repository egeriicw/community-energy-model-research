"""BSA filings: (1) weather effect on kWh by class and month, annual reports; (2) monthly customers and billed distribution revenue"""
import re,csv,sys,glob,os
R="/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/txt/";O=sys.argv[1]
n=lambda x:0.0 if x in('-','‐','') else float(x.strip('()').replace(',',''))*(-1 if x.startswith('(') else 1)
MON='January February March April May June July August September October November December'.split()
CL=['R','MMA','GS ND','GS LV','GS 3A','MGT LV','GT LV','GT 3A','GT 3B']
w=csv.writer(open(O+'/weather_effect_kwh_by_class_2023_2025.csv','w'));w.writerow("year month rate_schedule weather_effect_kwh attachment_id source_id".split());seen=set()
for f in ['PEPBSAR2024-01-E-5__203685','PEPBSAR2025-01-E-3__221755','PEPBSAR2025-01-E-4__221891','PEPBSAR2026-01-E-8__241490']:
    for p in open(R+f+'.txt',errors='ignore').read().split('\f'):
        m=re.search(r'Consumption due to Weather[\s\S]*?January\s*[-‐–]?\s*December\s*(\d{4})',p)
        if not m: continue
        y=int(m[1]);tot=None;S=[0]*10;hdr=re.search(r'MONTH\s+(.*)',p);rows=[]
        for l in p.split('\n'):
            q=re.match(r'\s*('+'|'.join(MON)+r')\s*(?:\d{4})?\s+((?:\(?[\d,]+\)?|[-‐]|\s)+)$',l)
            if q:
                v=[n(x) for x in q[2].split()]
                rows.append((MON.index(q[1])+1,v))
            if re.match(r'\s*TOTAL',l): tot=[n(x) for x in l.split()[1:]]
        S=[sum(r[1][i] for r in rows) for i in range(len(rows[0][1]))] if rows else []
        print(f,y,hdr and hdr[1][:120],'months',len(rows),'match printed totals within',max(abs(a-b) for a,b in zip(S,tot)) if tot else None,'total',tot and tot[-1])
        if y in seen: continue
        seen.add(y)
        for mth,v in rows:
            for c,x in zip(CL,v): w.writerow([y,mth,c,round(x),f.split('__')[1],'B09'])
# monthly customers and revenue
latest={}
for f in sorted(glob.glob(R+'PEPBSAR202*.txt'),key=lambda x:int(re.search(r'__(\d+)',x)[1])):
    a=re.search(r'__(\d+)',f)[1]
    for p in open(f,errors='ignore').read().split('\f'):
        for me,pat in (('customers',r'(\d{4}) BSA Class Customer Counts'),('billed_distribution_revenue_usd',r'(\d{4}) Monthly Billed Distribution Revenue')):
            m=re.search(pat,p)
            if not m: continue
            part=p[m.start():].split('Deferred (Over)')[0]
            for l in part.split('\n'):
                q=re.match(r'\s*(R|MMA|GS ND|GS LV|GS 3A|MGT LV|GT LV|GT 3A|GT 3B|Total)\s+(\$?\s*[\d(-].*)$',l)
                if not q: continue
                v=[n(x) for x in re.findall(r'\([\d,]+\)|[\d,]*\d|(?<=\s)-(?=\s|$)',q[2])]
                latest[me,int(m[1]),q[1]]=(a,v[:12] if me=='customers' else v,part)
w=csv.writer(open(O+'/monthly_customers_and_billed_revenue_2025_2026.csv','w'));w.writerow("year month metric rate_schedule value attachment_id source_id".split())
import collections;S=collections.defaultdict(float);T={}
for (me,y,c),(a,v,_) in sorted(latest.items()):
    nm=12
    if me!='customers':
        # last value before next label is TOTAL; find index i where v[i]==sum(v[:i])
        k=next((i for i in range(1,len(v)) if i>=1 and abs(v[i]-sum(v[:i]))<=i+1 and v[i]>0 and i>=2),None)
        if k is None: print('no total check',me,y,c,len(v),v[:14]);continue
        nm=k
    for i,x in enumerate(v[:nm]):
        if x==0 and me=='customers': continue
        if c=='Total': T[me,y,i]=x;continue
        w.writerow([y,i+1,me,c,int(x),a,'B08']);S[me,y,i]+=x
for k in sorted(T): 
    if T[k]: print(k[0][:9],k[1],k[2]+1,'sum of classes',round(S[k]),'printed',round(T[k]))
