import sys;sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-B/code')
from edk import *
r=filings(caseNumber="FC1176");json.dump(r,open(R+"fc1176.json","w"))
print(r['totalRecords'],len(r['resultsSet']));print(json.dumps(r['resultsSet'][0],indent=0))
x=[f for f in r['resultsSet'] if not f.get('isConfidential')][0]
print(json.dumps(atts(x['filingId'])))
