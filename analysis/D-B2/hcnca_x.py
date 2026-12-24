import sys,re,csv,collections; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-B2/code')
from hcnca import rows
num=re.compile(r'^\d[\d,.]*$')
M='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
def grab(pages,cols):   # cols: name->right edge ; returns list of dict in order
    out=[]
    for p in pages:
        for y,c in rows(p):
            d={}
            for a,b,t in c:
                # headers and stamps are dropped because they are not numeric / not on an edge
                m=re.match(r'^(\d[\d.]*?)(Page\d+)?$',t)
                if not m: continue
                for n,e in cols.items():
                    if abs(b-e)<1.6: d[n]=m.group(1)
            if d and y>50: d['_p']=p; out.append(d)
    return out
if __name__=='__main__':
    A=grab(range(3,7),dict(zip(['id']+M[:6],[174,266,316,367,418,469,519])))
    B=grab(range(7,11),dict(zip(M[6:]+['tot','id'],[99,150,201,252,303,353,417,542])))
    print(len(A),len(B),A[0],B[0],A[-1],B[-1])
    a={int(d['id']):d for d in A if 'id' in d}; b={int(d['id']):d for d in B if 'id' in d}
    print(len(a),len(b)); bad=0;s=0
    for i in a:
        v=[float(a[i].get(m,0)) for m in M[:6]]+[float(b[i].get(m,0)) for m in M[6:]]
        t=float(b[i].get('tot',0)); s+=t
        if abs(sum(v)-t)>1: bad+=1; print('bad',i,sum(v),t)
    print('GT3A total',s,'bad',bad)
    C=grab(range(25,128),dict(zip(['id']+M[:11],[171.5,221.5,271.5,322,372,422,472,522,572,622,673,723])))
    D=grab(range(128,231),dict(zip(['Dec','tot','id']+['kw'+m for m in M[:8]],[99,149,322,372,422,472,522,572,622,673,723])))
    c={int(d['id']):d for d in C if 'id' in d}; dd={int(d['id']):d for d in D if 'id' in d}
    print(len(c),len(dd),[d for d in C if 'id' not in d][:5],[d for d in D if 'id' not in d][:5])
    bad=0;s=0;same=0;act=0
    for i in c:
        v=[float(c[i].get(m,0)) for m in M[:11]]+[float(dd.get(i,{}).get('Dec',0))]
        t=float(dd.get(i,{}).get('tot',0)); s+=t
        if abs(sum(v)-t)>2: bad+=1; (bad<8) and print('bad',i,sum(v),t,c[i],dd.get(i))
        if v[3]>0: act+=1; same+= v[3]==v[6]
    print('GTLV total',s,'bad',bad,'Apr==Jul',same,'of',act)
