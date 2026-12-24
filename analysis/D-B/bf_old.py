"""search every downloaded text for bill-frequency / usage-distribution tables; de-duplicate boilerplate"""
import re,glob,os,collections
R="/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/txt/"
pat=re.compile(r'(bill[- ]frequency|frequency distribution|(?:usage|consumption|kwh|bill|load)[- ]distribution\b|distribution of (?:residential |monthly |customer |the )*(?:customers|bills|usage|consumption|kwh)|(?:usage|consumption|kwh)[- ](?:decile|quartile|percentile|bin|tier|strata|band|block)s?\b|\bdeciles?\b|\bquartiles?\b|histogram|stratif|ogive|cumulative bills|customers by usage|percentile)',re.I)
n=0;seen=collections.OrderedDict()
for f in sorted([f for d in ("DR1103","DR1087","FC1139-1_","FC1156-1_","FC1156-73","FC1103") for f in glob.glob(R+d+"*.txt")]):
    P=open(f,errors='ignore').read().split('\f');n+=1
    for i,p in enumerate(P,1):
        p=re.sub(r'\s+',' ',p)
        for m in pat.finditer(p):
            c=p[max(0,m.start()-90):m.end()+110]
            k=re.sub(r'\W|\d','',p[max(0,m.start()-25):m.end()+25]).lower()
            seen.setdefault(k,[]).append((os.path.basename(f)[:-4],i,m[1],c))
print('files searched',n,'unique',len(seen))
for k,v in seen.items(): print(f"{v[0][0]} p{v[0][1]} x{len(v)}: {v[0][3]}")
