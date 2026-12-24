"""How much of interconnected_solar_by_quadrant_monthly.csv is not solar? System type by list and quadrant (no addresses printed)."""
import re,glob,csv,collections
T="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/txt/"
R=list(csv.DictReader(open("/home/user/community-energy-model-research/data/pepco-public/D/interconnected_solar_by_quadrant_monthly.csv")))
for s in dict.fromkeys(r['source_id'] for r in R):
    mon=[r['list_filed_month'] for r in R if r['source_id']==s][0]
    if mon not in('2024-01','2025-06','2025-08','2026-06','2026-10','2026-12'): continue
    A=collections.defaultdict(lambda:[0,0.]);Q=collections.defaultdict(float);miss=0
    for l in open(glob.glob(T+s[2:]+'_*.txt')[0],errors='replace'):
        m=re.search(r'\b(DC|D\.C\.|Dc|dc|District of Columbia)\s+([1-4])\s+([\d,]*\.?\d+)(?:\s+([\d,]*\.?\d+))?\s+(\S.*)$',l)
        if not m: miss+=bool(re.search(r'\d\s+(Solar|Co-?Gen|CHP|Natural Gas|Energy Storage)',l)); continue
        k=m[5].lower(); c='solar' if 'solar' in k and 'storage' not in k and 'thermal' not in k else 'storage' if 'storage' in k else 'generator' if re.search('gen|chp|gas',k) else 'other'
        a=float(m[3].replace(',',''))/1000; A[c][0]+=1;A[c][1]+=a
        if c=='generator': q=re.search(r'\bN\.? ?W|\bN\.? ?E|\bS\.? ?E|\bS\.? ?W',l[:m.start()],re.I); Q[re.sub(r'\W','',q[0]).upper() if q else '?']+=a
    print(mon,s,{k:(n,round(v,2)) for k,(n,v) in A.items()},'generators by quadrant',{k:round(v,2) for k,v in Q.items()},'unparsed lines',miss,'file total',round(sum(float(r['kw_ac']) for r in R if r['source_id']==s)/1000,1))
