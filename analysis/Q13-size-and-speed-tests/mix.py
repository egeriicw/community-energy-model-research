import numpy as np,time
r=np.random.default_rng(0); L=r.random((5000*6,8760),dtype=np.float32); W=r.random((50*20,5000*6),dtype=np.float32)
print("lib GB",L.nbytes/1e9); t=time.time(); O=W@L; print(O.shape,"s",round(time.time()-t,1))
