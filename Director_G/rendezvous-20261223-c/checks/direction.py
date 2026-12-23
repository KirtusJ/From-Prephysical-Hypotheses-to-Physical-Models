"""Exact interval of fast directions supporting the four-reversal thermal instance."""
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from law import PI, X, Y, ZERO, ONE, require, at, strict_roots

d, e = (tuple(x-p for x, p in zip(law, PI)) for law in (X, Y))
L, R = -d[0]/d[1], -e[0]/e[1]
B0 = F(16, 59)


def coeff(B):
    v = (-B, ONE, B-1)
    w = sum(t*t/p for t, p in zip(v, PI))
    fac = lambda a: sum(s*t/p for s, t, p in zip(a, v, PI))
    gx = [u*fac(d) for u in v]
    gy = [u*fac(e) for u in v]
    # w times the scaled z=0 deviations, and the z slopes.
    x = [w*r-t for r, t in zip(d, gx)]
    y = [w*r-t for r, t in zip(e, gy)]
    return w, gx, gy, x, y


def tests(B):
    w, gx, gy, x, y = coeff(B)
    # Evaluate d - tau*gx/w and e - tau*gy/w at tau=1-z of each zero.
    # Positive multipliers are -gx[1], gy[2], gx[0].
    return {
        "rates": PI[0]*PI[2]*w-B*(1-B),
        "slope-X": gx[0],
        "slope-Y": gy[0],
        "X1 low": -x[0], "X2 low": x[1], "X3 low": x[2],
        "Y1 low": y[0], "Y2 low": -y[1], "Y3 low": -y[2],
        "X2 before Y3": e[2]*gx[1]-d[1]*gy[2],
        "Y3 before X1": e[2]*gx[0]-d[0]*gy[2],
        "start low z": -x[0]-y[0],
        "X2 valley": (d[0]+e[0])*gx[1]-d[1]*(gx[0]+gy[0]),
        "Y3 peak": (d[2]-e[0])*gy[2]-e[2]*(gx[2]-gy[0]),
        "X1 valley": (e[1]-d[1])*gx[0]-d[0]*(gy[1]-gx[1]),
    }


def example(B):
    w, gx, gy, x, y = coeff(B)
    hx = list(zip(x, gx))
    hy = list(zip(y, gy))
    pts = sorted({ZERO, ONE} | {-a/b for a, b in hx+hy if b and 0 < -a/b < 1})
    gap = lambda z: sum(abs(at(u, z))-abs(at(v, z)) for u, v in zip(hx, hy))
    return len(strict_roots(gap, pts))


def poly(name, l, r):
    a, c = tests(l)[name], tests(r)[name]
    b = 2*tests((l+r)/2)[name]-(a+c)/2
    for t in (F(1, 3), F(3, 5)):
        require(a*(1-t)**2+2*b*t*(1-t)+c*t*t == tests(l+(r-l)*t)[name], name)
    return a, b, c


def main():
    require(0 < L < B0 < R < 1, "initial ordering")
    require(d[0] > 0 > d[1] and d[2] > 0 and e[0] > 0 > e[1] and e[2] > 0,
            "same sign pattern")
    require(d[1] < e[1], "initial TV order")
    lower, upper = [], []
    print("Opposite slow signs require", L, "< B <", R)
    for k in tests(B0):
        # Negate valley values so the desired signs are all positive.
        flip = -1 if "valley" in k else 1
        a, b, c = [flip*t for t in poly(k, L, R)]
        require(flip*tests(B0)[k] > 0, k)
        if min(a, b, c) >= 0:
            require(b > 0, k)
            print(k, "positive inside")
            continue
        inc = a < b < c
        require((inc or a > b > c) and a*c < 0, k+" monotonicity")
        lo, hi = L, R
        for _ in range(49):
            mid = (lo+hi)/2
            if (flip*tests(mid)[k] < 0) == inc:
                lo = mid
            else:
                hi = mid
        scale = 10**12
        index = (lo*scale)//1
        require(tests(F(index, scale))[k]*tests(F(index+1, scale))[k] < 0, k)
        print(k, "above" if inc else "below", "root bracket", index, index+1, "times 10^-12")
        (lower if inc else upper).append((index, k))
    low, high = max(lower), min(upper)
    require(low[1] == "Y3 peak" and high[1] == "X1 valley", "active constraints")
    require(low[0]+1 < high[0], "nonempty")
    for B, n in [(F(2709, 10000), 2), (B0, 4), (F(2716, 10000), 2)]:
        require(tests(B)["rates"] > 0 and example(B) == n, "rate control")
        print(B, "reversals", n)


if __name__ == "__main__":
    main()
