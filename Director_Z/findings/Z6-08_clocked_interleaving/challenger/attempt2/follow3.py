"""Follow-up 3. Diagnosis of P6/F2 'violations': all at clock states whose exact weight is 0 (coefficient cancels,
e.g. n=3,(i,k)=(1,1)); table entries ~1e-34 were normalised by their own maximum. That is my predicate's fault.
F5  same draws, minor normalised by the TOTAL weight squared ((2 delta)^n)^2 (basis: total weight is the natural scale
    of the state; rounding ~1e-16 relative to it). Tolerance 1e-9; report max for n<=m and min at n=m+1 (sizes>=2).
F6  second seed 7, 300 trials, same.
"""
import numpy as np
src=open('chal.py').read().split("names=list(cat)")[0].replace("out=open('results.txt','x')","out=open('follow3_results.txt','x')")
exec(src)
def absminor(W):
    r=0.0
    for a,b in np.ndindex(W.shape): r=max(r,np.abs(W*W[a,b]-np.outer(W[:,b],W[a,:])).max())
    return r
for seed,T,tag in [(20261211,200,'F5'),(7,300,'F6')]:
    rng=np.random.default_rng(seed)
    def ru(n,delta):
        Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Q,R=np.linalg.qr(Z); return np.sqrt(delta)*Q*(np.diag(R)/np.abs(np.diag(R)))
    bad=tot=0; mx=0; mn=[]
    for t in range(T):
        n1,n2=int(rng.integers(1,5)),int(rng.integers(1,5)); delta=float(rng.uniform(0.3,3)); m=int(rng.integers(1,6))
        A1,A2=ru(n1,delta),ru(n2,delta); A=bigA(A1,A2,m)
        x1,x2,i0=int(rng.integers(n1)),int(rng.integers(n2)),int(rng.integers(2))
        v=np.zeros(n1*n2*2*m,dtype=complex); v[(x1*n2+x2)*2*m+i0*m]=1
        for n in range(m+2):
            V=np.abs(v.reshape(n1,n2,2,m))**2; sc=(2*delta)**(2*n)
            r=max(absminor(V[:,:,i,j]) for i in range(2) for j in range(m))/sc
            if n<=m: tot+=1; mx=max(mx,r); bad+= r>=1e-9
            elif n1>1 and n2>1: mn.append(r)
            v=A@v
    P(tag,'seed',seed,'C2 violations',bad,'/',tot,'max scaled minor',mx,'| C3 at n=m+1, sizes>=2:',len(mn),'trials, min scaled minor',min(mn),', below 1e-9:',sum(x<1e-9 for x in mn))
