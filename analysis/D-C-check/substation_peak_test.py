"""Independent re-derivation of implied substation peak (rating - capacity) and test against lane A forecast/history CSVs.
Usage: substation_peak_test.py load_0.csv A_DIR"""
import csv,sys,re,statistics as S,collections as C
R=[r for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')) if r['State']=='DC']
print('DC rows',len(R),'unique',len({r['FEEDERID'] for r in R}),C.Counter(r['Transformer'] for r in R),C.Counter(r['Voltage_kV'] for r in R),C.Counter(r['Region'] for r in R),{r['UpdateDate'][:10] for r in R})
sub={}
for r in R:
    s=r['Substation'];sub.setdefault(s,(float(r['Substation_NormRating_MVA']),float(r['Substation_Capacity_MW'])))
def num(s):
    m=re.search(r'Sub\.? ?(\d+)',s);return m and m[1]
imp=C.defaultdict(dict)
for s,(a,b) in sub.items(): imp[num(s)][s]=a-b
A=sys.argv[2]
fc=C.defaultdict(dict)
for r in csv.DictReader(open(A+'/substation_peak_forecast.csv')): fc[(r['source_id'],r['year'])][(r['substation_no'],r['note'])]=float(r['forecast_mva'] or 0)
hi=C.defaultdict(dict)
for r in csv.DictReader(open(A+'/substation_peak_history.csv')): hi[(r['source_id'],r['year'])][(r['substation_no'],r['note'])]=float(r['peak_mva'] or 0)
def test(name,tab):
    for k in sorted(tab):
        if k[0] not in('ACR2023','ACR2024','ACR2025','ACR2026'): continue
        e=[]
        for (n,note),v in tab[k].items():
            for s,p in imp.get(n,{}).items():
                if v<=0: continue
                if n=='12' and (('4kV' in s)!=(('4' in note) and '13' not in note)): continue
                e.append((p-v,s,v,p))
        if not e: continue
        d=[abs(x[0]) for x in e]
        print(name,k,'n',len(e),'within .06:',sum(x<=.0601 for x in d),'within 1:',sum(x<=1 for x in d),'median|d|',round(S.median(d),2),'MAPE%',round(100*S.mean(abs(x[0])/x[2] for x in e),1),'bias%',round(100*(sum(x[3] for x in e)/sum(x[2] for x in e)-1),1),'worst',sorted([(round(x[0],1),x[1],x[2]) for x in e],key=lambda x:-abs(x[0]))[:3])
test('FC',fc);test('HIST',hi)
