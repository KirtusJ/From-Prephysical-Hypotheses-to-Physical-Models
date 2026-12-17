"""Gauge comparison independent of the PCP-OS elimination. No statistical inference."""
from fractions import Fraction as F
from itertools import product
from flint import arb,ctx,fmpq as Q
def need(b):
    if not b:raise ArithmeticError
def ball(v):
    if type(v)==F:return arb(Q(v.numerator,v.denominator))
    return arb(v)
def index(weights):
    # sum of squares with tr_fund T^2=1/2
    return sum(x*x for x in weights)
def sym(w):return [x+y for j,x in enumerate(w) for y in w[j:]]
def coefficients():
    f=[-F(1,2),F(1,2)]
    four=f+[F(0)]*2
    need(index(four)==index(f)==F(1,2))
    need(index(sym(four))==3 and index(sym(f))==2)
    # IR per generation: Q, ubar, dbar, L, ebar, plus sterile singlet
    beta=[F(0),-F(22,3),-11]
    for dc,dw,y in [(3,2,F(1,6)),(3,1,F(-2,3)),(3,1,F(1,3)),(1,2,-F(1,2)),(1,1,1),(1,1,0),(1,2,F(1,2))]:
        # the last state has positive hypercharge (Higgs)
        factor=F(1,3) if y==F(1,2) and dw==2 else 2
        beta[0]+=factor*F(3,5)*dw*dc*y*y
        beta[1]+=factor*dc*index(f)*(dw==2)
        beta[2]+=factor*dw*index(f)*(dc==3)
    need(beta==[F(41,10),F(-19,6),-7])
    c4=-F(44,3)+3*F(2,3)*2*2*index(four)
    c2=-F(22,3)+3*F(2,3)*4*index(f)+F(2,3)*index(f)
    for i in [0,1]:
        z=c4+(1+i)*index(sym(four))
        l=c2+i*F(10,3)*index(sym(f))
        r=c2+F(10,3)*index(sym(f))
        yield beta,[F(3,5)*r+F(2,5)*z,l,z]
def solve(a,b,c):
    # eliminate the gauge term, project along b to fix u
    j=(b[1]-b[2])/(b[0]-b[2])
    u=((a[1]-a[2])-j*(a[0]-a[2]))/((c[1]-c[2])-j*(c[0]-c[2]))
    t=(a[0]-a[2]-(c[0]-c[2])*u)/(b[0]-b[2])
    alpha=a[0]-b[0]*t-c[0]*u
    return t,u,alpha
def high(a3,a1,t):
    return (Q(7007,4000)*((a3/(a3+7*t)).log()*4/7+
               (a1/(a1-Q(41,10)*t)).log()*10/41).exp())
def main():
    ctx.prec=152
    for b,c in coefficients():
        print("beta",b,c)
        t,u,x=solve([F(i,100) for i in (5901,2959,847)],b,c)
        print("G1",t,u,x)
        b,c=list(map(ball,b)),list(map(ball,c))
        for mode in (0,1):
            # mode one uses each reported interval as a box, not independent data
            HZ=[(Q(3,5),Q(357254,10**6),Q(69,10**6)),
                (1,Q(65100,10**5),Q(28,10**5)),(1,Q(12104,10**4),Q(51,10**4))]
            A=[4*arb.pi()*y/arb(m,mode*r)**2 for y,m,r in HZ]
            need(all(arb(m,mode*r).contains(m-mode*r) and arb(m,mode*r).contains(m+mode*r)
                     for y,m,r in HZ))
            # Linear solve as a sum of three independent terms
            l=[solve([arb(i==j) for j in range(3)],b,c) for i in range(3)]
            t,u,x=[sum(y*z for y,z in zip(A,col,strict=True)) for col in zip(*l)]
            print("HZ",mode,*[str(v.lower().str(10))+' to '+str(v.upper().str(10)) for v in (t,u,x)])
            # Include threshold shift -11/30 on top of changes to the solved value.
            # Bound in the direction of largest gauge-only upper estimate.
            need(t>3 and t<5 and u>0 and x>0)
            th=high(A[2].upper(),A[0].lower(),t.lower()-Q(11,30))
            print("HZ U by monotonicity",th.str(12))
if __name__=='__main__':main()
