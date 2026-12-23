"""Construct and check four smooth crossings with prescribed law and rates."""
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from three import I, check, segments, validate


def build(weights, slow, fast):
    # Inputs are positive integers or rationals. Relabel the coordinates so p2 <= p3.
    order = sorted(I, key=weights.__getitem__)
    pi = tuple(F(weights[i], sum(weights)) for i in order)
    p1, p2, p3 = pi
    a, b = F(slow), F(fast)
    check(p1 > 0 and 0 < a < b, "input")
    B = min(F(1, 2), p1/(p1+p3), a*p1*p3/((b-a)*p2))/2
    A = (1-B-p3*B/p1)/(1-B+p3/p2)
    u, v = (F(1), -A, A-1), (-B, F(1), B-1)
    check(0 < A < 1 and 0 < B < 1, "shape")
    check(sum(u[i]*v[i]/pi[i] for i in I) == 0, "weighted orthogonality")
    norm = sum(v[i]**2/pi[i] for i in I)
    Q = [[a*(pi[i]-int(i == j))-(b-a)*v[i]*v[j]/(pi[j]*norm)
          for j in I] for i in I]
    validate(Q, pi, u, v, a, b)
    d = (1-A)/(1-B)
    check(A < d < 1/B, "interlacing")
    valley = (1-A*B)/(1+A*B)
    peak = 2*(1-A)*(1-B)/(1-A*B)
    C = (valley + min(peak, 1))/2
    check(0 < valley < C < min(peak, 1), "threshold")
    end = 2*max(1/B, A*(1+C)/(1-C))
    eps = p1/(2*(1+end))
    for scale, sign in [(eps, 1), (eps*C, -1)]:
        x = [pi[i]+scale*(u[i]+sign*end*v[i]) for i in I]
        check(sum(x) == 1 and min(x) > 0, "physical preparation")
    rows, gap = segments(u, v, C, F(1), end)
    check(len(rows) == 4, "number of cells")
    for i, s in enumerate([0, A, d, 1/B, end]):
        check((-1)**i * gap(s) > 0, "signed gap")
    for lo, hi, _, slope, z in rows:
        check(slope and z is not None and lo < z < hi and not gap(z), "smooth tie")
    return order, pi, Q, rows


if __name__ == "__main__":
    laws = set()
    for v in [(1, 1, 1), (1, 1, 2), (1, 4, 4), (1, 2, 3), (1, 3, 10000),
              (1, 10**20, 10**40), (10**8-1, 10**8, 10**8+1)]:
        laws.update(permutations(v))
    rates = [(1, 2), (2, 3), (1, 10**12), (10**12, 10**12+1),
             (F(1, 3), F(1, 2)), (F(1, 10**8), 1)]
    n = 0
    for law, (a, b) in product(sorted(laws), rates):
        build(law, a, b)
        n += 1
    print("PASS", n, "settings,", len(laws), "ordered weight triples,", len(rates), "rate pairs")
    print("Label permutations count as settings, not independent laws.")
    print("Rational simple roots checked:", 4*n)
