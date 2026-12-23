import csv,datetime as dt,glob,os
D='/tmp/claude-0/s/105343616819/scratchpad/check-Q5a/data/'
f=lambda s: float(s.replace(',','')) if s.strip() else None
def sales(pat):
    out={}
    for p in sorted(glob.glob(D+pat)):
        for r in list(csv.reader(open(p)))[1:]:
            d=dt.datetime.strptime(r[0],'%m/%d/%Y').date(); k=(d,r[2])
            if k in out: print('DUP',k)
            out[k]=[f(x) for x in r[3:27]]
    return out
