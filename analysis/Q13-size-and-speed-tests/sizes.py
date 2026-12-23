import subprocess,re,sys,urllib.parse
B="https://oedi-data-lake.s3.amazonaws.com";P="nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/"
def ls(p):
    tok=None;out=[]
    while True:
        u=f"{B}/?list-type=2&prefix={urllib.parse.quote(P+p)}"+(f"&continuation-token={urllib.parse.quote(tok,safe='')}" if tok else "")
        x=subprocess.run(["curl","-s","--max-time","60",u],capture_output=True,text=True).stdout
        out+=[(k,int(s)) for k,s in re.findall(r"<Key>(.*?)</Key>.*?<Size>(\d+)</Size>",x)]
        m=re.search(r"<NextContinuationToken>(.*?)<",x)
        if not m: return out
        tok=m[1]
for n,p in [("res","2025/resstock_amy2018_release_1/timeseries_individual_buildings/by_state/upgrade=0/state=DC/"),
 ("com","2026/comstock_amy2018_release_1/timeseries_individual_buildings/by_state/upgrade=0/state=DC/"),
 ("resagg","2025/resstock_amy2018_release_1/timeseries_aggregates/by_state/upgrade=0/state=DC/"),
 ("comagg","2026/comstock_amy2018_release_1/timeseries_aggregates/by_state/upgrade=0/state=DC/"),
 ("resmd","2025/resstock_amy2018_release_1/timeseries_individual_buildings/by_state/upgrade=0/state=MD/")]:
    f=ls(p); s=sum(b for _,b in f); print(n,len(f),"files",round(s/1e9,2),"GB",round(s/max(len(f),1)/1e6,2),"MB avg")
    if n in("res","com"): open(n+".lst","w").write("\n".join(k for k,_ in f))
