import json,re,collections
S='/tmp/claude-0/s/105343616819/scratchpad/'
d=json.load(open(S+'data-D/raw/all_filings.json')); d=d if isinstance(d,list) else d.get('resultsSet',[])
print(len(d),d[0])
ks=[k for k in d[0]]
c=collections.Counter()
for r in d:
    t=json.dumps(r)
    if re.search(r'tariff|rate schedule|clean and redlin|compliance fil',t,re.I) and re.search('pepco|potomac',t,re.I):
        c[str(r.get('caseNumber') or r.get('docketNumber'))[:14]]+=1
print(sum(c.values()),c.most_common(40))
