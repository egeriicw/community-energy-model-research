import re,glob,collections,csv,json
T="/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/txt/";OUT="/home/user/community-energy-model-research/data/pepco-public/D/"
z=lambda f:f.zfill(5)
C=collections.defaultdict(collections.Counter)
files=0
for g in glob.glob(T+"*.txt"):
    t=open(g,errors='replace').read(); 
    if not re.search(r'NON-MAJOR CUSTOMER OUTAGE|Service Outage SO|MANHOLE',t,re.I): continue
    files+=1; L=t.split('\n')
    for i,l in enumerate(L):
        m=re.search(r'Sub(?:station)?\.? ?# ?(\d{1,3})\b',l)
        if not m: continue
        n=int(m.group(1))
        # same line first, then +-1/2 lines
        a=re.findall(r'\((\d{5}[A-Z]?)\)',l) or re.findall(r'(?<=\s)(\d{5}[A-Z]?)\s+\d{4}\s',l+' ')
        if not a and 'NON-MAJOR CUSTOMER OUTAGE' in t and len(re.findall(r'Sub(?:station)?\.? ?# ?(\d{1,3})\b',t))==1:
            a=re.findall(r'\((\d{5}[A-Z]?)\)',t)
            if len(set(a))!=1: a=[]
        for f in set(a): C[f][n]+=1
print(files,len(C)); 
r=list(csv.DictReader(open(OUT+"dlc_devices_by_feeder_quarterly.csv"))); nm=collections.defaultdict(collections.Counter)
for x in r:
    if x['feeder']!='UNKNOWN': nm[x['feeder']][x['substation']]+=1
X=collections.defaultdict(collections.Counter)
for f,c in C.items():
    if f in nm: X[c.most_common(1)[0][0]][nm[f].most_common(1)[0][0]]+=1
for n in sorted(X): print(n,dict(X[n]))
json.dump({f:dict(c) for f,c in C.items()},open("/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/subnum.json","w"))
print('no name:',{f:dict(c) for f,c in C.items() if f not in nm})
