"""Independent 2022 yield per installation: sum readings, scaled to 365 days covered. Usage: 211563.txt"""
import re,sys,datetime as D,collections as C,statistics as S
f=lambda s:D.datetime.strptime(s,'%m/%d/%Y').date();K=C.defaultdict(lambda:[0,0.]);M={};n=0
for l in open(sys.argv[1]):
    m=re.match(r'^\s*(70\d{8})\s.*?\s([\d.,]+)\s+([\d.,]+)\s+(\d+/\d+/\d{4}).*?\s(\d+/\d+/\d{4})\s+(\d+/\d+/\d{4})\s+(-|\(?[\d,]+\)?)\s*$',l)
    if not m: continue
    n+=1;a,b=f(m[5]),f(m[6]);k=0 if m[7]=='-' else float(re.sub(r'[(),]','',m[7]));M[m[1]]=(float(m[2].replace(',','')),float(m[3].replace(',','')))
    d=(b-a).days+1
    if d<1 or d>70: continue
    ov=sum((a+D.timedelta(i)).year==2022 for i in range(d));K[m[1]][0]+=ov;K[m[1]][1]+=k*ov/d
Y=[(v[1]/v[0]*365,M[i]) for i,v in K.items() if 355<=v[0]<=375 and v[1]>0 and M[i][0]>0]
z=[y/m[0] for y,m in Y];print(n,len(Y),'pooled per kW DC',round(sum(y for y,_ in Y)/sum(m[0] for _,m in Y)),'median',round(S.median(z)),'per kW AC',round(sum(y for y,_ in Y)/sum(m[1] for _,m in Y)),'min/max',round(min(z)),round(max(z)),'DC<AC',sum(m[0]<m[1] for _,m in Y))
