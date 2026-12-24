import json,sys,re,html
f=sys.argv[1];pat=re.compile(sys.argv[2],re.I) if len(sys.argv)>2 else None;n=int(sys.argv[3]) if len(sys.argv)>3 else 170
for r in sorted(json.load(open(f)),key=lambda r:r['receivedDate']):
    d=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',r['description'] or '')))
    s=f"{r['receivedDate'][:10]}|{r['docketNumber'][:40]}|{(r['companyOrIndividual'] or '')[:28]}|{r['filingType']}|{r['order_number'] or ''}|{'CONF' if r['isConfidential'] else ''}|{r['attachmentId']}|{d[:n]}|{(r['attachmentFileName'] or '')[:80]}"
    if not pat or pat.search(s+d): print(s)
