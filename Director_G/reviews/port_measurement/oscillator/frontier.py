"""Unequal-loss controls for the proposed S=1/2 criterion."""
from pathlib import Path
from math import comb
from flint import arb,ctx
import json
import numpy as np
from scipy.optimize import brentq
ctx.prec=384


def check(ok,label):
    if not ok:
        raise ArithmeticError(label)


def S(a,r):
    # asin series over odd Hermite powers.
    M=80
    low=sum(arb(comb(2*k,k))*a**(2*k+1)/(4**k*(2*k+1)*(1-r**(2*k+1)))
            for k in range(M))
    return (2/arb.pi())*low.union(low+a**(2*M+1)/((1-a*a)*(1-r**(2*M+1))))


def packet():
    v,a,D,z=arb(21)/10,arb(4916)/10000,arb(80),arb(1)/40
    r=(v-1)/(v+1)
    u=a/(1-a)
    x=(u*D/(1+u*z)).sqrt()
    A=x.erf()
    B=(1+v)*(-D/(v+z)).exp()/((v+z)*(v+1/z)).sqrt()
    M=2*(A*A+B*B).sqrt()-2
    # Also test spin settings fixed by an exact rational half-angle.
    t=arb('7.3e-18')
    fixed=2*((1-t*t)*A+2*t*B)/(1+t*t)-2
    check(S(a,r)<arb(1)/2<S(arb('0.491691'),r) and u*v>2 and M>fixed>0,'counterexample')
    return dict(v=v,eta=a,uv=u*v,level=S(a,r),A=A,B=B,excess=M,half_angle=t,
                fixed=fixed,occupation=D/2+(z+1/z-2)/4)


def critical(v):
    r=(v-1)/(v+1)
    j=np.arange(640)
    return brentq(lambda a:(2/np.pi)*np.arcsin(a*r**j).sum()-.5,0.,.95,xtol=2.e-15)


def matrix(n,a):
    F=np.zeros((n,n))
    for i in range(0,n,2):
        for j in range(1,n,2):
            for k in range(min(i,j)+1):
                x,y=i-k,j-k
                if x%2:
                    x,y=y,x
                h=(-1)**(x//2+y//2)*np.sqrt(2*y*comb(x,x//2)*comb(y-1,y//2)/
                                            (2**(x+y-1)*np.pi))/(y-x)
                F[i,j]+=h*np.sqrt(comb(i,k)*comb(j,k)*a**(i+j-2*k))*(1-a)**k
            F[j,i]=F[i,j]
    return F[::2,1::2]


def slope(v):
    r=(v-1)/(v+1)
    a=critical(v)
    B=matrix(70,a)
    n=np.arange(1,70,2)
    g=B[0]/(1-r**n)
    T=(g*g*r**n).sum()
    h=(B@g)[1:]
    ok=4*(h*h/(1-r**(n[1:]-1))).sum()-.5-2*T
    check(abs(.5-B[0]@g)<1e-10,'arc series vs vacuum row')
    return dict(v=v,eta=a,uv=a*v/(1-a),slope=ok,missing=0.5-B[0]@g)


def norms(B,X,r):
    i=np.arange(0,len(B)*2,2)
    den=[np.sqrt(np.outer(1+b*r**i,1-b*r**(i+1))) for b in [1,-1]]
    W=[(B+X)/den[0],(B-X)[1:]/den[1][1:]]
    return [np.linalg.norm(w,2) for w in W]


def primal(v,a):
    # Minimize distances to two spectral norm balls under the sum constraint.
    B=matrix(40,a)
    r=(v-1)/(v+1)
    i=np.arange(0,40,2)
    plus,minus=[np.sqrt(np.outer(1+b*r**i,1-b*r**(i+1))) for b in [1,-1]]
    # Douglas-Rachford iteration in the two weighted matrix coordinates.
    W,V=B.copy(),B.copy()
    def clip(M):
        U,S,T=np.linalg.svd(M,full_matrices=False)
        return (U*np.minimum(S,.999999))@T
    for k in range(20001):
        gap=2*B-plus*W-minus*V
        Q=W+gap*plus/(plus**2+minus**2)
        R=V+gap*minus/(plus**2+minus**2)
        if k%50==0:
            X=Q*plus-B
            X[0]=B[0]
            values=norms(B,X,r)
            if max(values)<.99999999:
                break
        W+=clip(2*Q-W)-Q
        V+=clip(2*R-V)-R
    check(max(values)<1,'finite feasibility')
    return dict(v=v,a=a,k=k,norms=values,X=X.tolist())

def cert(model):
    # Treat the saved repr decimals as exact rational entries, except
    # the first row, which is pinned to the unrounded optical coefficients.
    v,a=arb(model['v']),arb(str(model['a']))
    r=(v-1)/(v+1)
    def pull(i,j):
        B=arb(0)
        for k in range(min(i,j)+1):
            x,y=i-k,j-k
            if x%2:
                x,y=y,x
            # half-line integral from normalized Hermite values at zero
            even=(-1)**(x//2)*(arb(comb(x,x//2))/2**x).sqrt()
            odd=(-1)**(y//2)*(arb(2*y*comb(y-1,y//2))/2**(y-1)).sqrt()
            amp=(comb(i,k)*comb(j,k)*a**(i+j-2*k)).sqrt()*(1-a)**k
            B+=amp*even*odd/((y-x)*arb.pi().sqrt())
        return B
    R=range(20)
    B=[[pull(2*i,2*j+1) for j in R] for i in R]
    X=[[arb(str(c)) for c in row] for row in model['X']]
    X[0]=B[0]
    piv=[]
    for sign in (1,-1):
        ev=range(0 if sign==1 else 1,20)
        # Schur complement on the even rows. Omit identically zero
        # vacuum row only for the minus block.
        W=[[B[i][j]+sign*X[i][j] for j in R] for i in ev]
        H=[[(1+sign*r**(2*i) if i==k else 0)-
            sum(u[j]*w[j]/(1-sign*r**(2*j+1)) for j in R)
            for k,w in zip(ev,W)] for i,u in zip(ev,W)]
        p=[]
        for i in range(len(H)):
            d=H[i][i]
            check(d>0,'Schur pivot')
            p.append(float(d))
            for j in range(i+1,len(H)):
                for k in range(i+1,len(H)):
                    H[j][k]-=H[j][i]*H[i][k]/d
        piv.append(min(p))
    return piv


def angle(v,t):
    B=matrix(80,2/(v+2))
    r=(v-1)/(v+1)
    A=np.zeros((80,80))
    A[0::2,1::2]=B
    A+=A.T.copy()
    val=2*np.linalg.eigvalsh(np.sin(t)*A+np.diag(np.cos(t)*r**np.arange(80)))[-1]
    check(val>2,'finite angle')
    return dict(v=v,theta=t,CHSH=val)

if __name__=='__main__':
    opt=[primal(6,.223034),primal(10,.14259)]
    for point in opt:
        point['minimum_pivots']=cert(point)
        print(point['v'],point['k'],point['norms'],point['minimum_pivots'])
    data=dict(counterexample=packet(),slopes=[slope(v) for v in
        [2.05,2.25627636764754,3.,20.]],primal=opt,angles=[angle(2.30,.55),angle(2.50,.80)])
    print(data['angles'])
    Path('frontier.json').write_text(json.dumps(data,indent=2,default=str)+'\n',encoding='utf8')
