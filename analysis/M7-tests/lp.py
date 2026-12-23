# Smallest feasible maximum weight ratio for the neighbourhood targets
import re
src=open('run/neigh.py').read().split("E_=m[")[0]; exec(src)
from scipy.optimize import linprog
import numpy as np
q=linprog(np.r_[np.zeros(n),1],A_ub=np.column_stack([np.eye(n),-np.ones(n)]),b_ub=np.zeros(n),A_eq=np.column_stack([(X*d[0]).T,np.zeros(X.shape[1])]),b_eq=T,bounds=[(.1,None)]*n+[(0,None)]); print(q.status,q.fun)
