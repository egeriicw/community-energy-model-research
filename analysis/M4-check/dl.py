import pandas as pd, io, requests, pyarrow.parquet as pq, concurrent.futures as cf, sys
D='/tmp/claude-0/s/105343616819/scratchpad/check-M4/data/'
m=pd.read_parquet(D+'amy2018.meta.parquet').reset_index()
ids=m['bldg_id'].tolist(); print(len(ids))
B='https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2024/resstock_amy2018_release_2/timeseries_individual_buildings/by_state/upgrade%3D0/state%3DDC/'
import threading; L=threading.local()
def S():
    if not hasattr(L,'s'): L.s=requests.Session()
    return L.s
class H(io.RawIOBase):
    def __init__(s,u):
        s.u=u;s.p=0
        r=S().get(u,headers={'Range':'bytes=-262144'},timeout=60);r.raise_for_status()
        s.n=int(r.headers['Content-Range'].split('/')[1]);s.t=r.content;s.o=s.n-len(s.t)
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0):
        s.p=o if w==0 else (s.p+o if w==1 else s.n+o);return s.p
    def read(s,k=-1):
        if k<0:k=s.n-s.p
        if k==0:return b''
        if s.p>=s.o: b=s.t[s.p-s.o:s.p-s.o+k]
        else:
            r=S().get(s.u,headers={'Range':f'bytes={s.p}-{s.p+k-1}'},timeout=60);r.raise_for_status();b=r.content
        s.p+=len(b);return b
C='out.electricity.total.energy_consumption'
def f(i):
    for a in range(4):
        try:
            t=pq.read_table(H(B+f'{i}-0.parquet'),columns=['timestamp',C],use_threads=False,pre_buffer=False).to_pandas()
            return i,t['timestamp'],t[C].astype('float32').values
        except Exception as e: err=e
    print(i,err); return i,None,None
o={};ts=None
with cf.ThreadPoolExecutor(24) as ex:
    for i,t,v in ex.map(f,ids):
        if v is not None:o[i]=v;ts=t
df=pd.DataFrame(o);df.index=pd.to_datetime(ts);df.to_parquet(D+'ind15.parquet');print(df.shape)
