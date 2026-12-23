"""Single-microstate Gibbs example, using exact polynomial semigroup entries."""
from fractions import Fraction as F
from pathlib import Path
from itertools import chain
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from three import I, act, check, tv, validate


def law(j):
    w = [a**j for a in (23, 26, 21)]
    return tuple(F(x, sum(w)) for x in w)


PI, X, Y = law(5), law(1), law(2)
V = -16, 59, -43
W = sum(V[i]**2/PI[i] for i in I)
P = [[V[i]*V[j]/(PI[j]*W) for j in I] for i in I]
Q = [[PI[i]-int(i == j)-P[i][j] for j in I] for i in I]
PROBES = (F(1, 2), F(1, 20), F(1, 96), F(1, 144), F(1, 400))


def reduced(x, z):
    w = act(P, x)
    return tuple(x[i]-PI[i]+(z-1)*w[i] for i in I)


def delta(z):
    return tv(reduced(X, z))-tv(reduced(Y, z))


def main():
    # Q has two prescribed eigenmodes, and P projects onto the fast one.
    u = reduced(X, F(0))
    validate(Q, PI, u, V, 1, 2)
    check(act(P, u) == act(P, PI) == (0, 0, 0) and act(P, V) == V, "projector")
    print("equilibrium, hotter and warmer")
    for x in (PI, X, Y):
        print(*x)
    print("generator, by rows")
    for row in Q:
        print(*row)
    knots = set()
    for x in (X, Y):
        for intercept, slope in zip(reduced(x, F(0)), act(P, x)):
            check(slope != 0, "active coordinate")
            root = -intercept/slope
            if 0 < root < 1:
                knots.add(root)
    check(len(knots) == 3, "three distinct bends")
    bounds = sorted(knots | {F(0), F(1)})
    roots = []
    for a, b in zip(bounds, bounds[1:]):
        left, right = delta(a), delta(b)
        check(left*right < 0, "opposite ends")
        root = a-(b-a)*left/(right-left)
        check(a < root < b and delta(root) == 0, "interior crossing")
        check(all(chain(reduced(X, root), reduced(Y, root))), "both smooth")
        roots.append(root)
    print("z = exp(-t) roots in time order")
    for z in reversed(roots):
        print(z, f"{float(z):.12f}")
    print("z, TV gap, numerical display")
    last = [tv(tuple(x[i]-PI[i] for i in I)) for x in (X, Y)]
    check(last[0] > last[1], "initial order")
    for j, z in enumerate(PROBES):
        D = [tv(reduced(x, z))*z for x in (X, Y)]
        check(all(a > b > 0 for a, b in zip(last, D)), "strict contraction")
        last = D
        gap = D[0]-D[1]
        print(z, gap, f"{float(gap):.11g}")
        check((-1)**j*gap > F(1, 10**7), "strict margin")
    print("PASS four simple reversals with two hotter Gibbs laws")


if __name__ == "__main__":
    main()
