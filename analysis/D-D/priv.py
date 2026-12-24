import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
import json,re,collections
A=json.load(open("/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/all_filings.json"))
A=A if isinstance(A,list) else list(A.values())
s=set()
for f in A:
    d=re.sub(r'<[^>]+>|\s+',' ',f.get('description') or '')
    if re.search(r'aggregat|customer data|data access|privacy|green button|benchmark|energy usage data|customer usage|customer information|third.party',d,re.I) and f['filingId'] not in s:
        s.add(f['filingId']); print(f['rDate'][:10],f['docketNumber'][:30],f['filingId'],(f['companyOrIndividual'] or '')[:25],'|',d[:170])
