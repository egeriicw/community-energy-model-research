import os,sys
R="../raw/"
for lf in ('l_retry2','l_1017'):
    for l in open(lf):
        d,i,g,k=l.rstrip('\n').split('\t');f=f"{R}pdf/{d}__{i}.pdf"
        if not os.path.exists(f) or os.path.getsize(f)<700: print(l,end='')
