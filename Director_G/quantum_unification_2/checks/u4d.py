"""Sharp degree bounds for pairings with norm-two lattice vectors.

Run with Python 3.11+ and the standard library. This file derives the
finite tail from U4A, verifies linear certificates for every root
projection, enumerates integral realizations in the high tail as a
different check, and matches the PCP-OS results and Lean receipt.
"""
import sys
from fractions import Fraction as F
from itertools import product, combinations
from math import isqrt, lcm
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from evidence import need, payload, formal
sys.path.insert(0, str(here.parent / 'reviews' / 'U4A'))
import verify as v
from verify import dot

A = (2, 2, 62, -1, -6, -5)
B = (4, 6, 26, -4, -2, -5)
H = (2, 6, 42, -3, 4, -13)
SPECIAL = {(A, (0, 1, -4)): F(67), (B, (0, 0, 1)): F(141, 2)}


def selected():
    # Independently of the logs, recompute the U4A enumeration and
    # both necessary lists, allowing all ranks in the upstream bound.
    result, equality = [], set()
    n = 0
    for g in v.grams():
        d = v.det(g)
        need(d >= 0, "indefinite")
        k, bound = v.upper(g, d)
        h = v.equality(g, k, d)
        if h and sum(h[:4]) % 8 == 0 and h[3] >= 1922:
            equality.add(h)
        if bound >= 2178:
            n += 1
            p, q, r, a, b, c = g
            m = p*q - a*a
            need((k == 3 and d in (4, 6)) or (k == 2 and m == 3), "saturation")
            if p != q or b <= c:
                result.append((g, bound))
    need(equality == {(2, 6, 42, 2070, -3, 4, -13)}, "equality tail")
    need(n == 13 and len(result) == 9, "high tail")
    return sorted(result)


def span(n):
    h = isqrt(n)
    return range(-h, h+1)


def sr(a, b, h):
    """All integers n with (a*n+b)^2 <= h and a > 0."""
    need(a > 0, "coefficient")
    if h < 0:
        return range(0)
    z = isqrt(h)
    return range(-((z+b)//a), (z-b)//a+1)


def dual(g):
    """Integral pairings z whose projection has squared length <= 2."""
    p, q, r, a, b, c = g
    d, m = v.det(g), p*q-a*a
    for i, j in product(span(2*p), span(2*q)):
        f = q*i*i-2*a*i*j+p*j*j
        if f > 2*m:
            continue
        u = i*(q*b-a*c)+j*(p*c-a*b)
        for k in sr(m, -u, d*(2*m-f)):
            yield i, j, k


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return b*f-c*e, c*d-a*f, a*e-b*d


def multiplier(matrix, z):
    a, b, c = matrix
    adj = (cross(b, c), cross(c, a), cross(a, b))
    d = dot(a, adj[0])
    if d:
        return tuple(F(dot(z, x), d) for x in adj)


def planes(g):
    p, q, r, a, b, c = g
    if v.det(g):
        box = [((-1, 0, 0), -1), ((0, -1, 0), -1), ((0, 0, -1), -1),
               ((1, -1, -1), 0), ((-1, 1, -1), 0), ((-1, -1, 1), 0)]
    else:
        box = [((0, 0, 1), 0), ((0, 0, -1), 0)]
    return box + [((p+a, a+q, b+c), 12+a), ((p+b, a+c, b+r), 12+b),
                  ((a+b, q+c, c+r), 12+c)]


def certificates(g):
    rows, limits = zip(*planes(g))
    for z in dual(g):
        if not any(z):
            continue
        best = None
        for idx in combinations(range(len(rows)), 3):
            mat = [rows[i] for i in idx]
            lam = multiplier(mat, z)
            if lam is not None and min(lam) >= 0:
                ans = (dot([limits[i] for i in idx], lam), idx, lam)
                if best is None or ans < best:
                    best = ans
        need(best is not None, (g, z))
        cut, idx, lam = best
        den = lcm(*(m.denominator for m in lam))
        nums = [int(m*den) for m in lam]
        # Compare both sides directly in integers. No reliance on LP software.
        need(den > 0 and min(nums) >= 0, "negative multiplier")
        for i in range(3):
            need(den*z[i] == dot(nums, [rows[t][i] for t in idx]), "normal")
        need(den*cut == dot(nums, [limits[t] for t in idx]), "cut")
        if (g, z) in SPECIAL:
            need(cut == SPECIAL[g, z] and idx == (6, 7, 8), "exceptional cuts")
        else:
            need(cut <= 62, "omitted projection")
        yield z, cut, idx, den, nums


def check_lp(groups):
    total, special = 0, {}
    for g, _ in groups:
        certs = list(certificates(g))
        need(len(certs) == len(set(dual(g)))-1, "projection coverage")
        top = max(cut for z, cut, *_ in certs)
        print(g, len(certs), "largest certified linear bound", top)
        for z, cut, idx, den, nums in certs:
            total += 1
            if cut > 62:
                special[g, z] = cut
                norm = dot(z, [dot(row, z) for row in v.adjugate(g)])
                need(norm == 2*v.det(g), "unique root in the span")
                print("  exceptional", z, "nonnegative multipliers", nums, "/", den)
    need(special == SPECIAL, "two exceptions")
    print("Verified", total, "signed linear bounds")

def rows(g, mmax):
    # Complete the primal square. In rank two use P and Q only.
    p, q, r, a, b, c = g
    d = v.det(g)
    m = p*q-a*a
    if d:
        for k in span(m*mmax//d):
            for j in sr(m, (p*c-a*b)*k, p*(m*mmax-d*k*k)):
                t = mmax-q*j*j-r*k*k-2*c*j*k
                for i in sr(p, a*j+b*k, p*t+(a*j+b*k)**2):
                    yield i, j, k
    else:
        for j in span(p*mmax//m):
            for i in sr(p, a*j, p*mmax-m*j*j):
                yield i, j, 0


def high(g, limit, last):
    p, q, r, a, b, c = g
    d = v.det(g)
    m = p*q-a*a
    u, w = q*b-a*c, p*c-a*b
    if not d:
        need(u % m == w % m == 0, "rank two")
    for i, j, k in rows(g, limit):
        x, y, z = p*i+a*j+b*k, a*i+q*j+c*k, b*i+c*j+r*k
        n = x*i+y*j+z*k
        if n < (1922 if last else 2178):
            continue
        need(n <= limit and n % 2 == 0, "even")
        if x+y > 12+a or x+z > 12+b or y+z > 12+c:
            continue
        if d:
            if min(i, j, k) <= 0 or 2*max(i, j, k) > i+j+k:
                continue
            parity = all(h % 2 for h in (i, j, k))
        else:
            # Deliberately omit the slope test in this outer bound.
            parity = (i-1-u//m) % 2 == 0 and (j-1-w//m) % 2 == 0
        eq = x+y == 12+a and x+z == 12+b and y+z == 12+c and a+b+c == -12
        if last and not (eq and parity):
            continue
        yield (i, j, k), n, parity, eq


def records(index, g, limit):
    roots = list(dual(g))
    results, large = [], []
    for xyz, n, parity, eq in high(g, limit, index == 9):
        best = 0
        for z in roots:
            value = dot(xyz, z)
            best = max(best, value)
            if value >= 66:
                need(not parity and (g, z) in SPECIAL and value <= 68, "exception")
                need(value != 68 or not eq, "saturated")
                if value % 2 == 0:
                    need((sum(z)-value) % 2 == 1, "odd singleton block")
                large.append((2, index, value, *xyz, n, *z))
        results.append((n, parity, eq, best))
    yield from large
    yield (1, index, *g, limit, len(roots), len(results),
           sum(z[1] for z in results), sum(z[2] for z in results), len(large),
           max([0]+[z[3] for z in results]), max([0]+[z[3] for z in results if z[1]]),
           sum(z[0] for z in results))


def e8_twice(t):
    # Input is twice a vector. E8=D8 union (D8+(1/2,...,1/2)).
    return len(t) == 8 and len({k % 2 for k in t}) == 1 and sum(t) % 4 == 0


def witness(cols, h, u, wanted):
    result = v.data(cols, h)
    colsum = tuple(map(sum, zip(*cols)))+(0,)*4
    need(sum(u) == 0 and dot(u, u) == 2, "root")
    need(all(e8_twice(tuple(2*k for k in row)+(0,)*4) for row in (*cols, u)), "lattice")
    z = tuple(dot(u, row) for row in cols)
    par = e8_twice(colsum)
    eq = result[4:] == (24,)*4
    need((z, par, eq) == wanted, (z, par, eq))
    print("witness", z, "Chern pairings", result[4:], "torus", par, "total", colsum)
    return colsum


def examples():
    a = ((1,-1,0,0), (0,1,-1,0), (-6,0,5,1))
    b = ((1,1,-1,-1), (-2,0,1,1), (3,-4,0,1))
    h = ((1,-1,0,0), (-1,2,-1,0), (0,-4,5,-1))
    w = (0,0,-1,1)
    witness((*b, (2,-6,36,-32)), (278,242,68,1), w, ((0,0,1,-68), False, False))
    ell = witness((*a, (10,15,21,-46)), (266,251,46,1), w, ((0,1,-4,-67), False, True))
    witness((*a, (9,16,20,-45)), (261,245,45,1), w, ((0,1,-4,-65), True, False))
    witness((*h, (-24,-11,-2,37)), (207,183,37,1), (1,0,0,-1), ((1,-1,1,-61), True, True))
    # Commutator of the two group lifts is trivial after compensation.
    r = (0,0,0,0,1,1,0,0)
    s = (0,0,0,0,0,0,1,1)
    for v0 in (r, s):
        need(dot(v0,v0) == 2 and not any(v0[:4]) and e8_twice(tuple(2*k for k in v0)), "root")
    need(dot(r, s) == 0, "orthogonal")
    need(e8_twice(tuple(i-j-k for i,j,k in zip(ell,r,s))), "central sign")
    need(not e8_twice(tuple(i-j for i,j in zip(ell,r))), "one root does not suffice")
    # An odd lattice extension changes the answer to the parity question.
    z = tuple(x+y for x,y in zip(a[0],a[2]))
    need(dot(z,z) == 52 and all(dot(z,t) % 2 == 0 for t in a), "index two")
    need(all((x-y) % 2 == 0 for x,y in zip(ell[:4],z)), "odd lift")


def main():
    groups = selected()
    check_lp(groups)
    examples()
    expected = [r for i, (g,m) in enumerate(groups+[(H,2070)]) for r in records(i,g,m)]
    rows = [tuple(map(int, r.split())) for r in payload("U4D_Charges")]
    need(sorted(rows) == sorted(expected) and len(rows) == 15, "guest mismatch")
    need(sum(r[0] == 2 for r in rows) == 5, "high oriented classes")
    need([r[-3] for r in rows if r[0] == 1 and r[1] == 9] == [61], "tight parity")
    names = formal("RootLift", "U4D")
    need(names == "even_saturation lift68 lift67 third_column pairing_thresholds primal_square dual_square dual_bound exception_parity".split(), "Lean")
    print("PASS U4D. Root bounds 68, 67, 65 and 61. Checked 15 guest rows and 9 Lean records.")


if __name__ == "__main__":
    main()
