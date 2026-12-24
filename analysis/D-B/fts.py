"""full-text search inside every PDF on the DC PSC e-docket (searchThruPDF=true, isExactMatch=true)"""
import sys,re,html,json;sys.path.insert(0,"/tmp/claude-0/s/105343616819/scratchpad/data-B/code")
import edk
for q in sys.argv[2:]:
    r=edk.get("Filing/GetFilings",keywords=q,isExactMatch="true",searchThruPDF="true",isAdvanced="true",isAdmin="false",orderByColumn="receivedDate",sortBy="desc",recordsToSkip=0,recordsToShow=int(sys.argv[1]))
    if not r: print('##',q,'NO RESPONSE');continue
    print('##',q,'total',r.get('totalRecords'))
    for x in r.get('resultsSet') or []:
        print('  ',(x.get('rDate') or '')[:10],x.get('docketNumber','')[:60],'CONF' if x.get('isConfidential') else 'pub',(x.get('companyOrIndividual') or '')[:35],'|',re.sub(r'<[^>]+>|\s+',' ',html.unescape(x.get('description') or ''))[:120])
