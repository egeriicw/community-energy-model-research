"""Pull Pepco utility projects (DDOT/PTP) and Pepco outage zip customer counts from DC GIS. usage: dcgis_extract.py outdir"""
import json,subprocess,sys,csv,re,datetime
B='https://maps2.dcgis.dc.gov/dcgis/rest/services/'
def q(l,**k):
    a=['curl','-s','--max-time','120','-G',B+l+'/query','-d','f=json']
    for x,y in k.items():a+=['--data-urlencode',f'{x}={y}']
    return json.loads(subprocess.run(a,capture_output=True,text=True).stdout)
def ymd(v):
    return '' if not v else datetime.datetime.fromtimestamp(v/1000,datetime.timezone.utc).strftime('%Y-%m-%d')
o=sys.argv[1];rows=[]
keep=['ObjectID','UWNSProjectIDBI','ProjectName','BudgetYear','FacilityType','WorkType','ProjectPhase','ProjectIdentifier','EstimatedStartDate','EstimatedCompletionDate','ActualStartDate','ActualCompletionDate','Description','Comments','RouteName','FromStreet','ToStreet','IntersectionName','RouteID','FromMeasure','ToMeasure','Miles','Ward','ANC','SMD']
for n,g in((25,'point'),(26,'line'),(27,'polygon')):
    ids=q(f'DDOT/PTP/MapServer/{n}',where="UtilityCompany LIKE '%Potomac Electric%' OR UtilityCompany LIKE '%Pepco%' OR UtilityCompany LIKE '%PEPCO%'",returnIdsOnly='true').get('objectIds')or[]
    print(g,len(ids))
    for i in range(0,len(ids),200):
        d=q(f'DDOT/PTP/MapServer/{n}',objectIds=','.join(map(str,ids[i:i+200])),outFields='*',returnGeometry='true',outSR='4326',geometryPrecision='5')
        for f in d['features']:
            a=f['attributes'];G=f.get('geometry')or{}
            r={k:(ymd(a.get(k)) if k.endswith('Date') else a.get(k)) for k in keep}
            for k in('Description','Comments'):
                if r[k]:r[k]=re.sub(r'\S+@\S+','[email removed]',' '.join(str(r[k]).split()))
            pts=[p for s in (G.get('paths')or G.get('rings')or([[[G['x'],G['y']]]] if 'x' in G else [])) for p in s]
            r['mid_lon'],r['mid_lat']=(pts[len(pts)//2][:2] if pts else ('',''))
            r['geometry_type']=g;r['source_id']='E-GIS-1';rows.append(r)
w=csv.DictWriter(open(o+'/utilproj_all.csv','w'),fieldnames=list(rows[0]));w.writeheader();w.writerows(rows);print(len(rows))
