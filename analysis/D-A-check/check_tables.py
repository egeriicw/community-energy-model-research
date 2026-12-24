"""usage: python3 -I check_tables.py RAW DATA  : re-trace every machine-read row to a source line; recompute headline figures."""
import csv,glob,re,sys,collections as C
R,A=sys.argv[1:3]
rd=lambda n:list(csv.DictReader(open(f'{A}/{n}.csv')))
F={'ACR2012':'42271','ACR2013':'45711','ACR2014':'49089','ACR2015':'54919','ACR2016':'59862','ACR2017':'64664','ACR2018':'78952','ACR2019':'85769','ACR2020':'104302','ACR2021':'126064','ACR2022':'167027','ACR2023':'187493','ACR2024':'202348','ACR2025':'220297','ACR2026':'239935'}
c={}
def pg(s,p,load=False):
    f='63901' if load and s=='ACR2017' else F[s]
    if f not in c: c[f]=open(glob.glob(f'{R}/{f}_*.txt')[0]).read().split('\f')
    return c[f][int(p)-1]
def fmt(x): return {f'{int(x):,}',str(int(x))}
def has(l,vals):
    t=C.Counter(re.findall(r'[\d,]*\.?\d+',l)); return all(any(t[a] for a in v) for v in vals)
# customers / peaks: each value must be on a line starting with the substation number
for n,cols in (('substation_customers',('residential','commercial','total')),('substation_peak_history',('peak_mva',)),('substation_peak_forecast',('forecast_mva',))):
    bad=[];k=0
    for r in rd(n):
        if 'reprinted' in r['source_id'] or 'transcribed' in r['note'] or '-' in r['pdf_page']: continue
        k+=1; b="B" if r['substation_no']=='B' else r['substation_no']
        L=[l for l in pg(r['source_id'],r['pdf_page'],True).split('\n') if (re.match(r'\s*'+re.escape(b)+r'(?!\d)',l) if b!='B' else re.match(r'\s*Sta',l))]
        v=[({f'{float(r[c_]):.1f}',f'{float(r[c_]):g}'} if 'mva' in c_ else fmt(r[c_])) for c_ in cols]
        if not any(has(l,v) for l in L): bad.append(r)
    print(n,'traced',k-len(bad),'of',k,[ (r['source_id'],r['substation_no'],r['year']) for r in bad[:6]])
    if n=='substation_customers': print('  res+com!=total',[(r['source_id'],r['substation_no'],r['year']) for r in rd(n) if int(r['residential'])+int(r['commercial'])!=int(r['total'])][:10])
bad=[];k=0
for r in rd('tree_outages_by_feeder'):
    k+=1; L=[l for l in pg(r['source_id'],r['pdf_page']).split('\n') if r['event_id'] in l]
    m=float(r['customer_minutes']); 
    ok=any(re.search(r'(?<!\d)0*'+r['feeder']+r'(?!\d)',l) and any(str(int(float(r['customers_affected'])))==x.replace(',','').split('.')[0] for x in re.findall(r'[\d,.]+',l)) and any(x.replace(',','').rstrip('.') and abs(float(x.replace(',','').rstrip('.'))-m)<.06 for x in re.findall(r'\d[\d,]*\.?\d*',l)) for l in L)
    if not ok: bad.append(r)
print('tree traced',k-len(bad),k,bad[:4])
x=rd('feeder_cross_border_customers'); bad=[];k=0
for r in x:
    if '-' in r['pdf_page'] or (r['source_id'],r['pdf_page'])==('ACR2025','152'): continue
    k+=1; L=[l for l in pg(r['source_id'],r['pdf_page']).split('\n') if re.match(r'\s*'+r['feeder']+r'\s',l)]
    if not any(has(l,[fmt(r['md_customers']),fmt(r['dc_customers']),{r['pct_underground']},{r['pct_overhead']}]) for l in L): bad.append(r)
print('cross-border traced',k-len(bad),k,bad[:4])
# headline sums
def tot(n,s,y,col): return round(sum(float(r[col]) for r in rd(n) if r['source_id']==s and r['year']==str(y)),1)
act={}
for s in ('ACR2018','ACR2021','ACR2026'):
    for r in rd('substation_peak_history'):
        if r['source_id']==s: act.setdefault((s,r['year']),0); act[s,r['year']]+=float(r['peak_mva'])
print({k:round(v,1) for k,v in act.items()})
A25={y:v for (s,y),v in sorted(act.items())}
print('actual by latest report',{k:round(v,1) for k,v in A25.items()})
fc=C.defaultdict(float)
for r in rd('substation_peak_forecast'): fc[r['source_id'],r['year']]+=float(r['forecast_mva'])
for (s,y),v in sorted(fc.items()):
    if y in A25: print(s,y,round(v,1),round(A25[y],1),f'{100*(v/A25[y]-1):+.0f}%')
for y in (2020,2025): print('customers',y,tot('substation_customers','ACR2026',y,'total'),tot('substation_customers','ACR2024',y,'total'))
