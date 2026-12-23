"""Sharp-limit construction. Signs, bounds and generators use rational arithmetic.
Only the displayed time attenuation and scaled margin use floating point.
"""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from math import exp, log
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from three import I, check, validate, segments


def instance(weights, n):
    # n -> infinity along r = n^4. Delta = 1/n leaves O(delta) slack.
    p1, p2, p3 = pi = tuple(F(j, sum(weights)) for j in weights)
    check(p2 <= p3, "label order")
    r, delta = n**4, F(1, n)
    x, L = p2/(p2+p3), p1*(p2+p3)/p2
    y, B = (2-delta)*x, (1-delta)*L/r
    A = (1-(1+p3/p1)*B)/(1-B+p3/p2)
    C = 1-x*B
    k = (1-y*B)/C
    s0 = (1+2*delta)/B
    eps = (1-delta)*p3/s0
    d = (1-A)/(1-B)
    u, v = (F(1), -A, A-1), (-B, F(1), B-1)
    w = sum(v[i]*v[i]/pi[i] for i in I)
    Q = [[pi[i]-int(i == j)-(r-1)*v[i]*v[j]/(w*pi[j]) for j in I] for i in I]
    validate(Q, pi, u, v, 1, r)
    X = [pi[i]+eps*(u[i]+s0*v[i]) for i in I]
    Y = [pi[i]-eps*C*(u[i]-k*s0*v[i]) for i in I]
    check(sum(X) == sum(Y) == 1 and min(X+Y) > 0, "two positive preparations")
    rows, gap = segments(u, v, C, k, s0)
    probes = [(1+delta)/B, 1/B, d/k, A, B]
    check(all(t > s for t, s in zip([s0]+probes, probes)), "time ordering")
    check(len(rows) == 4 and all(row[-1] for row in rows), "four interior roots")
    vals = [eps*(-1)**i*gap(s) for i, s in enumerate(probes)]
    check(min(vals) > 0, "alternating signs")
    check(eps <= p3*B/(1-A*B), "initial positivity bound")
    check(min(vals) < eps*A*B, "first two pieces bound")
    check(B*(r-1) <= p1*(p1+p3)*w, "large rate bound")
    target = p3*x*L**2
    # This display does not certify the limit. It includes the slow exponential.
    factor = min(float(z*r*r/target)*exp(log(float(s/s0))/(r-1))
                 for z, s in zip(vals, probes))
    return target, factor


def main():
    print("weights, sharp constant for labels, normalized margin at n=50,500,5000")
    count = 0
    for triple in [(1, 1, 1), (1, 4, 4), (1, 2, 3), (1, 1, 50), (2, 7, 25)]:
        best = F(0)
        for weights in sorted(set(permutations(triple))):
            if weights[1] > weights[2]:
                continue
            values = []
            for n in (50, 500, 5000):
                target, factor = instance(weights, n)
                values.append(f"{factor:.6f}")
                count += 1
            best = max(target, best)
            print(weights, target, *values)
        a, b, c = (F(z, sum(triple)) for z in sorted(triple))
        check(best == c*c*b*(a+b)/a, "best permutation")
    print("PASS", count, "exact constructions. Displayed ratios are numerical.")


if __name__ == "__main__":
    main()
