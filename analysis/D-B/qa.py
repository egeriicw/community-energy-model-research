"""split data-request responses into question/response rows"""
import re,glob,sys,json,os
R="/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/"
out=[]
for f in sorted(glob.glob(R+"txt/DR1*-*.txt")):
    t=open(f,errors='ignore').read()
    pos=0;pages=[m.start() for m in re.finditer('\f',t)]
    ms=list(re.finditer(r'^\s*QUESTION NO\.? ?(\d+)',t,re.M))
    for i,m in enumerate(ms):
        b=t[m.end(): ms[i+1].start() if i+1<len(ms) else len(t)]
        p=1+sum(1 for x in pages if x<m.start())
        sp=re.split(r'^\s*RESPONSE:?\s*$',b,maxsplit=1,flags=re.M)
        q=re.sub(r'\s+',' ',sp[0]).strip(); r=re.sub(r'\s+',' ',sp[1][:6000]).strip() if len(sp)>1 else ''
        r=r.split('SPONSOR')[0]
        out.append(dict(file=os.path.basename(f),page=p,q=m.group(1),Q=q,A=r,n=b.count('\n')))
json.dump(out,open(R+"qa.json","w"));print(len(out))
