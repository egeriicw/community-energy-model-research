"""Master index: all Pepco filings 2024-01-01 to 2026-12-24 and docket table."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
import json,re,csv,collections,datetime,edk
O="/home/user/community-energy-model-research/data/pepco-public/D/"
p=json.load(open(edk.R+"pepco.json"));T=json.load(open(edk.R+"titles.json"))
key=lambda x:re.sub(r'(-[EGMT])? - \d+.*$','',x.strip())
A={'PEPACR','DRPEPACR','FC766-ACR','FERC20','PEPCAM','PEPIA','PEPADTR','ASMT','FC1119','PEPISCR','PEPPIWGR'}
B={'FC1176','DR1176','DCC20','FC1150','FC1139','FC1156','DR1156','PEPBSAR','ET2','ET0','DRET','FC939','GD-2023-02','RM2-','PEPRADR','DR-PEPRADR','FC1120','FC1185','DR1185'}
C={'FC1130','DR1130','FC1182','FC1163','DR1163','FC1166','RM48','RM29','RM42','RM43','FC1167','FC1144','ET2025-02','RM40','GD-2019-04'}
def lane(k):
    for L,S in(('C',C),('A',A),('B',B)):
        if any(k.startswith(s) for s in S): return L
    return 'D'
rows=[];dk=collections.defaultdict(list)
for f in sorted(p,key=lambda f:(f['rDate'],f['filingId'])):
    ks=[key(x) for x in f['docketNumber'].split(',')]
    for k in dict.fromkeys(ks): dk[k].append(f)
    at=f['atts'] or [None]
    for a in at:
        rows.append([f['rDate'][:10],f['docketNumber'],';'.join(dict.fromkeys(ks)),';'.join(dict.fromkeys(map(lane,ks))),f['desc'],f['filingId'],'yes' if f['isConfidential'] else 'no',a['attachmentId'] if a else '',a['filename'] if a else '',a['pageCount'] if a else '',a['fileSize'] if a else '',edk.url(a) if a else ''])
w=csv.writer(open(O+"pepco-filings-index.csv","w"));w.writerow("date,docket_numbers_as_filed,cases,lanes,title,filing_id,confidential,attachment_id,filename,pages,bytes,url".split(','));w.writerows(rows)
print('rows',len(rows),'filings',len({r[5] for r in rows}),'per year',collections.Counter(f['rDate'][:4] for f in p),'conf',collections.Counter(f['rDate'][:4] for f in p if f['isConfidential']))
MON='January February March April May June July August September October November December'.split()
def norm(d):
    d=re.sub(r"^Pepco[’'`]?s? ?|[’']",'',d); d=re.sub(r'\b('+'|'.join(MON)+r')\b|\b20\d\d(-20\d\d)?\b|\d+[/.]\d+[/.]\d+|\b(First|Second|Third|Fourth|1st|2nd|3rd|4th|Q[1-4])\b|\d+|[.,()“”"]',' ',d,flags=re.I); return re.sub(r'\s+',' ',d).strip().lower()[:55]
out=[]
for k,fs in dk.items():
    v=T.get(k) or []; cap=edk.clean((next((c for c in v if c['caseNumber']==k),v[0] if v else {}) or {}).get('caseCaption'))
    g=collections.defaultdict(list)
    for f in fs: g[norm(f['desc'])].append(f)
    rec=[]
    for n,x in sorted(g.items(),key=lambda z:-len(z[1])):
        if len(x)<3 or not re.search('report|update|list|status|schedule|adjust|rider|filing|notice|summary|data',n): continue
        ds=sorted({f['rDate'][:10] for f in x}); gaps=[(datetime.date.fromisoformat(b)-datetime.date.fromisoformat(a)).days for a,b in zip(ds,ds[1:])]
        if not gaps: continue
        m=sorted(gaps)[len(gaps)//2]; fr='several a week' if m<=3 else 'weekly' if m<=9 else 'every two weeks' if m<=20 else 'monthly' if m<=45 else 'every two months' if m<=75 else 'quarterly' if m<=120 else 'twice a year' if m<=230 else 'yearly'
        rec.append(f"{x[0]['desc'][:80].strip()} [{len(x)}, {fr}]")
    y=collections.Counter(f['rDate'][:4] for f in fs)
    out.append([k,cap,lane(k),len(fs),y['2024'],y['2025'],y['2026'],sum(bool(f['isConfidential']) for f in fs),fs[0]['rDate'][:10],fs[-1]['rDate'][:10],' | '.join(rec[:4])])
out.sort(key=lambda r:(r[2],-r[3]))
w=csv.writer(open(O+"pepco-dockets.csv","w"));w.writerow("case,case_title_as_printed,lane,pepco_filings,filings_2024,filings_2025,filings_2026,confidential,first_in_period,last_in_period,recurring_filings".split(','));w.writerows(out)
print(len(out),'dockets',collections.Counter(r[2] for r in out),{L:sum(r[3] for r in out if r[2]==L) for L in 'ABCD'})
for r in out:
    if r[3]>=6: print(r[0],'|',r[2],r[3],'|',r[10][:230])
