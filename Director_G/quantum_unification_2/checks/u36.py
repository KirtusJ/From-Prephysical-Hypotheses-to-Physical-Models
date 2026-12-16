"""Exact local cone checks for U36, with a coordinate curvature reconstruction."""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import formal, need, payload

R = range(6)
PAIRS = list(combinations(R, 2))


def coordinate_curvature():
    # Coordinates r, psi, theta_1, phi_1, theta_2, phi_2 at r=1, both
    # theta=pi/2. Store each entry as (value, first jet, second jet).
    # dpsi + cos(theta_1) dphi_1 + cos(theta_2) dphi_2 gives the only
    # nonconstant terms besides r^2 and the two sin^2 factors.
    g = [Q(1), Q(1, 9)] + [Q(1, 6)] * 4
    first, second = {}, {}
    for a in R[1:]:
        first[0, a, a] = second[0, 0, a, a] = 2*g[a]
    for i in (2, 4):
        for a, b in [(1, i+1), (i+1, 1)]:
            first[i, a, b] = -Q(1, 9)
            second[i, 0, a, b] = second[0, i, a, b] = -Q(2, 9)
        second[i, i, i+1, i+1] = Q(2, 9) - Q(1, 3)
        second[i, 6-i, 3, 5] = second[i, 6-i, 5, 3] = Q(1, 9)

    def dg(i, a, b, *ds):
        return (second if ds else first).get((*ds, i, a, b), Q(0))

    def gamma(i, j, k, *ds):
        return (dg(i, j, k, *ds) + dg(j, i, k, *ds) - dg(k, i, j, *ds))/2

    def term(i, j, k, l):
        return gamma(j, l, k, i) - sum(gamma(j, l, a)*gamma(i, k, a)/g[a] for a in R)

    def curv(i, j, k, l):
        raw = term(i, j, k, l) - term(j, i, k, l)
        if min(i, j, k, l) < 2:
            need(raw == 0, 'radial and vertical curvature')
        return raw*36  # four orthonormal horizontal factors sqrt(6)

    t = {(i, j, k, l): curv(i, j, k, l) for (i, j), (k, l) in product(PAIRS, repeat=2)}
    need(all(v.denominator == 1 for v in t.values()), 'curvature scale')
    p = [(i, j) for i, j in PAIRS if i >= 2]
    a = [[int(t[x+y]) for y in p] for x in p]
    ric = [[sum(t[tuple(sorted((k, i))) + tuple(sorted((k, j)))] *
                (1 if (k < i) == (k < j) else -1)
                for k in R if k not in (i, j)) for j in R] for i in R]
    norm = sum(v*v for v in t.values())
    n3 = sum(a[i][j]*a[j][k]*a[k][i] for i, j, k in product(R, repeat=3))
    need(not any(any(x) for x in ric) and norm == 24 and n3 == 48, 'cone Ricci or norm')
    return [[1, n] + row for n, row in enumerate(a)] + [[2, 0, norm, 4*norm, n3]]


def modes():
    # Reconstruct using contractions rather than the C coefficient
    # arrays. Write the three contact moment coefficients in each sphere
    # as a vector resolved into pole and transverse directions.
    def data(k):
        m = k % 7
        slope = -4 if k >= 7 else 2
        a = int(m == 3)
        b = int(m == 6)
        mu = int(m == 0) + Q(a+b, 3)
        # Radial/Reeb, W1, W2. The transverse energy consists of
        # w^2 |u|^2 + |d mu|^2, with |u|^2=1/6, |d mu|^2=2/3.
        return slope, (slope * mu, 2*a-2*mu, 2*b-2*mu), m if m % 3 else 0

    def pairing(i, j):
        r, a, u = data(i)
        s, b, v = data(j)
        e = sum(x*y for x, y in zip(a, b)) + (Q(r*s + 4, 6) if u and u == v else 0)
        return e*18**2

    rows = []
    for k in range(14):
        w, (rad, a, b), u = data(k)
        trace = 18*6*(-rad+a+b)
        n = Q(2*(w-2)**2, 6)*18**2 if u else 0
        row = [3, k, trace, n, *(pairing(k, i) for i in range(8))]
        need(all(x == int(x) for x in row), 'frame scale')
        rows.append(list(map(int, row)))
    # Independent adverse cuts. The Reeb mode of positive weight fails
    # the trace test. A negative lifted rotation fails type or trace.
    need(rows[0][2] and all(r[2] or r[3] for r in rows[8:]), 'primitive exclusions')
    need(all(not (r[2] or r[3]) for r in rows[1:8]), 'allowed modes')
    need(sum(pairing(i, i) for i in (1, 2, 3)) == 18**2 * Q(16, 3), 'triple energy')
    need(pairing(3, 6) == -18**2 * Q(4, 3) and pairing(7, 6) == -18**2*4, 'mixed terms')
    return rows


def cuts():
    d = 10**12
    # The C code bisects the cubic in b-a. These brackets instead
    # start from the Lean bounds for the relative error.
    x, y = [(3 * (1 + Q(n, 10**14)) * d/2) for n in (31937160085048, 31937160085049)]
    left, right = x//1, y//1+1

    def sign(t):
        g = (3 + 3*t) / 2
        return 2*g**3 + 24*g - 63

    need(sign(Q(2*left-3*d,3*d)) < 0 < sign(Q(2*right-3*d,3*d)), 'strict cut brackets')
    need(right == left + 1, 'consecutive')
    return [[4, d, left, right, 2*left-3*d, 2*right-3*d, 3*d]]


def main():
    count = len(formal('ConeEnergy', 'U36'))
    rows = coordinate_curvature() + modes() + cuts()
    need(payload('U36_Cone') == [' '.join(map(str, r)) for r in rows], 'cone evidence')
    print('PASS U36.', len(rows), 'guest rows and', count, 'recorded Lean declarations.')


if __name__ == '__main__':
    main()
