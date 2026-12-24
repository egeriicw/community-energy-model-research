"""description keyword search across all dockets"""
import sys,re,html;sys.path.insert(0,"/tmp/claude-0/s/105343616819/scratchpad/data-B/code")
import edk
for q in sys.argv[1:]:
    r=edk.filings(12,keywords=q)
    print('##',q,'total',r and r.get('totalRecords'))
    for x in (r or {}).get('resultsSet') or []: print('  ',(x.get('rDate') or '')[:10],x['docketNumber'][:50],'CONF' if x['isConfidential'] else 'pub',(x.get('companyOrIndividual') or '')[:28],'|',re.sub(r'<[^>]+>|\s+',' ',html.unescape(x.get('description') or ''))[:130])
