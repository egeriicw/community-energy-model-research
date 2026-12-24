import re,glob,sys
for f in sys.argv[2:]:
    t=open(glob.glob(f'{sys.argv[1]}/{f}_*.txt')[0]).read().split('\f'); print('=====',f,len(t))
    for i,x in enumerate(t):
        n=len(re.findall(r'(?<!\d)1[456]\d{3}[RW]?(?!\d)',x)); 
        cs=len(re.findall(r'(?i)customers served|neighborhood|KVLEV|MVA',x))
        if n>15 or cs>2 or len(x.strip())<60:
            L=[' '.join(a.split()) for a in x.split('\n') if a.strip()]
            print(i+1,n,cs,' | '.join(L[1:6])[:200])
