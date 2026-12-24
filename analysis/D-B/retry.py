"""re-fetch attachments that returned 'Internal server error' (sequential, with waits)"""
import glob,os,subprocess,time,re
R="/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/"
G={}
for f in glob.glob(R+"index_*.tsv"):
    for l in open(f):
        if l.split("\t")[2]!='pub': continue
        for m in re.finditer(r'(\d+)~([0-9a-f-]+\.\w+)~[^~]*~(\d+)p~(\d+)k',l): G[m[1]]=(m[2],int(m[4]))
for rnd in range(4):
    bad=[f for f in glob.glob(R+"pdf/*.pdf") if os.path.getsize(f)<600]
    bad.sort(key=lambda f:G.get(re.search(r'__(\d+)',f)[1],('',0))[1])
    for f in bad:
        i=re.search(r'__(\d+)',f)[1]
        if i not in G: continue
        subprocess.run(["curl","-sL","--max-time","600","-o",f,f"https://edocket.dcpsc.org/apis/api/Filing/download?attachId={i}&guidFileName={G[i][0]}"])
        s=os.path.getsize(f);print(rnd,os.path.basename(f),G[i][1],"k ->",s,flush=True)
        if s>600: subprocess.run(["pdftotext","-layout",f,f.replace('/pdf/','/txt/')[:-3]+"txt"],stderr=subprocess.DEVNULL)
        time.sleep(1)
print("done")
