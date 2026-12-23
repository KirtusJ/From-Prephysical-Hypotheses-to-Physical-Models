"""Independent area check. Use a tail second moment at each rational hinge zero.
Bracket the signs by direct optimization over all eight events of each law.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from law import PI, ZERO, ONE, X, Y, Q, I, grid, act, require
from curves import partition, areas


def scaled(x, z):
    # Use the rate matrix twice in place of an eigenvector projection.
    q = act(Q, x)
    qq = act(Q, q)
    return tuple((-2*q[i]-qq[i]+z*(q[i]+qq[i])/2)/PI[i] for i in I)


def support(u, t):
    return max(sum(p*k*(r-t) for k, p, r in zip(event, PI, u))
               for event in product((0, 1), repeat=3))


def excess(u, t):
    return sum(p*max(r-t, ZERO)**2 for p, r in zip(PI, u))/2


def audit(z):
    u, v = scaled(X, z), scaled(Y, z)
    score = lambda t: support(u, t)-support(v, t)
    integral = lambda t: excess(u, t)-excess(v, t)
    pts = sorted(set(u+v))
    more = []
    for a, b in grid(pts):
        x, y = score(a), score(b)
        if x*y < 0:
            more.append((a*y-b*x)/(y-x))
    pos = neg = ZERO
    for l, r in grid(sorted(pts+more)):
        d = integral(l)-integral(r)
        if score((l+r)/2) > 0:
            require(d > 0, "positive integral")
            pos += d
        else:
            require(d <= 0, "nonpositive integral")
            neg -= d
    require((pos, neg) == areas(z), "tail and trapezoid disagreement")
    return pos, neg


def main():
    nodes = partition()
    p0, n0 = audit(ZERO)
    K = p0/n0
    for l, r in grid(nodes):
        def f(z):
            p, n = audit(z)
            return p-n*K
        a, b, c = f(l), f((l+r)/2), f(r)
        require(a >= 0 and c > 0 and 4*b > a+c, "quadratic inequality")
    print("PASS all 11 cell certificates by integrated positive-part squares")
    print("Support computed as maximum over 8 events per preparation")


if __name__ == "__main__":
    main()
