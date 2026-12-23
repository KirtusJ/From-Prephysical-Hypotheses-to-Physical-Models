"""All finite tests use integer or rational arithmetic. No sampled-time sign inference."""
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from law import (PI, H, W, LINES, ZERO, ONE, at, cuts, grid, heights, hinge,
                 partition, require, gap, strict_roots)


def areas(z):
    """Integrate positive and negative parts of the six-knot hinge difference."""
    axis = sorted(set(at(l, z) for l in LINES))
    above = below = ZERO
    for l, r in grid(axis):
        a, b = sorted((hinge(z, l), hinge(z, r)))
        if a >= 0:
            above += (r-l)*(a+b)/2
        elif b <= 0:
            below -= (r-l)*(a+b)/2
        else:
            above += (r-l)*b*b/(2*(b-a))
            below += (r-l)*a*a/(2*(b-a))
    return above, below


def chi(q, z):
    return sum(at(l, z)**2/p for l, p in zip(q, PI))


def bern(fun, l, r):
    left, right = fun(l), fun(r)
    middle = 2*fun((l+r)/2)-(left+right)/2
    for t in (F(1, 3), F(3, 5)):
        val = (1-t)**2*left+2*t*(1-t)*middle+t*t*right
        require(val == fun((1-t)*l+t*r), "quadratic replay")
    return left, middle, right


def difference(z, K):
    p, n = areas(z)
    return p-K*n


def sign(x):
    return "+" if x > 0 else "-" if x < 0 else "."


def linear(h):
    return tuple(at(l, h) for l in LINES)


def main():
    pts = partition()
    require(len(cuts(LINES)) == 10 and len(pts) == 12, "cell decomposition")
    knots = sorted({ZERO, ONE} | {-a/b for a, b in H+W if b and 0 < -a/b < 1})
    critical = max(strict_roots(gap, knots))
    require(critical == F(378914443729186976, 7493313540996901135), "boundary")
    require(critical in pts and critical < F(51, 1000), "grid")
    p0, n0 = areas(ZERO)
    require(p0 > n0 > 0, "nondegenerate tail")
    K = p0/n0
    print("First TV crossing in z", critical)
    print("P(0)", p0, "N(0)", n0)
    print("Exact curvature threshold", K, f"{float(K):.12f}")
    print("Each row: left endpoint z, decimal, signs AT endpoint, then signs INSIDE next cell")
    print("Order H1,H2,H3,W1,W2,W3. Dot = zero. At z=0 these are scaled limits.")
    for z in pts:
        a, b = areas(z)
        require(2*(a-b) == chi(H, z)-chi(W, z) > 0, "quadratic identity")
        if z < critical:
            require(heights(z)[1] < 0, "strict negative at hot coordinate 2")
        else:
            require(min(heights(z)) >= 0, "dominance")
    for l, r in grid(pts):
        mid = (l+r)/2
        for j, val in enumerate(heights(mid)):
            require(2*val == heights(l)[j]+heights(r)[j], "height linearity")
            require(heights(l)[j]*heights(r)[j] >= 0, "no lost hinge root")
        print(l, f"{float(l):.10f}", "".join(map(sign, heights(l))),
              "".join(map(sign, heights(mid))))
        c0, c1, c2 = bern(lambda z: difference(z, K), l, r)
        require(c0 >= 0 and c1 > 0 and c2 > 0 and (c0 == 0) == (l == 0),
                "Bernstein positivity")
        print("  quadratic coefficient signs", sign(c0), sign(c1), sign(c2))
    print(ONE, "1.0000000000", "".join(map(sign, heights(ONE))), "end")
    # Endpoint bounds on affine U suffice on the entire late range.
    for z in (ZERO, F(51, 1000)):
        require(max(map(abs, linear(z)))*F(51, 1000) < F(1, 500), "likelihood band")
    require(F(501, 499)**211 < K < F(501, 499)**212, "power band")
    # The smooth counterexample only uses z <= 1/10000.
    require(all(at(l, ZERO)*at(l, F(1, 10000)) > 0 for l in LINES), "unchanged low signs")
    for z in (ZERO, F(1, 10000)):
        h = linear(z)
        require(max(map(abs, h)) < F(1, 100), "support")
        require(max(h[:3]+h[4:]) < F(6, 1000) and F(61, 10000) < h[3] < F(66, 10000),
                "one warm coordinate at the negative probe")
        require(min(map(abs, h)) > F(1, 10000), "no low-probe bends")
        for t in (ZERO, F(1, 10000)):
            require(hinge(z, t) > F(1, 10000), "positive rectangle")
        for t in (F(6, 1000), F(61, 10000)):
            require(hinge(z, t) < -F(1, 10000), "negative rectangle")
    require(all(abs(b) < 1 for a, b in LINES) and LINES[3][1] > 0, "slope bounds")
    print("PASS dominance boundary, sharp curvature constant and local rectangles")


if __name__ == "__main__":
    main()
