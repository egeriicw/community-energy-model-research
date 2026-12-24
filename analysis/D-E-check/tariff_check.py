"""Look up every tabulated rate on the cited PDF page; print effective-date lines and dates."""
import csv,re,collections
D='/tmp/claude-0/s/105343616819/scratchpad/data-E/raw/'
F={'E-T02':'arc/t20100323','E-T03':'ed/17144','E-T05':'ed/23994','E-T06':'ed/19237','E-T09':'arc/t20180501','E-T10':'ed/80388','E-T12':'ed/184833','E-T14':'arc/t20261001'}
P={k:open(D+v+'.txt',errors='replace').read().split('\f') for k,v in F.items()}
R=list(csv.DictReader(open('/home/user/community-energy-model-research/data/pepco-public/E/tariff_distribution_rates_2010_2026.csv')))
c=collections.Counter(); bad=[]
for r in R:
    pg=P[r['source_id']][int(r['pdf_page'])-1]; t=re.sub(r'[\s,]','',pg); v=float(r['value']); s=set()
    for d in(2,3,4,5): s.add(f'{v:.{d}f}')
    s={x for x in s if abs(float(x)-v)<1e-9}; ok=any(x in t or x.lstrip('0') in t for x in s); sch=r['schedule'].replace(' ','') in re.sub(r'\s','',pg)
    c[(r['source_id'],ok,sch)]+=1
    if not(ok and sch): bad.append((r['source_id'],r['schedule'],r['charge'],r['season'],r['value'],r['pdf_page'],ok,sch))
for k in sorted(c): print(k,c[k])
for b in bad[:25]: print(b)
for k,p in P.items():
    d=collections.Counter()
    for r in R:
        if r['source_id']==k:
            for m in re.findall(r'(?i)(?:effective)[^\n]{0,70}?((?:January|February|March|April|May|June|July|August|September|October|November|December)\s*\d+,\s*20\d\d)',p[int(r['pdf_page'])-1]): d[m]+=1
    print(k,d.most_common(5))
