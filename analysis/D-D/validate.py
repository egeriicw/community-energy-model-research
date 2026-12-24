"""Validate inferred feeder customers against Pepco's own priority-feeder statements in Annual Consolidated Reports (lane A downloads)."""
import re,glob,csv,json,statistics as st,collections
O="/home/user/community-energy-model-research/data/pepco-public/D/"
c={x['feeder']:x for x in csv.DictReader(open(O+"feeder_customers_inferred.csv"))}
A="/tmp/claude-0/s/105343616819/scratchpad/data-A/raw/"
yr={'104302_102620':2020,'104854_103174':2020,'107161_105489':2020,'126064_124435':2021,'167027_168274':2022,'187493_188799':2023,'188020_189329':2023,'202348_203727':2024,'220297_221776':2025,'239935_241503':2026}
P={}
for g in glob.glob(A+"*.txt"):
    k=g.split('/')[-1][:-4]
    if k not in yr: continue
    t=re.sub(r'\s+',' ',open(g,errors='replace').read())
    for m in re.finditer(r'[Ff]eeder (\d{4,5}[A-Z]?)\b((?:(?!Feeder \d).){0,400}?)\bapproximately ([\d,]{2,6}) customers',t):
        P[(m.group(1).zfill(5),yr[k])]=int(m.group(3).replace(',',''))
print(len(P)); e=[];rows=[]
for (f,y),n in sorted(P.items()):
    r=c.get(f)
    if not r or not r['customers_median']: rows.append([f,y,n,'','','']); continue
    # report of April y describes performance year ending Sept y-1
    v=r.get(f'c{y-1}') or ''; use=float(v or r['customers_median']); e.append(use/n-1); rows.append([f,y,n,v,r['customers_median'],round(100*(use/n-1),1)])
for r in rows: print(r)
a=sorted(abs(x) for x in e); print('n',len(e),'median abs err',round(st.median(a),3),'within5%',sum(x<.05 for x in a),'within10%',sum(x<.1 for x in a),'within20%',sum(x<.2 for x in a))
w=csv.writer(open(O+"feeder_customers_validation.csv","w")); w.writerow("feeder,annual_report_year,pepco_stated_customers,inferred_same_year,inferred_median,error_pct".split(',')); w.writerows(rows)
