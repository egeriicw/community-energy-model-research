"""usage: srchn.py regex width attid... : search named attachments"""
import re,glob,os,sys
S="/tmp/claude-0/s/105343616819/scratchpad/";pat=re.compile(sys.argv[1],re.I);w=int(sys.argv[2]);seen=set()
for id in sys.argv[3:]:
    for f in glob.glob(S+f'data-B2/raw/txt/*__{id}.txt')+glob.glob(S+f'data-B2/raw/ocr/*__{id}.txt'):
        for i,p in enumerate(open(f,errors='ignore').read().split('\f'),1):
            p=re.sub(r'\s+',' ',p)
            for x in pat.finditer(p):
                k=re.sub(r'\W|\d','',p[max(0,x.start()-30):x.end()+30]).lower()
                if k in seen: continue
                seen.add(k);print(os.path.basename(f)[:-4],'p',i,':',p[max(0,x.start()-w):x.end()+w]);break
