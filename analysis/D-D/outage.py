"""Parse Pepco monthly outage reports: event list (Att 1) and feeder indices (Att 1-6)."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
from edk import *
import csv,glob,collections
T=R+"txt/"; OUT="/home/user/community-energy-model-research/data/pepco-public/D/"
ev=re.compile(r'^\s*(\d{6,8})\s+(\d+)\s+(\d\d?/\d\d?/\d{4})\s+(\d\d?:\d\d(?::\d\d)? [AP]M)\s+(\d\d?:\d\d(?::\d\d)? [AP]M)\s+([\d,.]+)\s+(\S.*?)\s{2,}(.*)$')
rep={'2019':'91463','2020':'113215','2021':'143833','2022':'183722','2023':'197190','2024':'215555','2025':'235373','2026':'252331'}
rows=[];bad=collections.Counter();badl=[]
for y,fid in rep.items():
    t=open(glob.glob(T+fid+"_*.txt")[0],errors='replace').read()
    i=t.find('Attachment 1-1'); seg=t[:i] if i>0 else t
    pages=seg.split('\f')
    for l in seg.replace('\f','').split('\n'):
        m=ev.match(l)
        if not m:
            if re.match(r'^\s*\d{6,8}\s+\d',l): bad[y]+=1; badl.append(l[:200])
            continue
        x=re.split(r'\s{2,}',m.group(8).strip())
        # tail: ... cause, equipment, cust, minutes, feeder
        q=re.search(r'([\d,]+)\s+([\d,.]+)\s+(\w[\w-]*)\s*$',m.group(8))
        if not q: bad[y]+=1; badl.append(l[:200]); continue
        head=re.split(r'\s{2,}',m.group(8)[:q.start()].strip())
        rows.append([m.group(1),m.group(2),m.group(3),m.group(4),m.group(5),m.group(6).replace(',',''),m.group(7).strip(),head[0],head[1] if len(head)>1 else '',q.group(1).replace(',',''),q.group(2).replace(',',''),q.group(3),'D-'+fid])
print(collections.Counter(r[-1] for r in rows),bad); print('\n'.join(badl[:12]))
w=csv.writer(open(OUT+"outage_events_by_feeder_2019_2026.csv","w")); w.writerow("event_id,nested,date,begin_time,end_time,duration_min,construction,cause,equipment,customers_affected,customer_minutes,feeder,source_id".split(',')); w.writerows(rows)
ix=re.compile(r'^\s*(\d{3,5}[A-Z]?)\s+([\d.,]+)\s+([\d.,]+)\s+([\d.,]+)\s+([\d.]+)\s*$'); fi=[]
p=json.load(open(R+"pepco.json"))
p+=[dict(rDate=a,filingId=b,docketNumber='SO20',desc="Pepco's Monthly Report") for a,b in (('2020-01-15',91463),('2021-01-15',113215),('2022-01-14',143833),('2023-01-17',183722))]
for f in sorted(p,key=lambda f:f['rDate']):
    if not re.search(r'(^|, )SO20',f['docketNumber']) or not re.search('Pepco.s Monthly (Outage )?Report',f['desc'],re.I): continue
    g=glob.glob(T+str(f['filingId'])+"_*.txt")
    if not g: print('no text',f['filingId']);continue
    t=open(g[0],errors='replace').read(); 
    w0=re.search(r'([A-Z][a-z]+ \d+, ?\d{4})\s*-\s*([A-Z][a-z]+ \d+, ?\d{4})\s+Indices',t); n=0
    pg=[q for q in t.split('\f') if re.search('SAIFI',q) and re.search(r'CAIDI',q) and re.search('SPC',q)]
    # continuation pages carry the attachment number but may lose the heading
    pg+=[q for q in t.split('\f') if q not in pg and re.search(r'Attachment\s+1-6',q)]
    for q in pg:
        q=re.sub(r'\s+Page \d+ of \d+.*','',q)
        if f['filingId'] in (91463,113215,143833,183722):
            for l in q.split('\n'):
                k=l.replace(',','').split()
                if not k or not all(re.fullmatch(r'\d+[A-Z]?|\d*\.\d+',z) for z in k): continue
                b=[k[:4],k[4:]] if len(k) in (8,9) else [k] if len(k) in (4,5) else []
                for z in b:
                    if re.fullmatch(r'\d{2,5}[A-Z]?',z[0]) and '.' in z[1]:
                        n+=1; fi.append(['','',*z,*(['']*(5-len(z))),f"D-{f['filingId']}"])
            continue
        for m in re.finditer(r'(?<![\d.])(\d{3,5}[A-Z]?)\s+([\d,]*\.?\d+)\s+([\d,]*\.?\d+)\s+([\d,]*\.?\d+)\s+(0?\.\d+|0|\d\.\d+E-\d+)(?![\d.])',q):
            n+=1; fi.append([w0.group(1) if w0 else '',w0.group(2) if w0 else '',*[v.replace(',','') for v in m.groups()],f"D-{f['filingId']}"])
    j=re.search(r'\n.*Indices.*\n',t)
    print(f['rDate'][:10],f['filingId'],w0 and w0.groups(),n, None if w0 else (j and j.group(0).strip()[:100]))
json.dump(fi,open(R+"feeder_idx.json","w"))
