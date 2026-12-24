"""AOBA DR 4-44 Attachment (pdf pp52-55): actual monthly billing determinants CY2021-2022 incl. RAD split and 400 kWh blocks"""
import re,csv,sys
t=open("/tmp/claude-0/s/105343616819/scratchpad/data-B/raw/txt/DR1176-20__192218.txt",errors='ignore').read().split('\f')
SCH=['R','MMA','GS ND','T','GS LV','GS 3A','MGT LV','GT LV','GT 3A','GT 3B','RT','TS','SL','TN','SSL']
out=[];bad=[]
for pn in (52,53,54,55):
    yr=int(re.search(r'CY (\d{4})',t[pn-1])[1]);sch=None
    for l in t[pn-1].split('\n'):
        s=l.strip()
        h=re.sub(r'\s*\(.*\)','',s)
        if h in SCH: sch=h;continue
        m=re.match(r'(.*?)((?:\s+(?:\(?[\d,]+\)?|-)){15})$',l)
        if not m or not sch: continue
        lab=m[1].strip() or 'Total kWh'
        v=[0 if x=='-' else int(x.strip('()').replace(',',''))*(-1 if x[0]=='(' else 1) for x in m[2].split()]
        if abs(sum(v[:12])-v[12])>6: bad.append((pn,sch,lab,sum(v[:12]),v[12]))
        for i in range(12): out.append((yr,i+1,sch,lab,v[i],pn,'B06'))
print('rows',len(out),'rows whose months do not sum to printed annual total:',bad)
w=csv.writer(open(sys.argv[1],'w'));w.writerow("year month rate_schedule determinant value source_page source_id".split());w.writerows(out)
import collections
S=collections.defaultdict(int)
for o in out: S[o[0],o[2],o[3]]+=o[4]
for k,v in S.items():
    if k[1] in('R','MMA','GS LV'): print(k,v)
