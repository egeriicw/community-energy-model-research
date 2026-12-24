"""usage: mklist.py out index regex_include regex_exclude minkB maxkB"""
import sys,re,os,glob
R='/tmp/claude-0/s/105343616819/scratchpad/data-B2/raw/'
out,ix,inc,exc,lo,hi=sys.argv[1:7];lo=int(lo);hi=int(hi)
have={re.search(r'__(\d+)',f)[1] for r in (R,R.replace('data-B2/','data-B/')) for f in glob.glob(r+"pdf/*.pdf") if os.path.getsize(f)>600}
n=0;s=0;o=open(out,"w")
for l in open(R+f"index_{ix}.tsv"):
    c=l.rstrip("\n").split("\t")
    if c[2]!='pub' or not c[6] or 'confidential' in c[5].lower() and 'public' not in c[5].lower() : continue
    if not re.search(inc,l,re.I) or (exc and re.search(exc,l,re.I)): continue
    d=re.sub(r'[^A-Za-z0-9]+','-',c[1].split(',')[0].replace(' ','')).strip('-')
    if ix.startswith('DR'):
        m=re.search(r'DR\d+ ?- ?\w+',c[1]);d=m[0].replace(' ','') if m else d
    for a in c[6].split(" | "):
        p=a.split("~");k=int(p[-1][:-1])
        if p[0] in have or not lo<=k<=hi: continue
        o.write(f"{d}\t{p[0]}\t{p[1]}\t{k}\n");n+=1;s+=k
print(ix,n,s//1024,"MB")
