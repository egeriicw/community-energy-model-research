import csv,collections
D='/home/user/community-energy-model-research/data/pepco-public/'
A=collections.defaultdict(list)
for r in csv.DictReader(open(D+'A/substation_peak_history.csv')): A[r['substation_no'],r['year'],r['ward_of_substation']].append((r['peak_mva'],r['note'],r['source_id']))
ids=lambda k:{x[0] for x in A}
n=ok=0;bad=[];un=set()
an={x[0] for x in A};print(sorted(an))
for r in csv.DictReader(open(D+'B/substation_peak_load_by_ward_2017_2032.csv')):
    if r['actual_or_forecast']!='actual': continue
    if r['substation_number'] not in an: un.add(r['substation_number']);continue
    c=[x for k,v in A.items() if k[0]==r['substation_number'] and k[1]==r['year'] for x in v]
    if not c: continue
    n+=1
    if any(abs(float(x[0] or -1)-float(r['peak_mva']))<.06 for x in c): ok+=1
    else: bad.append((r['substation_number'],r['primary_voltage'],r['year'],r['peak_mva'],[x[:2] for x in c][:3]))
print('unmatched ids',un,'compared',n,'equal',ok,bad[:30])
