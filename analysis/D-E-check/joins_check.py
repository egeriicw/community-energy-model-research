import pandas as pd,re,subprocess,json,random
R='/home/user/community-energy-model-research/data/pepco-public/'
rd=lambda f:pd.read_csv(R+f,dtype=str,keep_default_na=False)
W=set(rd('C/map-derived/dc_feeder_ward_shares.csv').feeder_id); print('map feeders',len(W))
n=rd('E/feeder_neighborhoods.csv'); print('nbhd',n.feeder.nunique(),len(set(n.feeder)&W)); q=rd('E/interconnection_queue_feeder_zip_2024q4.csv'); print('queue',len(q),q.feeder.isin(W).sum())
t=rd('E/feeder_locations_from_ddot_permits.csv'); print('permit',t.feeder.nunique(),len(set(t.feeder)&W),'union placed',len((set(t.feeder)|set(n.feeder))&W))
f=rd('E/ferc_form1_substations_2019_2020.csv'); a=set(rd('A/substation_customers.csv').substation_no); dc=set(re.sub(r'\D','',x) for x in f[f.place.str.contains('Washington')].substation_no); print('subs',len(a),len(a&dc),sorted(a-dc)); 
for s in ('13','38','2','10','129'): print(s,f[(f.substation_no.str.strip()==s)&(f.report_year=='2020')][['place','function','primary_kv','secondary_kv','capacity_mva','transformers_in_service']].values.tolist())
import glob
for g in glob.glob(R+'C/map-derived/*sub*'): print(g); x=rd(g[len(R):]); print(x.head(3).to_string())
x=rd('A/substation_summer_ratings_in_project_pages.csv'); print(x.head(8).to_string())
B='https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_APPS/PepcoPowerOutages2020/MapServer/4/query'
z=rd('E/customers_by_zip_from_outage_map.csv'); z=z[z.window_start!='2026-12-24']; bad=0
st=json.dumps([{"statisticType":s,"onStatisticField":"TOT_ZIP_CUSTS","outStatisticFieldName":k} for s,k in(('max','mx'),('min','mn'))]+[{"statisticType":"count","onStatisticField":"OBJECTID","outStatisticFieldName":"n"}])
for _,r in z.sample(8,random_state=4).iterrows():
    o=subprocess.run(['curl','-s','--max-time','60','-G',B,'-d','f=json','--data-urlencode',f"where=ZIP='{r.zip}' AND KUBRA_TIMESTAMP >= DATE '{r.window_start}' AND KUBRA_TIMESTAMP < DATE '{r.window_end}'",'--data-urlencode','outStatistics='+st],capture_output=True,text=True).stdout
    try: v={k.lower():x for k,x in json.loads(o)['features'][0]['attributes'].items()}
    except Exception: v=o[:100]
    print(r.zip[:12],r.window_start,r.customers_min,r.customers_max,r.snapshots,v)
