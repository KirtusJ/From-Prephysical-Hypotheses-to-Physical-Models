"""Check of the revival relation of Cedzich et al. (2013), Theorem 1, for the step of G9 (6.1):
for Phi = 2 pi/m, m even, sup_k || Pi_m(k) + (-1)^{m/2} || = 2 |a|^{m/2} with |a| = 2^{-1/2};
m odd: sup_k || Pi_{2m}(k) + 1 || = 2 |a|^m.   Predicate fixed first: relative error < 1e-9 for
m in {3,4,5,6,8,16,32,64}; 400 values of k.  Usage: python3 revival_check.py OUT"""
import sys,os,json,numpy as np
out=sys.argv[1]; assert not os.path.exists(out)
def U(k):
    e=np.exp(1j*k); return np.array([[1/e,1/e],[e,-e]])/np.sqrt(2)
res={}; ok=True
for m in (3,4,5,6,8,16,32,64):
    Phi=2*np.pi/m; T=m if m%2==0 else 2*m; sign=(-1)**(m//2) if m%2==0 else 1
    pred=2*2**(-m/4) if m%2==0 else 2*2**(-m/2)
    w=0
    for k in np.linspace(0,2*np.pi,400,endpoint=False):
        P=np.eye(2,dtype=complex)
        for s in range(1,T+1): P=U(k-s*Phi)@P
        w=max(w,np.linalg.norm(P+sign*np.eye(2),2))
    res[str(m)]={"computed":w,"predicted":pred}; ok&=abs(w/pred-1)<1e-9
json.dump({"argv":sys.argv,"holds":bool(ok),"by_m":res},open(out,"x"),indent=1); print(ok,res)
