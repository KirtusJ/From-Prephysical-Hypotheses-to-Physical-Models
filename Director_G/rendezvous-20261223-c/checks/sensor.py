"""A symmetric interchange of reported labels 1 and 2. All signs and bounds exact."""
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from law import H, W, ZERO, ONE, I, at, grid, strict_roots, require

R = F(1, 10)


def sensor(u, e):
    return tuple(tuple((1-e)*a+e*b for a, b in zip(u[i], u[j]))
                 for i, j in ((0, 1), (1, 0), (2, 2)))


def events(e):
    h, w = sensor(H, e), sensor(W, e)
    h1, h2, h3 = h
    w1, w2, w3 = w
    z1, z2, z3 = [-a/b for a, b in (h2, w3, h1)]
    # Endpoint inequalities at e=0,1/10 are affine after clearing fixed-sign denominators.
    require(h1[1] > 0 > h2[1] and w3[1] > 0, "knot directions")
    require(0 < z1 < F(8, 1000) < z2 < F(2, 100) < z3 < 1, "knot order")
    for t in [ZERO, ONE]:
        require(min(at(w1, t), -at(w2, t), at(h3, t)) > 0, "other coordinates")
    pts = [ZERO, z1, z2, z3, ONE]

    def g(z):
        return sum(abs(at(x, z))-abs(at(y, z)) for x, y in zip(h, w))/2

    require(g(ZERO) == -h1[0]-w1[0] > 0, "end")
    require(g(ONE) == -at(h2, ONE)+at(w2, ONE) > 0, "start")
    require(g(z1) == -at(h1, z1)-at(w1, z1), "valley 1")
    require(g(z2) == at(h3, z2)-at(w1, z2) > 0, "peak")
    require(g(z3) == at(w2, z3)-at(h2, z3), "valley 3")
    return [-h2[1]*g(z1), h1[1]*g(z3)], len(strict_roots(g, pts))


def main():
    for j in (1, 0):
        fn = lambda e: events(e)[0][j]
        c = [fn(ZERO), 2*fn(R/2)-(fn(ZERO)+fn(R))/2, fn(R)]
        # Strictly increasing quadratic in Bernstein form on [0,R].
        require(c[0] < c[1] < c[2] and c[0] < 0 < c[2], "single threshold")
        lo, hi = ZERO, R
        for _ in range(60):
            m = (lo+hi)/2
            if fn(m) < 0:
                lo = m
            else:
                hi = m
        k = int(lo*10**12)
        require(fn(F(k, 10**12)) < 0 < fn(F(k+1, 10**12)), "enclosure")
        print("Valley", (1, 3)[j], "probability threshold in", k, k+1, "times 10^-12")
    for e in map(F, ("0", ".001", ".005", ".01", ".05", ".1")):
        print("swap probability", e, "strict changes", events(e)[1])


if __name__ == "__main__":
    main()
