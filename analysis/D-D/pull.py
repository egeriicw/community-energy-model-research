import sys;sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
from edk import *
r=filings(n=2,startDate="01/01/2024",endDate="01/31/2024");print(r and r['totalRecords'],[x['rDate'] for x in r['resultsSet']]);print(json.dumps(r['resultsSet'][0]))
r=filings(n=2,startDate="2024-01-01",endDate="2024-01-31");print(r and r['totalRecords'],[x['rDate'] for x in r['resultsSet']])
r=filings(n=2,startDate="01/01/2024",endDate="12/24/2026");print(r and r['totalRecords'],[x['rDate'] for x in r['resultsSet']])
for c in ["Pepco","Potomac Electric Power Company","Potomac Electric"]:
    r=filings(n=2,startDate="01/01/2024",endDate="12/24/2026",companyIndividual=c);print(c,r and r['totalRecords'])
c=get("Company/getCompanyList");print(type(c),len(c));json.dump(c,open(R+"companies.json","w"))
print([x for x in c if re.search('pepco|potomac|exelon|PHI ',json.dumps(x),re.I)][:20])
t=get("CaseType/GetCaseTypes");print(json.dumps(t)[:5000])
