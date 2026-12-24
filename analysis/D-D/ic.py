import re,csv,json,glob
R="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/";O="/home/user/community-energy-model-research/data/pepco-public/D/"
p=json.load(open(R+"pepco.json"));rows=[]
n=lambda s:s.replace(',','').replace(' ','')
for f in sorted(p,key=lambda f:f['rDate']):
    if f['isConfidential'] or 'FC1050' not in f['docketNumber'] or not re.search('Quarterly Interconnection|246261',f['desc']+str(f['filingId'])): continue
    t=re.sub(r'\s+',' ',open(glob.glob(f"{R}txt/{f['filingId']}_*")[0]).read())
    g=lambda r:(lambda m:n(m.group(1)) if m else '')(re.search(r,t))
    Q=[x for x in re.findall(r'(?i)quarter ending ([A-Z][a-z]+ \d+, ?\d{4})',t) if '2016' not in x][0]
    six=re.search(r'received ([\d,]{3,7}?)(?: ?\d)? ?interconnection requests with an aggregate',t); six=n(re.sub(r'(,\d{3})\d$',r'\1',six.group(1))) if six else ''
    0 and print(Q,re.findall(r'.{60}received.{0,30}(?:interconnection|applications).{40}',t)[:3],re.findall(r'.{25}aggregate nameplate',t))
    q=g(r'(?i)quarter ending ([A-Z][a-z]+ \d+, ?\d{4})')
    rows.append([Q,g(r'received (?:and reviewed )?([\d,]+) interconnection requests'),g(r'of which ([\d,]+) \(or'),g(r'issued ([\d,]+) approvals to install \('),g(r'issued ([\d,]+) Level 1 applications'),g(r'has received ([\d,]+?)1? ?interconnection requests with an aggregate') if False else g(r'received ([\d,]{3,7}) ?\d? ?interconnection requests with an aggregate'),g(r'aggregate nameplate capacity of ([\d.]+) ?MW'),f"D-{f['filingId']}"])
rec=[912,932,1036,1394,1202,864,1058,1560,1634,842,876,792]  # read by eye: digits are spaced and carry footnote marks
six=['','','',2430,2596,2066,1922,2618,3194,2397,1722,1663]
for r,a,b in zip(rows,rec,six): r[1]=a; r[5]=b
print([ (six[i],rec[i]+rec[i-1]) for i in range(3,12)])
w=csv.writer(open(O+"interconnection_requests_quarterly.csv","w"));w.writerow("quarter_ending,requests_received,incomplete,approvals_to_install,level1_authorizations_to_operate,requests_last_6_months_incl_md_cross_border,mw_last_6_months,source_id".split(','));w.writerows(rows)
