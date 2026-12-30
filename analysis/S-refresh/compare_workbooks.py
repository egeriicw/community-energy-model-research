"""Compare two recalculated copies of a workbook: cells that differ, and Checks rows whose result changed.
Usage: python3 -I compare_workbooks.py OLD.xlsx NEW.xlsx [cells to list, default 0]"""
import openpyxl,sys
from collections import Counter
a,b=[openpyxl.load_workbook(p,data_only=True) for p in sys.argv[1:3]];n=d=0;out=[]
num=lambda v:isinstance(v,(int,float))
for s in a:
    if s.title not in b.sheetnames:print('sheet missing:',s.title);continue
    t=b[s.title]
    for r in s.iter_rows():
        for c in r:
            v,w=c.value,t[c.coordinate].value
            if v is None and w is None:continue
            n+=1
            if v!=w and not(num(v) and num(w) and abs(v-w)<=1e-6*max(1,abs(v))):d+=1;out.append((s.title,c.coordinate,str(v)[:80],str(w)[:80]))
print('cells',n,'different',d)
for o in out[:int(sys.argv[3]) if len(sys.argv)>3 else 0]:print(o)
def checks(w):
    o={}
    for i,r in enumerate(w['Checks'].iter_rows(min_row=4,values_only=True)):
        t=[x for x in r[4:7] if isinstance(x,str)]
        if r[0] and t:o[i,str(r[0])[:110]]=(r[1],r[2],t[0])
    return o
x,y=checks(a),checks(b);K=[k for k in sorted(set(x)|set(y)) if x.get(k,(0,0,0))[2]!=y.get(k,(0,0,0))[2]]
print('Checks rows whose result changed:',len(K))
for k in K:print(' ',k[1],x.get(k),'=>',y.get(k))
