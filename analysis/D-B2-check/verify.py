# independent re-read of B2 tables against pdf text
import csv,re,subprocess,random,glob,collections
R='/home/user/community-energy-model-research/data/pepco-public/'; D='/tmp/claude-0/s/105343616819/scratchpad/data-B2/raw/pdf/'
def rd(n): return list(csv.DictReader(open(R+n)))
def F(a):
    g=glob.glob(D+'*__%s.pdf'%a) or glob.glob('raw/%s.pdf'%a); return g[0] if g else None
c={}
def pg(a,p):
    if (a,p) not in c:
        f=F(a); c[a,p]=subprocess.run(['pdftotext','-layout','-f',str(p),'-l',str(p),f,'-'],capture_output=True,text=True).stdout.replace('‐','-').replace(',','') if f else None
    return c[a,p]
for n in('annual_billing_determinants_2018_2025','transmission_peak_contribution_by_class_2019_2025'):
    T=rd('B2/%s.csv'%n); ok=0;miss=[];nof=0
    for r in T:
        t=pg(r['attachment_id'],int(r['pdf_page'])); v=r.get('value') or r.get('kw')
        if t is None: nof+=1; continue
        if re.search(r'(?<![\d.])'+re.escape(v).replace(r'\.0','(?:\\.0+)?')+r'(?!\d)',t): ok+=1
        else: miss.append((r['year_label'],r['rate_schedule'],r.get('line'),v,r['attachment_id'],r['pdf_page']))
    print(n,'ok',ok,'of',len(T),'nofile',nof,'miss',miss[:10])
print(pg('247019',69)[:2500]); print(pg('247019',55)[:1800])
# hourly
T=rd('B2/residential_and_mma_kwh_by_hour_2014_2016.csv'); t=pg('77660',2839)+pg('77660',2840)
print('hour miss',[ (r['class'],r['year'],r['season'],r['hour_ending'],r['kwh']) for r in T if not re.search(r'(?<![\d.])'+re.escape(r['kwh'].rstrip('0').rstrip('.') if '.' in r['kwh'] else r['kwh']),t)][:10])
# MMA accounts sequential
t=''.join(pg('76974',p) for p in range(1320,1338))
s=[(int(a),0 if b=='-' else int(b)) for a,b in re.findall(r'^\s*(\d+)\s+(\d+|-)\s*$',t,re.M)]
M=[(int(r['dwelling_units_on_account']),int(r['avg_monthly_kwh_per_unit'])) for r in rd('B2/master_metered_accounts_units_and_usage.csv')]
print('MMA',len(s),len(M),s==M,'units',sum(a for a,b in M),'kWh',sum(a*b*12 for a,b in M)/1e6)
cu=collections.Counter(a for a,b in M); print('accounts',len(M),'unit counts that occur once',sum(1 for k,v in cu.items() if v==1),'over 200 units',sum(a>200 for a,b in M),'over200 unique',sum(1 for k,v in cu.items() if v==1 and k>200),'max',max(cu)); print('zero use',sum(b==0 for a,b in M),'<100: acc',sum(b<100 for a,b in M)/len(M),'units',sum(a for a,b in M if b<100)/sum(a for a,b in M))
P=rd('B2/master_metered_units_by_usage_band_2014_2016.csv'); t=pg('76974',1315)+''.join(pg('76974',p) for p in range(1316,1320))
rows=re.findall(r'^\s*([<>]?\d+)\s+([\d.]+)%\s+([\d.]+)%\s+([\d.]+)%',t,re.M); m={(y,b):v for r in rows for b,(y,v) in ((r[0],z) for z in zip(('2014','2015','2016'),r[1:]))}
print('bands',len(rows),len(P),sum(m.get((r['year'],r['avg_monthly_kwh_per_unit']))!=r['percent_of_units'] and float(m[(r['year'],r['avg_monthly_kwh_per_unit'])])!=float(r['percent_of_units']) for r in P))
for y in('2014','2015','2016'): print(y,round(sum(float(v) for (a,b),v in m.items() if a==y and b[0]!='>' and int(b.strip('<'))<=640),1))
# reproduce band 2014 by accounts vs units
import math
da=du=0
U=sum(a for a,b in M)
for (y,b),v in m.items():
    if y!='2014': continue
    f=(lambda k:k<100) if b=='<100' else (lambda k:k>2000) if b[0]=='>' else (lambda k,b=int(b):k==b)
    da+=abs(100*sum(f(k) for a,k in M)/len(M)-float(v)); du+=abs(100*sum(a for a,k in M if f(k))/U-float(v))
print('sum abs diff, accounts',round(da,1),'units',round(du,1))
# large customers: own read of GT-LV p25-127
rng=random.Random(1); L=rd('B2/large_customer_monthly_kwh_2016.csv')
lv={r['customer_number_in_source']:r for r in L if r['rate_schedule']=='GT-LV'}; bad=0;n=0;tot=0
for p in range(25,128):
    for l in pg('77714',p).split('\n'):
        q=re.findall(r'-?\d+(?:\.\d+)?',re.sub(r'[A-Za-z].*','',l))
        if len(q)==12:
            n+=1;r=lv.get(q[0]); mo=[r['kwh_'+k] for k in 'jan feb mar apr may jun jul aug sep oct nov dec'.split()[:11]] if r else None
            if not r or any(float(a or 0)!=float(b) for a,b in zip(mo,q[1:])): bad+=1
print('GT-LV rows reread',n,'bad',bad)
for cl in('GT-3A','GT-LV'):
    w=[r for r in L if r['rate_schedule']==cl]; print(cl,len(w),'total GWh',sum(float(r['kwh_total_printed'] or 0) for r in w)/1e6,'apr=jul',sum(r['april_equals_july']=='1' for r in w),'nonblank apr',sum(r['kwh_apr']!='' for r in w))
    for m_ in 'jan feb mar apr may jun jul aug sep oct nov dec'.split(): print('  ',m_,round(sum(float(r['kwh_'+m_] or 0) for r in w)/1e6,1),end='')
    print()
# class peak from B
t=''.join(pg('77714',p) for p in range(441,1179)); q=re.findall(r'D-(GT-LV|GT-3A)\s+(\d+)\s+25-Jul-16\s+(\d+)\s+([\d.]+)',t)
for cl in('GT-LV','GT-3A'):
    v=sorted(float(x[3]) for x in q if x[0]==cl); print(cl,'25 Jul',len(v),sum(v),'median',v[len(v)//2],v[-1],'top10%',sum(v[-len(v)//10:])/sum(v),'distinct sp',len({x[1] for x in q if x[0]==cl}))
