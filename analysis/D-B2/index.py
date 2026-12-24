import sys;sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-B2/code')
from edk import *
import re,html
from concurrent.futures import ThreadPoolExecutor
def clean(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
allf={}
for c in sys.argv[1:]:
    r=filings(caseNumber=c)
    if not r: print(c,'FAIL');continue
    print(c,r['totalRecords'])
    for f in r['resultsSet']: allf[f['filingId']]=f
def ga(f):
    f['desc']=clean(f['description']); f['atts']=[] if f['isConfidential'] else (atts(f['filingId']) or [])
    return f
with ThreadPoolExecutor(8) as ex: L=list(ex.map(ga,allf.values()))
L.sort(key=lambda f:f['rDate'])
fn=R+"index_"+sys.argv[1]+".tsv"
with open(fn,"w") as o:
    for f in L:
        o.write("\t".join([f['rDate'][:10],f['docketNumber'],'CONF' if f['isConfidential'] else 'pub',f['companyOrIndividual'] or '',f['filingType'] or '',f['desc'],
          " | ".join(f"{a['attachmentId']}~{a['guidFilename']}~{a['filename']}~{a['pageCount']}p~{int(float(a['fileSize'] or 0))//1024}k" for a in f['atts'])])+"\n")
print(len(L),fn, sum(f['isConfidential'] for f in L))
