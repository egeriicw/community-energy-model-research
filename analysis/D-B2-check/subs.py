import csv,re,subprocess,collections
R='/home/user/community-energy-model-research/data/pepco-public/'
T=list(csv.DictReader(open(R+'B2/customers_by_substation_and_ward_2019_2025.csv')))
C={(int(r['year']),r['ward'],r['substation']):(int(r['residential_customers']),int(r['commercial_customers']),int(r['total_customers'])) for r in T}
print(len(T),len(C)); 
def parse(f,p,years):
    t=subprocess.run(['pdftotext','-layout','-f',str(p),'-l',str(p),f,'-'],capture_output=True,text=True).stdout
    out={};w=None;sub={}
    for l in t.split('\n'):
        m=re.match(r'\s*Ward (\d) Sub',l); w=m[1] if m else w
        n=len(years)*3
        m=re.match(r"\s+(DC TOTAL|Subtotal - Ward \d|Sta\. 'B'|\d+(?: \(\d+kV\))?)\s+(?:(4\.33|13\.8)\s+)?((?:[\d,]+\s+){%d}[\d,]+)"%(n-1),l)
        if m:
            v=[int(x.replace(',','')) for x in m[3].split()]
            for i,y in enumerate(years): (sub if 'TOT' in m[1].upper() else out)[y,w,m[1]]=tuple(v[3*i:3*i+3])
    return out,sub
a,sa=parse('raw/246649.pdf',268,range(2020,2026)); b,sb=parse('raw/222790.pdf',1579,range(2019,2025))
for nm,S in(('A',a),('B',b)):
    bad=[(k,S[k],C.get(k)) for k in S if C.get(k)!=S[k]]; print(nm,len(S),'mismatch',len(bad),bad[:20])
print('csv keys not in either',[k for k in C if k not in a and k not in b])
for y in range(2019,2026):
    s=[sum(v[i] for k,v in C.items() if k[0]==y) for i in range(3)]; print(y,s,(sa|sb).get((y,'8','DC TOTAL')))
B=list(csv.DictReader(open(R+'B/monthly_billing_determinants_2009_2023.csv')))
g=collections.defaultdict(list)
for r in B:
    if r['metric']=='customers' and int(r['year'])>=2018: g[r['section'],r['rate_schedule'],r['year']].append(float(r['value'] or 0))
for s in('Total Residential','Pepco DC Residential Svc','Total Commercial','Pepco DC Master Metered Account','Total Retail'):
    print(s,{k[2]:(round(sum(v)/len(v)),len(v)) for k,v in g.items() if k[1]==s and k[0]=='Rate Schedule'})
k=collections.defaultdict(float)
for r in B:
    if r['metric']=='kwh' and r['section']=='Rate Schedule' and r['rate_schedule'] in('Total Residential','Pepco DC Residential Svc','Pepco DC Master Metered Account','Total Retail','Pepco DC Time Meter GS-Primary Svc','Pepco DC Time Meter GS-Low Voltage','Pepco DC Time Meter Med GS-Low Voltage'): k[r['rate_schedule'],r['year']]+=float(r['value'] or 0)/1e6
for x in sorted(k): 
    if x[1]>='2013': print(x,round(k[x],1))
