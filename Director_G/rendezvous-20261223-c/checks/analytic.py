"""A single analytic comparison with at least eight reversals.
Exact signs for unsmoothed strips with a uniform bound on smoothing error.
"""
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from law import LINES, H, W, ONE, at, hinge, require, grid
from curves import chi


def integral(z, a, b):
    pts = sorted({a, b} | {at(l, z) for l in LINES if a < at(l, z) < b})
    return sum((r-s)*(hinge(z, s)+hinge(z, r))/2 for s, r in grid(pts))


def main():
    probes = [F(1, 10**(6+3*j)) for j in range(9)]
    strips = [(z*F(63, 100000), z*F(655, 100000)) for z in probes[1::2]]
    height, width = F(7, 5), F(1, 10**40)
    require(all(a > v for (a, b), (u, v) in grid(strips)), "disjoint strips")
    print("j, z, reduced step gap, analytic smoothing error bound")
    for j, z in enumerate(probes):
        require(max(abs(at(l, z)) for l in LINES) < F(1, 100), "support")
        base = (chi(H, z)-chi(W, z))/2
        gap = base+height*sum(integral(z, a/z, b/z) for a, b in strips)
        error = F(1, 50)*2*len(strips)*height*width/z
        require((-1)**j*gap-error > F(1, 10**7), "analytic sign margin")
        print(j, z, f"{float(gap):+.9g}", f"{float(error):.4g}")
    print("PASS 8 or more strict sign changes for one analytic f, 1 <= f'' <= 12/5")
    print("Displayed values are divided by z^2. At the final probe z^2 = 10^-60.")


if __name__ == "__main__":
    main()
