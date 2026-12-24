"""Pull every Pepco-owned DDOT construction permit row (public maps2 layer DDOT/TOPS/0)."""
import subprocess,json,concurrent.futures as cf
B='https://maps2.dcgis.dc.gov/dcgis/rest/services/DDOT/TOPS/MapServer/0/query'
OUT='/tmp/claude-0/s/105343616819/scratchpad/data-E/raw/tops/'
W="(UPPER(OwnerName) LIKE '%PEPCO%' OR UPPER(OwnerName) LIKE '%POTOMAC ELEC%')"
F='OBJECTID,TrackingNumber,PermitNumber,IssueDate,ApplicationDate,StatusDescription,WorkLocationFullAddress,WorkLocationAddressID,TypeDetailNames,Ward,ZipCode,ANC,SMD,NeighborhoodClusters,Longitude,Latitude,WorkDetail'
def q(**k):
    a=['curl','-s','-G','--max-time','110',B,'-d','f=json']
    for x,y in k.items(): a+=['--data-urlencode',f'{x}={y}']
    for _ in range(3):
        try: return json.loads(subprocess.run(a,capture_output=True,text=True).stdout)
        except Exception: pass
    return {'error':'x'}
ids=q(where=W,returnIdsOnly='true')['objectIds']; ids.sort(); print(len(ids))
ch=[ids[i:i+1000] for i in range(0,len(ids),1000)]
def g(i):
    c=ch[i]; d=q(where=f"{W} AND OBJECTID>={c[0]} AND OBJECTID<={c[-1]}",outFields=F,returnGeometry='false',resultRecordCount=1000)
    if 'features' not in d: return i,-1
    json.dump([f['attributes'] for f in d['features']],open(OUT+f'{i:03d}.json','w')); return i,len(d['features'])-len(c)
with cf.ThreadPoolExecutor(5) as e: r=list(e.map(g,range(len(ch))))
print([x for x in r if x[1]!=0])
