import sys,glob
S="/tmp/claude-0/s/105343616819/scratchpad/"
f=(glob.glob(S+f"data-B/raw/txt/*{sys.argv[1]}*.txt")+glob.glob(S+f"data-B2/raw/txt/*{sys.argv[1]}*.txt"))[0]
P=open(f,errors='ignore').read().split('\f')
a,b=(sys.argv[2].split('-')+[sys.argv[2]])[:2]
import re
for i in range(int(a),int(b)+1):
    print(f"=== {f.split('/')[-1]} p{i}/{len(P)}");print(re.sub(r'\n\s*\n+','\n',re.sub(r' {4,}','   ',P[i-1])))
