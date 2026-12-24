"""List public attachments per index that lane B did not download, or that hold little text per page."""
import glob,os,re,sys
R="/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/"
have={}
for f in glob.glob(R+"pdf/*.pdf"):
    have[re.search(r'__(\d+)',f)[1]]=f
for ix in sys.argv[1:]:
    miss=[];low=[]
    n=0
    for l in open(R+f"index_{ix}.tsv"):
        c=l.rstrip("\n").split("\t")
        if c[2]!='pub' or not c[6]: continue
        for a in c[6].split(" | "):
            p=a.split("~");n+=1;i=p[0];k=int(p[-1][:-1]);pg=int(p[-2][:-1] or 0) if p[-2][:-1].isdigit() else 0
            f=have.get(i)
            if not f or os.path.getsize(f)<600: miss.append((c[0],c[1],i,pg,k,c[3][:18],c[5][:90]))
            else:
                t=f.replace('/pdf/','/txt/')[:-3]+'txt'
                s=os.path.getsize(t) if os.path.exists(t) else 0
                if s<200*max(pg,1): low.append((c[0],c[1],i,pg,k,s,c[3][:18],c[5][:90]))
    print("##",ix,"atts",n,"missing",len(miss),"lowtext",len(low))
    for m in miss: print("  M",*m)
    for m in low: print("  L",*m)
