"""Feeder-to-block links from DDOT construction permits. Keeps no free text, names or emails."""
import json,glob,re,collections,csv,datetime
D='/tmp/claude-0/s/105343616819/scratchpad/data-E/'; R='/home/user/community-energy-model-research/data/pepco-public/'
rows=[r for f in sorted(glob.glob(D+'raw/tops/*.json')) for r in json.load(open(f))]
fm={r['feeder'].strip():r for r in csv.DictReader(open(R+'D/feeder_master.csv'))}
ws={r['feeder_id']:r for r in csv.DictReader(open(R+'C/map-derived/dc_feeder_ward_shares.csv'))}
known=set(fm)|set(ws)
KW=re.compile(r'(?:FEEDERS?|FDRS?|DC\s?PLUG)[^0-9]{0,12}((?:#?\s*\d{3,5}(?!\d)[\s,&/;]*(?:AND\s*)?)+)')
out={}
drop=collections.Counter()
for r in rows:
    t=(r['WorkDetail'] or '').upper()
    s=set()
    for m in KW.finditer(t):
        for n in re.findall(r'\d{3,5}(?!\d)',m[1]):
            n=n.zfill(5)
            if n in known: s.add(n)
            else: drop[n]+=1
    cat=('DC PLUG undergrounding' if re.search(r'DC\s?PLUG',t) else 'extension or new conduit' if re.search(r'EXTEN|CONDUIT|DUCT',t) else 'reliability or reconductoring' if re.search(r'RECONDUC|RELIAB|PRIORITY|IMPROVE|RECLOSER|ACR',t) else 'pole or transformer work' if re.search(r'POLE|XFMR|TRANSFORMER',t) else 'other')
    d=r['IssueDate'] or r['ApplicationDate']; y=datetime.datetime.utcfromtimestamp(d/1000).year if d else ''
    for f in s:
        k=(f,r['WorkLocationFullAddress'],r['Ward'],r['ZipCode'],y,cat)
        e=out.setdefault(k,dict(trk=set(),lat=r['Latitude'],lon=r['Longitude'],smd=r['SMD'],n=len(s),aid=r['WorkLocationAddressID'])); e['trk'].add(r['TrackingNumber']); e['n']=min(e['n'],len(s))
H=['feeder','location','ward','zip','smd','latitude','longitude','year','work_type','permits','fewest_feeders_named_in_one_permit','example_permit_tracking_no','source_id']
with open(D+'out/feeder_locations_from_ddot_permits.csv','w',newline='') as fo:
    w=csv.writer(fo); w.writerow(H)
    for k,e in sorted(out.items(),key=lambda x:tuple(map(str,x[0]))): w.writerow([k[0],k[1],k[2],k[3],e['smd'],e['lat'],e['lon'],k[4],k[5],len(e['trk']),e['n'],min(e['trk']),'E-TOPS'])
print('rows',len(out),'feeders',len({k[0] for k in out}),'years',collections.Counter(k[4] for k in out)); print('unknown numbers dropped',drop.most_common(12))
print('multi-ward/zip strings',collections.Counter(k[2] for k in out).most_common(12))
hit=tot=share=0; bad=[]
for k,e in out.items():
    if k[0] in ws and str(k[2]).strip().isdigit():
        tot+=1; s=float(ws[k[0]].get(f'share_ward_{k[2]}',0) or 0); ok=s>0; hit+=ok
        if not ok: bad.append((k[0],k[2],e['n'],k[5]))
print('ward falls on feeder route per map',hit,tot,round(hit/tot,3)); print(collections.Counter(b[0] for b in bad).most_common(15))
print('single-feeder permits only',sum(1 for k,e in out.items() if e['n']==1 and k[0] in ws and float(ws[k[0]].get(f'share_ward_{k[2]}',0) or 0)>0),sum(1 for k,e in out.items() if e['n']==1 and k[0] in ws and str(k[2]).isdigit()))
print('feeders not in map layer',sorted({k[0] for k in out}-set(ws)))
