"""Separate flag labels. Arb checks the scalar proof constants.
A finite compression checks every marginal on an independent matrix construction.
"""
import json
from math import comb,pi,sqrt
from pathlib import Path
from flint import arb,ctx
import numpy as np


def check(ok,label):
    if not ok:
        raise RuntimeError(label)


def bounds():
    ctx.prec=160
    t,R,q=arb(59)/100,arb(1)/1000,arb(1)/3
    e=t*R
    c=arb(1)/60
    check(t>2-arb(2).sqrt() and e/(1-e)<arb(1)/9,'threshold')
    p=arb.pi()
    h=(2/p)*t/(1-t)+(t**3/(3*p)+(1-2/p-1/(3*p))*t**5)/((1-(2*t-1)**3)/2)
    T=e/(2*q)*((1-e/q)**(-2)-1).sqrt()
    schur=c-3*R/(2*q)-T
    odd=2*c*e-(R/q)**2/2
    trace=4*p.sqrt()*arb(2).exp()
    check(trace<60 and h<1 and schur>0 and odd>0,'analytic budgets')
    return dict(h=h,T=T,even_slack=schur,odd_slack=odd,trace=trace)


def compress(n=12):
    # Real Hermite basis. S(t) by explicit binomial thinning of the
    # sharp sign, independently of the vacuum-row scaling identity.
    z=[pi**(-.25),0.]
    for j in range(2,n):
        z.append(-sqrt((j-1)/j)*z[j-2])
    A=np.zeros((n,n))
    for i in range(0,n,2):
        for j in range(1,n,2):
            A[i,j]=A[j,i]=z[i]*sqrt(2*j)*z[j-1]/(j-i)
    I=np.eye(n)
    V=I.copy()
    V[1:]=0
    B=np.diag([0,1]+[0]*(n-2))
    P=I-V-B
    def loss(x):
        return [np.diag([sqrt(comb(i+k,k)*x**i*(1-x)**k) for i in range(n-k)],k)
                for k in range(n)]
    def sign(x):
        a=sum(L.T @ A @ L for L in loss(x))
        return [(I+a)/2,(I-a)/2]
    def parity(x):
        a=np.diag([(1-2*x)**i for i in range(n)])
        return [(I+a)/2,(I-a)/2]
    R,t=.001,.59
    e=t*R
    K=np.diag([R**(j/2) for j in range(n)])
    W=[K @ a @ K for a in sign(t)]
    Y=[K @ a @ K for a in parity(t)]
    H=[2*a @ V @ a for a in W]
    C=[w-h for w,h in zip(W,H)]
    D=[Y[0]-sum(H),Y[1]]
    J=np.zeros((2,2,n,n))
    for k,L in enumerate(loss(1-e)):
        for a,G in enumerate(sign(e/(1-e))):
            J[a,k%2]+=L.T @ G @ L
    # Indices: sign, parity, flag_sign, flag_parity. Zero means vacuum.
    G=np.zeros((2,2,2,2,n,n))
    for a in [0,1]:
        G[a,0,0,0]=H[a]
        G[a,0,0,1]=C[a]
        for p in [0,1]:
            G[a,p,1,0]=D[p]/2
        G[a,1,1,1]=P @ (J[a,1]-D[1]/2) @ P
        T=J[a,1]-P @ J[a,1] @ P-e*B/2
        G[a,0,1,1]=J[a,0]-W[a]-D[0]/2+T
    err=max(np.max(abs(G.sum(axis=(1,3))-np.stack([W,np.array(sign(e))-W],axis=1))),
            np.max(abs(G.sum(axis=(0,2))-np.stack([Y,np.array(parity(e))-Y],axis=1))),
            np.max(abs(G.sum(axis=(0,1,2,3))-I)))
    least=float(np.linalg.eigvalsh(G).min())
    mismatch=(G[:,:,0,1]+G[:,:,1,0]).sum(axis=(0,1))[1,1]
    check(err<1e-13 and least>-1e-13 and mismatch>.001,'compressed parent')
    return dict(cutoff=n,max_error=float(err),min_eigenvalue=least,one_photon_disagreement=float(mismatch))


if __name__=='__main__':
    r=dict(bounds=bounds(),finite=compress())
    print(r)
    Path('separate.json').write_text(json.dumps(r,indent=2,default=str)+'\n')
