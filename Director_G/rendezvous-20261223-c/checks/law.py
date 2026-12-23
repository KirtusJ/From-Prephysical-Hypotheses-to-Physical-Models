"""Recover both laws from the generator. All decision arithmetic is rational."""
from fractions import Fraction as F
from itertools import combinations
from math import log

I = range(3)
ZERO = F(0)
ONE = F(1)
WEIGHTS = (23, 26, 21)
V = (-16, 59, -43)


def require(b, why):
    if not b:
        raise ValueError(why)


def gibbs(j):
    w = [i**j for i in WEIGHTS]
    return tuple(F(i, sum(w)) for i in w)


X, Y, PI = map(gibbs, (1, 2, 5))


def matrix(f):
    return tuple(tuple(f(i, j) for j in I) for i in I)


def act(q, x):
    return tuple(sum(q[i][j]*x[j] for j in I) for i in I)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def check_chain(q):
    for j in I:
        require(sum(q[i][j] for i in I) == 0, "conservation")
        for i in I:
            require(i == j or q[i][j] > 0, "rate sign")
            require(q[i][j]*PI[j] == q[j][i]*PI[i], "detailed balance")
    require(act(q, PI) == (0, 0, 0), "bath")


def generator():
    # Work with symmetric conductances first, with the diagonal filled by conservation.
    W = sum(x*x/p for x, p in zip(V, PI))
    c = matrix(lambda i, j: PI[i]*PI[j]-V[i]*V[j]/W)
    q = matrix(lambda i, j: (c[i][j] if i != j else -sum(c[k][j] for k in I if k != j))/PI[j])
    require(q == matrix(lambda i, j: PI[i]-int(i == j)-V[i]*V[j]/(W*PI[j])), "definition")
    check_chain(q)
    return q


Q = generator()


def path(x):
    # Determine affine coefficients from the initial displacement and derivative.
    # Check the resulting polynomial against the differential equation identically.
    v = act(Q, x)
    a = tuple(2*(x[i]-PI[i])+v[i] for i in I)
    b = tuple(x[i]-PI[i]-a[i] for i in I)
    require(act(Q, a) == tuple(-t for t in a), "slow coefficient")
    require(act(Q, b) == tuple(-2*t for t in b), "fast coefficient")
    require(tuple(PI[i]+a[i]+b[i] for i in I) == x, "initial condition")
    require(sum(a) == sum(b) == 0, "mass conservation")
    return tuple(zip(a, b))


H, W = map(path, (X, Y))
LINES = tuple((a/p, b/p) for u in (H, W) for (a, b), p in zip(u, PI))


def at(line, z):
    return line[0]+z*line[1]


def gap(z):
    return (sum(abs(at(l, z)) for l in H)-sum(abs(at(l, z)) for l in W))/2


def zero(lo, hi, vl, vh):
    return lo-(hi-lo)*vl/(vh-vl)


def cuts(lines):
    points = {ZERO, ONE}
    for (a, b), (c, d) in combinations(lines, 2):
        if b != d and 0 < (z := (c-a)/(b-d)) < 1:
            points.add(z)
    return sorted(points)


def grid(points):
    return zip(points, points[1:])


def strict_roots(fun, pts):
    return [zero(l, h, fun(l), fun(h)) for l, h in grid(pts) if fun(l)*fun(h) < 0]


def hinge(z, t):
    return sum(p*(max(ZERO, at(a, z)-t)-max(ZERO, at(b, z)-t))
               for p, a, b in zip(PI, LINES[:3], LINES[3:]))


def heights(z):
    return [hinge(z, at(l, z)) for l in LINES]


def partition():
    # Six affine likelihood-ratio slopes order the hinges.
    pts = cuts(LINES)
    allpts = set(pts)
    for j in I:
        for i in [j, j+3]:
            allpts.update(strict_roots(lambda z: heights(z)[i], pts))
    return sorted(allpts)
