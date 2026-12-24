"""Feeder->substation evidence, cross-border customers, priority-feeder metrics, tree outages, wards, locations, long table.
usage: python3 -I build.py RAW OUT CODE TMP"""
import re,glob,csv,sys,collections,json,statistics as st
R,O,C,TMP=sys.argv[1:5]; sys.path.insert(0,C); import transcribed as T
def pages(f): return open(glob.glob(f'{R}/{f}_*.txt')[0]).read().split('\f')
def w(n,h,r):
    with open(f'{O}/{n}','w',newline='') as f: c=csv.writer(f); c.writerow(h); c.writerows(r)
    print(n,len(r))
ACR={'2012':'42271','2013':'45711','2014':'49089','2015':'54919','2016':'59862','2017':'64664','2018':'78952','2019':'85769','2020':'104302','2021':'126064','2022':'167027','2023':'187493','2024':'202348','2025':'220297','2026':'239935'}
SRC={v:'ACR'+k for k,v in ACR.items()}; SRC.update({'50498':'ACR2014-supp','65288':'ACR2017-errata','79772':'ACR2018-supp','81581':'ACR2018-errata','55944':'ACR2015-supp'})
YR=lambda s:int(re.search(r'20\d\d',s).group())
# substation name -> number
S=[(r'12th.{0,5}(I[rn]v|St.*Irv)',133),(r'New Jersey|N\.?J\.? Ave',161),(r'Benning|A23013',7),(r'Van Ness',129),(r'Alabama',136),(r'Twining',150),(r'Champlain',25),(r'Buzzard|Station B|Sta\.? ?.?B\b','B'),(r'Tenth|10th S',52),(r'Slocum',190),(r'North ?east',212),(r'Takoma',27),(r'Veaz[ei]y',90),(r'Georget',12),(r'Florida',10),(r'Harvard',13),(r'Harrison',38),(r'Little Falls',77),(r'"?\bG"? St',28),(r'Grant Ave',183),(r'Bladensb',175),(r'Walker Mill',15),(r'Suitland',134),(r'Beech',159),(r'Barnabas',59),(r'\bF"? St',74),(r'\bL"? St',21),(r'Ninth|9th S',117),(r'\bI"? St',197),(r'\bO"? St',2),(r'Westmor',93),(r'Palisades',145),(r'Oliver',146),(r'53rd',48),(r'(12|Twelf)th S',126),(r'Wesley',61),(r'Randle',71),(r'Chaplin',70),(r'Dupont',58),(r'(Fort|Ft\.?) Davis',100),(r'Texas',111),(r'Seat Pl',30),(r'Quesada',89),(r'Nebraska',92),(r'North Cap|No\.? Cap',40),(r'Congress H',64),(r'Chesapeake',181),(r'Anacostia',8),(r'MacArthur|Mac Arthur',152),(r'Carroll',130),(r'Southwest',18),(r'22nd|Twenty.?second',124),(r'Waterfront',223),(r'Mt\.? ?Vernon|Mount Vernon',230),(r'N\.?R\.?L|Naval Res',168),(r'Linden',156),(r'Sligo',9),(r'Tuxedo',148),(r'Wood Acres',154),(r'Green Mead','GM'),(r'Fulton','FULTON'),(r'Livingston','LIVINGSTON')]
S=[(re.compile(a,re.I),str(b)) for a,b in S]
def sub(s):
    h=[(m.start(),b) for a,b in S for m in [a.search(s)] if m]
    return min(h)[1] if h else None
def fn(x):
    m=re.fullmatch(r'0*(\d{2,5})\s?([RWN]?)',x); return m.group(1)+m.group(2) if m else None
ev=[]  # feeder, sub, year, src, page, kind
def add(f,s,src,pg,k):
    f=fn(f); s=str(s).lstrip('0') if s else s
    if f and s: ev.append((f,str(s),YR(src),src,pg,k))
wards=[]; 
FT=r'(1[456]\d{3}[RWN]?|0{0,3}[1-9]\d{1,2})'
for fid,src in SRC.items():
    fs=glob.glob(f'{R}/{fid}_*.txt')
    if not fs: continue
    P=pages(fid)
    for i,p in enumerate(P):
        L=p.split('\n')
        isveg='REVENT' in p and re.search(r'(?i)preventa?tive maintenance schedule',p)
        # wards
        rw=[(m.group(1),re.findall(r'(?i)ward (\d)',l)) for l in L for m in [re.search(r'(?:^|\s)'+FT+r'(?=\s)',l+' ')] if m and re.search(r'(?i)DC Ward \d',l)]
        if len(rw)>=5 and re.search(r'(?i)13 ?KV',p):
            for f,ws in rw:
                for x in ws: wards.append((fn(f),x,YR(src),src,i+1))
        # table rows: feeder id + substation name on one short line
        rows=[]
        for l in L:
            if re.search(r'%\s+\d+%',l): continue
            x=l.strip()
            m=re.match(FT+r'\s{1,}(.*)$',x)
            if m:
                a=re.split(r'\s{2,}',m.group(2)); s=None
                if re.search(r'[Vv]oltage Class|Description/Location',p): s=sub(a[0])
                elif isveg: s=sub(m.group(2))
                elif re.search(r'Neighborhood.*Substation',p): s=sub(a[-1]) if len(a)>1 else None
                if s: rows.append((m.group(1),s))
                continue
            m=re.match(r'(?:4 ?KV|13 ?KV)\s+(.*?)\s+(?:DC WARD.*?\s+)?'+FT+r'\b',x)
            if m and sub(m.group(1)): rows.append((m.group(2),sub(re.split(r'\s{2,}',m.group(1))[0]))); continue
            m=re.match(r'([A-Z1-9][^\d]*?(?:\d{1,3}|&[^\d]*)?)\s{2,}'+FT+r'\s{2,}',x)
            if m and 'ASR' in p and sub(m.group(1)): rows.append((m.group(2),sub(m.group(1))))
        if len(rows)>=5:
            for f,s in rows: add(f,s,src,i+1,'table')
    # ECA minutes
    t=re.sub(r'\s+',' ',' '.join(P))
    for m in re.finditer(r'Sub\.? ?(\d{1,3}|B)\b(.{0,260}?)[Ss]erves [Ff]eeders?:? ([\dRW, and]+)',t):
        if re.search(r'Sub\.? ?\d',m.group(2)): continue
        for f in re.findall(r'\b\d{2,5}[RW]?\b',m.group(3)): add(f,m.group(1),src,'ECA','equipment-team list')
# cross-border
xb=[]
for fid,pg in {'59862':(231,232),'64664':(150,151),'78952':(167,168),'85769':(173,174),'104302':(167,168),'167027':(150,151),'187493':(142,143),'220297':(151,),'239935':(157,158)}.items():
    P=pages(fid)
    for g in pg:
        for l in P[g-1].split('\n'):
            m=re.match(r'\s*(\d{2,5})\s+(.*?)\s{2,}([\d,]+)\s+([\d,]+)\s+(\d+)%\s+(\d+)%',l)
            if not m: continue
            nums=re.findall(r'(?<![\w])(\d{1,3}(?:-\d)?)(?=\s|$)',m.group(2)+' ')
            nums=[n for n in nums if n not in()] 
            s1=nums[0] if nums else sub(m.group(2)); s2=nums[1] if len(nums)>1 else ''
            xb.append((SRC[fid],YR(SRC[fid])-1,g,m.group(1),s1,s2,int(m.group(3).replace(',','')),int(m.group(4).replace(',','')),int(m.group(5)),int(m.group(6))))
for (src,y,g),tx in T.XB.items():
    for l in tx.split('\n'):
        a=l.split(); xb.append((src,y,g,a[0],a[1],'' if a[2]=='-' else a[2],*map(int,a[3:])))
for r in xb:
    for s in (r[4],r[5]):
        if s: add(r[3],s.split('-')[0],r[0],r[2],'cross-border table')
w('feeder_cross_border_customers.csv',['source_id','year_end','pdf_page','feeder','substation_no','second_substation_no','md_customers','dc_customers','pct_underground','pct_overhead'],xb)
print('  pct not summing to 100:',[(r[0],r[3],r[8],r[9]) for r in xb if abs(r[8]+r[9]-100)>1])
HAND={('ACR2017','139'):'228',('ACR2017','102'):'15705'}
print('  rows by report',collections.Counter(r[0] for r in xb))
# priority feeders
pri=[]
for (src,y),tx in T.PRI.items():
    for l in tx.split('\n'):
        a=l.split(); pri.append([src,y,a[11],a[0],a[1],int(a[2]),int(a[3]),float(a[4]),float(a[5]),float(a[6]),int(a[7]),int(a[8]),float(a[9]),a[10],'image'])
for l in '''ACR2021 2020 137 14150 129 874 10 2.054 224 109.2 13 87 4.37 N
ACR2021 2020 140 372 30 756 26 2.292 189 82.8 98 2 4.40 N
ACR2021 2020 143 15166 136 1251 11 1.317 75 57.2 72 28 10.64 N
ACR2021 2020 146 14766 77 599 12 1.691 81 48 30 70 9.67 N
ACR2021 2020 150 14005 133 472 10 1.379 191 138.7 39 61 8.75 N
ACR2021 2020 153 14133 129 322 21 1.866 203 108.9 59 41 7.23 N
ACR2022 2021 103 14014 133 2074 24 1.868 89.5 47.9 91 9 9.84 N'''.strip().split('\n'):
    a=l.split(); pri.append([a[0],int(a[1]),int(a[2]),HAND.get((a[0],a[2]),a[3]),a[4],int(a[5]),int(a[6]),float(a[7]),float(a[8]),float(a[9]),int(a[10]),int(a[11]),float(a[12]),a[13],'text, read by hand'])
for y in ('2017','2018','2019','2020','2021','2022'):
    P=pages(ACR[y])
    for i,p in enumerate(P):
        if 'SAIFI' not in p or not re.search(r'Repeated',p): continue
        q=re.search(r'([\d,]{3,6})\s+(\d{1,3})\s+(\d+\.\d+)\s+([\d.,]+)\s+([\d.,]+)\s+(\d+)%\s+(\d+)%\s+([\d.]+)\s+([YN])',p)
        CR=r'(?:Circuit|Feeder)\s*:\s*0*(\d{2,5}[RWN]?)'
        hh=(re.findall(CR,p[:q.start()]) or re.findall(CR,P[i-1]) or re.findall(CR,P[i-2])) if q else None
        if q and not hh: print('  NO CIRCUIT',y,i+1); continue
        if not q: print('  priority page needs hand row',y,i+1); continue
        k=60 if y in('2017','2018') else 1
        n=[float(v.replace(',','')) for v in q.groups()[:8]]
        l=re.split(r'(?i)feeder map|Outage Data',p[max(0,q.start()-160):q.end()+200])[0]; l=l[l.rfind('Total')+5:] if 'Total' in l else l
        z=re.search(r'\((\d{1,3})\)',l); s=z.group(1) if z else sub(l)
        pri.append([SRC[ACR[y]],int(y)-1,i+1,hh[-1],(s or '').lstrip('0'),int(n[0]),int(n[1]),n[2],round(n[3]*k,1),round(n[4]*k,1),int(n[5]),int(n[6]),n[7],q.group(9),'text'])
assert len({(r[0],r[3]) for r in pri})==len(pri),[k for k,c in collections.Counter((r[0],r[3]) for r in pri).items() if c>1]
for r in pri: add(r[3],re.sub('[EW]$','',r[4]),r[0],r[2],'priority-feeder page')
w('priority_feeders.csv',['source_id','program_year','pdf_page','feeder','substation_no','customers_served','outages','saifi','saidi_min','caidi_min','pct_overhead','pct_underground','circuit_length','repeated_last_2yrs','read_from'],pri)
print('  per report',collections.Counter(r[0] for r in pri)); print('  SAIDI/SAIFI vs CAIDI >6% off:',[(r[0],r[3],r[7],r[8],r[9]) for r in pri if abs(r[8]/r[7]-r[9])>max(1.5,.06*r[9])])
# neighbourhood customers table 2.4-H1
nb=[]
for y in ('2014','2015','2016'):
    P=pages(ACR[y])
    for i,p in enumerate(P):
        for l in p.split('\n'):
            m=re.match(r'\s*Ward (\d)\s+(\d{2,5})\s+([YN])\s+([\d,]+)\s',l)
            if m: nb.append(['ACR'+y,int(y)-1,i+1,m.group(1),m.group(2),m.group(3),int(m.group(4).replace(',',''))])
nb=[list(x) for x in dict.fromkeys(map(tuple,nb))]
w('feeder_ward_customers_table_2_4_H.csv',['source_id','year','pdf_page','ward','feeder','cross_border','customers_served'],nb)
# tree outages
tree=[]
for y,(a,b) in {'2013':(387,412),'2014':(321,326),'2015':(284,290),'2016':(268,270),'2017':(186,188),'2018':(201,203),'2019':(204,207),'2020':(197,200),'2022':(178,184),'2023':(303,309),'2024':(275,281),'2025':(285,290),'2026':(293,295)}.items():
    P=pages(ACR[y]); n=0
    for i in range(a-1,b):
        for l in P[i].split('\n'):
            if not re.match(r'\s*\d{7}\s',l) or not re.search('Tree',l): continue
            n+=1
            e=re.match(r'\s*(\d{7})',l).group(1); tail=re.split(r'Tree.*?(?:Limb|Down|ROW|Trim|limb|down)\w*',l,1)[-1]
            v=re.findall(r'[\d,.]+[RWN]?',tail); 
            if len(v)!=3: continue
            if y in('2019','2020'): cu,cm,f=v
            elif y in('2013','2014','2015','2016','2017','2018'): f=None; cand=v
            else: f,cu,cm=v
            if y in('2013','2014','2015','2016','2017','2018'):
                # column order differs; feeder is the token that is a plausible id: try last then first
                f,cu,cm=(v[2],v[0],v[1]) if re.fullmatch(r'(1[456]\d{3}|0*\d{2,3})[RWN]?',v[2]) and '.' not in v[2] and not re.fullmatch(r'1[456]\d{3}[RWN]?',v[0]) else (v[0],v[1],v[2])
            f=fn(f.replace(',',''))
            if not f: continue
            try: tree.append(['ACR'+y,int(y)-1,i+1,e,f,int(float(cu.replace(',',''))),float(cm.replace(',',''))])
            except ValueError: pass
    print('  tree',y,'lines',n,'parsed',sum(t[0]=='ACR'+y for t in tree))
w('tree_outages_by_feeder.csv',['source_id','year','pdf_page','event_id','feeder','customers_affected','customer_minutes'],tree)
# outage log evidence and location
LOC=[r for r in csv.DictReader(open(TMP+'/_events_all.csv')) if r['valid']=='1']
wd=json.load(open(TMP+'/wards.json'))
def inside(x,y,ring):
    c=False
    for (x1,y1),(x2,y2) in zip(ring,ring[1:]):
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
def ward(lo,la):
    for f in wd['features']:
        g=f['geometry']; ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        if any(inside(lo,la,p[0]) for p in ps): return str(next(v for k,v in f['properties'].items() if k.upper()=='WARD'))
    return ''
by=collections.defaultdict(list)
for r in LOC:
    by[r['feeder']].append(r); m=re.search(r'(\d{1,3})\s*$',r['substation_raw']); s=sub(r['substation_raw'])
    r['w']=ward(float(r['lon']),float(r['lat']))
    if s: ev.append((r['feeder'],s,int(r['year']),'DR2016-1-2A',int(r['pdf_page']),'outage log'))
loc=[]
for f,rs in sorted(by.items(),key=lambda x:int(re.match(r'\d+',x[0]).group())):
    la=[float(r['lat']) for r in rs]; lo=[float(r['lon']) for r in rs]; W=collections.Counter(r['w'] or 'outside DC' for r in rs)
    loc.append([f,len({(a,b) for a,b in zip(la,lo)}),round(st.median(la),5),round(st.median(lo),5),min(la),max(la),min(lo),max(lo),'; '.join(f'{k}:{v}' for k,v in W.most_common()),'DR2016-1-2A'])
w('feeder_location_from_outage_devices_2014_2015.csv',['feeder','distinct_device_points','median_lat','median_lon','min_lat','max_lat','min_lon','max_lon','device_events_by_2022_ward','source_id'],loc)
# feeder list to screen OCR noise
xw=collections.defaultdict(lambda:collections.defaultdict(list))
ev=list(dict.fromkeys(ev))
for f,s,y,src,pg,k in ev: xw[f][s].append((y,src,k,pg))
w('feeder_substation_evidence.csv',['feeder','substation_no','report_or_data_year','source_id','pdf_page','evidence'],sorted(ev,key=lambda r:(int(re.match(r'\d+',r[0]).group()),r[2])))
GROUP={'14652':'161',**{str(f):'21' for f in range(14501,14513)},**{f:'10' for f in ('15333','15637','15638','15639','15767','15768')}}
TWO={r[3] for r in xb if r[5]}
def status(f,o):
    n=len(o); real={x[1] for x in o[0][1] if x[2]!='equipment-team list'}
    if f in TWO: return 'two-substation 4 kV primary network feeder'
    if n==1: return 'consistent, 2+ reports' if len({x[1] for x in o[0][1]})>1 else 'one report only'
    if all(x[2]=='equipment-team list' for k,v in o[1:] for x in v): return 'consistent except equipment-team list'  if real else ('equipment-team lists disagree; settled by group-mates in the outage log' if f in GROUP or o[0][0]=='161' or f=='14652' else 'conflict, equipment-team lists only')
    return 'conflict between tables or real transfer'
out=[];multi=[]
for f,d in xw.items():
    W=lambda v:sum(1 for t in {(y,src,k) for y,src,k,pg in v} if t[2]!='equipment-team list')
    o=sorted(d.items(),key=lambda kv:(-W(kv[1]),-len({x[1] for x in kv[1]}),-max(x[0] for x in kv[1])))
    if f in GROUP and status(f,o).startswith('equipment'): o.sort(key=lambda kv:kv[0]!=GROUP[f])
    s,e=o[0]; out.append([f,s,min(y for y,*_ in e),max(y for y,*_ in e),len(e),len({x[1] for x in e}),'; '.join(f'{k} ({min(y for y,*_ in v)}-{max(y for y,*_ in v)}, n={len(v)})' for k,v in o[1:]),status(f,o)])
    if len(d)>1: multi.append((f,{k:[(x[0],x[1]) for x in v][:3] for k,v in o}))
out.sort(key=lambda r:int(re.match(r'\d+',r[0]).group()))
w('feeder_substation_crosswalk.csv',['feeder','substation_no','first_year','last_year','evidence_lines','distinct_sources','other_substations_seen','status'],out)
print('multi',len(multi)); 
print(collections.Counter(r[7] for r in out))
for r in out:
    if r[7].startswith('conflict'): print('  ',r)
wards=sorted(w_ for w_ in set(wards) if w_[3]!='ACR2019')  # 2019 ward column disagrees with device locations on 41 of 59 feeders
w('feeder_ward_from_vegetation_schedules.csv',['feeder','ward','year','source_id','pdf_page'],wards)
json.dump({'multi':multi},open(TMP+'/multi.json','w'))
# ward test
vw=collections.defaultdict(set)
for f,x,*_ in wards: vw[f].add(x)
hit=tot=0; ft=fh=0; miss=[]
for f,rs in by.items():
    if f in vw:
        ft+=1; top=collections.Counter(r['w'] for r in rs).most_common(1)[0][0]; fh+=top in vw[f]; 
        if top not in vw[f]: miss.append((f,top,vw[f],len(rs)))
        for r in rs: tot+=1; hit+=r['w'] in vw[f]
print('ward test: events',hit,tot,'feeders',fh,ft,miss)
# long table
sl={r[0]:r[1] for r in out}; LT=[]
def a(f,s,y,m,v,src): LT.append((f,s or sl.get(f,''),y,m,v,src))
for r in xb:
    for m,v in zip(('md_customers','dc_customers','pct_underground','pct_overhead'),r[6:]): a(r[3],r[4],r[1],m,v,r[0])
    a(r[3],r[4],r[1],'customers_served',r[6]+r[7],r[0])
for r in pri:
    for m,v in zip(('customers_served','sustained_outages','saifi','saidi_min','caidi_min','pct_overhead','pct_underground','circuit_length'),r[5:13]): a(r[3],r[4],r[1],m+('_12mo_to_sep' if m in('sustained_outages','saifi','saidi_min','caidi_min') else ''),v,r[0])
for r in nb: a(r[4],None,r[1],'customers_served',r[6],r[0])
g=collections.defaultdict(lambda:[set(),0,0.])
for r in tree: z=g[r[4],r[1],r[0]]; z[0].add(r[3]); z[1]+=r[5]; z[2]+=r[6]
for (f,y,s),z in g.items():
    a(f,None,y,'tree_outage_events',len(z[0]),s); a(f,None,y,'tree_customer_interruptions',z[1],s); a(f,None,y,'tree_customer_minutes',round(z[2],1),s)
for f,rs in by.items():
    for y in('2014','2015'):
        n=len({r['event_id'] for r in rs if r['year']==y and r['event_id']})
        if n: a(f,None,int(y),'sustained_outage_events_parsed',n,'DR2016-1-2A')
for r in loc: a(r[0],None,2015,'median_device_lat',r[2],r[9]); a(r[0],None,2015,'median_device_lon',r[3],r[9])
LT=list(dict.fromkeys(LT)); w('feeder_long.csv',['feeder','substation','year','measure','value','source_id'],sorted(LT,key=lambda r:(int(re.match(r'\d+',r[0]).group()),r[0],r[2],r[3])))
print(collections.Counter(r[3] for r in LT)); print('distinct feeders in long',len({r[0] for r in LT}),'crosswalk',len(out),'customers',len({r[0] for r in LT if r[3]=='customers_served'}),'location',len(loc),'ward',len(vw))

rt=[]
for y in ACR:
    for i,p in enumerate(pages(ACR[y])):
        fac=None
        for l in p.split('\n'):
            m=re.search(r'Facility:?\s*(.+?)\s*$',l)
            if m: fac=m.group(1)
            m=re.search(r'Summer Rating\s*=?\s*([\d.]+)\s*MVA',l)
            if m: rt.append(['ACR'+y,i+1,(sub(fac) if fac else '') or '',fac or '',float(m.group(1)),re.sub(r'\s+',' ',l).strip()[:120]])
w('substation_summer_ratings_in_project_pages.csv',['source_id','pdf_page','substation_no','facility_as_printed','summer_rating_mva','line_as_printed'],rt)
for r in rt: print('  ',r)
