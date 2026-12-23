# Downloads DC (ResStock 2025.1) metadata and hourly end-use sums. Usage: dl.py OUTDIR
import sys,requests,io,pyarrow.parquet as pq,numpy as np,pandas as pd,time
from concurrent.futures import ThreadPoolExecutor
D=sys.argv[1]; R="https://oedi-data-lake.s3.amazonaws.com/nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2025/resstock_amy2018_release_1/"
s=requests.Session(); s.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=24,max_retries=4))
def ls(p):
    r=s.get("https://oedi-data-lake.s3.amazonaws.com/?list-type=2&prefix=nrel-pds-building-stock/end-use-load-profiles-for-us-building-stock/2025/resstock_amy2018_release_1/"+p,timeout=60).text
    import re; return re.findall('<Key>([^<]+)</Key>',r)
k=ls('metadata_and_annual_results/by_state/full/parquet/state=DC/'); print(k[:5])
if not k: print(ls('metadata_and_annual_results/by_state/')[:10])
u=[x for x in k if 'baseline' in x or 'upgrade0' in x or 'upgrade=0' in x][0]
b=s.get('https://oedi-data-lake.s3.amazonaws.com/'+u,timeout=300).content; open(D+'/meta.parquet','wb').write(b)
m=pd.read_parquet(D+'/meta.parquet').reset_index(); print(m.shape)
B=R+"timeseries_individual_buildings/by_state/upgrade=0/state=DC/"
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
E_=['total','heating','heating_fans_pumps','heating_hp_bkup','heating_hp_fans_pumps','heating_hp_bkup_fa','cooling','cooling_fans_pumps']
def cols(i):
    n=pq.ParquetFile(F(B+f"{i}-0.parquet"),pre_buffer=False).schema.names
    return [c for c in n if c.endswith('..kwh') and any(c.startswith(f'out.electricity.{e}.energy_consumption') for e in E_)]
ids=m['bldg_id'].tolist(); C=cols(ids[0]); print(C)
H=[c for c in C if '.heating' in c]; K=[c for c in C if '.cooling' in c]; T=[c for c in C if '.total.' in c]
def g(i):
    t=pq.read_table(F(B+f"{i}-0.parquet"),columns=['timestamp']+C,pre_buffer=False).to_pandas().sort_values('timestamp')
    assert len(t)==35040
    f=lambda c:t[c].sum(axis=1).to_numpy(float).reshape(-1,4).sum(1)
    return f(T),f(H),f(K)
t0=time.time()
with ThreadPoolExecutor(20) as ex: a=np.array(list(ex.map(g,ids)),dtype='float32')
print(a.shape,time.time()-t0); np.savez(D+'/ts.npz',a=a,ids=ids)
