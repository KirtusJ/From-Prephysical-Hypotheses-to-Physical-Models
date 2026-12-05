"""Version 2 of the check of the revival relation of Cedzich et al. (2013), Theorem 1, for the step of G9 (6.1).
Version 1 failed (result kept as revival_check_v1_FAILED.json) through two defects of the program:
(1) the step of G9 is i times a gauge transform of the paper's S C (Z5-08), so W^m carries i^m and the
    sign in the relation changes: for G9, m even: W^m ~ -1; m odd: W^{2m} ~ +1;
(2) the supremum over k was taken on 400 grid points with a tolerance of 1e-9, which a grid cannot meet.
Predicate (fixed before this run): for Phi = 2 pi/m,
  m even: sup_k || Pi_m(k) + 1 || = 2 * 2^{-m/4};   m odd: sup_k || Pi_{2m}(k) - 1 || = 2 * 2^{-m/2},
relative error < 1e-6 for m in {3,4,5,6,7,8,16,32,64}; sup by a grid of 400 points refined with a
bounded scalar maximiser (xatol 1e-12) around the best grid point; 1e-6 is the stated basis (optimiser).
Usage: python3 revival_check_v2.py OUT"""
import sys,os,json,numpy as np
from scipy.optimize import minimize_scalar
out=sys.argv[1]; assert not os.path.exists(out)
def U(k):
    e=np.exp(1j*k); return np.array([[1/e,1/e],[e,-e]])/np.sqrt(2)
res={}; ok=True
for m in (3,4,5,6,7,8,16,32,64):
    Phi=2*np.pi/m; T=m if m%2==0 else 2*m; sign=1 if m%2==0 else -1
    pred=2*2**(-m/4) if m%2==0 else 2*2**(-m/2)
    def f(k):
        P=np.eye(2,dtype=complex)
        for s in range(1,T+1): P=U(k-s*Phi)@P
        return np.linalg.norm(P+sign*np.eye(2),2)
    grid=np.linspace(0,2*np.pi,400,endpoint=False); vals=[f(k) for k in grid]; i=int(np.argmax(vals)); h=grid[1]
    r=minimize_scalar(lambda k:-f(k),bounds=(grid[i]-h,grid[i]+h),method='bounded',options={'xatol':1e-12})
    w=max(vals[i],-r.fun)
    res[str(m)]={"computed":float(w),"predicted":pred,"rel_err":float(abs(w/pred-1))}; ok&=abs(w/pred-1)<1e-6
json.dump({"argv":sys.argv,"holds":bool(ok),"by_m":res},open(out,"x"),indent=1); print(ok); print(res)
