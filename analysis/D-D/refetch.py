import sys;sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-D/code')
from edk import *
from concurrent.futures import ThreadPoolExecutor
p=json.load(open(R+"pepco.json")); J=[]
for f in p:
    for a in f['atts']:
        o=f"{R}pdf/{f['filingId']}_{a['attachmentId']}.pdf"
        if os.path.exists(o) and os.path.getsize(o)<2000: J.append((f,a,o))
print(len(J))
def d(j):
    f,a,o=j
    r=subprocess.run(["curl","-sL","--max-time","280","-o",o,"-w","%{http_code} %{size_download} %{time_total}",url(a)],capture_output=True,text=True).stdout
    subprocess.run(["pdftotext","-layout",o,o.replace('/pdf/','/txt/').replace('.pdf','.txt')],stderr=subprocess.DEVNULL)
    return f"{f['filingId']} {a['filename'][:50]} {r} {open(o,'rb').read(30)}"
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(d,J): print(r)
