"""Follow-up 2 (after follow1: C2 violations on random complex factors by the literal matrix, 53/807).
F4  list the violating (sizes, m, i0, n, clock state) and tabulate by (n, m, i0); print one explicit small instance
    with its W table and its amplitude table's singular values (to see if the AMPLITUDE is rank one while |.|^2 is not
    -- impossible -- or whether my relminor is faulty: cross-check with numpy SVD rank of W).
"""
import numpy as np, collections
src=open('chal.py').read().split("names=list(cat)")[0].replace("out=open('results.txt','x')","out=open('follow2_results.txt','x')")
exec(src)
rng=np.random.default_rng(20261211)
def ru(n,delta):
    Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Q,R=np.linalg.qr(Z); return np.sqrt(delta)*Q*(np.diag(R)/np.abs(np.diag(R)))
tab=collections.Counter(); shown=0
for t in range(200):
    n1,n2=int(rng.integers(1,5)),int(rng.integers(1,5)); delta=float(rng.uniform(0.3,3)); m=int(rng.integers(1,6))
    A1,A2=ru(n1,delta),ru(n2,delta); A=bigA(A1,A2,m)
    x1,x2,i0=int(rng.integers(n1)),int(rng.integers(n2)),int(rng.integers(2))
    v=np.zeros(n1*n2*2*m,dtype=complex); v[(x1*n2+x2)*2*m+i0*m]=1
    for n in range(m+1):
        V=v.reshape(n1,n2,2,m)
        for i in range(2):
            for j in range(m):
                W=np.abs(V[:,:,i,j])**2; r=relminor(W)
                if r>=1e-9:
                    sv=np.linalg.svd(W,compute_uv=False); sa=np.linalg.svd(V[:,:,i,j],compute_uv=False)
                    tab[('n-m',n-m,'i0',i0,'clock i',i,'j',j,'m=1' if m==1 else 'm>1')]+=1
                    if shown<2 and n1<=2 and n2<=2:
                        shown+=1; P('F4 instance trial',t,'sizes',n1,n2,'m',m,'i0',i0,'x',x1,x2,'n',n,'clock',(i,j),'relminor',r,'\n W=',W.tolist(),'\n sv(W)=',sv.tolist(),' sv(amplitude)=',sa.tolist(),'\n A1=',A1.tolist(),'\n A2=',A2.tolist(),'delta',delta)
        v=A@v
for k,c in sorted(tab.items(),key=str): P('F4',k,c)
