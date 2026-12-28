"""Checker's own download. Usage: python3 -I 1_download.py OUTDIR
Benchmarking is requested with REPORTINGYEAR<=2024 only: no 2025 record is touched."""
import json,subprocess,sys,urllib.parse,concurrent.futures as cf
OUT=sys.argv[1];B="https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/"
def q(p,**k):
    k.update(f='json',returnGeometry='false')
    for i in range(5):
        r=subprocess.run(['curl','-sL','--max-time','120',B+p+'/query?'+urllib.parse.urlencode(k)],capture_output=True,text=True).stdout
        try:
            d=json.loads(r)
            if 'features' in d or 'count' in d:return d
        except Exception:pass
    raise SystemExit('failed '+p+r[:200])
def get(p,o,w,f):
    n=q(p,where=w,returnCountOnly='true')['count'];rows=[]
    while len(rows)<n:
        x=q(p,where=w,outFields=f,orderByFields='OBJECTID',resultOffset=len(rows),resultRecordCount=1000)['features']
        if not x:break
        rows+=[a['attributes'] for a in x]
    json.dump(rows,open(f'{OUT}/{o}','w'));print(o,n,len(rows),flush=True)
P='Property_and_Land_WebMercator/MapServer/'
J=[('Environment_Energy_WebMercator/MapServer/45','bench.json','REPORTINGYEAR>=2018 AND REPORTINGYEAR<=2024','*'),
(P+'23','cama.json','1=1','SSL,BLDG_NUM,NUM_UNITS,AYB,LIVING_GBA,USECODE,OBJECTID'),
(P+'24','condo.json','1=1','SSL,CMPLX_NUM,AYB,LIVING_GBA,USECODE,OBJECTID'),
(P+'53','tax.json',"NEWIMPR>0 OR USECODE<'999'",'SSL,USECODE,OWNERNAME,NEWIMPR,OBJECTID'),
('Facility_and_Structure_WebMercator/MapServer/12','gsa.json','1=1','*')]
def go(j):
    try:get(*j)
    except BaseException as e:print('ERR',j[1],e,flush=True)
with cf.ThreadPoolExecutor(5) as ex:list(ex.map(go,J))
