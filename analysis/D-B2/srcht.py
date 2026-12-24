"""usage: srcht.py docketprefix regex width : search texts whose name starts with a prefix, dedup"""
import re,glob,os,sys
S="/tmp/claude-0/s/105343616819/scratchpad/";pat=re.compile(sys.argv[2],re.I);w=int(sys.argv[3]);seen=set()
for f in sorted(glob.glob(S+'data-B2/raw/txt/*.txt')):
    b=os.path.basename(f)[:-4]
    if not re.match(sys.argv[1],b): continue
    for i,p in enumerate(open(f,errors='ignore').read().split('\f'),1):
        p=re.sub(r'\s+',' ',p);last=-9999
        for x in pat.finditer(p):
            if x.start()-last<600: continue
            last=x.start();k=re.sub(r'\W|\d','',p[max(0,x.start()-30):x.end()+30]).lower()
            if k in seen: continue
            seen.add(k);print(b,'p',i,':',p[max(0,x.start()-w):x.end()+w])
