"""Off-grid gap bounds for the specified finite slab. Run with one BLAS thread.

The default audited geometry is Ls=16. All matrix decompositions supply
candidates; orthogonality and residual bounds are tested at each accepted cell.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
import argparse
import math

import numpy as np
from mpmath import iv
from scipy.linalg import svd

iv.dps = 36
PI_UP = 3.141593
COS_UP = 0.259
PHASE_ERROR = 2**-48
# Bounds apply in binary64, round-to-nearest, without unsafe fast-math.
MATRIX_MARGIN = 1.e-8
I2 = np.eye(2)
I4 = np.eye(4)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
GAMMA = [np.kron(X, pauli) for pauli in (X, Y, Z)] + [np.kron(Y, I2)]


@cache
def phase(turns_of_pi):
    """Represent exp(i*pi*r) and check both binary64 components by interval arithmetic."""
    r = turns_of_pi
    angle = iv.pi * r.numerator / r.denominator
    re, im = iv.cos(angle), iv.sin(angle)
    value = complex(float(re.mid), float(im.mid))
    assert abs(re-value.real) < PHASE_ERROR and abs(im-value.imag) < PHASE_ERROR
    return value


def mass(r):
    z = phase(-r)
    return np.diag([z, z, z.conjugate(), z.conjugate()])


PHI = Fraction(-5, 12)
THETA = Fraction(1, 12)
R = mass(PHI)


@cache
def brane(axis, r):
    e = phase(-r)
    plus = (I4+GAMMA[axis])/2
    minus = I4-plus
    return (plus+e.conjugate()*minus) @ R @ (e*plus+minus) @ R.conj().T


def make_slab(length):
    shift = np.roll(np.eye(length), 1, axis=0)
    plus = (I4+GAMMA[3])/2
    minus = I4-plus
    identity = np.eye(length)
    forward = np.kron(shift,plus)+np.kron(identity,minus)
    backward = np.kron(identity,plus)+np.kron(shift.T,minus)
    spin = np.kron(identity,R)
    mass_diagonal = np.concatenate([np.diag(mass(THETA if j<length//2 else -THETA))
                                    for j in range(length)])
    return mass_diagonal[:,None] * (backward @ spin @ forward @ spin.conj().T)


def matrix(slab, r):
    local = brane(2,r[2]) @ brane(1,r[1]) @ brane(0,r[0])
    n = slab.shape[0]
    # Multiply each four-column group by the local matrix.
    return (slab.reshape(n,n//4,4) @ local).reshape(n,n)


def max_component(a):
    return max(np.abs(a.real).max(),np.abs(a.imag).max())


def center_bound(slab, r):
    w = matrix(slab,r)
    n = len(w)
    eye = np.eye(n)
    u, values, vh = svd(w-eye,check_finite=True,lapack_driver="gesvd")
    assert np.isfinite(values).all() and 0 <= values[-1] <= values[0] < 2.000001
    ru = max_component(u.conj().T@u-eye)
    rv = max_component(vh@vh.conj().T-eye)
    residual = max_component((u*values)@vh-(w-eye))
    # A max-component bound times 2n dominates either complex matrix's 2-norm.
    # See zone.md for the binary64 margins, including construction of W.
    guard = 2*n*max(ru,rv)+MATRIX_MARGIN
    assert guard < .001 and np.linalg.norm(u,"fro") < 2*n**.5 and np.linalg.norm(vh,"fro") < 2*n**.5
    allowance = 2*n*residual + 2*MATRIX_MARGIN
    return values[-1]*(1-guard) - allowance, values[-1]*(1+guard) + allowance, values[-1]


def certified_volume(length):
    assert 4 <= length <= 32 and length%2==0
    slab = make_slab(length)
    # An interior/exterior box must establish the exterior threshold, too.
    pending = [(2,cell) for cell in product(range(4),repeat=3)]
    counts = Counter()
    leaves = Counter()
    low = {"whole":1., "outside":1.}
    while pending:
        level,cell = pending.pop()
        denom = 1<<level
        center = tuple(Fraction(2*i+1-denom,denom) for i in cell)
        far2 = sum((abs(x)+Fraction(1,denom))**2 for x in center)
        # Slightly overestimate pi and the squared radius using exact rationals.
        exterior = far2 * Fraction(3141593,1000000)**2 >= Fraction(16,25)
        radius = 3*COS_UP*PI_UP/denom + 1.e-12
        lower, _, _ = center_bound(slab,center)
        certified = lower - radius
        counts[level] += 1
        if certified > (.135 if exterior else .0001):
            leaves[level] += 1
            low["whole"] = min(low["whole"],certified)
            if exterior:
                low["outside"] = min(low["outside"],certified)
            continue
        if level >= 18:
            raise ArithmeticError(("unresolved box",level,cell,certified))
        pending.extend((level+1,tuple(2*i+j for i,j in zip(cell,child)))
                       for child in product((0,1),repeat=3))
    assert sum(Fraction(n,8**k) for k,n in leaves.items()) == 1
    print("full-volume leaf counts",sorted(leaves.items()),"visited",sum(counts.values()))
    print("whole/exterior lower bounds on distance from +1",low)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--length",default=16,type=int)
    parser.add_argument("--probes",action="store_true")
    opts = parser.parse_args()
    assert np.finfo(float).eps == 2.0**-52 and bool(iv.pi < PI_UP)
    assert abs(iv.cos(iv.pi*PHI.numerator/PHI.denominator)) < COS_UP
    slab=make_slab(opts.length)
    for center in ((Fraction(0),)*3,(Fraction(51,200),Fraction(0),Fraction(0)),
                   (Fraction(51,200),)*3,(Fraction(1),Fraction(0),Fraction(0))):
        lower,upper,chord=center_bound(slab,center)
        if opts.length == 16 and center == (Fraction(51,200),Fraction(0),Fraction(0)):
            assert iv.pi*51/200 > 0.8 and upper < 2*iv.sin(iv.mpf('0.181')/2)
        print("k/pi",tuple(map(str,center)),"lower chord",lower,
              "estimated nearest zero phase",2*math.asin(chord/2),flush=True)
    if not opts.probes:
        certified_volume(opts.length)


if __name__=="__main__":
    main()
