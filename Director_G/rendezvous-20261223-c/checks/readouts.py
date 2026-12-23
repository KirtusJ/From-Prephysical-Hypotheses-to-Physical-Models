"""Absolute and signed scalar readouts with rational enclosures of log energy."""
import sys
from fractions import Fraction as F
from math import log
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from law import (I, X, Y, PI, H, W, Q, WEIGHTS, ZERO, ONE, gap, at, grid,
                 strict_roots, require, check_chain)


def log_energy(w, n=12):
    # log(26/w) = 2 atanh((26-w)/(26+w)), enough because additive constants cancel.
    x = F(26-w, 26+w)
    lo = 2*sum(x**(2*k+1)/(2*k+1) for k in range(n))
    return lo, lo+2*x**(2*n+1)/((2*n+1)*(1-x*x))


def expectation(B, coefficients):
    lows, highs = [], []
    for j in (0, 1):
        vals = [[q * c[j] for q in interval] for c, interval in zip(coefficients, B)]
        lows.append(sum(map(min, vals)))
        highs.append(sum(map(max, vals)))
    return list(zip(lows, highs))


def energy():
    B = [log_energy(w) for w in WEIGHTS]
    ends = []
    for name, op in [("hot", 0), ("warm", None), ("difference", -1), ("sum", 1)]:
        terms = W if op is None else [
            tuple(a+op*b for a, b in zip(h, w)) for h, w in zip(H, W)]
        (al, ah), (bl, bh) = expectation(B, terms)
        require(bl > 0 and al+bl > 0, "positive slopes and start")
        if name == "warm":
            require(al > 0, "warm side")
            print("Warm mean energy always above equilibrium at finite times")
            continue
        require(ah < 0, "negative late sign")
        lo, hi = -ah/bh, -al/bl
        require(0 < lo < hi < 1 and hi-lo < F(1, 10**19), "energy root enclosure")
        floor = lo*10**15 // 1
        require(hi*10**15 < floor+1, "displayed bracket")
        print(name, "z root between", floor, "and", floor+1, "times 10^-15",
              "t approx", f"{-log(float(lo)):.8f}")
        ends.append((lo, hi))
    require(ends[1][0] > ends[0][1] and ends[0][0] > ends[2][1], "energy ordering")


def main():
    check_chain(Q)
    require(all(sum(p) == 1 and min(p)>0 for p in (X, Y, PI)), "Gibbs laws")
    print("Smallest off-diagonal", min(Q[i][j] for i in I for j in I if i != j))
    for n in (1, 2, 25, 50, 125, 500):
        z = F(1, n)
        x = gap(z)*z
        print("Independent probe z=1/"+str(n), f"{float(x):+.12g}")
        require((x < 0) == (n in (25, 125)) and abs(x) > F(1, 10**7), "independent probe")
    pts = sorted({ZERO, ONE} | {-a/b for a, b in H+W if b and 0 < -a/b < 1})
    roots = strict_roots(gap, pts)
    require(len(roots) == 4 and len(pts) == 5, "four cells")
    for z in reversed(roots):
        require(not gap(z) and all(at(l, z) for l in H+W), "smooth root")
        print("TV", z, "t approx", f"{-log(float(z)):.8f}")
    for j, (a, b) in enumerate(zip(H, W)):
        roots = []
        for sign in (-1, 1):
            l = tuple(u+sign*v for u, v in zip(a, b))
            require(l[1] != 0, "nonconstant factor")
            z = -l[0]/l[1]
            if 0 < z < 1:
                roots.append(z)
        require(len(set(roots)) == len(roots) == (2, 2, 0)[j], "binary sensor")
        app = [f"{-log(float(z)):.8f}" for z in sorted(roots, reverse=True)]
        print("Isolate state", j+1, "changes", len(roots), "t approx", *app)
    energy()
    print("PASS thermal dynamics, strict roots, detectors and energy enclosures")


if __name__ == "__main__":
    main()
