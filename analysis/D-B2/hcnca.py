# positional parse of DR1150-19 Attachment A. returns {page: [(y, [(x0,x1,text)...])]}
import csv,collections,re
P=collections.defaultdict(list)
for l in open('/tmp/claude-0/s/105343616819/scratchpad/data-B2/raw/hc.tsv',encoding='utf8'):
    f=l.rstrip('\n').split('\t')
    if f[0]!='5': continue
    x,y,w,h=map(float,f[6:10]); P[int(f[1])].append((y,x,x+w,f[11]))
def rows(p):
    ws=sorted(P[p]); out=[]
    for y,a,b,t in ws:
        if x_skip(y,a,t): continue
        if out and abs(out[-1][0]-y)<4: out[-1][1].append((a,b,t))
        else: out.append((y,[(a,b,t)]))
    return [(y,sorted(r)) for y,r in out]
def x_skip(y,a,t): return False
if __name__=='__main__':
    for p in (3,7,8,25,26,128,129,230):
        r=rows(p); print('PAGE',p,len(r))
        for y,c in r[:9]+r[-2:]: print(round(y),[(round(a),round(b),t) for a,b,t in c])
