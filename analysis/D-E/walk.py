"""List every layer of every MapServer on maps2.dcgis.dc.gov; print those with grid words in name or fields."""
import json,re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor as T
B='https://maps2.dcgis.dc.gov/dcgis/rest/services'
def g(u):
    try:return json.loads(subprocess.run(['curl','-s','--max-time','60',u],capture_output=True,text=True).stdout)
    except Exception as e:return {'error':str(e)}
root=g(B+'?f=json');S=[s['name'] for s in root['services'] if s['type']=='MapServer']
for f in root['folders']:S+=[s['name'] for s in g(f'{B}/{f}?f=json').get('services',[]) if s['type']=='MapServer']
S=[s for s in dict.fromkeys(S) if not re.search('Violations|Ortho|HISTORICAL|Surface_Model|Hydro_',s)]
with T(8) as p:R=list(p.map(lambda s:(s,g(f'{B}/{s}/MapServer/layers?f=json')),S))
out=[]
for s,d in R:
    if 'layers' not in d: print('ERR',s,str(d)[:90]);continue
    for l in d['layers']+d.get('tables',[]):
        out.append([s,l['id'],l['name'],l.get('type'),[x['name'] for x in l.get('fields')or[]],l.get('description','')])
json.dump(out,open(sys.argv[1],'w'))
print(len(S),'services',len(out),'layers')
