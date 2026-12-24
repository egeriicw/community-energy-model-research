"""Pepco (FC1050, 217402 p.27): hosting capacity = normal thermal rating + net minimum daytime load. Test the arithmetic. Usage: dc_feeders_2026.csv hc.csv"""
import csv,sys,statistics as S,collections as C
H={r['FeederID']:r for r in csv.DictReader(open(sys.argv[2],encoding='utf-8-sig')) if r['State']=='DC'}
o=[]
for r in csv.DictReader(open(sys.argv[1])):
    h=H.get(r['feeder_id'])
    if not h: continue
    rt=float(r['feeder_normal_rating_mva'])*1000;pv=float(h['Allowable_PV_kW']);g=float(h['Total_Active_Gen_kW'] or 0)+float(h['Total_Pending_Gen_kW'] or 0);pk=float(r['implied_feeder_peak_mw'])*1000
    o.append((r['feeder_id'],rt,pv,g,pk,pv-rt,pv-rt+g))
for n,i in(('HC-rating',5),('HC-rating+gen',6)):
    v=[x[i] for x in o];q=[x[i]/x[4] for x in o if x[4]>200]
    print(n,'n',len(v),'negative',sum(a<-1 for a in v),'median kW',round(S.median(v)),'share of implied peak: median',round(S.median(q),2),'quartiles',[round(a,2) for a in S.quantiles(q,n=4)],'>1:',sum(a>1 for a in q))
print(o[:12])
