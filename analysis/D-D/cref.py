"""Monthly metered output of community solar sites (Pepco CREF meter report, FC1171, filed 2024-07-26, Attachment 5).
Columns are printed on separate page runs (site, meters, date); rows are rejoined by page position. House numbers are dropped."""
import re,csv,glob,collections,json
O="/home/user/community-energy-model-research/data/pepco-public/D/";R="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/"
P=open(glob.glob(R+"txt/206954_*.txt")[0]).read().replace('‐','-').split('\f')
N=lambda s:None if s is None or s.strip() in('','-') else float(s.replace(',','').replace('(','-').replace(')',''))
def lines(pg): return [l.rstrip() for l in P[pg-1].split('\n') if l.strip()]
isA=lambda l:re.search(r'\b70\d{8}\b',l); isC=lambda l:re.search(r'\d{1,2}/\d{1,2}/\d{4}\s+20\d\d',l)
rows=[];bad=[]
for k in range(182):
    A=[l for l in lines(95+k) if isA(l)]; C=[l for l in lines(459+k) if isC(l)]
    B=[l for l in lines(277+k) if not re.search(r'1\. ?[a-d]|Street|kWh|ATTACH|^\s*House|^\s*\d+\s*$',l)]
    if not len(A)==len(B)==len(C): bad.append((k,len(A),len(B),len(C),B[:2])); continue
    for x,y,z in zip(A,B,C):
        m=re.search(r'(70\d{8})\s+(.*?)(?:\s{2,}(\S.*))?$',x); d=re.search(r'(.*?)(\d{1,2}/\d{1,2}/\d{4})\s+(20\d\d)\s*([A-Z][a-z]+)',z)
        t=re.split(r'\s{2,}',y.strip()); var=N(d.group(1)); 
        nums=re.findall(r'(?<!\S)(?:\(?[\d,]+(?:\.\d+)?\)?|-)(?!\S)',re.sub(r'^.*?\d{1,2}/\d{1,2}/\d{4}\S*(\s+\(.*?\))?','',y) if re.search(r'\d/\d{4}',y) else y[60:])
        rows.append((m.group(1),m.group(2),(m.group(3) or '').strip(),y,nums,var,d.group(3),d.group(4),d.group(2)))
print('pages misaligned',len(bad),bad[:8]); print(len(rows),collections.Counter(len(r[4]) for r in rows))
ok=[];x=collections.Counter()
for r in rows:
    n=[N(v) or 0 for v in r[4]]
    v=r[5] or 0
    if len(n)==2: c,p=n
    elif len(n)==1: c,p=(n[0],None) if abs(abs(v)-abs(n[0]))<1 and v<0 else (None,n[0])
    else: c=p=None
    good=abs(((p or 0)-(c or 0))-v)<=1.5; x[(len(n),good)]+=1
    q=re.search(r'\b(NW|NE|SE|SW)\b',r[3]); ok.append((r,c,p,good,q.group(1) if q else ''))
print(x)
print([ (r[0][0],r[0][3][:90],r[0][4],r[0][5]) for r in ok if not r[3]][:10])
json.dump([[r[0],r[1],r[2],r[3],c,p,g,q,r[6],r[7],r[8]] for r,c,p,g,q in ok],open(R+"cref_rows.json","w"))
# site size: match address (used only in memory) to the public interconnection list
L=open(glob.glob(R+"txt/252347_*.txt")[0],errors='replace').read().split('\n')
S={'STREET':'ST','AVENUE':'AVE','ROAD':'RD','PLACE':'PL','TERRACE':'TER','DRIVE':'DR','LANE':'LN','COURT':'CT','BOULEVARD':'BLVD','NORTH':'N','SOUTH':'S','EAST':'E','WEST':'W','NORTHEAST':'NE','NORTHWEST':'NW','SOUTHEAST':'SE','SOUTHWEST':'SW','AV':'AVE'}
def norm(s):
    s=re.sub(r'[.,#]',' ',s.upper()); return ' '.join(S.get(w,w) for w in s.split())
kw=collections.defaultdict(list);tot=[0,0.0]
for l in L:
    m=re.search(r'\b(DC|D\.C\.|Dc|dc|District of Columbia)\s+([1-4])\s+([\d,]*\.?\d+)(?:\s+([\d,]*\.?\d+))?\s+(\S.*)$',l)
    if m:
        tot[0]+=1;tot[1]+=float(m.group(3).replace(',',''))
        ad=norm(l[:m.start()]); ad=re.sub(r'\b(WASHINGTON|WASH)\b.*','',ad).strip()
        a=re.search(r'(\d+)\s+(.*?\b(?:NW|NE|SE|SW))\b',ad)
        if a: kw[a.group(1)+' '+a.group(2)].append(float(m.group(3).replace(',','')))
print('interconnection list Dec 2026',tot)
site={}
M='January February March April May June July August September October November December'.split()
out=[];agg=collections.defaultdict(lambda:[0,0.0,0.0,0])
for r,c,p,g,q in ok:
    st=re.sub(r'\s+\d{1,2}/\d{1,2}/\d{4}.*','',r[3].strip()); h=re.match(r'\d+',r[2] or ''); 
    key=norm((h.group(0) if h else '')+' '+st); v=kw.get(key); 
    size=v[0] if v and len(v)==1 else ''
    mo=f"{r[6]}-{M.index(r[7])+1:02d}" if r[7] in M else ''
    out.append([r[0],q,mo,r[8],c if c is not None else '',p if p is not None else '',int(g),size])
hdr="installation_no,quadrant,billing_month,meter_read_date,site_meter_kwh,pepco_meter_kwh,matches_printed_variance,ac_kw_from_interconnection_list,source_id"
w=csv.writer(open(O+"community_solar_monthly_output_2018_2023.csv","w")); w.writerow(hdr.split(','))
for o in sorted(out): w.writerow(o+['D-206954'])
print(len(out),'rows',len({o[0] for o in out}),'sites; good',sum(o[6] for o in out),'months',min(o[2] for o in out if o[2]),max(o[2] for o in out),'with kW',len({o[0] for o in out if o[7]!=''}))
# yield test: sites with size, complete calendar 2023/2022
Y=collections.defaultdict(dict)
for o in out:
    if o[7]!='' and o[6] and (o[5] not in('',0) or o[4] not in('',0)): Y[(o[0],o[2][:4],o[7])][o[2]]=o[5] or o[4]
f=[(sum(v.values())/k[2]) for k,v in Y.items() if len(v)==12]
f.sort(); print('site-years',len(f),'kWh per kWac p10/50/90',[round(f[int(len(f)*x)]) for x in(.1,.5,.9)])
# check against printed site totals (Attachment 3)
seg='\n'.join(P[82:95]); T={}
for m in re.finditer(r'\b(70\d{8})\s+([\d,]+|-)\s+([\d,]+|-)\s',seg): T[m.group(1)]=(N(m.group(2)) or 0,N(m.group(3)) or 0)
s=collections.defaultdict(lambda:[0,0])
for o in out: s[o[0]][0]+=o[5] or 0; s[o[0]][1]+=o[4] or 0
hit=[k for k in T if k in s and abs(s[k][0]-T[k][0])<=2 and abs(s[k][1]-T[k][1])<=2]
print('sites printed',len(T),'both totals match',len(hit),'printed kWh',sum(v[0] for v in T.values()),'extracted',sum(v[0] for v in s.values())); print([(k,T[k],s[k]) for k in T if k in s and k not in hit][:5])
