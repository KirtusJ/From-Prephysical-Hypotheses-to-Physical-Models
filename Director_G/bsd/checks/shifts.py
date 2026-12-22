"""Power sums at the absolute-convergence shift via a finite series inverse."""
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import json
from sampling import sample, check

N=180
M=100
D=10**146

def round_div(a,b):
    return (2*a+b)//(2*b)

def convolution(a,b,i):
    return sum(a[j]*b[i-j] for j in range(i+1))

def norm(a):
    return Q(sum(map(abs,a)),D)

def shifted(data):
    check(len(data)==M+1,"moments")
    g=[0]*(N+1)
    error=Q(0)
    for j,(lo,hi) in enumerate(data):
        check(lo<=hi,"ordered bounds")
        # [u^j] F(sqrt(u)). The sample already contains the weight 4^j.
        a=round_div(((lo+hi)*D).numerator,((lo+hi)*D).denominator*2*4**j)
        error+=2**j*max(abs(lo/4**j-Q(a,D)),abs(hi/4**j-Q(a,D)))
        for i in range(j+1):
            g[i]+=(-1)**i*comb(j,i)*a
    # l1 cost after substituting (1-v)^j is 2^j.
    error+=8*factorial(10)*80**11*Q(1,50)**(M+1)*Q(50,49)
    check(error<Q(1,10**114) and g[0]>0,"transfer")
    return g,error

def inverse(g):
    q=[0]*(N+1)
    s=[0]*(N+1)
    for i in range(N+1):
        q[i]=round_div((D*D if i==0 else 0)-convolution(g,q,i),g[0])
        s[i]=round_div(-2*i*g[i]*D-convolution(g,s,i),g[0])
    return q,s

def certify(g,error,q,s):
    e=Q(sum(abs((D*D if i==0 else 0)-convolution(g,q,i)) for i in range(N+1)),D*D)
    d=Q(sum(abs(-2*i*g[i]*D-convolution(g,s,i)) for i in range(N+1)),D*D)
    e+=norm(q)*error
    d+=(2*N+norm(s))*error
    check(0<=e<Q(1,2),"inverse residual")
    bound=norm(q)*d/(1-e)
    check(bound<Q(1,10**108),"logarithmic residual")
    return bound

def results(samples=None):
    g,error=shifted((samples if samples is not None else sample(M))[0])
    q,s=inverse(g)
    bound=certify(g,error,q,s)
    rec=json.loads((Path(__file__).resolve().parents[1]/"records"/"spectrum.json").read_bytes())
    a,b=(1+Q(h,rec["height_denominator"])**2 for h in rec["heights"])
    check(4<a<b<Q(41,10),"isolated pair")
    check(40*Q(9,2)*(Q(41,10)*Q(2,9))**80<1,"outer contribution")
    rows=[]
    res=10**9
    for k in range(80,N+1):
        v=Q(s[k],D)-4
        lo=(v-bound)*a**k
        hi=(v+bound)*b**k
        check(1<lo<=hi<3,"power sum "+str(k))
        rows.append([k,int(lo*res),-((-hi*res)//1)])
    check(Q(180)*Q(41,45)**180<Q(1,10**5),"tail at 180")
    check(all(1998490245<=lo<=hi<=2001509755 for k,lo,hi in rows),"published interval")
    check(Q(8,10000)/4**180/90 < Q(4,10**114),"inversion at 180")
    return dict(N=234446,shift_s=2,Taylor_degree=2*M,through=N,
                l1_error_below="1e-114",log_error_below="1e-108",
                ratio_denominator=res,smallest_lower=min(x[1] for x in rows),
                largest_upper=max(x[2] for x in rows),
                enclosures=[x for x in rows if x[0]%10==0])

if __name__=="__main__":
    print(json.dumps(results(),indent=2))
