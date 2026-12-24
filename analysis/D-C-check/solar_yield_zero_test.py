"""How much does dropping zero/negative readings raise the 2022 solar yield? Usage: 211563.txt"""
import re,sys,datetime as D,collections as C,statistics as S
f=lambda s:D.datetime.strptime(s,'%m/%d/%Y').date();R=C.defaultdict(list);M={}
for l in open(sys.argv[1]):
    m=re.match(r'^\s*(70\d{8})\s.*?\s([\d.,]+)\s+([\d.,]+)\s+(\d+/\d+/\d{4}).*?\s(\d+/\d+/\d{4})\s+(\d+/\d+/\d{4})\s+(-|\(?[\d,]+\)?)\s*$',l)
    if not m: continue
    k=0 if m[7]=='-' else float(re.sub(r'[(),]','',m[7]))*(-1 if '(' in m[7] else 1);R[m[1]].append((f(m[5]),f(m[6]),k));M[m[1]]=float(m[2].replace(',',''))
for keep in('all readings','positive readings only'):
    Y=[]
    for i,v in R.items():
        c=C.Counter();e=0
        for a,b,k in v:
            if keep!='all readings' and k<=0: continue
            n=(b-a).days+1
            if not 1<=n<=70: continue
            o=[d for d in (a+D.timedelta(j) for j in range(n)) if d.year==2022];c.update(o);e+=k*len(o)/n
        if len(c)>=360 and max(c.values())==1 and M[i]>0: Y.append((e,M[i]))
    z=[a/b for a,b in Y];print(keep,len(Y),'pooled',round(sum(a for a,_ in Y)/sum(b for _,b in Y)),'median',round(S.median(z)))
ov=sum(1 for v in R.values() for a,b,k in v if k<=0 and a.year==2022);print('2022 readings <=0:',ov,'of',sum(1 for v in R.values() for a,b,k in v if a.year==2022))
