import sys;sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
from edk import *
p=[];
for s in range(0,3000,1000): 
    r=filings(n=1000,recordsToSkip=s,startDate="01/01/2024",endDate="12/24/2026",companyIndividual="Potomac Electric Power Company"); p+=r['resultsSet']
P={f['filingId'] for f in p}; al=json.load(open(R+"all_filings.json")); A={f['filingId'] for f in al}
print(r['totalRecords'],len(P),len(P-A))
import collections
c=collections.Counter(f['companyOrIndividual'] for f in al)
for k,v in c.most_common():
    if re.search(r'pepco|potomac e|exelon|PHI\b',k or '',re.I): print(v,k)
q=[f for f in al if f['filingId'] not in P and re.search(r'pepco|potomac electric',clean(f['description']),re.I)]
print(len(q)); print(collections.Counter(f['companyOrIndividual'] for f in q).most_common(40))
