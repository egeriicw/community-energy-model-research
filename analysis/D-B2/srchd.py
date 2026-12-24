"""usage: srchd.py since regex ctx : search DR1176/FC1176/FC1156/PEP* texts filed since date; print doc, date, page"""
import re,glob,os,sys,collections
S="/tmp/claude-0/s/105343616819/scratchpad/"
D={}
for r in ('data-B','data-B2'):
    for ix in glob.glob(S+r+'/raw/index_*.tsv'):
        for l in open(ix):
            c=l.rstrip('\n').split('\t')
            for m in re.finditer(r'(?:^| \| |\t)(\d+)~',l): D[m[1]]=(c[0],c[3][:14])
pat=re.compile(sys.argv[2],re.I);w=int(sys.argv[3]);seen=set()
for f in sorted(glob.glob(S+'data-B/raw/txt/*.txt')+glob.glob(S+'data-B2/raw/txt/*.txt')):
    m=re.search(r'__(\d+)',f)
    if not m or D.get(m[1],('0',''))[0]<sys.argv[1]: continue
    for i,p in enumerate(open(f,errors='ignore').read().split('\f'),1):
        p=re.sub(r'\s+',' ',p);last=-999
        for x in pat.finditer(p):
            if x.start()-last<400: continue
            last=x.start();k=re.sub(r'\W|\d','',p[max(0,x.start()-40):x.end()+40]).lower()
            if k in seen: continue
            seen.add(k);print(D[m[1]][0],D[m[1]][1],os.path.basename(f)[:-4],'p',i,':',p[max(0,x.start()-w):x.end()+w])
