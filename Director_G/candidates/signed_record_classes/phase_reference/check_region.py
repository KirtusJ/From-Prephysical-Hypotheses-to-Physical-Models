"""Exact four-mean phase-reference checks. Run with Python 3.9+ (standard library)."""

from fractions import Fraction as F
from itertools import combinations, product


SIGNS = (-1, 1)
LABELS = list(product(SIGNS, repeat=2))


def matrix_product(left, right):
    return tuple(tuple(sum(a*b for a, b in zip(row, column))
                       for column in zip(*right)) for row in left)


def tensor(left, right):
    return tuple(tuple(a*b for a in first for b in second)
                 for first in left for second in right)


def minus(matrix):
    return tuple(tuple(-x for x in row) for row in matrix)


def check_signs():
    x, z = ((0, 1), (1, 0)), ((1, 0), (0, -1))
    # Y = i times XZ as single-qubit matrices, so YY is real.
    xz = matrix_product(x, z)
    yy = minus(tensor(xz, xz))
    a, b = tensor(x, z), tensor(z, x)
    u, j = minus(tensor(x, x)), tensor(z, z)
    assert matrix_product(a, b) == matrix_product(b, a) == yy
    assert matrix_product(u, j) == matrix_product(j, u) == yy


def readings(science, reference):
    a, b = science
    x, y = reference
    return a+b, x, y, a*b*x*y


def check_null_vertices():
    # The science graph-Bell populations sum to 1 and each is at most 1/2.
    # The vertices have half weight on two distinct science cells. Choose
    # any deterministic reference signs conditional on each of these cells.
    generators = set()
    strategy_count = 0
    for first, second in combinations(LABELS, 2):
        for ref_first, ref_second in product(LABELS, repeat=2):
            one = readings(first, ref_first)
            two = readings(second, ref_second)
            point = tuple(F(a+b, 2) for a, b in zip(one, two))
            assert all(abs(x) <= 1 for x in point) and sum(map(abs, point)) <= 3
            generators.add(point)
            strategy_count += 1

    # In an orthant, 0<=x_i<=1 and sum<=3 only have binary vertices.
    # A vertex with fewer than three ones is an average of signed triples
    # by independently filling spare coordinates with fair signs.
    vertices = {p for p in product((-1, 0, 1), repeat=4) if sum(map(abs, p)) == 3}
    assert len(vertices) == 32 and vertices <= generators
    assert strategy_count == 96 and len(generators) == 40
    print("Null region: 96 fine strategies, 40 projected generators, all 32 vertices attained.")


def feasible_m_interval(c, u, j):
    """Eliminate k independently by exact planar vertex enumeration in (k,m)."""
    low, high = abs(u+j)-1, 1-abs(u-j)
    bounds = [(-1, 0, -low), (1, 0, high)]
    # Each row (a,b,g) means a*k+b*m<=g from a nonnegative parity-bin weight.
    bounds += [(-r, -s*r, 1+s*c) for s, r in LABELS]
    results = []
    for (a, b, g), (e, f, h) in combinations(bounds, 2):
        determinant = a*f - b*e
        if determinant == 0:
            continue
        k, m = F(g*f-b*h, determinant), F(a*h-g*e, determinant)
        if all(a0*k + b0*m <= g0 for a0, b0, g0 in bounds):
            results.append(m)
    return min(results), max(results)


def check_thermal_bounds():
    settings = [F(i, 4) for i in range(-4, 5)]
    for t in [F(i, 16) for i in range(17)]:
        c, d = t*t, 2*t
        for u, j in product(settings, repeat=2):
            h = abs(u)+abs(j)
            low, high = feasible_m_interval(c, u, j)
            least_magnitude = max(0, low, -high)
            assert least_magnitude == max(0, c+h-2)
            guaranteed = d > 1 or d+least_magnitude+h > 3
            # Squared form of t > sqrt(6-2h)-1 (both sides are nonnegative
            # before squaring t+1 and sqrt(6-2h)).
            assert guaranteed == (d > 1 or (1+t)**2 > 6-2*h)

    # At t=1/2 the native d=1 test has zero margin. A positive additional
    # margin here is equivalent by continuity to improving the threshold.
    t = F(1, 2)
    grid = sorted({F(i, 100) for i in range(101)} | {F(8, 9), F(15, 16)})
    for v in grid:
        h = 2*v
        independent_m = v*t*t
        worst_m = max(0, t*t+h-2)
        assert (2*t+independent_m+h > 3) == (v > F(8, 9))
        assert (2*t+worst_m+h > 3) == (v > F(15, 16))
    print("Thermal worst-case bound checked on 1,377 rational settings.")
    print("Depolarized reference improves the threshold above v=8/9 (independent)")
    print("or above v=15/16 (arbitrary correlations).")


def sign_law(first, second, correlation):
    return {(a, b): (1+a*first+b*second+a*b*correlation)/4 for a, b in LABELS}


def check_camouflage(target_k, numerators, denominator):
    t, u, j = F(9, 20), F(19, 20), F(19, 20)
    d, m = 2*t, target_k*t*t
    assert (1+t)**2 > 2  # The thermal target has Bell fidelity above 1/2.
    assert abs(m) <= min(1, 3-abs(d)-abs(u)-abs(j)) == F(1, 5)
    target_reference = sign_law(u, j, target_k)
    assert min(target_reference.values()) >= 0 and sum(target_reference.values()) == 1

    # Rival science is graph-diagonal with each of its two real stabilizer
    # means equal to t. Its four Bell weights obey the separable bound.
    c, k = 1-d, F(9, 10)
    science = sign_law(t, t, c)
    reference = sign_law(u, j, k)
    parity_bins = sign_law(c, k, m)
    order = ((1, 1), (1, -1), (-1, 1), (-1, -1))
    assert tuple(parity_bins[key] for key in order) == tuple(F(n, denominator) for n in numerators)
    assert max(science.values()) == F(1, 2)
    assert tuple(reference[key] for key in order) == (F(19, 20), F(1, 40), F(1, 40), 0)

    joint = {}
    for (a, b), science_prob in science.items():
        for (x, y), reference_prob in reference.items():
            s, r = a*b, x*y
            science_sector, reference_sector = (1+s*c)/2, (1+r*k)/2
            joint[a,b,x,y] = parity_bins[s,r]*(science_prob/science_sector)*(reference_prob/reference_sector)

    assert min(joint.values()) >= 0 and sum(joint.values()) == 1
    for a, b in LABELS:
        assert sum(joint[a,b,x,y] for x, y in LABELS) == science[a,b]
    for x, y in LABELS:
        assert sum(joint[a,b,x,y] for a, b in LABELS) == reference[x,y]
    for i, expected in enumerate((d, u, j, m)):
        observed = sum(p*readings((a,b), (x,y))[i] for (a,b,x,y), p in joint.items())
        assert observed == expected
    print(f"Camouflage at t={t}, u=j={u}: target k={target_k}, rival k={k}, observed m={m}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled (omit -O).")
    check_signs()
    check_null_vertices()
    check_thermal_bounds()
    check_camouflage(F(9, 10), (8729, 71, 6471, 729), 16000)
    check_camouflage(F(19, 20), (17539, 61, 12861, 1539), 32000)
