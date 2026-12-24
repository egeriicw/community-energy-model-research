import sys,json,html,re
sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
import edk
for c in sys.argv[1:]:
    r=edk.filings(n=1000,caseNumber=c); print('##',c,r['totalRecords'])
    for f in r['resultsSet']:
        if f['isConfidential']: continue
        print(f['filingId'],(f.get('rDate') or f['receivedDate'])[:10],f['docketNumber'][:24],'|',f['companyOrIndividual'][:18],'|',edk.clean(f['description'])[:150])
