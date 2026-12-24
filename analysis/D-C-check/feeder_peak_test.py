"""Feeder-level tests of rating minus capacity. Usage: feeder_peak_test.py load_0.csv A_DIR heat.csv"""
import csv,sys,statistics as S,collections as C
R=[r for r in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')) if r['State']=='DC']
F=lambda r,k:float(r[k]) if r[k] not in('',None) else None
P={r['FEEDERID']:F(r,'Feeder_NormRating_MVA')-F(r,'Feeder_Capacity_MW') for r in R}
print('sum implied feeder',round(sum(P.values()),1),'zero implied',sum(abs(v)<.005 for v in P.values()),'negative',sum(v<-.005 for v in P.values()),'capacity<=0',sum(F(r,'Feeder_Capacity_MW')<=0 for r in R),'capacity max',max(F(r,'Feeder_Capacity_MW') for r in R))
L=[100*P[r['FEEDERID']]/F(r,'Feeder_NormRating_MVA') for r in R]
print('loading median',round(S.median(L),1),'>75',sum(x>75 for x in L),'>90',sum(x>90 for x in L),'>100',sum(x>100 for x in L),'zero list',[(r['FEEDERID'],r['Substation']) for r in R if abs(P[r['FEEDERID']])<.005][:40])
ok=sum(abs(F(r,'Capacity_MW')-min(x for x in (F(r,'Feeder_Capacity_MW'),F(r,'Transformer_or_Network_Capacity_MW'),F(r,'Substation_Capacity_MW')) if x is not None))<.011 for r in R);print('limiting=min',ok)
g=C.defaultdict(list);[g[r['Substation']].append(r) for r in R]
rat=[]
for s,v in sorted(g.items()):
    sp=F(v[0],'Substation_NormRating_MVA')-F(v[0],'Substation_Capacity_MW');fs=sum(P[r['FEEDERID']] for r in v);rat.append((fs/sp,s,round(sp,1),round(fs,1),len(v)))
for x in sorted(rat): print(round(x[0],2),*x[1:])
m=[x[0] for x in rat if 'Network' not in x[1] and '4kV' not in x[1] and x[2]>12];print('13kV sum/sub: n',len(m),'median',round(S.median(m),3),'min',round(min(m),2),'max',round(max(m),2),'within10%',sum(abs(x-1)<=.1 for x in m))
print('substation totals rating',round(sum(F(v[0],'Substation_NormRating_MVA') for v in g.values()),1),'cap',round(sum(F(v[0],'Substation_Capacity_MW') for v in g.values()),1))
ng=C.defaultdict(set)
for r in R:
    if r['Transformer']=='Network': ng[(r['Substation'],r['Transformer_or_Network_Capacity_MW'])].add(r['FEEDERID'])
print('network groups',len(ng),'sizes',C.Counter(len(v) for v in ng.values()))
H={r['FEEDERID']:r for r in csv.DictReader(open(sys.argv[3],encoding='utf-8-sig')) if r['COMPANY']=='PEPCO'}
m=[k for k in P if k in H];print('heat match',len(m),'gen MW',round(sum(float(H[k]['Total_Active_Gen_kW'] or 0) for k in m)/1000,1),'gen>peak',[(k,round(P[k],2),H[k]['Total_Active_Gen_kW']) for k in m if float(H[k]['Total_Active_Gen_kW'] or 0)/1000>P[k]])
