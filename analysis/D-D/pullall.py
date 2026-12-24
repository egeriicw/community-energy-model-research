import sys;sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
from edk import *
import calendar
from concurrent.futures import ThreadPoolExecutor
def m(ym):
    y,mo=ym; d=calendar.monthrange(y,mo)[1]; out=[];s=0
    while True:
        r=filings(n=1000,recordsToSkip=s,startDate=f"{mo:02}/01/{y}",endDate=f"{mo:02}/{d}/{y}",orderByColumn="receivedDate",sortBy="asc")
        x=r['resultsSet']; out+=x; s+=1000
        if s>=r['totalRecords'] or not x: break
    return ym,r['totalRecords'],out
al={}
with ThreadPoolExecutor(6) as ex:
    tot=0
    for ym,t,o in ex.map(m,[(y,k) for y in (2024,2025,2026) for k in range(1,13)]):
        ids={f['filingId'] for f in o}; print(ym,t,len(o),len(ids)); tot+=t
        for f in o: al[f['filingId']]=f
print(tot,len(al)); json.dump(list(al.values()),open(R+"all_filings.json","w"))
