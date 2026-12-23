import sys,requests,io,pyarrow.parquet as pq,numpy as np,pandas as pd,time
from concurrent.futures import ThreadPoolExecutor
D=sys.argv[1]; B="https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2024/resstock_amy2018_release_2/timeseries_individual_buildings/by_state/upgrade=0/state=DC/"
s=requests.Session(); s.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=24,max_retries=4))
class F(io.RawIOBase):
    def __init__(f,u):
        f.u=u;f.p=0
        r=s.get(u,headers={'Range':'bytes=-262144'},timeout=60);r.raise_for_status()
        f.n=int(r.headers['Content-Range'].split('/')[1]);f.t=r.content;f.o=f.n-len(f.t)
    def seekable(f):return True
    def readable(f):return True
    def tell(f):return f.p
    def seek(f,o,w=0):
        f.p=o if w==0 else (f.p+o if w==1 else f.n+o);return f.p
    def read(f,n=-1):
        if n<0:n=f.n-f.p
        if n==0:return b''
        if f.p>=f.o:b=f.t[f.p-f.o:f.p-f.o+n]
        else:
            r=s.get(f.u,headers={'Range':f'bytes={f.p}-{f.p+n-1}'},timeout=60);r.raise_for_status();b=r.content
        f.p+=len(b);return b
def g(i):
    t=pq.read_table(F(B+f"{i}-0.parquet"),columns=['timestamp','out.electricity.total.energy_consumption'],pre_buffer=False).to_pandas()
    t=t.sort_values('timestamp'); v=t.iloc[:,1].to_numpy(float)
    assert len(v)==35040; return v.reshape(-1,4).sum(1)
ids=pd.read_parquet(D+'/meta.parquet').reset_index()['bldg_id'].tolist()
t0=time.time()
if len(sys.argv)>2: ids=ids[:8]
with ThreadPoolExecutor(20) as ex: a=np.array(list(ex.map(g,ids)))
print(a.shape,time.time()-t0); np.savez(D+'/ts.npz',a=a,ids=ids)
