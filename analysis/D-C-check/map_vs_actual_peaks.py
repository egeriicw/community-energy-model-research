"""Map-implied substation peak against measured summer peaks 2019-2025 (13 kV rows). Usage: load_0.csv A_DIR"""
import csv,sys,re,statistics as S,collections as C
R=[r for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')) if r['State']=='DC']
imp={}
for r in R:
    if float(r['Voltage_kV'])<5: continue
    n=re.search(r'Sub\.? ?(\d+)',r['Substation'])[1];imp[n]=(float(r['Substation_NormRating_MVA'])-float(r['Substation_Capacity_MW']),float(r['Substation_NormRating_MVA']))
print('13 kV substations',len(imp),'median loading',round(100*S.median(a/b for a,b in imp.values()),1),'>75%',sum(a/b>.75 for a,b in imp.values()))
H=C.defaultdict(dict)
for r in csv.DictReader(open(sys.argv[2]+'/substation_peak_history.csv')):
    if '4.33' in r['note'] or not r['peak_mva']: continue
    if r['source_id']==('ACR2026' if r['year']>='2020' else 'ACR2025'): H[r['year']][r['substation_no']]=float(r['peak_mva'])
for y in sorted(H):
    e=[(imp[n][0]/v-1,n,round(imp[n][0],1),v) for n,v in H[y].items() if n in imp and v>5]
    if len(e)<10: continue
    a=sorted(abs(x[0]) for x in e)
    print(y,'n',len(e),'median abs %',round(100*S.median(a)),'80th pct',round(100*a[int(.8*len(a))]),'within 10%',sum(x<=.1 for x in a),'within 25%',sum(x<=.25 for x in a),'median signed %',round(100*S.median(x[0] for x in e)),'sum ratio',round(sum(x[2] for x in e)/sum(x[3] for x in e),3))
    if y in('2024','2025'): print(sorted([(n,p,v,round(100*d)) for d,n,p,v in e],key=lambda x:-abs(x[3])))
