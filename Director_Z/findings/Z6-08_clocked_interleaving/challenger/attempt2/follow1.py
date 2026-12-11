"""Follow-up 1 (written after run 1; P6's C2 FAIL is kept in results.txt).
F1  locate the P6 failure: same random draws, per-trial (n1,n2,m,i0,n) of the first violations; cross-check
    the fast stepper against the full matrix A^n v0 (if they differ, the fault is my stepper, not the claim).
F2  re-run C2 on random complex factors using ONLY the full matrix A (the literal definition), tol 1e-9.
F3  C3 structure, exact: for the 'sometimes' pairs print which (m,start) hold for H2/H2 and perm3cyc/perm3cyc.
"""
import numpy as np, io, contextlib, builtins
src=open('chal.py').read().split("names=list(cat)")[0].replace("out=open('results.txt','x')","out=open('follow1_results.txt','x')")
exec(src)
rng=np.random.default_rng(20261211)
def ru(n,delta):
    Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Q,R=np.linalg.qr(Z); return np.sqrt(delta)*Q*(np.diag(R)/np.abs(np.diag(R)))
bad=0; step_mismatch=0; tot=0; mxfull=0; mn3=[]; shown=0
for t in range(200):
    n1,n2=int(rng.integers(1,5)),int(rng.integers(1,5)); delta=float(rng.uniform(0.3,3)); m=int(rng.integers(1,6))
    A1,A2=ru(n1,delta),ru(n2,delta); A=bigA(A1,A2,m)
    x1,x2,i0=int(rng.integers(n1)),int(rng.integers(n2)),int(rng.integers(2))
    Ws=run(A1,A2,m,x1,x2,i0,m+1,False)
    v=np.zeros(n1*n2*2*m,dtype=complex); v[(x1*n2+x2)*2*m+i0*m]=1
    for n in range(m+2):
        Wf=(np.abs(v)**2).reshape(n1,n2,2,m)
        if not np.allclose(Wf,Ws[n],rtol=1e-9,atol=1e-12):
            step_mismatch+=1
            if shown<3: shown+=1; P('F1 stepper != full matrix at trial',t,'sizes',n1,n2,'m',m,'i0',i0,'n',n)
        r=max(relminor(Wf[:,:,i,j]) for i in range(2) for j in range(m))
        if n<=m: tot+=1; mxfull=max(mxfull,r); bad+= r>=1e-9
        elif n1>1 and n2>1: mn3.append(r)
        v=A@v
P('F1 stepper/full-matrix mismatches',step_mismatch)
P('F2 C2 by full matrix: violations',bad,'/',tot,'(trial,n) with n<=m; max rel minor',mxfull)
P('F2 C3 by full matrix, both sizes>=2: trials',len(mn3),'min rel minor at n=m+1',min(mn3),'count below 1e-9:',sum(x<1e-9 for x in mn3))
E={k:toobj(M) for k,(M,d) in cat.items()}
for a,b in [('H2','H2'),('perm3cyc','perm3cyc'),('swap2','swap2'),('H4','H4'),('perm4cyc','perm4cyc')]:
    n1,n2=len(cat[a][0]),len(cat[b][0]); res={}
    for m in range(1,9):
        h=0
        for x1 in range(n1):
            for x2 in range(n2):
                W=run(E[a],E[b],m,x1,x2,0,m+1,True)[m+1]
                h+=all(rank1_exact(W[:,:,i,j]) for i in range(2) for j in range(m))
        res[m]='%d/%d'%(h,n1*n2)
    P('F3',a,b,'starts independent at n=m+1 by m:',res)
