"""Rational checks for the correlated matching and phase examples, Python 3.11+."""
from fractions import Fraction as F
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import formal, payload, need


def whole(v):
    z = F(v)
    need(z.denominator == 1, "integral scaling")
    return int(z)


def circles(p, q, z):
    """Reconstruct W and Im(w)^2 relative to the second circle."""
    A, B, V = 11-5*z/3, 1-3*z, 3-2*z
    right = (V**2*(p-q)-(A-B)**2)/(2*(A-B))
    height = q*V**2-right**2
    value = height+(right-B)**2
    need(height+(right-B+A)**2 == p*V**2, "first circle")
    return value, height


def lift(p, q, x, t, h):
    """Reconstruct the real products and expand the Gram determinant."""
    S = 9-12*x+4*t
    U = p*S-121+110*x/3-25*t/9-h
    V = q*S-1+6*x-9*t-h
    s = 3*(U-11*V)/188
    r = V/2+3*s
    need(22*r-10*s/3 == U and 2*r-6*s == V, "cross terms")
    return r, s, t*h+2*x*r*s-t*r*r-h*x*x-s*s


def real_splits():
    p, q = F(1600,81), F(4,9)
    a, b = F(3,20), F(6,13)
    need(circles(p,q,a)==(F(25,16),0) and circles(p,q,b)==(1,0), "real controls")
    for u in (F(4,3),F(110,73)):
        def high(z):
            return circles(p,q,z)[0] > u*u
        middle = F(1,3)
        need(not high(a) and not high(b) and high(middle), "open gap")
        for i in (0,1):
            lo, hi = (a,middle) if not i else (middle,b)
            while hi-lo > F(1,10**13):
                z = (lo+hi)/2
                if high(z)==bool(i):
                    lo = z
                else:
                    hi = z
            print("Endpoint, upper",u, float(lo), float(hi))
    p, q = F(67,5), F(9,40)
    for z in (F(1,10),F(1,5),F(1,4)):
        w, height = circles(p,q,z)
        need(w>1 and height>0 and ((w<F(110,73)**2)==(z!=F(1,5))),
             "smaller correction split")
        print("real", z, w, height)


def expected():
    n = k = k0 = n0 = sumsq = 0
    for f,A,B,H,M,L,d in product(range(-1,2), repeat=7):
        m = F(2,3)*(A-M)-B
        U = f+6*(A-M)-4*B+H
        t = L-m-H
        X = F(33,5)*m+F(3,5)*t-d+U
        Y,Z = m+t-3*d+U, -3*m+2*d+U
        R = 5*X-3*Y+10*Z
        need((R-12*Z)/36 == m and R==12*(U+2*d), "projection")
        n += 1
        k += m>0
        k0 += R==0
        n0 += R==0 and d!=0 and m>0
        sumsq += R**2
    yield (1,n,k,k0,n0,whole(sumsq))
    u = F(110,73)
    def N(z):
        return (30+4*z)*u*u+(141-94*z)*u-396+z*(1248-180*z)
    need(N(F(1052597,10**7))<0<N(F(1052598,10**7)),"narrow onset")
    for i in (105259,105260):
        yield (2,i,whole(-N(F(i,10**6))*73**2*10**12/2))
    for u in (F(4,3),F(110,73)):
        keep, lost = [], []
        for i in range(-1000,1001):
            w, height = circles(F(1600,81),F(4,9),F(i,1000))
            if height>=0:
                need(w>=1,"annulus")
                keep.append(i)
                if w > u*u:
                    lost.append(i)
        need(lost == list(range(min(lost),max(lost)+1)),"connected gap")
        yield (3,u.numerator,u.denominator,len(keep),min(lost),max(lost),len(lost))
    c = 719100
    for i,j in product((-1,0,1),(1,16,36)):
        r,s,d = lift(F(578,45),F(18,85),F(i,20),F(1,9),F(j,9))
        if i==0:
            need(d>0,"middle exclusion")
        elif j!=36:
            need((d<0 if j==1 else d>0),"change of sign")
        yield (4,i,j,whole(r*c),whole(s*c),whole(d*3600*c*c))
    # Mix the real endpoints, including their squared scales.
    lam = F(100,243)
    def blend(i,j):
        return lam*i+(1-lam)*j
    z,w,Z,W = F(3,20),F(5,4),F(6,13),F(-1)
    def fields(z,w):
        return (1,z,w,11-5*z/3+w,1-3*z+w,3-2*z)
    result = [blend(a*a,b*b) for a,b in zip(fields(z,w),fields(Z,W))]
    x,t,h = blend(z,Z), result[1], result[2]
    need((x,t,h)==(F(1,3),F(7,52),F(133,108)), "bridge parameters")
    need(lift(F(1600,81),F(4,9),x,t,h)==(blend(w,W),blend(z*w,Z*W),0), "rank")
    yield (5, *(whole(v*341172) for v in result))


def validate():
    count = 0
    for mod, log in (("UnsignedMass","U2p"),("ComplexShift","U2c"),("SoftMatching","U2m")):
        count += len(formal(mod,log))
    need(count==67,"Lean selection size")
    rows = list(expected())
    need(payload("U2_Phase") == [" ".join(map(str,row)) for row in rows], "phase evidence")
    return len(rows)


if __name__ == "__main__":
    count = validate()
    real_splits()
    print("PASS",count,"guest rows and 67 archived declarations")
