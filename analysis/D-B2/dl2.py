"""usage: dl2.py listfile workers. listfile rows: docket<TAB>attid<TAB>guid<TAB>kB. Downloads (retrying) and extracts text."""
import sys,subprocess,os,time
from concurrent.futures import ThreadPoolExecutor
R="/tmp/claude-0/s/105343616819/scratchpad/data-B2/raw/"
J=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])]
def go(j):
    d,i,g,k=j;f=f"{R}pdf/{d}__{i}.pdf";t=f"{R}txt/{d}__{i}.txt"
    for n in range(6):
        if os.path.exists(f) and os.path.getsize(f)>600: break
        subprocess.run(["curl","-sL","--max-time","900","-o",f,f"https://edocket.dcpsc.org/apis/api/Filing/download?attachId={i}&guidFileName={g}"])
        if os.path.exists(f) and os.path.getsize(f)>600: break
        time.sleep(3+5*n)
    s=os.path.getsize(f) if os.path.exists(f) else 0
    if s>600 and not os.path.exists(t): subprocess.run(["pdftotext","-layout",f,t],stderr=subprocess.DEVNULL)
    print(d,i,k,s,os.path.getsize(t) if os.path.exists(t) else 0,flush=True)
with ThreadPoolExecutor(int(sys.argv[2])) as ex: list(ex.map(go,J))
print("DONE")
