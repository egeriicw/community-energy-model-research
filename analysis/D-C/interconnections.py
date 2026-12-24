"""Aggregate Pepco's public monthly list of final interconnection approvals (FC1050). No addresses are written.
Usage: python3 -I interconnections.py 253168.txt OUT.csv"""
import re,sys,csv,collections as C
P=re.compile(r'^\s*(\S.*?)\s{2,}Washington\s+DC\s+(\S+)\s+([\d,.]+)(?:\s+([\d,.]+))?\s+(\S.*?)\s*$',re.I)
n=bad=0;A=C.defaultdict(lambda:[0,0.0,0.0,0,set()]);tot=0;ex=[]
for l in open(sys.argv[1]):
    if not re.search(r'\sWashington\s+DC\s',l,re.I): 
        if re.search(r'(Solar|Battery|Storage|Wind)\s*$',l): bad+=1;ex.append(l[:0]+re.sub(r'\d+ .*?  ','<a> ',l)[:120])
        continue
    m=P.match(l)
    if not m: bad+=1; ex.append(re.sub(r'^\s*\S.*?\s{2,}','<addr> ',l).strip()[:120]); continue
    f=lambda s:float(s.replace(',','')) if s else 0
    ad,lev,ac,dc,ty=m[1],m[2],f(m[3]),f(m[4]),m[5]
    q=re.search(r'\b(NW|NE|SE|SW)\b',ad.upper());q=q[1] if q else 'unknown'
    b='under 10' if ac<10 else '10 to under 20' if ac<20 else '20 to under 100' if ac<100 else '100 to under 500' if ac<500 else '500 and over'
    a=A[(q,b,ty)];a[0]+=1;a[1]+=ac;a[2]+=dc;a[3]+=m[4] is None;a[4].add(re.sub(r'\W+',' ',ad.upper()));n+=1;tot+=ac
print('rows',n,'unparsed',bad,'AC MW',round(tot/1000,1),C.Counter(k[2] for k in A for _ in range(A[k][0])).most_common(8));print(ex[:8])
w=csv.writer(open(sys.argv[2],'w',newline=''));w.writerow('as_of quadrant size_band_kw_ac system_type approvals distinct_addresses ac_kw dc_kw_where_given rows_without_dc source_id'.split())
for (q,b,t),a in sorted(A.items()):w.writerow(['2026-10-31',q,b,t,a[0],len(a[4]),round(a[1],1),round(a[2],1),a[3],'C11'])
