"""Feeder->substation evidence, feeder locations from device coordinates, neighbourhoods, cross-border customers."""
import re,glob,csv,sys,math,collections
R,O=sys.argv[1:3]
def pages(fid): return open(glob.glob(f'{R}/{fid}_*.txt')[0]).read().split('\f')
def w(n,h,r):
    with open(f'{O}/{n}','w',newline='') as f: c=csv.writer(f); c.writerow(h); c.writerows(r)
def fid_norm(x):
    m=re.match(r'0*(\d{2,5})([RN]?)$',x); return m.group(1)+m.group(2) if m else None
# ---- 1 outage logs in DR 2016 (pp 23-89)
SUB=[(r'New Jersey',161,'New Jersey Ave'),(r'12th\s*[!I1l]rv',133,'12th & Irving'),(r'Benning|8ennir|Bennino|A23013',7,'Benning'),(r'Van Ness',129,'Van Ness'),(r'Alabama',136,'Alabama Ave'),(r'Twining',150,'Twining City'),(r'Champlain',25,'Champlain'),(r'Buzzard',None,'Buzzard Point (B)'),(r'Tenth',52,'Tenth Street'),(r'Slocum',190,'Fort Slocum'),(r'Northeast',212,'Northeast'),(r'Takoma',27,'Takoma'),(r'Veaz',90,'Veazey'),(r'Georget',12,'Georgetown'),(r'Florida',10,'Florida Ave')]
ev=[];subc=collections.defaultdict(collections.Counter);raw=collections.Counter()
P=pages('61499')
def spcs(E,N):  # Maryland State Plane NAD27 (ftUS), Lambert 2SP, Clarke 1866
    a=6378206.4*3937/1200; e2=0.006768658; e=math.sqrt(e2); r=math.radians
    p1,p2,p0,l0=r(38.3),r(39.45),r(37+50/60),r(-77.0); FE=800000.
    m=lambda p: math.cos(p)/math.sqrt(1-e2*math.sin(p)**2)
    t=lambda p: math.tan(math.pi/4-p/2)/((1-e*math.sin(p))/(1+e*math.sin(p)))**(e/2)
    n=(math.log(m(p1))-math.log(m(p2)))/(math.log(t(p1))-math.log(t(p2))); F=m(p1)/(n*t(p1)**n)
    r0=a*F*t(p0)**n; x=E-FE; y=r0-N; rho=math.hypot(x,y); th=math.atan2(x,y); T=(rho/(a*F))**(1/n)
    p=math.pi/2-2*math.atan(T)
    for _ in range(6): p=math.pi/2-2*math.atan(T*((1-e*math.sin(p))/(1+e*math.sin(p)))**(e/2))
    return math.degrees(p),math.degrees(th/n+l0)
nl=0
for i in range(22,90):
    yr='2014' if i<42 else '2015'
    for L in P[i].split('\n'):
        L2=L.replace('·','-').replace('·','-')
        m=re.search(r'([A-Z]{2,7}\d?)?\s?(\d{3})(\d{3})-(\d{3})(\d{3})(?:-(\d+))?[ _.\-]+0*(\d{2,5}[RN]?)\s*$',L2)
        if re.match(r'\s*\d{7}\s',L): nl+=1
        if not m: continue
        t,e1,n1,e2,n2,sfx,f=m.groups(); f=fid_norm(f)
        body=L2[:m.start()]
        fm=re.search(r'\b0*(\d{2,5}[RN]?)\s*$',body); fcol=fid_norm(fm.group(1)) if fm else None
        E=int(e1)*1000+int(e2); N=int(n1)*1000+int(n2); la,lo=spcs(E,N)
        ok=fcol==f and 38.78<la<39.03 and -77.14<lo<-76.88
        s=body[:fm.start()] if fm else body
        sm=re.search(r'([A-Z8][A-Za-z0-9 .&\']+?)\s+([A-Z]?\d{1,3}[A-Z]?)\s*$',s)
        sub=re.sub(r'\s+',' ',(sm.group(1)+' '+sm.group(2)).split('  ')[-1]) if sm else ''
        c=re.search(r'\b(\d{1,2}/\d{1,2}/\d{4})\b',L2)
        idm=re.match(r'\s*(\d{7})',L2)
        ev.append(['DR2016-1-2A',i+1,yr,idm.group(1) if idm else '',t or '',f,int(ok),sub,E,N,round(la,5),round(lo,5)])
        if ok and sub: subc[f][sub]+=1
print('outage lines w/ID',nl,'parsed',len(ev),'validated',sum(r[6] for r in ev),'feeders',len({r[5] for r in ev if r[6]}))
c=collections.Counter(s for f in subc for s in subc[f].elements()); print(c.most_common(130))
w('_events_all.csv',['source_id','pdf_page','year','event_id','device_type','feeder','valid','substation_raw','e','n','lat','lon'],ev)
