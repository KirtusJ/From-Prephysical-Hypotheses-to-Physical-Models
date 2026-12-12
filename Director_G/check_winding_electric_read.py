"""Exact four-link gauge dynamics, two walker readouts, and fixed-count designs."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb

import sympy as sp

I = sp.eye(2)
X = sp.Matrix([[0, 1], [1, 0]])
Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
Z = sp.diag(1, -1)
RATIONAL_FIELD = (3-4*sp.I)/5


def string_at(x, y, winding):
    """Gauss solution in the chosen E3 chart of the periodic four-link array."""
    left, right = sorted((x, y))
    return sum((winding ^ (left <= j < right)) << j for j in range(4))


def hop(paths, particle, plate=None):
    """Integer Hadamard numerators, with explicit toggles of the traversed link."""
    out = defaultdict(int)
    for (x, rail, y, other_rail, field, exponent), weight in paths.items():
        pos, incoming = (x, rail) if particle == 0 else (y, other_rail)
        for terminal in (0, 1):
            dest = (pos + 1-2*terminal) % 4
            link = pos if terminal == 0 else dest
            after = field ^ (1 << link)
            sign = bool(incoming and terminal) ^ (dest == plate)
            ports = (dest, terminal, y, other_rail) if particle == 0 else (x, rail, dest, terminal)
            assert string_at(ports[0], ports[2], after >> 3) == after
            out[(*ports, after, exponent)] += -weight if sign else weight
    return {key: value for key, value in out.items() if value}


def pulse(paths, repetitions=1):
    return {(*key[:5], key[5]+repetitions*key[4].bit_count()): weight
            for key, weight in paths.items()}


def two_charge_circuit():
    gates = [(0, (8,)), (1, (8,)), (0, (1,4,5)), (1, (1,4,5))]
    exponents = {}
    for ra, rb, winding in product((0,1), repeat=3):
        field = string_at(0,1,winding)
        ports = (0,ra,1,rb,field)
        paths = {(*ports,0): 1}
        for stage, (particle, plate_times) in enumerate(gates):
            for t in range(1,13):
                plate = (2+t%2+particle)%4 if t in plate_times else None
                paths = hop(paths,particle,plate)
            assert len(paths) == 1
            if stage < 3:
                paths = pulse(paths)
        exceptional = ra == 0 and rb == 1
        power = 5+4*exceptional if not winding else 7-4*exceptional
        assert paths == {(*ports,power): 2**24}
        final_key, = pulse(paths,3)
        assert final_key[-1] % 8 == 4*exceptional
        exponents[ra,rb,winding] = power
    return exponents


def local_analyzer(mark):
    """One real four-step line analyzer, with or without a first-clock site sign."""
    live = {(0,0): sp.Matrix([[1,0]]), (0,1): sp.Matrix([[0,1]])}
    for tick in range(1,5):
        nxt = defaultdict(lambda: sp.zeros(1,2))
        for (x, rail), row in live.items():
            for d in (0,1):
                dest = x+1-2*d
                sign = bool(rail and d) ^ (mark and tick == 1 and dest == -1)
                nxt[dest,d] += -row if sign else row
        live = nxt
    effect = sp.zeros(2)
    total = sp.zeros(2)
    for (x,d), row in live.items():
        positive = x > 0 or (x == 0 and d == 0)
        gram = row.T * row/16
        total += gram
        effect += gram if positive else -gram
    assert total == I
    assert effect == 3*X/4 + (-1 if mark else 1)*Z/2
    return effect


def upper_tail(n,k,p):
    """Fixed-count binomial tail as a rational; recurrence in integer numerators."""
    a, b = p.numerator, p.denominator-p.numerator
    term = comb(n,k)*a**k*b**(n-k)
    total = term
    for j in range(k+1,n+1):
        term = term*(n-j+1)*a//(j*b)
        total += term
    return Fraction(total,p.denominator**n)


def check_readouts(exponents):
    kron = sp.kronecker_product
    b0, b1 = local_analyzer(False), local_analyzer(True)
    witness = kron(X,Z)-kron(Z,X)
    chsh = kron(-Z,b0+b1)+kron(X,b0-b1)
    for w, target, bell in [(RATIONAL_FIELD,sp.Rational(1152,625),sp.Rational(288,125)),
                             (sp.I,0,0), (1,0,0)]:
        for e in (0,1):
            state = sp.Matrix([sp.expand_complex(w**exponents[ra,rb,e])/2
                               for ra,rb in product((0,1),repeat=2)])
            assert sp.simplify((state.H*witness*state)[0]) == target
            assert sp.simplify((state.H*chsh*state)[0]) == bell
            win = 0
            for x, alice in enumerate((-Z,X)):
                for y, bob in enumerate((b0,b1)):
                    for i,j in product((-1,1),repeat=2):
                        if i*j == (-1)**(x*y):
                            effect = kron(I+i*alice,I+j*bob)/4
                            win += (state.H*effect*state)[0]/4
            assert sp.simplify(win-sp.Rational(1,2)-bell/8) == 0
    for n,k,p in [(29,26,Fraction(1201,1250)), (1500,1154,Fraction(197,250))]:
        size, power = upper_tail(n,k,Fraction(3,4)), upper_tail(n,k,p)
        assert size < Fraction(1,20) and power > Fraction(19,20)
        print(n, k, "size and nominal power", round(float(size),7), round(float(power),7))


def single_ring_effects(ticks, site, w):
    """Only A moves; a fixed charge at 0 supplies its neutralizing background."""
    transfer = sp.zeros(32,2)
    for e in (0,1):
        paths = {(0,0,0,0,15*e,0): 1}
        for t in range(1,ticks+1):
            paths = hop(paths,0)
            if t == 2:
                paths = pulse(paths)
        for (x,r,_,__,f,power), value in paths.items():
            if x == site:
                transfer[16*r+f,e] += value*w**power
    adjoint = transfer.T.subs(w,1/w)
    # Transfer entries are real Laurent coefficients; only the seam phase is conjugated.
    return [(adjoint*sp.kronecker_product(m,sp.eye(16))*transfer / 2**ticks).applyfunc(sp.expand)
            for m in (I,X,Y,Z)]


def check_purity():
    w = sp.Symbol("w", nonzero=True)
    cosine, sine = (w**2+w**-2)/2, (w**2-w**-2)/(2*sp.I)
    occupancy, x_read, y_read, z_read = single_ring_effects(3,1,w)
    equal = lambda a,b: (a-b).applyfunc(sp.simplify) == sp.zeros(*a.shape)
    assert equal(occupancy,(3*I+X)/4)
    assert equal(x_read,(cosine*(I+X)-sine*Y)/2)
    assert equal(y_read,sine*Z/2)
    assert equal(z_read,(I-X)/4)
    p4,_,__,z4 = single_ring_effects(4,2,w)
    assert equal(p4+z4,occupancy+x_read)
    pair = sp.kronecker_product(occupancy,occupancy)/2 - sp.kronecker_product(y_read,y_read)/8
    rational = pair.subs(w,RATIONAL_FIELD).applyfunc(sp.simplify)
    assert rational[0,0] == rational[3,3] == sp.Rational(5049,20000)
    assert rational.trace()/4 == sp.Rational(9,32)
    # Recover a vector with nonzero components and test the simultaneous antiunitary ambiguity.
    x,y,z = map(sp.Rational,("1/5","-2/5","3/5"))
    sigma = (I+x*X+y*Y+z*Z)/2
    twin = X*sigma.conjugate()*X
    for state in (sigma,twin):
        mean = lambda m: sp.simplify((state*m.subs(w,RATIONAL_FIELD)).trace())
        p,m = mean(occupancy), mean(x_read)
        joint = sp.simplify((sp.kronecker_product(state,state)*rational).trace())
        c,t = sp.Rational(-7,25),sp.Rational(-24,25)
        x_obs = 4*p-3
        y_obs = (c*(1+x_obs)-2*m)/t
        z_sq = 32*(p**2/2-joint)/t**2
        assert (x_obs,y_obs,z_sq) == (x,y,z**2)
        assert (1+x_obs**2+y_obs**2+z_sq)/2 == (state**2).trace()
    print("Single-ring readout and paired-contact purity checked on the four physical links.")


def check_no_passing():
    # At fixed, distinct named positions, no allowed hop connects the two sectors.
    for n in range(3,10):
        for a,b,e in product(range(n),range(n),(0,1)):
            if a == b:
                continue
            sector = e ^ (a>b)
            for who,step in product((0,1),(-1,1)):
                src = (a,b)[who]
                dst = (src+step)%n
                aa,bb = (dst,b) if who == 0 else (a,dst)
                if aa==bb:
                    continue
                ee = e ^ ({src,dst} == {0,n-1})
                assert (ee ^ (aa>bb)) == sector
    # Exchanging two names across the interior bond (0,1) changes only their order.
    assert (0 ^ (0>1)) != (0 ^ (1>0))


if __name__ == "__main__":
    check_readouts(two_charge_circuit())
    check_purity()
    check_no_passing()
