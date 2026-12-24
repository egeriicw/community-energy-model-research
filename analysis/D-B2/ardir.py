"""Pepco monthly disconnection/arrears reports (ARDIR): take every monthly filing, keep the latest filing's figure for each month"""
import re,glob,csv,os,sys
S="/tmp/claude-0/s/105343616819/scratchpad/data-B2/raw/"
MON='January February March April May June July August September October November December'.split()
meta={}
for ix in glob.glob(S+'index_ARDIR*.tsv'):
    for l in open(ix):
        c=l.rstrip('\n').split('\t')
        for m in re.finditer(r'(\d+)~([0-9a-f-]{36}\.pdf)~',l): meta[m[1]]=(c[0],c[1].split(',')[0],c[3])
ROW=[(r'number of low.?income residential customers\b(?! in| def)',None,'low_income_customers'),(r'number of residential customers\b(?! in| def| with)',None,'residential_customers'),
(r'number of low.?income residential terminations',None,'low_income_terminations'),(r'number of residential terminations',None,'residential_terminations'),
(r'number of low.?income residential service arrear',None,'low_income_restorations'),(r'number of residential service arrear',None,'residential_restorations'),
(r'notices issued to low.?income',None,'low_income_notices'),(r'notices issued to residential',None,'residential_notices'),
(r'total revenues? from low',None,'low_income_revenue_usd'),(r'total revenues? from residential',None,'residential_revenue_usd')]
out={};files=0
for f in sorted(glob.glob(S+'txt/ARDIR*.txt')):
    a=re.search(r'__(\d+)',f)[1];d,dk,who=meta.get(a,('','',''))
    t=open(f,errors='ignore').read()
    if 'low income' not in t.lower() or 'terminations' not in t: continue
    y=re.search(r'(January|February|March|April|May|June|July|August|September|October|November|December),?\s+(20\d\d)\s*\n?\s*information',t)
    rm=y[1] if y else None;yr=int(y[2]) if y else None
    if not yr: # infer: report filed the month after
        yy,mm=int(d[:4]),int(d[5:7]);yr=yy if mm>1 else yy-1
    used=0
    for p in t.split('\f'):
        hdr=None;low=False;sec=''
        for l in p.split('\n'):
            h=[m for m in re.findall(r'\b('+'|'.join(MON)+r')\b',l)]
            if len(h)>=3: hdr=h;continue
            if not hdr: continue
            ll=l.strip()
            if re.search('customers in arrears and total',ll): sec='low_income_arrears' if 'low' in ll else 'residential_arrears';continue
            if re.search('accounts determined uncoll',ll): sec='low_income_bad_debt' if 'low' in ll else 'residential_bad_debt';continue
            if re.search('deferred payment',ll): sec='low_income_payment_plans' if 'low' in ll else 'residential_payment_plans';continue
            name=None
            m=re.match(r'([#$])\s*(customers in arrears|deem|Time)',ll)
            if m and sec: name=sec+('_number' if m[1]=='#' else '_usd');body=ll[m.end():]
            else:
                for rx,_,n in ROW:
                    m=re.search(rx,ll)
                    if m: name=n;body=ll[m.end():];break
            if not name: continue
            v=[x for x in re.findall(r'(?<![A-Za-z\d])\$?\s?(\d[\d,]*(?:\.\d+)?)',re.sub(r'\(TPA\)','',body))]
            v=[float(x.replace(',','')) for x in v]
            if not v or len(v)>len(hdr): continue
            for mo,x in zip(hdr,v):
                k=(yr,MON.index(mo)+1,name)
                if x==0 and k not in out: pass
                if k not in out or out[k][1]<=d: out.setdefault(k,None); prev=out[k]; out[k]=(x,d,dk,a,1+(prev[4] if prev else 0),(prev[5] if prev else set())|{x})
                used+=1
    files+=used>0
names=sorted({k[2] for k in out});ym=sorted({k[:2] for k in out})
if __name__=='__main__':
    print(files,'files',len(ym),'months',ym[0],ym[-1])
    for y in range(2017,2027): print(y,{n:sum(1 for k in out if k[0]==y and k[2]==n and out[k][0]) for n in names})
    for y,m in ym[::9]: print(y,m,[out.get((y,m,n),('',))[0] for n in ('residential_customers','low_income_customers','residential_arrears_number','residential_arrears_usd','residential_revenue_usd','low_income_revenue_usd')])
    rev=[(k,v[5]) for k,v in out.items() if len(v[5])>1];print('restated',len(rev),sorted(rev,key=lambda r:r[0])[:8])
