"""Outward-rounded gauge-only diagnostic for the one-pair limit of Q30.

Run under Python 3.11 or later with -IBO. No third-party packages.
Equation conventions and matrices from JHEP 01 (2016) 044, Eqs. 3.1-3.3.
All tests use integer endpoints. Final display values alone are rounded.
"""
from fractions import Fraction as Q

S = 10**16
SM = ([615,-475,-1050], [[597,405,1320],[135,875,1800],[165,675,-3900]])
MSSM = ([990,150,-450], [[1194,810,2640],[270,3750,3600],[330,1350,2100]])
# Above, all vector and matrix entries are multiplied by 150.


def require(ok, why):
    if not ok:
        raise RuntimeError(why)


def ceil(n,d):
    return -((-n)//d)


def grid(q):
    return (q.numerator*S//q.denominator, ceil(q.numerator*S,q.denominator))


def constants():
    def atan(x):
        t=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(18))
        return t,t+x**37/37
    a,b=atan(Q(1,5))
    c,d=atan(Q(1,239))
    plo,phi=16*a-4*d,16*b-4*c
    ratio=Q(1000000,91188)
    x=(ratio-1)/(ratio+1)
    z=2*sum(x**(2*k+1)/(2*k+1) for k in range(144))
    tail=2*x**289/(289*(1-x*x))
    pi=(grid(plo)[0],grid(phi)[1])
    u=(grid(z/(2*phi))[0],grid((z+tail)/(2*plo))[1])
    require(pi[0]>3*S and u[1]-u[0]<=2,"input enclosure")
    return pi,u


PI,U=constants()


def step(box,dt,law,second):
    b,B=law
    pad=8*dt[1]
    tube=[(l-pad,h+pad) for l,h in box]
    require(all(7*S<=l<=h<=65*S for l,h in tube),"outside domain")
    ds=[]
    for n,row in zip(b,B):
        lo,hi=(-n*S)//150,ceil(-n*S,150)
        if second:
            for w,(l,h) in zip(row,tube):
                n0=-w*S**3
                d0,d1=600*PI[0]*l,600*PI[1]*h
                if n0<0:
                    d0,d1=d1,d0
                lo+=n0//d1
                hi+=ceil(n0,d0)
        require(-8*S<lo<=hi<8*S,"slope bound")
        ds.append((lo,hi))
    require(ds[0][1]<ds[1][0],"first two couplings do not approach monotonically")
    end=[]
    for (l,h),(low,high) in zip(box,ds):
        l+=min(low*dt[0],low*dt[1])//S
        h+=ceil(max(high*dt[0],high*dt[1]),S)
        end.append((l,h))
    return end,tube


def run(second,div):
    a,s=Q(12793,100),Q(23122,100000)
    box=[grid(t) for t in (3*a*(1-s)/5,a*s,Q(500,59))]
    require(box[0][0]>box[1][1],"initial ordering")
    for _ in range(1024):
        box,_=step(box,(U[0]//1024,ceil(U[1],1024)),SM,second)
    require(box[0][0]>box[1][1],"ordering at 1 TeV")
    require(S%div==0,"time grid")
    dt=(S//div,)*2
    hit=[]
    for k in range(5*div):
        end,tube=step(box,dt,MSSM,second)
        if box[0][1]>=box[1][0] and end[0][0]<=end[1][1]:
            hit.append((k,tube[1][0]-tube[2][1],tube[1][1]-tube[2][0]))
        box=end
    require(hit and box[0][1]<box[1][0],"crossing")
    lo=min(h[1] for h in hit)
    hi=max(h[2] for h in hit)
    require((lo>0 if not second else hi<0),"sign")
    return (hit[0][0]*dt[0],(hit[-1][0]+1)*dt[0],lo,hi)


if __name__=="__main__":
    for model in [False,True]:
        for n in (2048,4096):
            result=run(model,n)
            print("gauge2" if model else "one",n,"exact /",S,result)
            print("display",*(format(a/S,'.7f') for a in result))
