"""A bound for every nonzero integral charge, with no charge cutoff.

Box arithmetic for changes in log occupancy at the same (s,z). We compare
two settings through a straight segment in (m,A,tau,d). The integrated
detector bounds on the other terms are handled by alternatives.py.
"""
from itertools import product
from pathlib import Path
import sys
from flint import arb, ctx, fmpq
sys.path.insert(0, str(Path(__file__).resolve().parent))
from enclose import DOMAIN, ensure, piece


def variation(s, z, m, A, tau, d, t, unit):
    """Bound the log differential along a straight path of length one in
    box coordinates. t=1/q. x0=tx, r0=tr are regular at t=0. For q>=2
    the final quotient g(B)/g(2x) is bounded separately in check_tail.
    """
    L = t*z+2*A
    V = s+m*m*(1-d)**2
    x0 = (L*L+t*t*V).sqrt()
    r0 = (A*A+(t*m*d)**2).sqrt()
    y = (s+z*z+(m*(1+d))**2).sqrt()
    # The difference c=x-2r and its A derivative both have removable
    # singularities in t. Rationalize before bounding either of them.
    c = (t*(s+z*z+m*m*(1-2*d-3*d*d))+4*z*A)/(x0+2*r0)
    ca = 2*t*((L*m*d)**2-A*A*V)/(x0*r0*(L*r0+A*x0))
    xm, rm = t*m*(1-d)**2/x0, t*m*d*d/r0
    xd, rd = -t*m*m*(1-d)/x0, t*m*m*d/r0
    ym, yd = m*(1+d)**2/y, m*m*(1+d)/y
    k = tau*arb.pi()

    def E(b):
        ensure(b>0 and k*b>0, "positive log argument")
        return 1/((k*b).exp()-1)
    U, W = E(y-c), E(2*y)
    ly = k*(U-1-2*W)
    lc = -k*(1+U)
    lk = -(y+c)+(y-c)*U-2*y*W
    lm = ly*ym+lc*(xm-2*rm)
    ld = ly*yd+lc*(xd-2*rd)
    la = lc*ca
    if unit:
        b = 2*r0+x0-y
        e, f = E(b), E(2*x0)
        lm += k*((xm+2*rm-ym)*e-2*xm*f)
        ld += k*((xd+2*rd-yd)*e-2*xd*f)
        la += k*((2*L/x0+2*A/r0)*e-4*L/x0*f)
        lk += b*e-2*x0*f
    return (abs(lm)+2*abs(la)+abs(ld)+arb.pi()*abs(lk))/100

def check_tail():
    # q>=2, all x>=3.86, r>=1.98, y<1.28. Compare a ratio by
    # bounding its two numerator g factors by one from above.
    m, A, d = fmpq(1005,1000), fmpq(99,100), fmpq(205,1000)
    x, r, y = 4*A-fmpq(1,10), 2*A, fmpq(128,100)
    ensure(fmpq(15,100)+fmpq(1,100)+(m*(1+d))**2 < y*y, "y bound")
    k = arb.pi()*fmpq(495,1000)
    def g(t):
        return 1-(-k*t).exp()
    ratio = arb(fmpq(7,100)).exp()/(g(2*r+x-y)*g(2*x))
    ensure(ratio < fmpq(1073,1000), "tail factor")
    return ratio


def verify():
    ctx.prec = 128
    ctx.cap = 2
    ensure(DOMAIN == ((50,150),(-100,100),(995,1005),(990,1010),(495,505),(195,205)),
           "prescribed widths and bounds")
    for unit,ncell,tcount in [(True,(8,12,3,3,3,3),1), (False,(5,10,1,1,1,1),12)]:
        g = [[piece(a,b,j,n) for j in range(n)]
             for (a,b),n in zip(DOMAIN,ncell,strict=True)]
        g.append([arb(1)] if unit else [piece(0,500,j,tcount) for j in range(tcount)])
        checked = 0
        upper = arb(0)
        for item in product(*g):
            bound = variation(*item, unit=unit)
            ensure(bound.is_finite() and bound < fmpq(7,100), "log differential")
            upper = upper.max(bound)
            checked += 1
        ensure(checked == (7776 if unit else 600), "cell count")
        print(("q=1" if unit else "q>=2, smooth part"), checked,
              "boxes, log differential <", upper.upper())
    print("Uniform ratio bound for every integer charge except zero",check_tail())


if __name__ == "__main__":
    verify()
