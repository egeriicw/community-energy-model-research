import json,re,html,sys
S='/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/'
seen=set()
rows=[]
import glob
for f in [S+'all_filings.json',S+'pepco_old.json']+glob.glob('F*.json')+glob.glob('/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/cases*.json')+glob.glob('/tmp/claude-0/s/105343616819/scratchpad/data-C/raw/cases*.json'):
    d=json.load(open(f)); d=d if isinstance(d,list) else d.get('resultsSet',[])
    rows+=[r for r in d if isinstance(r,dict) and 'attachmentId' in r]
for r in sorted(rows,key=lambda r:r['rDate'] or ''):
    t=re.sub(r'<[^>]+>|\s+',' ',html.unescape(r['description'] or ''))
    if r['attachmentId'] in seen: continue
    if re.search(sys.argv[1],t,re.I): seen.add(r['attachmentId']); print(r['rDate'][:10],(r['docketNumber'] or '')[:22],r['attachmentId'],'|',(r['companyOrIndividual'] or '')[:10],'|',t[:230])
