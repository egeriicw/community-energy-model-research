"""Join every feeder-level public table on the feeder number."""
import csv,json,collections
O="/home/user/community-energy-model-research/data/pepco-public/D/"
rd=lambda n:list(csv.DictReader(open(O+n)))
cust={x['feeder']:x for x in rd("feeder_customers_inferred.csv")}; ward={x['feeder']:x for x in rd("feeder_ward_crosswalk_from_outages.csv")}
sn=json.load(open("/tmp/claude-0/s/105343616819/scratchpad/data-D/raw/subnum.json"))
nm=collections.defaultdict(collections.Counter);dl={}
for x in rd("dlc_devices_by_feeder_quarterly.csv"):
    if x['feeder']=='UNKNOWN': continue
    nm[x['feeder']][x['substation']]+=1
    if x['quarter']=='2026Q3': dl[x['feeder']]=(sum(int(x[k]) for k in('devices_50pct','devices_75pct','devices_100pct')),x['est_shed_kw'])
idx=collections.defaultdict(dict)
for x in rd("feeder_reliability_indices_2019_2026.csv"): idx[x['feeder']][x['twelve_months_ending'][:4]]=x
n2n=collections.defaultdict(collections.Counter)
for f,c in sn.items():
    if f in nm: n2n[max(c,key=c.get)][nm[f].most_common(1)[0][0]]+=1
last=collections.Counter()
for x in rd("outage_events_by_feeder_2019_2026.csv"): last[x['feeder'].zfill(5)]=max(last[x['feeder'].zfill(5)] or 0,int(x['date'][-4:]))
A=O.replace('/D/','/A/')
ra=lambda n:list(csv.DictReader(open(A+n)))
ax={x['feeder'].zfill(5):x for x in ra('feeder_substation_crosswalk.csv')}
aw=collections.defaultdict(dict)
for x in ra('feeder_ward_from_vegetation_schedules.csv'): aw[x['feeder'].zfill(5)][x['ward']]=max(x['year'],aw[x['feeder'].zfill(5)].get(x['ward'],''))
for x in ra('feeder_ward_customers_table_2_4_H.csv'): aw[x['feeder'].zfill(5)].setdefault(x['ward'],x['year'])
al=collections.defaultdict(dict)
for x in ra('feeder_long.csv'):
    if x['measure'] in('customers_served','dc_customers','md_customers'): 
        k=al[x['feeder'].zfill(5)]
        if x['measure'] not in k or x['year']>k[x['measure']][0]: k[x['measure']]=(x['year'],x['value'])
rows=[]
for f in sorted(set(cust)|set(ward)|set(nm)|set(sn)|set(ax)|set(aw)):
    if not f[0].isdigit(): continue
    c=cust.get(f,{});w=ward.get(f,{}); s=sn.get(f); num=max(s,key=s.get) if s else ''
    name=nm[f].most_common(1)[0][0] if f in nm else ''; how='DLC table (PTM report Att. C)' if name else ''
    if not name and num and n2n[num]: name=n2n[num].most_common(1)[0][0]; how='via substation number in outage reports'
    a=ax.get(f,{}); num=num or a.get('substation_no',''); aconf='' if not(sn.get(f) and a) else 'agree' if str(max(sn[f],key=sn[f].get))==a['substation_no'] else 'differ'
    if not name and num and n2n[str(num)]: name=n2n[str(num)].most_common(1)[0][0]; how='via substation number'
    wd=w.get('main_ward','') or (max(aw[f],key=aw[f].get) if aw.get(f) else ''); wsrc='outage reports' if w else 'annual report (lane A)' if aw.get(f) else ''
    L=al.get(f,{})
    ys=[y for y in idx[f]]
    rows.append([f,f.lstrip('0'),name,num,how,aconf,wd,wsrc,w.get('share_main_ward',''),w.get('n_outages',''),c.get('customers_latest',''),c.get('customers_median',''),c.get('confidence',''),c.get('latest_year',''),*(dl.get(f,('',''))),max(ys) if ys else '',idx[f].get('2026',{}).get('saifi',''),idx[f].get('2026',{}).get('saidi_min',''),last[f] or '',*L.get('dc_customers',('','')),*L.get('md_customers',('',''))[1:]])
w=csv.writer(open(O+"feeder_master.csv","w")); w.writerow("feeder,feeder_no_zeros,substation_name,substation_number,substation_source,number_check_vs_lane_a,main_ward,ward_source,main_ward_share,n_located_outages,customers_latest,customers_median,customers_confidence,customers_year,dlc_devices_2026Q3,dlc_shed_kw_2026Q3,last_year_in_index,saifi_2026,saidi_2026,last_year_with_outage,annual_report_dc_customers_year,annual_report_dc_customers,annual_report_md_customers".split(',')); w.writerows(rows)
H="feeder,feeder_no_zeros,substation_name,substation_number,substation_source,number_check_vs_lane_a,main_ward,ward_source".split(',')
act=[r for r in rows if r[16] in('2025','2026')]
print(len(rows),'feeders; active 25/26',len(act),'substation',sum(bool(r[2] or r[3]) for r in act),'ward',sum(bool(r[6]) for r in act),'customers',sum(bool(r[10]) for r in act),'all three',sum(bool((r[2] or r[3]) and r[6] and r[10]) for r in act),'substation-number check',collections.Counter(r[5] for r in rows))
import statistics as st
e=[(r[0],int(r[10]),r[13],int(r[21] or 0),int(r[22] or 0)) for r in rows if r[10] and r[21]]
print('cross-border n',len(e)); 
print('vs DC only',st.median(abs(c/d-1) for _,c,_,d,m in e if d),'vs DC+MD',st.median(abs(c/(d+m)-1) for _,c,_,d,m in e if d+m)); print(e[:40])
