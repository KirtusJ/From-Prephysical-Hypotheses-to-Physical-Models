"""Exact 4-by-4 local carriers, a leakage flag, and the complete two-copy read."""
from fractions import Fraction as Q
from itertools import product
from sympy import I, Matrix, Rational, eye, expand, kronecker_product, ones, sqrt, symbols, zeros

if not __debug__:
    raise RuntimeError("Enable assertions")


def check():
    W = Matrix([[1,1,1,0],[1,-1,0,1],[1,0,-1,-1],[0,1,-1,1]])
    assert W.T*W == 3*eye(4)
    read = kronecker_product(W,W)
    assert read.T*read == 9*eye(16)
    assert all(sum(bool(read[i,j]) for i in range(16))==9 for j in range(16))
    cells = list(product(range(4),repeat=2))
    route = zeros(16)
    clean = zeros(16)
    for j,(a,b) in enumerate(cells):
        dest = ((a+b)%3,a) if a<3 and b<3 else (a,b)
        route[cells.index(dest),j] = 1
        clean[j,j] = int(a<3 and b<3)
    assert route.T*route == eye(16)
    # A flag flips on a spare input. Restricting the pass *rows* to flag zero
    # includes all flagged launches in the complementary hit probability.
    accepted = [cells.index((s,0)) for s in (1,2,3)]
    bare = (read*route)[accepted,:]/3
    rows = bare*clean
    P = rows.T*rows
    assert P*P==P and P.trace()==2
    omega = (-1+sqrt(3)*I)/2
    psi = Matrix([1,omega,expand(omega**2),0])/sqrt(3)
    trine = kronecker_product(psi,psi)
    assert (trine.conjugate().dot(trine)).expand()==1
    assert P == (trine*trine.H+trine.conjugate()*trine.T).applyfunc(expand)
    assert (trine.H*P*trine)[0].expand()==1
    opposite = kronecker_product(psi,psi.conjugate())
    assert (opposite.H*P*opposite)[0].expand()==0
    a,b = Matrix(symbols('a:4', real=True)),Matrix(symbols('b:4', real=True))
    v = kronecker_product(a,b)
    def plane_mass(v):
        active = v[:3,0]
        return active.dot(active)-sum(active)**2/3
    assert expand((v.T*P*v)[0]-plane_mass(a)*plane_mass(b)/2)==0
    # A distributed real input attaining the extremum.
    plane = Matrix([1,-1,0,0])/sqrt(2)
    v = kronecker_product(plane,plane)
    assert (v.T*P*v)[0]==Rational(1,2)
    # Remove flag: an initially occupied spare level fakes certain acceptance.
    v = kronecker_product(Matrix([0,0,0,1]),Matrix([1,1,1,0])/sqrt(3))
    assert (v.T*bare.T*bare*v)[0]==1 and (v.T*P*v)[0]==0
    # Count under the same native preparation, route and final branches.
    active = [j for j,(a,b) in enumerate(cells) if a<3 and b<3]
    count = Q(sum(bool((read*route)[i,j]) for i in accepted for j in active),81)
    assert count==Q(2,9)
    # Joint real density alternative: identical expectations at every real effect.
    rho = (trine*trine.H).applyfunc(expand)
    real_joint = (rho+rho.conjugate())/2
    assert real_joint == P/2 and (P*real_joint).trace()==1
    assert (rho-real_joint).T == -(rho-real_joint)
    # A native real preparation uses a random antisymmetric edge and the
    # uniform three-site state, followed by the inverse routing permutation.
    uniform = Matrix([1,1,1,0])/sqrt(3)
    real_mix = zeros(16)
    for i,j in ((0,1),(1,2),(2,0)):
        edge = (eye(4)[:,i]-eye(4)[:,j])/sqrt(2)
        routed = route.T*kronecker_product(edge,uniform)
        assert (routed.T*P*routed)[0] == 1
        real_mix += routed*routed.T/3
    assert real_mix == real_joint
    print("Acceptance: aligned complex trines 1; opposite 0; separable real at most 1/2;")
    print("  count 2/9; real joint P/2 gives 1; unflagged spare counterfeit 1, flagged 0.")


if __name__=="__main__":
    check()
