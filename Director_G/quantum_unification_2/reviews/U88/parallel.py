import runpy
from pathlib import Path
import math
m=runpy.run_path(str(Path(__file__).with_name("verify.py")))
F,REF,states,decision,need=(m[k] for k in ("F","REF","states","decision","need"))

from scipy.optimize import linprog
import numpy as np
from itertools import permutations,product
pi=np.pi
ncase=0
for idx,b,ok,units,raw,t,mat in states():
  y=np.array(raw,dtype=float).T/180
  n=y.shape[1]
  for g,da in product((5,1),(-3,0,3)):
    ai=np.array([59.02,29.585,8.475+.065*da])
    b0=np.array([4.1,-19/6,-7])
    for f,l,h in [(1,1,1),(.1,1,1),(10,1,1),(1,.1,1),(1,10,1),(1,1,.1),(1,1,10)]:
      eq=np.column_stack([2*pi*np.ones(3),b0+y.sum(axis=1),-y,np.zeros(3)])
      edges=np.eye(n+3)
      ineq=[edges[i]-edges[1] for i in range(2,n+2)]+[edges[i]-edges[j]-edges[-1] for i,j in permutations(range(2,n+2),2)]
      low=np.log(1e3*f/91.1876); minG=np.log(5e15*l/91.1876);maxG=np.log(1.2e19*h/91.1876)
      v=linprog(edges[-1],A_ub=ineq,b_ub=np.zeros(len(ineq)),A_eq=eq,b_eq=2*pi*ai,
             bounds=[(g,None),(minG,maxG)]+[(low,None)]*n+[(0,None)],method="highs")
      z,a=decision(raw,(*REF[:2],REF[2]+F("0.065")*da),g,round(5*10**15*l),round(12*10**18*h),round(1e3*f))
      need(v.success==(a is not None) and (v.status==2 if a is None else abs(v.fun-a[0]*2*pi)<1e-7),(idx,da,z,v.message))
      if v.success:
        t0=v.x[1]
        for t in [0,t0,*v.x[2:-1]]:
          running=ai-(t*b0+y@np.maximum(0,t-v.x[2:-1]))/(2*pi)
          need(np.min(running)>g-1e-6,"threshold")
          if t==t0:need(np.ptp(running)<1e-7,"unification")
      ncase+=1
print(ncase,"independent full LPs agree within 1e-7 or both return infeasible")
