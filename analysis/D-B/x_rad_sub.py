"""RAD customer history (PEPRADR2026-01-E-2 Att. B), monthly delivery sales 2021-2026, and substation peak loads by ward (DCG DR 5-1, 5-2)"""
import re,csv,sys
R="/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/txt/";O=sys.argv[1]+'/'
rd=lambda f:open(R+f,errors='ignore').read().split('\f');I=lambda x:int(x.replace(',',''))
t=rd('PEPRADR2026-01-E-2__242133.txt')
rows=[]
for l in t[25].split('\n'):
    a=l.split()
    if a and re.fullmatch(r'20\d\d',a[0]):
        for i,x in enumerate(a[1:13],1): rows.append((a[0],i,'rad_customers',I(x),26,'B13'))
av=[r[3] for r in rows if (r[0]=='2025' and r[1]>=3) or r[0]=='2026']
print('RAD 12-mo avg Mar25-Feb26',sum(av)/len(av),'printed 22,886; n',len(rows))
n=0
for l in t[24].split('\n'):
    m=re.match(r'\s*(20\d\d)\.(\d\d) PEPCO DC SOS.*?PD Sales\s+(.*)$',l)
    if not m: continue
    v=[0 if x=='-' else I(x) for x in m[3].split()]
    if len(v)!=7: print('len',l);continue
    n+=1
    if abs(sum(v[:6])-v[6])>5: print('row does not add',m[1],m[2],sum(v[:6]),v[6])
    for c,x in zip(['residential_non_rad_kwh','rad_kwh','small_commercial_kwh','large_commercial_kwh','mps_interval_kwh','mps_non_interval_kwh'],v): rows.append((m[1],m[2],c,x,25,'B13'))
print('sales months',n)
w=csv.writer(open(O+'rad_customers_2016_2026_and_delivery_sales_2021_2026.csv','w'));w.writerow('year month measure value source_page source_id'.split());w.writerows(rows)
t=rd('DR1176-53__194087.txt');rows=[]
for pn,kind,dr in ((3,'actual','DCG DR 5-1'),(4,'actual','DCG DR 5-1'),(6,'forecast','DCG DR 5-2'),(7,'forecast','DCG DR 5-2')):
    ward=None;S=None;yrs=None
    for l in t[pn-1].split('\n'):
        m=re.match(r'\s*Ward (\d)\s+Sub\. Number\s+(.*)$',l)
        if m: ward=m[1];yrs=m[2].split();S=[0]*len(yrs);continue
        m=re.match(r"\s*(Subtotal - Ward \d|Sta\. 'B'|\d+)\s*(\([\d.]+ ?kV\))?\s+((?:\d+\.\d\s*)+)",l)
        if not m or not yrs: continue
        v=[float(x) for x in m[3].split()]
        if m[1].startswith('Sub'):
            d=max(abs(a-b) for a,b in zip(S,v))
            print(kind,'ward',ward,'max gap to printed subtotal',round(d,2),'MVA');yrs=None;continue
        if len(v)!=len(yrs): print('len',l);continue
        for i,(y,x) in enumerate(zip(yrs,v)): S[i]+=x;rows.append((ward,m[1],(m[2] or '13.8 kV').strip('()').replace('.33kV','.33 kV').replace('13.8kV','13.8 kV'),y,kind,x,pn,'B14'))
w=csv.writer(open(O+'substation_peak_load_by_ward_2017_2032.csv','w'));w.writerow('ward substation_number primary_voltage year actual_or_forecast peak_mva source_page source_id'.split());w.writerows(rows);print(len(rows))
