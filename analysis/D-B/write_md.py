"""writes findings/DB-pepco-rate-cases.md and the data dictionary"""
import sys,re
G={}
import glob
for f in glob.glob('/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/index_*.tsv'):
    for l in open(f):
        c=l.rstrip('\n').split('\t')
        if len(c)>6:
            for a in c[6].split(' | '):
                p=a.split('~')
                if len(p)>3: G[p[0]]=(p[1],p[-2],p[-1])
G['49494']=('9f70b3a5-e727-4b6a-8080-664ed6c8d159.pdf','19p','871k');G['15229']=('fa30e278-9eee-4c76-90c5-5ce4f4183581.pdf','3p','141k')
def U(i): g=G[i]; return f"https://edocket.dcpsc.org/apis/api/Filing/download?attachId={i}&guidFileName={g[0]}"
def S(i): return f"PDF, {G[i][1][:-1]} pp, {int(G[i][2][:-1]):,} KB"
R=open(sys.argv[1]).read()
R=re.sub(r'\{U(\d+)\}',lambda m:U(m[1]),R);R=re.sub(r'\{S(\d+)\}',lambda m:S(m[1]),R)
open(sys.argv[2],'w').write(R);print(len(R),re.findall(r'\{[US]\d+\}',R))
