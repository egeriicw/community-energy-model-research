"""Build tidy DC feeder/substation tables from Pepco's public map layers (CSV via the Hub download API).
Usage: python3 -I build_feeder_tables.py HUBDIR OUTDIR"""
import csv,sys,collections as C
H,O=sys.argv[1],sys.argv[2]
def rd(n): return list(csv.DictReader(open(f'{H}/{n}.csv',encoding='utf-8-sig')))
def f(x):
    try: return float(x)
    except: return None
def wr(n,rows,cols):
    with open(f'{O}/{n}','w',newline='') as g:
        w=csv.DictWriter(g,cols,extrasaction='ignore');w.writeheader();w.writerows(rows)
    print(n,len(rows))
load=[r for r in rd('load_1') if r['State']=='DC']
heat={r['FEEDERID']:r for r in rd('heat_2025') if r['COMPANY']=='PEPCO'}
hc={r['FeederID']:r for r in rd('hc_oct26_0') if r['State']=='DC'}
xb={r['FEEDERID'] for r in rd('xborder_0')}
rows=[]
for r in load:
    k=r['FEEDERID'];h=heat.get(k);c=hc.get(k);rt,cp=f(r['Feeder_NormRating_MVA']),f(r['Feeder_Capacity_MW'])
    rows.append(dict(feeder_id=k,substation=r['Substation'],voltage_kv=r['Voltage_kV'],supply_type='network' if r['Transformer']=='Network' else 'radial',
     feeder_normal_rating_mva=rt,feeder_available_capacity_mw=cp,implied_feeder_peak_mw=round(rt-cp,3),implied_loading_pct=round(100*(rt-cp)/rt,1) if rt else '',
     network_group_available_capacity_mw=r['Transformer_or_Network_Capacity_MW'],substation_normal_rating_mva=r['Substation_NormRating_MVA'],substation_available_capacity_mw=r['Substation_Capacity_MW'],
     published_limiting_capacity_mw=r['Capacity_MW'],load_layer_date=r['UpdateDate'][:10],
     active_gen_kw_heatmap=h and h['Total_Active_Gen_kW'],pending_gen_kw_heatmap=h and h['Total_Pending_Gen_kW'],in_review_gen_kw_heatmap=h and h['Total_InReview_Gen_kW'],
     solar_hosting_capacity_kw=c and c['Allowable_PV_kW'],active_gen_kw_hosting=c and c['Total_Active_Gen_kW'],hosting_layer_date=c and c['UpdateDate'][:10],
     crosses_md_border='yes' if k in xb else 'no',source_id='C1;C2;C3;C6'))
wr('dc_feeders_2026.csv',rows,list(rows[0]))
s=C.defaultdict(list)
for r in rows:s[r['substation']].append(r)
out=[]
for k,v in sorted(s.items()):
    a,b=float(v[0]['substation_normal_rating_mva']),float(v[0]['substation_available_capacity_mw'])
    assert len({(x['substation_normal_rating_mva'],x['substation_available_capacity_mw']) for x in v})==1,k
    out.append(dict(substation=k,voltage_kv=v[0]['voltage_kv'],feeders=len(v),radial_feeders=sum(x['supply_type']=='radial' for x in v),network_feeders=sum(x['supply_type']=='network' for x in v),
     substation_normal_rating_mva=a,substation_available_capacity_mw=b,implied_substation_peak_mw=round(a-b,2),implied_loading_pct=round(100*(a-b)/a,1),
     sum_feeder_implied_peak_mw=round(sum(x['implied_feeder_peak_mw'] for x in v),1),active_gen_kw=round(sum(f(x['active_gen_kw_heatmap']) or 0 for x in v),1),source_id='C1;C3'))
wr('dc_substations_2026.csv',out,list(out[0]))
hist=[]
for n,yr in(('hc_2021_2','layer last updated to October 2022'),('hc_2024_2','layer last updated to February 2024')):
    for r in rd(n):
        if r['FeederID'] in {x['feeder_id'] for x in rows}:
            hist.append(dict(feeder_id=r['FeederID'],layer=yr,last_updated=r['Last_Updated'][:10],voltage_kv=r['Voltage'],solar_hosting_capacity_kw=r['Allowable_PV_kW'],active_gen_kw=r['Total_Active_Gen_kW'],pending_gen_kw=r['Total_Pending_Gen_kW'],in_review_gen_kw=r.get('Total_InReview_Gen_kW',''),source_id='C5'))
for n,yr in(('hc_public_0','June 2026 layer'),('hc_oct26_0','September 2026 layer')):
    for r in rd(n):
        if r['State']=='DC': hist.append(dict(feeder_id=r['FeederID'],layer=yr,last_updated=r['Last_Updated'][:10],voltage_kv=r['Voltage'],solar_hosting_capacity_kw=r['Allowable_PV_kW'],active_gen_kw=r['Total_Active_Gen_kW'],pending_gen_kw=r['Total_Pending_Gen_kW'],in_review_gen_kw=r['Feeder_InReview_Gen_kW'],source_id='C2'))
wr('dc_feeder_hosting_history.csv',hist,list(hist[0]))
print(C.Counter(h['layer'] for h in hist))
