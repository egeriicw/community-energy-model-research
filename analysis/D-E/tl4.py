import json,re,html,sys
for f in sys.argv[2:]:
    d=json.load(open(f+'.json'))
    for r in sorted(d,key=lambda r:r['rDate'] or ''):
        t=re.sub(r'<[^>]+>|\s+',' ',html.unescape(r['description'] or ''))
        if re.search(sys.argv[1],t,re.I): print(f,r['rDate'][:10],r['docketNumber'],r['attachmentId'],'|',(r['companyOrIndividual'] or '')[:12],'|',t[:260])
