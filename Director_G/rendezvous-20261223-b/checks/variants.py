"""Exact checks on the symmetric proposal, a threshold error and a rate error."""
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from three import I, check, segments, validate


def generator(pi, v, a, b):
    w = sum(v[i]**2/pi[i] for i in I)
    return [[a*(pi[i]-int(i == j))-(b-a)*v[i]*v[j]/(pi[j]*w)
             for j in I] for i in I]


def main():
    pi = tuple(F(t, 9) for t in (1, 4, 4))
    u, v = (1, 1, -2), (1, -2, 1)
    q = generator(pi, v, 2, 3)
    validate(q, pi, u, v, 2, 3)
    rows, gap = segments(u, v, F(63, 100), F(1), F(3))
    check([row[-1] for row in rows] == [F(74, 163), F(26, 37), F(37, 26), F(163, 74)],
          "variant roots")
    print("Symmetric variant", *(row[-1] for row in rows))
    check(generator(pi, v, 1, 2)[0][2] == 0, "edge boundary")
    check(generator(pi, v, 1, F(201, 100))[0][2] < 0, "rate excess")
    print("Rate ratio 2 closes one edge. 201/100 makes it negative.")
    u, v = (10, -1, -9), (-1, 10, -9)
    rows, gap = segments(u, v, F(6, 5), F(1), F(20))
    check(sum(row[-1] is not None for row in rows) == 2, "threshold counterexample")
    check(all(gap(s) for s in (0, F(1, 10), 1, 10, 20)), "no knot ties")
    print("Threshold 6/5 between valley and central peak gives only two crossings.")
    pi = tuple(F(t, 459) for t in (106, 265, 88))
    u, v = (5, -1, -4), (-9, 20, -11)
    validate(generator(pi, v, 2, 3), pi, u, v, 2, 3)
    check(F(5, 2)**5 > F(265, 88)**4, "positive derivative condition")
    check(F(5, 2)-F(1, 5)-F(4, 5)*F(265, 88) < 0, "opposite endpoint")
    print("Perturbative proposal: geometry and two endpoint conditions pass.")


if __name__ == "__main__":
    main()
