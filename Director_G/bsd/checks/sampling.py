"""Standard-library cross-check of the cluster and spectrum by strip sampling.

No evaluation of transcendental functions by the platform, no interval library.
The normalizing variable is z/2, so the enclosed coefficients are 2**j A_j.
"""
import json
from fractions import Fraction as Q
from math import factorial, isqrt
from pathlib import Path

S=10**154
M=50
N=27000

def check(ok,why):
    if not ok:
        raise ArithmeticError(why)

def up(a,b): return -((-a)//b)
def lower(q): return q.numerator*S//q.denominator
def upper(q): return up(q.numerator*S,q.denominator)

def constants():
    def atan_inv(r):
        a=sum(Q((-1)**i,(2*i+1)*r**(2*i+1)) for i in range(270))
        return a, a+Q(1,541*r**541)
    a,b=atan_inv(2)
    c,d=atan_inv(3)
    r=isqrt(234446*S*S)
    C=(lower(8*(a+c)*S/(r+1)),upper(8*(b+d)*S/r))
    check(C[0]*80>S,"small c")
    e=sum(Q(1,M**i*factorial(i)) for i in range(73))
    return C,(lower(e),upper(e+Q(2,M**73*factorial(73))))

def expneg(v):
    check(0<=v<=1024*S,"exponential range")
    # Alternating series at -v/(1024*S). One last unit covers the omitted term.
    lo=hi=S
    for i in range(120,0,-1):
        d=i*1024*S
        lo,hi=S-up(hi*v,d), S-lo*v//d
    check(factorial(121)>S and lo>1,"Taylor tail")
    lo-=1
    for _ in range(10):
        lo,hi=lo*lo//S,up(hi*hi,S)
    return lo,hi

def fourier():
    # Specific curve 234446.a1. Direct differences of 4x^3-3x^2-316x+1156.
    # Its only bad prime <= N is 2, with affine count 3.
    factor=list(range(N+1))
    for j in range(2,isqrt(N)+1):
        if factor[j]==j:
            for i in range(j*j,N+1,j):
                if factor[i]==i: factor[i]=j
    a=[0,1,-1]+[0]*(N-2)
    for i in range(3,N+1):
        p=factor[i]
        if p<i:
            q=i//p
            a[i]=a[p]*a[q]-(p*a[q//p] if p!=2 and q%p==0 else 0)
        else:
            chars=[-1]*p
            chars[0]=0
            for j in range(1,(p+1)//2):
                chars[j*j%p]=1
            y,d,e=1156,-315,18
            tr=0
            for j in range(p):
                tr-=chars[y%p]
                y+=d
                d+=e
                e+=24
            check(tr*tr<=4*p,"Hasse")
            a[p]=tr
    return a

def sample(pairs=40):
    check(40<=pairs<=120,"Taylor range")
    c,step=constants()
    a=fourier()
    den=[25**j*factorial(j) for j in range(2*pairs+1)]
    L=[0]*(pairs+1)
    H=[0]*(pairs+1)
    yl=yr=S
    work=0
    for k in range(551):
        v0=c[0]*yl//S
        v1=up(c[1]*yr,S)
        ql=expneg(v1)[0]
        qr=expneg(v0)[1]
        n=up(N*S,yl)
        check(0<yl<=yr and 1<=n<=N and 0<=ql<=qr<S,"range")
        work+=n
        low=high=0
        for j in range(n,0,-1):
            low+=a[j]*S
            high+=a[j]*S
            low=low*(ql if low>=0 else qr)//S
            high=up(high*(qr if high>=0 else ql),S)
        low=low*(yl if low>=0 else yr)//S
        high=up(high*(yr if high>=0 else yl),S)
        for j in range(0,2*pairs+1,2):
            num=(2 if k else 1)*k**j
            L[j//2]+=low*num//den[j]
            H[j//2]+=up(high*num,den[j])
        yl=yl*step[0]//S
        yr=up(yr*step[1],S)
    reserve=Q(1,10**116)
    return [(Q(l,M*S)-reserve,Q(h,M*S)+reserve) for l,h in zip(L,H)],work

def results(samples=None):
    data,work=sample() if samples is None else samples
    data=data[:41]
    check(len(data)==41,"Taylor sample")
    p=Path(__file__).resolve().parents[1]/"records"/"spectrum.json"
    cert=json.loads(p.read_bytes())
    check(cert["denominator"]==10**21 and len(cert["numerators"])==39, "list shape")
    check(data[0][0]<=0<=data[0][1],"constant")
    check(-4*Q(26,10**118)<data[1][0]<=data[1][1]<4*Q(26,10**118),"second")
    check(16*Q("689.2327823095034")<data[2][0]<=data[2][1]<16*Q("689.2327823095035"),"fourth")
    for j,(l,h) in enumerate(data[2:]):
        x=cert["numerators"][j]
        check(x-1<l*10**21<=h*10**21<x+1,"coefficient "+str(2*j+4))
    return dict(N=234446,mesh_denominator=M,nonnegative_nodes=551,
                horner_steps=work,rounded_coefficients_confirmed=39,
                absolute_a2_strictly_below="2.6e-117",
                interval_width_below_1e_minus_114=all(h-l<Q(1,10**114) for l,h in data))

if __name__=="__main__":
    print(json.dumps(results(),indent=2))
