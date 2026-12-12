"""Exact finite checks for the native real and complex scalar-read theorems."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import isqrt


def square_lists(total, slots, largest=None):
    """All unordered nonnegative integer lists with prescribed squared length."""
    if slots == 0:
        if total == 0:
            yield ()
        return
    hi = min(isqrt(total), largest if largest is not None else isqrt(total))
    for a in range(hi, -1, -1):
        rest = total - a*a
        if rest > (slots - 1)*a*a:
            break
        for tail in square_lists(rest, slots - 1, a):
            yield (a, *tail)


def one_representation(total, slots):
    return next(square_lists(total, slots))


@cache
def real_level(t):
    if t <= 2:
        return Q(1, 2**t)
    return (1 - real_level(t-2))/4


def real_rival(m, t):
    if m == 0:
        return 0
    while m % 2 == 0:
        m //= 2
        t -= 2
    return real_level(t)


@cache
def complex_level(t):
    if t <= 1:
        return Q(1, 2**t)
    return (1-complex_level(t-1))/2


def complex_rival(power):
    if not power:
        return 0
    return complex_level(power.denominator.bit_length()-1)


def check_grids():
    for t in range(2, 17):
        total = 2**t
        for m in range(5, isqrt(total)+1, 2):
            signs = next((i, j) for i, j in product((1, -1), repeat=2) if (m+i+j) % 3 == 0)
            w = (m, *signs)
            image = tuple(abs(a-2*(sum(w)//3)) for a in w)
            assert all(a % 2 and a < m for a in image)
            assert sum(a*a for a in image) == m*m + 2
            tail = one_representation(total-m*m-2, 3)
            assert sum(a*a for a in (*w, *tail)) == total
        if t >= 5:
            for b in (0, 4):
                odd = (1, *one_representation(total-5-b*b, 3))
                assert all(a % 2 for a in odd)
                assert sum(a*a for a in (*odd, 2, b)) == total
    for t in range(11):
        for state in square_lists(2**t, 5):
            assert sum(real_rival(m, t) for m in state) == 1
        # All three Gaussian modes are six real entries. Include every pairing.
        pairings = []
        def pair(indices, prior=()):
            if not indices:
                pairings.append(prior)
                return
            a, *rest = indices
            for b in rest:
                pair([x for x in rest if x != b], prior + ((a,b),))
        pair(list(range(6)))
        for state in square_lists(2**t, 6):
            for pairs in pairings:
                powers = [Q(state[a]**2 + state[b]**2, 2**t) for a,b in pairs]
                assert sum(map(complex_rival, powers)) == 1
    assert real_rival(1, 4) == real_rival(3, 4) == Q(3,16)
    assert [complex_rival(x) for x in (Q(5,8), Q(1,8), Q(1,4))] == [Q(3,8), Q(3,8), Q(1,4)]


def check_base_and_error():
    rows = list(square_lists(64, 6))
    items = [((0,0,4,4,4,4), -3), ((0,1,2,3,5,5), -4),
             ((0,1,3,3,3,6), -4), ((0,2,2,2,4,6), 4), ((1,2,3,3,4,5), 8)]
    coefficients = Counter()
    for v, a in items:
        assert tuple(reversed(v)) in rows
        for i in v:
            if i:
                coefficients[i] += a
    assert {k: v for k, v in coefficients.items() if v} == {2:16}
    assert sum(a for _, a in items) == 1
    assert sum(abs(a) for _, a in items) == 23
    width = {i: Q(w,64) for i,w in enumerate((0,87,92,15,-16,-129,-196,-217,0))}
    assert len(rows) == 9 and width[2] == Q(23,16)
    assert max(abs(sum(width[i] for i in v)) for v in rows) == 1


def walsh4(v):
    a, b, c, d = v
    return tuple(Q(x, 2) for x in (a+b+c+d, a-b+c-d, a+b-c-d, a-b-c+d))


def check_port():
    first = (7,3,1,1,2,0)
    assert walsh4(first[:4]) == (6,2,4,2)
    assert walsh4((6,2,2,0)) == (5,3,3,1)
    second = (5,3,3,1,2,4)
    for p, expected in ((2, (Q(1,16),Q(1,16))), (4,(Q(4,625),Q(4,265)))):
        assert tuple(Q(2**p,sum(a**p for a in row)) for row in (first,second)) == expected
    assert tuple(real_rival(2,6)/sum(real_rival(a,6) for a in v)
                 for v in (first,second)) == (Q(3,16), Q(3,20))


def check_mod3():
    # On the dyadic unit sphere reduction is into F3 with squared norm 1.
    # The two block norms and their zero/nonzero flags are invariant under
    # every native dyadic orthogonal operation that respects this partition.
    count = 0
    observed = {}
    for v in product(range(3), repeat=6):
        support = {i for i, a in enumerate(v) if a}
        if len(support) % 3 != 1:
            continue
        count += 1
        for mask in range(64):
            inside = sum(mask >> i & 1 for i in support)
            outside = len(support)-inside
            key = (inside % 3, outside % 3, bool(inside), bool(outside))
            weight = Q(inside, len(support))
            assert observed.setdefault(key, weight) == weight
    assert count == 252
    a, b = (1,6,3,3,3,0), (1,7,3,2,1,0)
    assert sum(i*i for i in a) == sum(i*i for i in b) == 64
    assert [Q(1, sum(i%3 != 0 for i in v)) for v in (a,b)] == [1,Q(1,4)]
    for k in range(3, 14):
        den = 2**k
        tail = one_representation(2*den-2, 3)
        near = (den-1, 1, *tail, 0)
        assert sum(i*i for i in near) == den**2
        p = Q(int(near[0]%3 != 0), sum(i%3 != 0 for i in near))
        assert p == (Q(1,4) if k%2 else 0)


def check_instruments():
    # Real register signs are invisible to a register read and visible at a
    # balanced walker analyzer. A position-diagonal joint copy has two records.
    before, after = (1, 1), (1, -1)
    assert [Q(sum(v)**2, 4) for v in (before, after)] == [1, 0]
    joint = {(0,0): Q(1,2), (1,1): Q(1,2)}
    assert [sum(p for (x,_),p in joint.items() if x == i) for i in (0,1)] == [Q(1,2)]*2
    assert joint[0,0] == Q(1,2) and joint[0,0] != Q(1,2)**2
    roots = (1, 1j, -1, -1j)
    registers = tuple((axis, phase) for axis in (0,1) for phase in roots)
    for vectors in product(registers, repeat=3):
        for edges in ((), ((0,1),), ((0,1),(1,2)), ((0,1),(1,2),(0,2))):
            factors = [(p.conjugate()*q if a == b else 0)
                       for i,j in edges for (a,q),(b,p) in [(vectors[i],vectors[j])]]
            same_rays = all(vectors[i][0] == vectors[j][0] for i,j in edges)
            can_correct = any(all(u[i]*u[j].conjugate()*h == 1 for (i,j),h in zip(edges, factors))
                              for u in product(roots, repeat=3))
            assert can_correct == same_rays


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    check_grids()
    check_base_and_error()
    check_port()
    check_mod3()
    check_instruments()
    print("Reflection and tail identities through exponent 16; both rivals through exponent 10.")
    print("Nine six-mode eighth-grid rows; sharp quarter-amplitude error factor 23/16.")
    print("Protected port: square 1/16 both; fourth power 4/625 versus 4/265.")
    print("All 252 mod-three unit vectors and all 64 block partitions pass; rates 1 versus 1/4.")
