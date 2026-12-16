"""Exact H and SU(5) torus characters. Python 3.11+, standard library.

All multiplicities count left-handed Weyl components. We use the group ring
of Z^5 / Z(1,1,1,1,1). Negative coefficients must survive intermediate sums.
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import prod

S5 = tuple(permutations(range(5)))
X = (1, 1, 1, -3, 0)
SWAP = (1, 1, 0, -3, 1)
ZERO = (0,) * 5
RHO = (4, 3, 2, 1, 0)  # differs from the Weyl vector by a constant
UNIT = {ZERO: 1}


def require(test, message):
    if not test:
        raise ValueError(message)


def norm(w):
    t = tuple(w)
    return tuple(x - min(t) for x in t)


def clean(pairs):
    out = Counter()
    for w, c in pairs:
        out[norm(w)] += c
    return {w: n for w, n in sorted(out.items()) if n}


def add(*args):
    return clean((w, a * n) for a, h in args for w, n in h.items())


def dual(h):
    return clean((tuple(-x for x in w), n) for w, n in h.items())


def mul(f, g):
    return clean((tuple(a + b for a, b in zip(w, v)), m * n)
                 for w, m in f.items() for v, n in g.items())


def basis(i):
    return tuple(int(k == i) for k in range(5))


def fundamental(indices):
    return clean((basis(i), 1) for i in indices)


def adjoint(h):
    return add((1, mul(h, dual(h))), (-1, UNIT))


def sym2(h):
    ww = [w for w, n in h.items() for _ in range(n)]
    return clean((tuple(x + y for x, y in zip(w, v)), 1)
                 for i, w in enumerate(ww) for v in ww[i:])


def even_content(h):
    return add((1, h), (1, dual(h)))


def permute(w, p):
    return tuple(w[i] for i in p)


def invariant(h):
    return all(h.get(permute(w, p)) == n for w, n in h.items() for p in S5)


def lifted(h):
    """Integral SU(5) irreducible coefficients, or None for failure of symmetry."""
    if not invariant(h):
        return None

    def sign(p):
        return (-1)**sum(p[i] > p[j] for i, j in combinations(range(5), 2))

    den = clean((permute(RHO, p), sign(p)) for p in S5)
    anti = mul(h, den)
    return {norm(t - z for t, z in zip(w, RHO)): n
            for w, n in anti.items() if all(x > y for x, y in zip(w, w[1:]))}


def measured(h, field):
    """Weyl multiplicities of the absolute charges."""
    require(len(field) == 5 and sum(field) == 0, "traceless generator")
    c = Counter()
    for w, n in h.items():
        c[abs(sum(x * y for x, y in zip(w, field)))] += n
    return {q: n for q, n in sorted(c.items()) if n}


def difference():
    d = UNIT
    for i in range(3):
        v = fundamental([i])
        d = mul(d, add((2, UNIT), (-1, v), (-1, dual(v))))
    return d

def spectra():
    five = fundamental(range(5))
    ten = clean((tuple(int(k in ij) for k in range(5)), 1)
                for ij in combinations(range(5), 2))
    complete = add((1, adjoint(five)), (1, ten), (1, dual(ten)), (1, UNIT))
    # A separate enumeration from H multiplets, independent of the defect below.
    color = fundamental(range(3))
    weak = fundamental(range(3, 5))
    singlet = {(0, 0, 0, 1, 1): 1}
    six = mul(sym2(color), singlet)
    incomplete = add((1, adjoint(weak)), (2, mul(color, weak)),
                     (2, mul(color, dual(weak))), (3, color),
                     (3, singlet), (1, six))
    return even_content(complete), even_content(incomplete)


def moment(h, powers):
    # Independent variables theta_1,...,theta_4 with theta_5 = -sum theta_i.
    return sum(n * prod((x - w[4])**k for x, k in zip(w[:4], powers))
               for w, n in h.items())


def indicator(h):
    lifts = lifted(h)
    return (lifts is not None and all(n > 0 for n in lifts.values())
            and all(n % 2 == 0 for w, n in lifts.items()
                    if w == norm(-x for x in reversed(w))))


def verify():
    c, i = spectra()
    d = difference()
    for h in c, i:
        require(h == dual(h) and sum(h.values()) == 90 and min(h.values()) > 0, "sector")
    require(d == add((1, c), (-1, i)), "character defect")
    require(indicator(c) and lifted(i) is None, "lift")
    require(lifted(c) == {ZERO: 2, (2, 1, 1, 1, 0): 2,
                           (1, 1, 0, 0, 0): 2, (1, 1, 1, 0, 0): 2}, "complete basis")
    virtual = add((2, adjoint(fundamental(range(5)))), (-2, UNIT))
    require(min(virtual.values()) > 0 and invariant(virtual) and not indicator(virtual)
            and lifted(virtual) == {ZERO: -2, (2, 1, 1, 1, 0): 2}, "negative singlet")
    n = 0
    for a in product(range(6), repeat=4):
        if sum(a) <= 5:
            require(moment(c, a) == moment(i, a), "low moment")
            n += 1
    require(n == 126 and moment(d, (2, 2, 2, 0)) == -8, "sixth moment")
    gap = measured(d, X)
    require(gap == {0: 20, 1: -30, 2: 12, 3: -2}, "one-dimensional restriction")
    require(sum(k**6*v for k, v in gap.items()) == -720, "directional sixth moment")
    require(measured(d, SWAP) == {} and measured(c, X) == measured(c, SWAP), "nulls")
    print("Weyl components", sum(c.values()), sum(i.values()))
    print("C, SU(5) coefficients", lifted(c))
    print("Weyl-invariant adverse control", lifted(virtual))
    print("Matched monomials", n, "moment 2220 of C-I", moment(d, (2,2,2,0)))
    for name, g in [("X", X), ("X'", SWAP)]:
        print(name, "C", measured(c, g), "I", measured(i, g))
    print("OK")


if __name__ == "__main__":
    verify()
