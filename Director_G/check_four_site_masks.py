"""Four-site masks and reciprocal winding records; exact checks with SymPy."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb

import sympy as sp

I = sp.eye(2)
X = sp.Matrix([[0, 1], [1, 0]])
Z = sp.diag(1, -1)
H_NUM = sp.Matrix([[1, 1], [1, -1]])
PLATE_SITES = (3, 0, 1)
MASKS = {(1, 1, 1): I, (0, 1, 1): X, (1, 1, 0): Z, (0, 1, 0): Z * X}


def lifted_blocks(schedule, ticks):
    """Integer matrix from both input rails at 0 to each lifted endpoint."""
    live = {0: I}
    for tick in range(ticks):
        nxt = defaultdict(lambda: sp.zeros(2))
        for site, block in live.items():
            split = H_NUM * block
            for rail, step in enumerate((1, -1)):
                dest = site + step
                slot = tick % 4
                flip = slot < 3 and schedule[slot] and dest % 4 == PLATE_SITES[slot]
                scale = -1 if flip else 1
                for source in range(2):
                    nxt[dest][rail, source] += scale * split[rail, source]
        live = nxt
    return live


def port_blocks(live, port):
    return {(site - port) // 4: m for site, m in live.items() if site % 4 == port}


def gram_coefficients(blocks, ticks):
    """Return effect as a Laurent polynomial in the unitary seam crossing."""
    coeff = defaultdict(lambda: sp.zeros(2))
    for left, a in blocks.items():
        for right, b in blocks.items():
            coeff[right-left] += a.T * b / (2**ticks)
    return {j: a for j, a in coeff.items() if a != sp.zeros(2)}


def scalar_effect(coeff):
    assert all(m == m[0, 0]*I for m in coeff.values())
    assert all(m == coeff[-j] for j, m in coeff.items())
    # Positive-frequency coefficients double when a Laurent pair is written as cos(k phi).
    return [coeff.get(k, sp.zeros(2))[0, 0] * (2 if k else 1)
            for k in range(max(coeff)+1)]


def check_programs():
    for bits in product((0, 1), repeat=3):
        live = lifted_blocks(bits, 4)
        hit = 0 if bits[1] else 2
        at_hit = sum(port_blocks(live, hit).values(), sp.zeros(2)) / 4
        off_port = sum(port_blocks(live, 2-hit).values(), sp.zeros(2))
        assert at_hit.T * at_hit == I and off_port == sp.zeros(2)
        if bits in MASKS:
            assert at_hit == MASKS[bits]
            assert live[0].T * live[0] / 16 == 5*I/8
            assert sum((m.T*m for m in port_blocks(live, 0).values()), sp.zeros(2))/16 == 3*I/4
    for b in (0, 1):
        live = lifted_blocks((b, 0, 0), 2)
        for port in (0, 2):
            m = sum(port_blocks(live, port).values(), sp.zeros(2))
            assert m.T*m == 2*I
    # Fair local branching erases the phases. From tick 2 the two occupied sites are equiprobable.
    for ticks in (4, 8):
        count = sum(sum(word) % 4 == 0 for word in product((-1, 1), repeat=ticks))
        assert Fraction(count, 2**ticks) == Fraction(1, 2)


def check_seam():
    u = sp.Symbol("u", nonzero=True)
    base = sp.Matrix([[u+3, u-1], [1-1/u, 3+1/u]])/4
    coeff_four = [sp.Rational(3, 4), sp.Rational(1, 4)]
    for bits, target in MASKS.items():
        blocks = port_blocks(lifted_blocks(bits, 4), 0)
        k = sum((v*u**j for j, v in blocks.items()), sp.zeros(2))/4
        expected = Z**(1-bits[2]) * base * X**(1-bits[0])
        assert (k-expected).applyfunc(sp.simplify) == sp.zeros(2)
        assert scalar_effect(gram_coefficients(blocks, 4)) == coeff_four
        overlap = target.T*k
        p = (6+u+1/u)/8
        assert ((overlap+overlap.T.subs(u, 1/u))/2 - p*I).applyfunc(sp.simplify) == sp.zeros(2)
        assert sp.simplify(sp.trace(overlap)/2-p) == 0
    expect = {(1, 1, 1): (50, 17, -2, -1), (0, 1, 0): (34, 17, 14, -1)}
    polynomials = []
    for bits, nums in expect.items():
        coeff = scalar_effect(gram_coefficients(port_blocks(lifted_blocks(bits, 8), 0), 8))
        assert coeff == [sp.Rational(n, 64) for n in nums]
        polynomials.append(coeff)
    for moments, probs in [
        ((1, 0, 1, 0), (sp.Rational(3, 4), sp.Rational(3, 4))),
        ((1, 0, -1, 0), (sp.Rational(13, 16), sp.Rational(5, 16))),
        ((1, 0, 0, 0), (sp.Rational(25, 32), sp.Rational(17, 32))),
    ]:
        assert tuple(sum(c*j for c, j in zip(co, moments)) for co in polynomials) == probs


def direct_hidden_walk(schedule, ticks, initial, seam):
    """Independent joint matrix propagation on four physical wells and a finite tag."""
    d = seam.rows
    seed = sp.zeros(8*d, 2)
    for rail in range(2):
        seed[rail*d:(rail+1)*d, rail:rail+1] = initial
    shift = sp.zeros(8*d)
    for site, rail in product(range(4), range(2)):
        dest = (site+(1 if rail == 0 else -1)) % 4
        tail, head = (2*site+rail)*d, (2*dest+rail)*d
        crossing = seam if (site, dest) == (3, 0) else seam.H if (site, dest) == (0, 3) else sp.eye(d)
        shift[head:head+d, tail:tail+d] = crossing
    tick = (shift * sp.kronecker_product(sp.eye(4), H_NUM, sp.eye(d))).as_mutable()
    live = seed
    for j in range(ticks):
        live = (tick*live).applyfunc(sp.expand)
        k = j % 4
        if k < 3 and schedule[k]:
            a = 2*PLATE_SITES[k]*d
            live[a:a+2*d, :] = -live[a:a+2*d, :]
    out = live[:2*d, :]
    assert (live.H*live).applyfunc(sp.expand) == 2**ticks*I
    return (out.H*out).applyfunc(sp.expand)/2**ticks


def check_hidden_controls():
    zero = sp.Matrix([1, 0])
    plus = sp.Matrix([1, 1])/sp.sqrt(2)
    for tag, p4 in [(zero, sp.Rational(3, 4)), (plus, 1)]:
        for bits in MASKS:
            assert direct_hidden_walk(bits, 4, tag, X) == p4*I
    minus = sp.Matrix([1, -1])/sp.sqrt(2)
    p_plus = direct_hidden_walk((1,1,1), 4, plus, X)[0,0]
    p_minus = direct_hidden_walk((1,1,1), 4, minus, X)[0,0]
    assert (p_plus+p_minus)/2 == sp.Rational(3,4)
    assert (p_plus**2+p_minus**2)/2 == sp.Rational(5,8)
    assert ((p_plus+p_minus)/2)**2 == sp.Rational(9,16)
    for bits, scalar_i in [((1, 1, 1), sp.Rational(13, 16)), ((0, 1, 0), sp.Rational(5, 16))]:
        assert direct_hidden_walk(bits, 8, zero, X) == 3*I/4
        assert direct_hidden_walk(bits, 8, sp.Matrix([1]), sp.Matrix([[sp.I]])) == scalar_i*I
    # An arbitrary complementary-basis gate test on the returned rail ignores a copied mask label.
    # A copied mask lets the detector use its label even on a maximally mixed input.
    max_mixed = I/2
    assert sp.trace(max_mixed*sp.Matrix([[0, -sp.I], [sp.I, 0]])) == 0
    signed = 0
    for bits in product((0, 1), repeat=8):
        char = (-1)**sum(bits)
        prob_positive = (1+sp.Rational(char, 256))/2
        signed += char*(2*prob_positive-1)/256
    assert signed == sp.Rational(1,256)


def compatible_with_static_seam(p4, p_identity, p_zx):
    """Exact population test for the three unconditional coherent origin rates."""
    p4, p_identity, p_zx = map(sp.Rational, (p4, p_identity, p_zx))
    c1 = 4*p4 - 3
    c2 = 1 - 4*(p_identity - p_zx)
    c3 = 50 + 17*c1 - 2*c2 - 64*p_identity
    m2, m3 = (1+c2)/2, (3*c1+c3)/4
    gram = sp.Matrix([[1, c1], [c1, m2]])
    moment = sp.Matrix([[c1, m2], [m2, m3]])
    return all(m.is_positive_semidefinite for m in (gram+moment, gram-moment))


def check_spectral_region():
    q = sp.Rational
    for p in ((q(3,4), q(3,4), q(3,4)), (q(3,4), q(13,16), q(5,16)),
              (q(3,4), q(25,32), q(17,32)), (q(1,2), q(1,2), q(1,2)), (1, 1, 1)):
        assert compatible_with_static_seam(*map(q, p))
    assert not compatible_with_static_seam(q(3,4), q(51,64), q(19,64))
    # This no-sign, three-tick read uses a sharp R input and the site-1 R output.
    blocks = port_blocks(lifted_blocks((0, 0, 0), 3), 1)
    assert {k:v[0,0] for k,v in blocks.items() if v[0,0]} == {0:2}
    words = [w for w in product((-1, 1), repeat=3) if sum(w)%4 == 1 and w[-1] == 1]
    assert len(words) == 2
    assert q(2**2, 8) == q(1, 2) and q(len(words), 8) == q(1,4)
    classical = q(2,7)
    reserve = classical/4 + (1-classical)/2
    panel = (q(3,4), q(25,32), q(17,32))
    mixed = [classical/2 + (1-classical)*p for p in panel]
    inferred = 2-4*reserve
    assert inferred == classical
    recovered = tuple((p-inferred/2)/(1-inferred) for p in mixed)
    assert recovered == panel and compatible_with_static_seam(*recovered)
    # Rank-two compression reconstructs these exact moments and both support points.
    nodes = (q(-2,3), q(3,5))
    masses = (q(4,7), q(3,7))
    moments = [sum(w*x**k for x,w in zip(nodes,masses)) for k in range(4)]
    gram = sp.Matrix(2,2,lambda i,j: moments[i+j])
    moment = sp.Matrix(2,2,lambda i,j: moments[i+j+1])
    op = gram.inv()*moment
    assert set(op.eigenvals()) == set(nodes)
    one = sp.Matrix([1,0])
    assert [(one.T*gram*op**k*one)[0] for k in range(4)] == moments


def check_fixed_design():
    """Integer binomial sums for the smallest two-cut design on the ZX repeat alone."""
    def mass(n, num, den):
        return [comb(n,k)*num**k*(den-num)**(n-k) for k in range(n+1)]

    def quantile95(masses):
        total = sum(masses)
        cumulative = 0
        for i, m in enumerate(masses):
            cumulative += m
            if 20*cumulative >= 19*total:
                return i

    for n in range(1,67):
        low, middle, high = [mass(n,a,b) for a,b in ((5,16), (17,32), (3,4))]
        a = quantile95(low)
        b = n-quantile95(list(reversed(high)))
        middle_hit = sum(middle[a+1:b])
        if n < 66:
            assert 20*middle_hit < 19*sum(middle)
        else:
            assert (a,b) == (27,44)
            hits = (Fraction(sum(low[:a+1]), sum(low)), Fraction(middle_hit, sum(middle)),
                    Fraction(sum(high[b:]), sum(high)))
            assert min(hits) >= Fraction(19,20)
            print("66 independent launches, correct probabilities", *(round(float(q),6) for q in hits))


if __name__ == "__main__":
    check_programs()
    check_seam()
    check_hidden_controls()
    check_spectral_region()
    check_fixed_design()
    print("Four ticks give I, X, Z and ZX with unit return. All two-tick port effects are I/2.")
    print("Return at four ticks is (3+C1)/4. At eight ticks p111-p010=(1-C2)/4.")
    print("Independent finite-tag propagation reproduces the scalar-flux and winding-bit controls.")
