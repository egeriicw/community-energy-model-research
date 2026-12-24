"""Everything else in data/pepco-public/B2 except the Formal Case 1150 and 2000-survey tables"""
import sys,re,csv,glob; sys.path.insert(0,'/tmp/claude-0/s/105343616819/scratchpad/data-B2/code')
S='/tmp/claude-0/s/105343616819/scratchpad/'
OUT='/home/user/community-energy-model-research/data/pepco-public/B2/'
def pages(n):
    f=[x for r in('data-B2','data-B') for x in glob.glob(f'{S}{r}/raw/txt/{n}*.txt')][0]
    return [re.sub('‐','-',p) for p in open(f,errors='ignore').read().split('\f')]
def W(n,h,r):
    with open(OUT+n,'w',newline='') as f: w=csv.writer(f);w.writerow(h);w.writerows(r)
    print('wrote',n,len(r))
I=lambda x:0 if x in('-','') else float(x.replace(',','')) if '.' in x else int(x.replace(',',''))
MN='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
# 1 FC1017
import parse1017 as q
bd=q.bd;tp=q.tp
seen=set();o=[]
for y,s,l,v,dk,d,a,p in bd:
    k=(y,s,l,dk)
    if k in seen: k=k+(p,)
    seen.add(k);o.append([y,s,l,v,dk,d,a,p,'B2-01'])
W('annual_billing_determinants_2018_2025.csv',['year_label','rate_schedule','line','value','docket_item','filing_date','attachment_id','pdf_page','source_id'],o)
W('transmission_peak_contribution_by_class_2019_2025.csv',['year_label','rate_schedule','kw','docket_item','filing_date','attachment_id','pdf_page','source_id'],[r+['B2-01'] for r in tp])
for dk in sorted({r[3] for r in tp}):
    a=[r for r in tp if r[3]==dk];t=[r[2] for r in a if r[1].lower().startswith('total')];s=sum(r[2] for r in a if not r[1].lower().startswith('total'));print(dk,a[0][0],round(s,2),t)
yrs=sorted({(r[4],r[0]) for r in bd});print('determinant years by filing',yrs)
# 2 forecast 2025-26
P=pages('FC1176-396__');o=[]
for y,pg in((2025,(156,157)),(2026,(162,163))):
    for p in pg:
        sch=None
        for l in P[p-1].split('\n'):
            s=l.strip()
            if re.fullmatch(r'(R|MMA|GS ND|GS LV|GS 3A|MGT LV|GT LV|GT 3A|GT 3B|T|RT|TN|SL-E|SL-S|TS)',s): sch=s;continue
            if sch=='SL-S' or not sch: continue
            v=re.findall(r'(?<![\w.])(?:\d[\d,]*|-)(?!\S)',s)
            name=re.split(r'\s{2,}',s)[0]
            if len(v)>=12 and re.match('[A-Za-z1]',s):
                v=v[-12:]
                o+= [[y,m+1,sch,name.lower(),I(x),p,'B2-07'] for m,x in enumerate(v)]
W('monthly_forecast_determinants_2025_2026.csv',['year','month','rate_schedule','line','value','pdf_page','source_id'],o)
from collections import defaultdict
z=defaultdict(int)
for r in o: z[r[0],r[2],r[3]]+=r[4]
for k,v in z.items(): print('  fc',k,v)
# 3 hourly
P=pages('DR1150-12__');o=[]
rows=[]
for l in P[2838].split('\n'):
    m=re.match(r'\s*(TOTAL|SUMMER|WINTER)\s+(1[456])\s+(.*)',l)
    if m:
        v=[float(x.replace(',','')) for x in m[3].split()]
        if len(v)!=24: print('!!',m[1],m[2],len(v))
        rows.append(('Residential',2000+int(m[2]),m[1].lower(),v,2839))
y=None;n=0
for l in P[2839].split('\n'):
    if re.fullmatch(r'\s*(201[456])\s*',l): y=int(l)
    m=re.match(r'\s*(Annual|Summer|Winter)\s+([\d ,]{100,})$',l)
    if m and y:
        v=[float(x.replace(',','')) for x in m[2].split()]
        rows.append(('MMA',y,{'Annual':'total'}.get(m[1],m[1].lower()),v,2840))
    m=None
    if m and y:
        v=[float(x) for x in m[2].split()]
        rows.append(('MMA per unit',y,{'Annual per unit':'total'}.get(m[1],m[1].split()[0].lower()),v,2840))
for c in('Residential','MMA'):
    for yy in(2014,2015,2016):
        g={s:v for cc,y1,s,v,_ in rows if cc==c and y1==yy}
        print(c,yy,{k:len(v) for k,v in g.items()},'total kWh',round(sum(g['total'])), 'max gap summer+winter-total',max(abs(a+b-t) for a,b,t in zip(g['summer'],g['winter'],g['total'])))
W('residential_and_mma_kwh_by_hour_2014_2016.csv',['class','year','season','hour_ending','kwh','pdf_page','source_id'],[[c,y1,s,h+1,x,p,'B2-04'] for c,y1,s,v,p in rows for h,x in enumerate(v)])
# 4 substations
def subs(fn,pg,years):
    out=[];w=None;tot={}
    for l in '\n'.join(pages(fn)[pg-1:pg]).split('\n'):
        m=re.match(r'\s*Ward (\d)',l)
        if m: w=int(m[1]);continue
        m=re.match(r"\s*(Sta\. 'B'|\d+(?: \((?:13|4)kV\))?)\s+([\d.]+)\s+((?:[\d,]+\s+){%d}[\d,]+)"%(3*len(years)-1),l)
        t=re.match(r'\s*(Subtotal - Ward \d|DC TOTAL)\s+(.*)',l)
        if m and w:
            v=[I(x) for x in m[3].split()]
            for i,y in enumerate(years): out.append([y,w,m[1],m[2]]+v[3*i:3*i+3])
        elif t:
            v=[I(x) for x in t[2].split()[:3*len(years)]]
            for i,y in enumerate(years): tot[y,t[1]]=v[3*i:3*i+3]
        elif re.match(r"\s*\S+.*\d+\.\d+\s+\d",l) and 'Sub' not in l: print('?',l[:110])
    return out,tot
P=pages('DR1176-220__')
o,t=subs('DR1176-220__',268,list(range(2020,2026)))
o2,t2=subs('DR1176-166__',1579,list(range(2019,2025)))
for O,T,n in((o,t,'220'),(o2,t2,'166')):
    bad=0;N=0
    for (y,k),v in T.items():
        g=[r for r in O if r[0]==y and (k=='DC TOTAL' or r[1]==int(k[-1]))]
        s=[sum(r[j] for r in g) for j in(4,5,6)];N+=1
        if s!=v: bad+=1;print(n,y,k,s,v)
    print('substation totals checked',N,'off',bad,'rows',len(O))
W('customers_by_substation_and_ward_2019_2025.csv',['year','ward','substation','kv','residential_customers','commercial_customers','total_customers','pdf_page','source_id'],[r+[1579,'B2-13b'] for r in o2 if r[0]==2019]+[r+[268,'B2-13'] for r in o])
# 5 ARDIR
import ardir
o=[[k[0],k[1],k[2],v[0],v[4],' | '.join(str(x) for x in sorted(v[5])) if len(v[5])>1 else '',v[1],v[2],v[3],'B2-10'] for k,v in sorted(ardir.out.items()) if v]
W('residential_and_low_income_accounts_monthly_2018_2026.csv',['year','month','item','value_latest_filing','filings_reporting','other_values_reported','filing_date','docket_item','attachment_id','source_id'],o)
# 6 low income
P=pages('DRARDIR2024-01-E-2__');o=[];y=None
for p in(3,4):
    for l in P[p-1].split('\n'):
        m=re.fullmatch(r'\s*(20[012]\d)\s*',l)
        if m: y=int(m[1])
        m=re.match(r'\s*(Customer|RAC Amount)\s+(.*)',l)
        if m and y:
            v=re.findall(r'\d[\d,]*|-',m[2]); v=[x for x in v]
            for i,x in enumerate(v):
                if x!='-': o.append([y,i+1,'low_income_customers' if m[1]=='Customer' else 'residential_aid_credit_usd',I(x),p,'B2-11'])
print('low income',{(yy,i):sum(1 for r in o if r[0]==yy and r[2]==i) for yy in(2009,2016,2020,2024) for i in('low_income_customers','residential_aid_credit_usd')})
W('low_income_customers_and_credits_2009_2024.csv',['year','month','item','value','pdf_page','source_id'],o)
# 7 load factors
o=[]
for l in pages('DR1156-216__')[7].split('\n'):
    m=re.match(r'\s*(\S+)\s+((?:[\d.]+%\s*)+)$',l)
    if m:
        v=m[2].split()
        if len(v)==6: o+=[[y,m[1],float(x[:-1]),8,'B2-15'] for y,x in zip(range(2014,2020),v)]
        else: print('skipped partial row',l.strip())
W('average_load_factor_by_rate_category_2014_2019.csv',['year','rate_category','load_factor_percent','pdf_page','source_id'],o)
