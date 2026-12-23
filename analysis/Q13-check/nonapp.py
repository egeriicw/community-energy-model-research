import subprocess,re,tarfile,csv,io,urllib.parse,duckdb
csv.field_size_limit(10**9)
B="https://oedi-data-lake.s3.amazonaws.com";P="nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2025/resstock_amy2018_release_1/timeseries_individual_buildings/by_state/upgrade=%d/state=DC/"
def ls(u):
    tok=None;o=[]
    while 1:
        x=subprocess.run(["curl","-s",f"{B}/?list-type=2&prefix={urllib.parse.quote(P%u)}"+(f"&continuation-token={urllib.parse.quote(tok,safe='')}" if tok else "")],capture_output=True,text=True).stdout
        o+=re.findall(r"<Key>.*?/(\d+)-\d+\.parquet</Key>",x); m=re.search(r"<NextContinuationToken>(.*?)<",x)
        if not m: return o
        tok=m[1]
t=tarfile.open('md/DC_4.csv.gz'); r=csv.reader(io.TextIOWrapper(t.extractfile(t.next()))); next(r); app={x[0] for x in r}
f=ls(4); non=[x for x in f if x not in app]; print('ts files up4',len(f),'metadata',len(app),'no metadata row',len(non)); print('up5',len(ls(5)))
for b in non[:12]+[x for x in f if x in app][:1]:
    for u in(0,4): subprocess.run(["curl","-s","-o",f"run/{b}_{u}.pq",f"{B}/{urllib.parse.quote(P%u)}{b}-{u}.parquet"])
    print(b,b in app,[duckdb.sql(f"select sum(\"out.electricity.total.energy_consumption..kwh\"),sum(\"out.natural_gas.total.energy_consumption..kwh\") from read_parquet('run/{b}_{u}.pq')").fetchall() for u in(0,4)])
