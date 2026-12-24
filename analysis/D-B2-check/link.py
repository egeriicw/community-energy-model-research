# is the row order of kWh pages the same as the row order of the account-number pages? (no account number is printed or saved)
import subprocess,re,csv
f='/tmp/claude-0/s/105343616819/scratchpad/data-B2/raw/pdf/DR1150-19__77714.pdf'
def pg(a,b): return subprocess.run(['pdftotext','-layout','-f',str(a),'-l',str(b),f,'-'],capture_output=True,text=True).stdout.replace('‐','-').split('\f')
import collections
P=pg(1,440); n=0; ann=[]; pages=collections.Counter()
for i,p in enumerate(P,1):
    for l in p.split('\n'):
        m=re.search(r'\b(7\d{9}|\d{10,11})\b',l)
        if m:
            pages[i]+=1
            q=re.findall(r'(-?[\d.]+)%',l); ann.append((i,q[-1] if q else None,m[1]))
print('lines with 10-11 digit numbers',len(ann),'distinct',len({a[2] for a in ann}),'pages',min(pages),max(pages),len(pages),[(p,c) for p,c in pages.items()][:6])
T=list(csv.DictReader(open('/home/user/community-energy-model-research/data/pepco-public/B2/large_customer_monthly_kwh_2016.csv')))
lv=[r for r in T if r['rate_schedule']=='GT-LV']; print(len(lv))
# annual LF from kwh and max kW: get kW jan..aug p128-230, sep..dec 231-333
def nums(l): return [x for x in re.findall(r'-?[\d.]+%?',l)]
for i in (18,20,21,334):print(i,'\n'.join(re.sub(r'\d{10}','<acct>',x)[:150] for x in P[i-1].split('\n')[:14]))
import pickle; pickle.dump([(a[0],a[1]) for a in ann],open('ann.pkl','wb'))
