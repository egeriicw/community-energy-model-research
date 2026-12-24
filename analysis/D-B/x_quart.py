"""Monthly quartiles of residential kWh, 2012 (DCG DR 1-5, 1-6, 1-7, FC1103) and class averages (PEPCO (I)-4 corrected, FC1103-203)"""
import re,csv,sys,math
R="/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/txt/"
t=open(R+'DR1103-109__32983.txt',errors='ignore').read().split('\f')
M='January February March April May June July August September October November December'.split()
def pairs(p):
    v=[]
    for l in t[p-1].split('\n'):
        m=re.match(r'\s*('+'|'.join(M)+r')\s+(\d+)\s+(\d+)',l)
        if m: v.append((int(m[2]),int(m[3])))
    assert len(v)==24; return dict(R=[a for a,b in v[:12]],AE=[b for a,b in v[:12]],RAD=[a for a,b in v[12:]],**{'RAD-AE':[b for a,b in v[12:]]})
q3,q1=pairs(41),pairs(51)
ma=[]
for l in t[27].split('\n'):
    m=re.match(r'\s*('+'|'.join(M)+r')\s+(\d+)\s+(\d+)',l)
    if m: ma.append((int(m[2]),int(m[3])))
assert len(ma)==24
med={}
for c,p in {'R':35,'AE':36,'RAD':37,'RAD-AE':39}.items():
    l=[l for l in t[p-1].split('\n') if 'Median' in l][0]; med[c]=[int(x) for x in re.findall(r'\b\d{3,4}\b',l)][:12]
A=dict(R=[a for a,b in ma[:12]],AE=[b for a,b in ma[:12]],RAD=[a for a,b in ma[12:]],**{'RAD-AE':[b for a,b in ma[12:]]})
for c in A:
    print(c,'Attachment A vs C medians differ:',[(i+1,x,y) for i,(x,y) in enumerate(zip(A[c],med[c])) if x!=y])
med=A
avg={'R':([689,640,584,477,491,679,979,1083,918,634,516,650],8340),'AE':([897,912,741,519,489,640,809,840,747,582,560,807],8543),'RAD':([654,595,517,416,416,576,814,813,699,451,426,532],6909),'RAD-AE':([1226,1103,902,624,563,635,780,729,636,499,590,852],9140)}
rows=[]
for c in q1:
    print(c,'averages sum',sum(avg[c][0]),'printed',avg[c][1])
    for i in range(12):
        a,b,d=q1[c][i],med[c][i],q3[c][i]
        if not a<b<d: print('ORDER',c,i+1,a,b,d)
        rows.append((2012,i+1,c,a,b,d,avg[c][0][i],'B15'))
    sg=[math.log(q3[c][i]/q1[c][i])/1.349 for i in range(12)]
    print('  lognormal sigma',[round(x,2) for x in sg],'mean/median implied',round(sum(math.exp(s*s/2) for s in sg)/12,3),'actual',round(sum(avg[c][0])/sum(med[c]),3))
w=csv.writer(open(sys.argv[1]+'/residential_usage_quartiles_by_month_2012.csv','w'));w.writerow('year month class_code bottom_quartile_kwh median_kwh top_quartile_kwh class_average_kwh source_id'.split());w.writerows(rows)
