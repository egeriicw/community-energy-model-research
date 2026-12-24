"""Ward + place per feeder. A: annual outage lists 2024-26 (geo.py output, feeder validated). B: single-event 'Non-Major Customer Outage' filings 2022-2026."""
import re,csv,glob,json,collections,datetime
R="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/";O="/home/user/community-energy-model-research/data/pepco-public/D/"
rd=lambda n:list(csv.DictReader(open(O+n)))
z=lambda f:(re.match(r'\d+',f).group(0).zfill(5)+re.sub(r'^\d+','',f))
valid={z(x['feeder']) for x in rd("outage_events_by_feeder_2019_2026.csv")}|{x['feeder'] for x in rd("feeder_reliability_indices_2019_2026.csv")}|{x['feeder'] for x in rd("dlc_devices_by_feeder_quarterly.csv")}
rows=[[x['year'],x['date'],x['feeder'],x['ward'],x['quadrant'],x['oh_ug'],x['location'],x['cause'],x['source_id']] for x in csv.DictReader(open(R+"nonmajor_outages_ward_location_feeder_2019_2026.csv")) if x['feeder'] in valid and int(x['year'])>=2024]
na=len(rows); date={}
for fn in ("pepco.json","pepco_old.json"):
    for f in json.load(open(R+fn)): date[str(f['filingId'])]=(f['rDate'][:10],f['docketNumber'],f['desc'])
n=0
for g in glob.glob(R+"txt/*.txt"):
    fid=g.split('/')[-1].split('_')[0]
    if fid not in date or not date[fid][1].startswith('SO') or date[fid][0]<'2022-01-15': continue
    t=open(g,errors='replace').read()
    if not re.search('NON-MAJOR CUSTOMER OUTAGE',t,re.I) or len(t)>25000: continue
    i=t.find('Outage Cause'); j=t.find('NOTE:'); b=t[i:j] if i>0 and j>i else t
    fe={z(x) for x in re.findall(r'\((\d{5}[A-Z]?)\)',b)}&valid; w=re.findall(r'\b(NW|NE|SE|SW)?\s+([1-8])\s+(?:\(?\d\d?/\d\d?\)?\s*)?\d{3,4}\b',b)
    if len(fe)!=1 or len({x[1] for x in w})!=1: continue
    loc=re.findall(r'(?:Vicinity of|\d+ (?:Block|Blk)|\d{2,5} )[^\n]*?(?:NW|NE|SE|SW)\b',b); n+=1
    d=re.search(r'OUTAGE\s+([A-Z][a-z]+ \d+, ?\d{4})',t)
    rows.append([date[fid][0][:4],d.group(1) if d else 'filed '+date[fid][0],fe.pop(),w[0][1],w[0][0],(re.search(r'\((OH|UG)\)',b) or [0,''])[1],re.sub(r'\s+',' ',loc[0]) if loc else '', '',f'D-{fid}'])
rows=[r[:6]+[re.sub(r'^\s*\d{2,5}[A-Z]?\s+(?!\s*(?:Bl|block))','',re.sub(r'& *\d{2,5} +','& ',r[6]),flags=re.I)]+r[7:] for r in rows]  # drop house numbers
print(na,n,len(rows)); w=csv.writer(open(O+"outage_places_by_feeder_2022_2026.csv","w")); w.writerow("year,date,feeder,ward,quadrant,oh_ug,place,cause,source_id".split(',')); w.writerows(sorted(rows))
fw=collections.defaultdict(collections.Counter)
for r in rows: fw[r[2]][r[3]]+=1
w=csv.writer(open(O+"feeder_ward_crosswalk_from_outages.csv","w")); w.writerow(["feeder","main_ward","share_main_ward","n_outages"]+[f"ward_{i}" for i in range(1,9)])
for f in sorted(fw):
    k=sum(fw[f].values());m,c=fw[f].most_common(1)[0];w.writerow([f,m,round(c/k,2),k]+[fw[f][str(i)] for i in range(1,9)])
print(len(fw),'feeders with ward')
