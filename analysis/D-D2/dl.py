# usage: dl.py  <ids...> or --set unopened|third   ; downloads all public attachments, makes text
import sys,json,os,subprocess
sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
import re,edk
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/105343616819/scratchpad/data-D2/raw/'
def one(fid):
    out=[]
    for a in edk.atts(fid):
        ext=os.path.splitext(a.get('guidFilename') or '')[1].lower() or '.pdf'
        o=f"{S}pdf/{fid}_{a['attachmentId']}{ext}"
        for i in range(4):
            if os.path.exists(o) and os.path.getsize(o)>500: break
            subprocess.run(["curl","-sL","--max-time","240","-o",o,edk.url(a)])
        t=f"{S}txt/{fid}_{a['attachmentId']}.txt"
        if ext=='.pdf': subprocess.run(["pdftotext","-layout",o,t],stderr=subprocess.DEVNULL)
        out.append(dict(fid=fid,att=a['attachmentId'],url=edk.url(a),size=os.path.getsize(o) if os.path.exists(o) else 0,ext=ext,chars=os.path.getsize(t) if os.path.exists(t) else 0,name=a.get('fileName') or a.get('attachmentFileName')))
    return out
if sys.argv[1]=='--set':
    if sys.argv[2]=='unopened':
        ids=[x['filing_id'] for x in json.load(open(S+'unopened.json')) if not any(k in x['cases'] for k in('1176','1156','1139'))]
    else:
        d=json.load(open('/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/all_filings.json'))
        ids=[f['filingId'] for f in d if not f['isConfidential'] and not f['companyOrIndividual'].startswith('Potomac Electric') and re.search(r'FC1130|FC1148|FC1167|FC1163|FC1182|FC1155|FC1086|GD-2020-02|FC1183|FC1171|FC1050|FC1144|GD-2019-04|FC1160|FC1186|RM40|RM9-|GD-2023-02|FC1185|FC1187',f['docketNumber'])]
else: ids=sys.argv[1:]
print(len(ids),flush=True)
with ThreadPoolExecutor(12) as ex: res=[r for l in ex.map(one,ids) for r in l]
n=S+'manifest_'+(sys.argv[2] if sys.argv[1]=='--set' else str(ids[0]))+'.json'
json.dump(res,open(n,'w')); print(len(res),sum(r['size']<500 for r in res),[ (r['fid'],r['att'],r['chars']) for r in res if r['chars']<300][:60])
