import json,re,html
seen=set()
S='/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/'
rows=[]
for f in [S+'all_filings.json',S+'pepco_old.json']+[x+'.json' for x in ('FC1017','ET00-2','FC945','PEPRADR','PEPPOR','FC1145','FC1159','FC1168')]:
    d=json.load(open(f)); d=d if isinstance(d,list) else d.get('resultsSet',[])
    rows+=d
for r in sorted(rows,key=lambda r:r['rDate'] or ''):
    t=re.sub(r'<[^>]+>|\s+',' ',html.unescape(r['description'] or ''))
    if r['attachmentId'] in seen: continue
    if re.search('pepco|potomac',(r['companyOrIndividual'] or '')+t,re.I) and re.search(r'public space occupancy|PSOS|SETF|sustainable energy trust|EATF|energy assistance trust|RADS|residential aid|underground (project|rider)|rider .?.?(UPC|UR)\b|procurement cost adj|PCA|standard offer service (rates|retail)|SOS.{0,40}(rate|tariff)|transmission.{0,30}(rate|tariff|update)|EDIT\b|surcharge|loss factor|load profile|supplier tariff',t,re.I) and not r['isOrder']:
        seen.add(r['attachmentId']); print(r['rDate'][:10],r['docketNumber'][:18] if r['docketNumber'] else '',r['attachmentId'],'|',(r['companyOrIndividual'] or '')[:10],'|',t[:200])
