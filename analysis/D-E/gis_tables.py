import json,csv,subprocess,re,collections
D='/tmp/claude-0/s/105343616819/scratchpad/data-E/';O=D+'out/';B='https://maps2.dcgis.dc.gov/dcgis/rest/services/'
R='/home/user/community-energy-model-research/data/pepco-public/'
ws={r['feeder_id']:r for r in csv.DictReader(open(R+'C/map-derived/dc_feeder_ward_shares.csv'))}
def q(l,w,**k):
    a=['curl','-s','-G','--max-time','110',B+l+'/query','--data-urlencode','where='+w,'-d','f=json']
    for x,y in k.items(): a+=['--data-urlencode',f'{x}={y}']
    for _ in range(3):
        try: return json.loads(subprocess.run(a,capture_output=True,text=True).stdout)
        except Exception: pass
    return {}
# queue
d=json.load(open(D+'raw/i_be2411fe989849a0bdccec8bd386e193.json')); F=[]
def walk(o):
    if isinstance(o,dict):
        if 'featureSet' in o: F.extend(x['attributes'] for x in o['featureSet'].get('features',[]))
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(d); seen=set(); rows=[]
for a in F:
    if a.get('8__Feeder') is None: continue
    t=(str(a['8__Feeder']).zfill(5),a['6__Zip_Code'],a['2__Facility_Capacity_AC__kW_'],a['3__Primary_fuel_type'],a['Year'],a['Quarter'],a['9__Status'])
    t=(t[0].replace(' ','')[-5:],)+t[1:]; rows.append(list(t)+['yes' if t[0] in ws else 'no','E-QUEUE'])
csv.writer(open(O+'interconnection_queue_feeder_zip_2024q4.csv','w',newline='')).writerows([['feeder','zip','capacity_ac_kw','fuel','year','quarter','status','feeder_on_2026_map','source_id']]+rows); print('queue',len(rows),sum(r[7]=='yes' for r in rows))
# substations 1999
g=q('DCGIS_DATA/Planimetrics_1999/MapServer/25','1=1',outFields='*',outSR=4326,returnGeometry='true')
s=[]
for f in g.get('features',[]):
    p=[pt for ring in f['geometry']['rings'] for pt in ring]; x=sum(a[0] for a in p)/len(p); y=sum(a[1] for a in p)/len(p)
    wd=q('DCGIS_DATA/Administrative_Other_Boundaries_WebMercator/MapServer/53','1=1',geometry=f'{x},{y}',geometryType='esriGeometryPoint',inSR=4326,spatialRel='esriSpatialRelIntersects',outFields='*',returnGeometry='false').get('features',[])
    wn=[v for k,v in (wd[0]['attributes'].items() if wd else []) if k.upper()=='WARD']
    at=f['attributes']; s.append([at.get('OBJECTID'),at.get('ELP_NAME') or '',at.get('DESC_'),round(y,6),round(x,6),(wn or [''])[0],'E-SUB1999'])
csv.writer(open(O+'electric_substation_footprints_1999.csv','w',newline='')).writerows([['object_id','name_in_source','description','latitude','longitude','ward_2022','source_id']]+s); print('subs',len(s),s[:3])
# utility projects
import shutil; shutil.copy(D+'raw/utilproj_all.csv',O+'pepco_utility_projects_ddot.csv')
# outage: customers per zip now and by year
l='DCGIS_APPS/PepcoPowerOutages2020/MapServer/'
n=q(l+'1','1=1',outFields='STATE,ZIP,TOT_ZIP_CUSTS,KUBRA_TIMESTAMP',returnGeometry='false'); print('now',len(n.get('features',[])),str(n)[:200])
st=json.dumps([{"statisticType":"max","onStatisticField":"TOT_ZIP_CUSTS","outStatisticFieldName":"mx"},{"statisticType":"min","onStatisticField":"TOT_ZIP_CUSTS","outStatisticFieldName":"mn"},{"statisticType":"count","onStatisticField":"OBJECTID","outStatisticFieldName":"n"}])
out=[]
for y in range(2020,2027):
    for (a,b) in ((f'{y}-01-01',f'{y}-07-01'),(f'{y}-07-01',f'{y+1}-01-01')):
        h=q(l+'4',f"KUBRA_TIMESTAMP >= DATE '{a}' AND KUBRA_TIMESTAMP < DATE '{b}'",outStatistics=st,groupByFieldsForStatistics='STATE,ZIP')
        fs=h.get('features',[]); print(y,a,len(fs),str(h.get('error'))[:100])
        for f in fs:
            v={k.lower():x for k,x in f['attributes'].items()}; v['STATE']=v.get('state');v['ZIP']=v.get('zip')
            if not re.match(r'20[0-5]',str(v['ZIP'])): continue
            out.append([a,b,v.get('STATE'),v['ZIP'],v['mn'],v['mx'],v['n'],'E-OUTZIP'])
for f in n.get('features',[]):
    v=f['attributes']; out.append(['2026-12-24','2026-12-24',v['STATE'],v['ZIP'],v['TOT_ZIP_CUSTS'],v['TOT_ZIP_CUSTS'],1,'E-OUTZIP'])
csv.writer(open(O+'customers_by_zip_from_outage_map.csv','w',newline='')).writerows([['window_start','window_end','state','zip','customers_min','customers_max','snapshots','source_id']]+out); print(len(out))
