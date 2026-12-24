"""AOBA DR 12-38 Attachment: monthly customers, kWh, billed kW by schedule, Jan 2009-Jun 2023 -> tidy csv"""
import re,csv,os,sys
R="/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/";O=sys.argv[1]
t=open(R+"txt/DR1176-95__196097.txt").read()
t=t[re.search(r'QUESTION NO\. 38',t).start():]
P=t.split('\f')
pages={}
for p in P:
    m=re.search(r'Page (\d+) of 52',p)
    if m and '12-38' in p: pages[int(m[1])]=p
MON=dict(zip('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(),range(1,13)))
hdr=re.compile(r'(?:Jan)-(\d\d)\s')
num=re.compile(r'\(?-?[\d,]*\d(?:\.\d+)?\)?|-(?=\s|$)')
def vals(s): 
    out=[]
    for x in num.findall(s):
        x=x.replace(',','')
        if x=='-': out.append(0.0)
        elif x.startswith('('): out.append(-float(x.strip('()')))
        else: out.append(float(x))
    return out
rows=[];issues=[]
for metric,start in (('customers',1),('kwh',16),('kw',31)):
    # row labels from the first page of the block, split by header lines (sections)
    secs=[];cur=None
    for l in pages[start].split('\n'):
        if hdr.search(l):
            cur=[re.sub(r'\s+',' ',l[:l.index('Jan-')]).strip(),[]];secs.append(cur);continue
        if cur is None: continue
        m=re.match(r'\s*(.*?[A-Za-z)])\s{2,}((?:\(?-?[\d,.]+\)?|-)(?:\s+(?:\(?-?[\d,.]+\)?|-))*)\s*$',l)
        if m: cur[1].append((m[1].strip(),vals(m[2])))
    for k in range(15):
        pg=pages[start+k];yr=2009+k;n=12 if yr<2023 else 6
        if k==0: data=[(s,[(lab,v) for lab,v in r]) for s,r in secs]
        else:
            data=[];cur=None
            blocks=[]
            for l in pg.split('\n'):
                if hdr.search(l): cur=[];blocks.append(cur);continue
                if cur is None or not re.search(r'\d|-',l): continue
                v=vals(l)
                if len(v)==n: cur.append(v)
                elif v and l.strip() and 'Page' not in l and 'AOBA' not in l and 'FC1176' not in l: issues.append((metric,yr,len(v),l.strip()[:120]))
            data=blocks
        if k and len(data)!=len(secs): issues.append((metric,yr,'sections',len(data),len(secs)))
        for si,(sname,sr) in enumerate(secs):
            if k==0: rr=data[si][1]
            else:
                if si>=len(data): continue
                if len(data[si])!=len(sr): issues.append((metric,yr,sname,'rows',len(data[si]),len(sr)))
                rr=[(sr[i][0],data[si][i]) for i in range(min(len(sr),len(data[si])))]
            for lab,v in rr:
                if len(v)!=n: issues.append((metric,yr,lab,len(v)));continue
                for mth in range(n): rows.append((yr,mth+1,metric,sname or 'Rate Schedule',lab,v[mth]))
for i in issues: print(i)
for s,r in secs: print(s,[x[0] for x in r])
import collections
idx={(y,m,me,s,l):v for y,m,me,s,l,v in rows}
# checks: components sum to printed totals
bad=0;chk=0
for me in ('customers','kwh','kw'):
  for y in range(2009,2024):
    for m in range(1,13):
      g=[(l,v) for (yy,mm,mm2,s,l),v in idx.items() if yy==y and mm==m and mm2==me and s=='Rate Schedule']
      if not g: continue
      tot=[v for l,v in g if l.startswith('Total Retail')]
      comp=sum(v for l,v in g if not l.startswith('Total'))
      if tot:
        chk+=1
        if abs(comp-tot[0])>5: bad+=1; print('mismatch',me,y,m,comp,tot[0]) if bad<15 else None
print('checked',chk,'bad',bad,'rows',len(rows))
w=csv.writer(open(O+"/monthly_billing_determinants_2009_2023.csv","w"));w.writerow("year month metric section rate_schedule value source_id".split())
for r in rows: w.writerow([*r[:5],int(r[5]) if r[5]==int(r[5]) else r[5],'B07'])
