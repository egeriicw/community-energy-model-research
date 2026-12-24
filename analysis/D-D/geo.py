"""Non-major outages with ward, location, feeder, customers (monthly outage report, Attachments 1-1..1-5)."""
import re,csv,glob,collections
T="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/txt/";OUT="/home/user/community-energy-model-research/data/pepco-public/D/"
rep={'2019':'91463','2020':'113215','2021':'143833','2022':'183722','2023':'197190','2024':'215555','2025':'235373','2026':'252331'}
rows={};c=collections.Counter()
def nf(f):
    m=re.match(r'\d+',f); return m.group(0).zfill(5)+f[m.end():]
for y,fid in rep.items():
    t=open(glob.glob(T+fid+"_*.txt")[0],errors='replace').read()
    for l in t.split('\n'):
        d=re.search(r'\b(\d{1,2}-(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec))\b',l)
        if not d or len(l)<100: continue
        w=re.search(r'\b(NW|NE|SE|SW)\s+([1-8])\b',l[:90]) or None
        ward=quad=None
        if w: quad,ward=w.groups()
        else:
            w=re.search(r'^\s*(?:\S+\s+)*?([1-8])\s+(NW|NE|SE|SW)\b',l[:90])
            if w: ward,quad=w.groups()
        o=re.search(r'\b(OH|UG)\s+(\S.*)$',l)
        if not (ward and o): c['nohead']+=1; continue
        m=re.match(r'(.*?\S)\s{2,}(\S.*?\S)\s*(?:\s{2,}|(?<=[a-z,]))(\d{2,5}[A-Z]?)\s+(\d{1,4})\s+(\d{1,4})\b\s*(.*)$',o.group(2))
        if not m: c['notail']+=1; continue
        loc,cause,f,a,b,rest=m.groups(); cust=re.findall(r'[\d,]+',rest)
        k=(y,d.group(1),nf(f),loc[:18],a)
        cu=int(cust[-1].replace(',','')) if cust else None
        if k not in rows or (rows[k][-2] in (None,'')): rows[k]=[y,d.group(1),ward,quad,o.group(1),loc,cause,nf(f),a,b,cu,'D-'+fid]
    print(y,sum(1 for k in rows if k[0]==y))
print(c)
w=csv.writer(open("/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/nonmajor_outages_ward_location_feeder_2019_2026.csv","w")); w.writerow("year,date,ward,quadrant,oh_ug,location,cause,feeder,time_out,time_restored,last_number_in_row,source_id".split(',')); w.writerows(rows.values())
fw=collections.defaultdict(collections.Counter)
for r in rows.values(): fw[r[7]][r[2]]+=1
print(len(fw)); w=csv.writer(open(OUT+"feeder_ward_crosswalk_from_outages.csv","w")); w.writerow(["feeder","main_ward","share_main_ward","n_outages"]+[f"ward_{i}" for i in range(1,9)]) 
for f in sorted(fw):
    n=sum(fw[f].values()); m,k=fw[f].most_common(1)[0]; w.writerow([f,m,round(k/n,2),n]+[fw[f][str(i)] for i in range(1,9)])
