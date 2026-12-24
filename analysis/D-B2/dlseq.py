"""sequential retry of failed downloads: three rounds; the server fails large files when requests overlap"""
import subprocess,os,time,sys
R="/tmp/claude-0/s/105343616819/scratchpad/data-B2/raw/"
J=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])]
for rnd in range(5):
    left=0
    for d,i,g,k in J:
        f=f"{R}pdf/{d}__{i}.pdf";t=f"{R}txt/{d}__{i}.txt"
        if os.path.exists(f) and os.path.getsize(f)>600: continue
        t0=time.time()
        subprocess.run(["curl","-sL","--max-time","1200","-o",f,f"https://edocket.dcpsc.org/apis/api/Filing/download?attachId={i}&guidFileName={g}"])
        s=os.path.getsize(f) if os.path.exists(f) else 0
        if s>600: subprocess.run(["pdftotext","-layout",f,t],stderr=subprocess.DEVNULL)
        else: left+=1
        print(rnd,d,i,k,s,round(time.time()-t0),os.path.getsize(t) if os.path.exists(t) else 0,flush=True)
        time.sleep(2)
    if not left: break
print("DONE")
