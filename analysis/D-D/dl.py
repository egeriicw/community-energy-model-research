import sys;sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
from edk import *
from concurrent.futures import ThreadPoolExecutor
p=json.load(open(R+"pepco.json"))
W=re.compile(r'(^|, ?)(SO20|FC1050|FC1171|ARDIR|PEPBSAR|FC1139|FC1164|FC1086|PEPEMMR|EQSSR|PEPAMIR|FMAER|RPSR|FC1130|FC1155|FC1159|FC1168|FC1145|FC1156|FC1017|DR|PEPMIR2|FC1134|PEPRADR|FC1172|FC1144|FC1183|FC1185|FC1186|FC1149|RM9-2015|PEPPIWGR|BE20|RM36|FC1163|PEPPOR|ET2022-05|FC1148)')
X=re.compile(r'Manhole Incident Report|Appearance|permits|Benning|Dividend',re.I)
J=[]
for f in p:
    if W.search(f['docketNumber']) and not X.search(f['desc']):
        for a in f['atts']:
            n=int(a.get('pageCount') or 0)
            if n>700: print('skip',f['filingId'],a['filename'],n); continue
            J.append((n,f['filingId'],a))
J.sort(key=lambda j:j[0]); print(len(J),sum(j[0] for j in J),sum(int(j[2]['fileSize'] or 0) for j in J)/1e6,flush=True)
def d(j):
    n,fid,a=j; e=a['guidFilename'].split('.')[-1].lower(); o=f"{R}pdf/{fid}_{a['attachmentId']}.{e}"
    if not os.path.exists(o) or os.path.getsize(o)<500: subprocess.run(["curl","-sL","--max-time","300","-o",o,url(a)])
    if e=='pdf': subprocess.run(["pdftotext","-layout",o,f"{R}txt/{fid}_{a['attachmentId']}.txt"],stderr=subprocess.DEVNULL)
    return e
with ThreadPoolExecutor(10) as ex:
    for i,e in enumerate(ex.map(d,J)):
        if i%200==0: print(i,flush=True)
print('done')
