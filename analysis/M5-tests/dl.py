import json,subprocess,sys
B="https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/"
def get(path,out,where="1%3D1",fields="*",order="OBJECTID"):
    rows=[];off=0
    while True:
        u=f"{B}{path}/query?where={where}&outFields={fields}&returnGeometry=false&orderByFields={order}&resultOffset={off}&resultRecordCount=1000&f=json"
        d=json.loads(subprocess.run(["curl","-sL","--retry","3","--max-time","120",u],capture_output=True,text=True).stdout)
        if "features" not in d: print(d);break
        f=[x["attributes"] for x in d["features"]]
        rows+=f;off+=len(f)
        if len(f)<1000 and not d.get("exceededTransferLimit"):break
        if not f:break
    json.dump(rows,open(out,"w"));print(out,len(rows),list(rows[0])[:60] if rows else "")
import threading
T=[("Environment_Energy_WebMercator/MapServer/45","bench.json"),("Property_and_Land_WebMercator/MapServer/23","camacom.json")]
[threading.Thread(target=get,args=(p,"data/"+o)).start() for p,o in T]
