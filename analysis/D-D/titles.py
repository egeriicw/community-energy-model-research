import sys; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
import json,re,concurrent.futures as cf,edk
p=json.load(open(edk.R+"pepco.json")); d={}
for f in p:
    for x in f['docketNumber'].split(','):
        k=re.sub(r'(-[EGMT])? - \d+.*$','',x.strip()); d.setdefault(k,f['filingId'])
def g(k): return k,edk.get("Filing/GetCaseInfoByFilingId",filingId=d[k])
print(g('FC1156'))
with cf.ThreadPoolExecutor(6) as e: r=dict(e.map(g,d))
json.dump(r,open(edk.R+"titles.json","w")); print(len(r))
