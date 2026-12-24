"""Public interconnection approval lists (FC1050): aggregate address-level rows to month x quadrant x level (no addresses kept)."""
import re,glob,json,csv,collections
R="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/";O="/home/user/community-energy-model-research/data/pepco-public/D/"
p=json.load(open(R+"pepco.json"));out=[];st=[]
for f in sorted(p,key=lambda f:f['rDate']):
    if f['isConfidential'] or not re.search('final interconnection|Monthly Interconnection',f['desc']): continue
    g=glob.glob(f"{R}txt/{f['filingId']}_*.txt")
    if not g: st.append([f['rDate'][:10],f['filingId'],'not downloadable']); continue
    t=open(g[0],errors='replace').read()
    if len(t)<5000: st.append([f['rDate'][:10],f['filingId'],'not downloadable']); continue
    A=collections.defaultdict(lambda:[0,0.0,0.0,0]); n=0;ty=collections.Counter()
    for l in t.split('\n'):
        m=re.search(r'\b(DC|D\.C\.|Dc|dc|District of Columbia)\s+([1-4])\s+([\d,]*\.?\d+)(?:\s+([\d,]*\.?\d+))?\s+(\S.*)$',l)
        if not m: continue
        _,lv,ac,dc,typ=m.groups(); ad=l[:m.start()]; U=re.sub(r'\bN\.? ?W\b\.?|NORTHWEST','NW',re.sub(r'\bN\.? ?E\b\.?|NORTHEAST','NE',re.sub(r'\bS\.? ?E\b\.?|SOUTHEAST','SE',re.sub(r'\bS\.? ?W\b\.?|SOUTHWEST','SW',ad.upper())))); q=re.search(r'(NW|NE|SE|SW)\b',U); n+=1; ty[re.sub(r'\s+',' ',typ.strip())]+=1
        k=(q.group(1) if q else 'unknown',lv); A[k][0]+=1; A[k][1]+=float(ac.replace(',','')); 
        if dc: A[k][2]+=float(dc.replace(',',''));A[k][3]+=1
    tot=re.findall(r'(?:Total|TOTAL).*',t)[:3]
    st.append([f['rDate'][:10],f['filingId'],n,round(sum(v[1] for v in A.values())),ty.most_common(5),tot])
    for (q,lv),v in sorted(A.items()): out.append([f['rDate'][:7],q,lv,v[0],round(v[1],1),round(v[2],1),v[3],f"D-{f['filingId']}"])
for s in st: print(s)
w=csv.writer(open(O+"interconnected_solar_by_quadrant_monthly.csv","w")); w.writerow("list_filed_month,quadrant,review_level,systems_listed,kw_ac,kw_dc_where_given,systems_with_dc,source_id".split(',')); w.writerows(out)
