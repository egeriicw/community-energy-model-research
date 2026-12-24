import sys;sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
from edk import *
from concurrent.futures import ThreadPoolExecutor
import collections
p=[]
for s in range(0,3000,1000): p+=filings(n=1000,recordsToSkip=s,startDate="01/01/2024",endDate="12/24/2026",companyIndividual="Potomac Electric Power Company")['resultsSet']
def g(f):
    f['desc']=clean(f['description']); f['atts']=[] if f['isConfidential'] else atts(f['filingId']); return f
with ThreadPoolExecutor(12) as ex: p=list(ex.map(g,p))
json.dump(p,open(R+"pepco.json","w"))
print(len(p),sum(f['isConfidential'] for f in p),sum(len(f['atts']) for f in p))
D=collections.defaultdict(list)
for f in p:
    for c in f['docketNumber'].split(','):
        k=re.sub(r'\s*-\s*[A-Z]*\s*-?\s*\d+$','',c.strip()); D[k].append(f)
for k,v in sorted(D.items(),key=lambda x:-len(x[1])): print(len(v),k,'|',v[0]['docketNumber'][:40],'|',collections.Counter(x['filingType'] for x in v).most_common(4))
