"""Deterministic enclosures for fundamental critical points. Only the Python standard library."""
from fractions import Fraction as Q
from math import isqrt
from hashlib import sha256
import json

# N, [a1,a2,a3,a4,a6] of the chosen minimal model. N is a documented input.
CURVES = {
    11: (0,-1,1,-7820,-263580),
    37: (0,0,1,-1,0),
    389: (0,1,1,-2,0),
    990: (1,-1,0,-10734,430740),
    5077: (0,0,1,-7,6),
    234446: (1,-1,0,-79,289),
}
S = 1 << 64

def need(ok, why):
    if not ok:
        raise ArithmeticError(why)

def inv(a):
    a1,a2,a3,a4,a6 = a
    b = a1*a1+4*a2
    d = a1*a3+2*a4
    e = a3*a3+4*a6
    b8 = (b*e-d*d)//4
    return -b*b*b8-8*d**3-27*e*e+9*b*d*e, b*b-24*d

def primes(n):
    sieve = bytearray([1])*(n+1)
    for p in range(2,n+1):
        if sieve[p]:
            yield p
            for j in range(p*p,n+1,p):
                sieve[j]=0

def trace(a,p):
    # Number of affine y roots of a monic quadratic is 1 + chi(discriminant).
    a1,a2,a3,a4,a6 = a
    if p == 2:
        return 2-sum((y*y+(a1*x+a3)*y-((x+a2)*x+a4)*x-a6)%2==0
                     for x in range(2) for y in range(2))
    symbol = [0]+[-1]*(p-1)
    for i in range(1,(p+1)//2):
        symbol[i*i%p]=1
    return -sum(symbol[((a1*x+a3)**2+4*(((x+a2)*x+a4)*x+a6))%p] for x in range(p))

def coeffs(a,n):
    delta,c4 = inv(a)
    need(delta!=0, "singular curve")
    cs=[0,1]+[None]*(n-1)
    for p in primes(n):
        ap = trace(a,p)
        good = delta%p!=0
        need(ap*ap <= 4*p if good else abs(ap)==int(c4%p!=0), "bad local factor")
        for j in range(1,n//p+1):
            if cs[j] is not None:
                cs[j*p]=ap*cs[j]-(p*cs[j//p] if good and j%p==0 else 0)
    need(all(abs(x)<=2*i for i,x in enumerate(cs)), "coefficient bound")
    return cs[1:]

def atan_pair(n):
    t=sum(Q((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(24))
    return t,t+Q(1,49*n**49)

def exp_neg(x,j):
    a=Q(1)
    for i in range(j,0,-1):
        a=1-a*x/i
    return a

def floor(x): return x.numerator//x.denominator
def ceil(x): return -floor(-x)

def center(N):
    # Machin's identity and alternating Taylor bounds.
    a,b=atan_pair(5)
    c,d=atan_pair(239)
    t=isqrt(N*S**4)
    lo=(32*a-8*d)*S**2/(t+1)
    hi=(32*b-8*c)*S**2/t
    need(0<lo<hi<2, "unexpected exponential")
    q=(floor(S*exp_neg(hi,39)),ceil(S*exp_neg(lo,40)))
    need(0<q[0]<q[1]<S and q[1]-q[0]<=2, "coarse center")
    return q,(floor(S*lo),ceil(S*hi))

def mul(x,y):
    # y nonnegative. Both pairs are in units of 1/S.
    a,b=x
    l,r=y
    return (a*(l if a>=0 else r)//S, -((-b)*(r if b>=0 else l)//S))

def tail(n,u):
    # P = sum_{k>=1} a_k q^(k-1), truncated at k=n. Error for P and P'.
    q=Q(u,S)
    power=q**(n-1)
    return (ceil(S*2*(n+1)*q*power/(1-q)**2),
            ceil(S*2*n*(n+1)*power/(1-q)**3))

def horner(rev,q,error):
    a=b=0
    l,r=q
    for c in rev:
        a=c + a*(l if a>=0 else r)//S
        b=c - ((-b)*(r if b>=0 else l)//S)
    return a-error,b+error

def sign(val):
    return int(val[0]>0)-int(val[1]<0)

def central_sum(cs,u,v):
    # Enclose sum of a_k q^k/k, including the infinite tail.
    p=[S*a//k for k,a in enumerate(cs,1)]
    h=horner(p[::-1],(u,v),0)
    y=mul((h[0],h[1]+len(p)),(u,v))
    err=ceil(S*2*Q(v,S)**(len(p)+1)/(1-Q(v,S)))
    return y[0]-err,y[1]+err

def isolate(N, a, terms=None, *, perturb=False):
    (u,v),c=center(N)
    n=terms or 11*(1+isqrt(N))
    cs=coeffs(a,n)
    f=[x*S for x in reversed(cs)]
    df=[k*f[n-1-k] for k in range(n-1,0,-1)]
    e,de=tail(n,v)
    if perturb:
        need(N==234446 and a==CURVES[N],"perturbation scope")
        # Reserve one unit each for the value and the q derivative on [1/8,q0].
        # The initial segment has a separate positive lower bound in Rigidity.md.
        e+=1
        de+=1
    def P(x,y): return horner(f,(x,y),e)
    def dP(x,y): return horner(df,(x,y),de)
    p=P(u,v)
    dp=dP(u,v)
    b=mul(dp,(u,v))
    t=mul((p[0]+b[0],p[1]+b[1]),c)
    hprime=(p[0]-t[1],p[1]-t[0])
    need(bool(sign(p))!=bool(sign(hprime)), "unresolved or inconsistent central parity")
    parity=int(sign(hprime)!=0)
    if parity:
        need(sign(dp)!=0, "central zero need not be simple")
    todo=[(S//8 if perturb else 0,u)]
    hits=[]
    visited=0
    while todo:
        l,r=todo.pop()
        visited+=1
        need(visited<=100000, "inconclusive subdivision")
        if sign(P(l,r)):
            continue
        if sign(dP(l,r)):
            sl=sign(P(l,l))
            sr=sign(P(r,r))
            if sl and sr:
                if sl!=sr:
                    # Already unique. Bisect for a compact diagnostic interval.
                    while r-l>1<<25:
                        mid=(r+l)//2
                        sm=sign(P(mid,mid))
                        if not sm: break
                        if sm==sl: l=mid
                        else: r=mid
                    hits.append([l,r])
                continue
        mid=(l+r)//2
        need(l<mid<r, "increase precision or number of terms")
        todo.extend([(mid,r),(l,mid)])
    return dict(N=N,model=a,discriminant=inv(a)[0],terms=n,
                coefficient_sha256=sha256(','.join(map(str,cs)).encode()).hexdigest(),
                q0=[u,v],central_sum=central_sum(cs,u,v),central_sign=sign(p),central_derivative_sign=sign(hprime),
                root_number=(-1)**parity,absolute_tail_units=[e,de],visited=visited,
                interior_brackets=hits,upper=2*len(hits)+parity)

def results():
    return {'denominator':S,'curves':[isolate(N,a) for N,a in CURVES.items()]}

if __name__=='__main__':
    print(json.dumps(results(), indent=2))
