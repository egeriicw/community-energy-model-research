"""usage: dl.py index.tsv regex(on whole line) -> downloads public attachments and extracts text to raw/txt/<docket>__<attid>.txt"""
import sys,re,subprocess,os
from concurrent.futures import ThreadPoolExecutor
R="/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/"
os.makedirs(R+"pdf",exist_ok=True);os.makedirs(R+"txt",exist_ok=True)
rx=re.compile(sys.argv[2],re.I);maxk=int(sys.argv[3]) if len(sys.argv)>3 else 60000
jobs=[]
for l in open(R+sys.argv[1]):
    c=l.rstrip("\n").split("\t")
    if c[2]!='pub' or not rx.search(l) or not c[6]: continue
    for a in c[6].split(" | "):
        p=a.split("~");k=int(p[-1][:-1])
        d=re.sub(r'[^A-Za-z0-9-]+','_',c[1].split(',')[0].replace(' ',''))
        if sys.argv[1].startswith('index_DR1176'):
            d=[re.sub(' ','',x) for x in c[1].split(', ') if x.startswith('DR1176')][0]
        if k>maxk: print("SKIP big",d,p[0],p[2],k);continue
        jobs.append((d,p[0],p[1]))
def go(j):
    d,i,g=j;f=f"{R}pdf/{d}__{i}.pdf";t=f"{R}txt/{d}__{i}.txt"
    if not os.path.exists(f) or os.path.getsize(f)<500:
        subprocess.run(["curl","-sL","--max-time","400","-o",f,f"https://edocket.dcpsc.org/apis/api/Filing/download?attachId={i}&guidFileName={g}"])
    if not os.path.exists(t): subprocess.run(["pdftotext","-layout",f,t],stderr=subprocess.DEVNULL)
    return d,i,os.path.getsize(f) if os.path.exists(f) else 0,os.path.getsize(t) if os.path.exists(t) else 0
with ThreadPoolExecutor(10) as ex:
    r=list(ex.map(go,jobs))
print(len(r),"files",sum(x[2] for x in r)//2**20,"MB; low/no text:",[x[:3] for x in r if x[3]<1500])
