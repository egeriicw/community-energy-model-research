"""Aggregate the public interconnection-approval lists to quadrant x review level. No address is written out.
Usage: python3 -I ic_quadrant.py out.csv id:month:txt ..."""
import re,sys,csv,collections
Q=[(r'\b(NW|N\.W\.?|Northwest)\b','NW'),(r'\b(NE|N\.E\.?|Northeast)\b','NE'),(r'\b(SE|S\.E\.?|Southeast)\b','SE'),(r'\b(SW|S\.W\.?|Southwest)\b','SW')]
rows=[]
for a in sys.argv[2:]:
    sid,mo,p=a.split(':');c=collections.defaultdict(lambda:[0,0.,0.,0]);bad=0
    for l in open(p,errors='replace'):
        m=re.search(r'\s([1234])\s+([\d,]*\.?\d+)(?:\s+([\d,]*\.?\d+))?\s+(Solar.*|CHP.*|.*[A-Za-z].*)$',l.rstrip())
        if not m or not re.search(r'\bDC\b|District of Columbia',l[:m.start()+1]):
            if re.search(r'\bSolar\b',l): bad+=1
            continue
        s=l[:m.start()];qq=[q for r,q in Q if re.search(r,s,re.I)]
        q=qq[0] if len(set(qq))==1 else 'unknown'
        ty='storage_plus_source' if 'torage' in m[4] else 'solar' if m[4].startswith('Solar') else 'other';k=c[(q,m[1],ty)];k[0]+=1;k[1]+=float(m[2].replace(',',''))
        if m[3]:k[2]+=float(m[3].replace(',',''));k[3]+=1
    for t in ('solar','storage_plus_source','other'): print('  ',t,sum(v[0] for k,v in c.items() if k[2]==t),round(sum(v[1] for k,v in c.items() if k[2]==t),1))
    print(sid,mo,'rows',sum(v[0] for v in c.values()),'AC kW',round(sum(v[1] for v in c.values()),1),'unparsed solar lines',bad)
    for (q,lv,ty),v in sorted(c.items()): rows.append([sid,mo,q,lv,ty,v[0],round(v[1],1),round(v[2],1),v[3]])
with open(sys.argv[1],'w',newline='') as f:
    w=csv.writer(f);w.writerow('source_id,list_date,quadrant,review_level,system_type,systems_listed,kw_ac,kw_dc_where_given,systems_with_dc'.split(','));w.writerows(rows)
