import json,subprocess
B="https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/Environment_Energy_WebMercator/MapServer/45"
rows=[];off=0
while True:
    u=f"{B}/query?where=1%3D1&outFields=*&returnGeometry=false&orderByFields=OBJECTID&resultOffset={off}&resultRecordCount=1000&f=json"
    d=json.loads(subprocess.run(["curl","-sL","--retry","3","--max-time","120",u],capture_output=True,text=True).stdout)
    f=[x["attributes"] for x in d.get("features",[])]
    if not f:print(str(d)[:200]);break
    rows+=f;off+=len(f)
    if len(f)<1000 and not d.get("exceededTransferLimit"):break
json.dump(rows,open("bench.json","w"));print(len(rows))
