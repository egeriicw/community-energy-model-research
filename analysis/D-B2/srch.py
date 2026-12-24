"""usage: srch.py outname dirs(B,B2,ocr) regex [context]. De-duplicated page-level search over extracted text."""
import re,glob,os,collections,sys
S="/tmp/claude-0/s/105343616819/scratchpad/"
D={'B':S+'data-B/raw/txt/','B2':S+'data-B2/raw/txt/','ocr':S+'data-B2/raw/ocr/'}
pat=re.compile(sys.argv[2],re.I);w=int(sys.argv[3]) if len(sys.argv)>3 else 110
seen=collections.OrderedDict();n=0
for d in sys.argv[1].split(','):
    for f in sorted(glob.glob(D[d]+"*.txt")):
        n+=1
        for i,p in enumerate(open(f,errors='ignore').read().split('\f'),1):
            p=re.sub(r'\s+',' ',p);last=-999
            for m in pat.finditer(p):
                if m.start()-last<150: continue
                last=m.start();c=p[max(0,m.start()-w):m.end()+w]
                k=re.sub(r'\W|\d','',p[max(0,m.start()-30):m.end()+30]).lower()
                seen.setdefault(k,[]).append((os.path.basename(f)[:-4],i,c))
print('files',n,'unique',len(seen))
for k,v in seen.items(): print(f"{v[0][0]} p{v[0][1]} x{len(v)}: {v[0][2]}")
