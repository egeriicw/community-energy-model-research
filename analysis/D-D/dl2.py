import sys;sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
from edk import *
from concurrent.futures import ThreadPoolExecutor
P={f['filingId']:f for f in json.load(open(R+"pepco.json"))}
old=[]
for y in range(2016,2024):
    r=filings(n=1000,startDate=f"01/01/{y}",endDate=f"12/31/{y}",companyIndividual="Potomac Electric Power Company")
    print(y,r['totalRecords'],len(r['resultsSet']))
    for f in r['resultsSet']:
        f['desc']=clean(f['description']); f['atts']=None; old.append(f)
json.dump(old,open(R+"pepco_old.json","w"))
J=[f for f in P.values() if re.search('Manhole Incident|Capital Grid permits',f['desc'],re.I)]
J+=[f for f in old if not f['isConfidential'] and re.search(r'^SO|FC982|FC1002|MIR',f['docketNumber'])]
print(len(J))
def d(f):
    aa=f['atts'] if f['atts'] is not None else atts(f['filingId'])
    for a in aa:
        if int(a.get('pageCount') or 0)>250: continue
        o=f"{R}pdf/{f['filingId']}_{a['attachmentId']}.pdf"
        if not os.path.exists(o): subprocess.run(["curl","-sL","--max-time","200","-o",o,url(a)])
        subprocess.run(["pdftotext","-layout",o,o.replace('/pdf/','/txt/').replace('.pdf','.txt')],stderr=subprocess.DEVNULL)
with ThreadPoolExecutor(12) as ex: list(ex.map(d,J))
print('done')
