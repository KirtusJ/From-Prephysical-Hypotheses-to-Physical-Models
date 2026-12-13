"""Exact comparisons of projective, native terminal, and two-launch flag reads."""
from fractions import Fraction
from itertools import product

import numpy as np

import check_network as neon
from sympy import eye, kronecker_product


def flag_numerator(n):
    # Real and imaginary parts of (1,i)^n, times its adjoint. Divide by 2^n.
    basis = list(product((0,1),repeat=n))
    real = np.array([(1,0,-1,0)[sum(b)%4] for b in basis])
    imaginary = np.array([(0,1,0,-1)[sum(b)%4] for b in basis])
    return np.outer(real,real)+np.outer(imaginary,imaginary)


def check_independence():
    # Source order: first Bell data, first two flags, second Bell data, last flags.
    bell = np.array([1,0,0,1])
    projector = np.outer(bell,bell)
    data = np.kron(projector,projector)
    rho = np.kron(data,flag_numerator(4)).reshape((4,)*8)
    rho = rho.transpose(0,2,1,3,4,6,5,7).reshape(16,16,16,16)
    denominator = 64
    a = rho.trace(axis1=1,axis2=3)
    b = rho.trace(axis1=0,axis2=2)
    diff = rho*denominator - np.einsum('ik,jl->ijkl',a,b)
    assert np.array_equal(diff,-diff.swapaxes(0,2))
    assert np.array_equal(diff,-diff.swapaxes(1,3))
    delta_square = Fraction(int((diff**2).sum()),denominator**4)
    purities = [Fraction(int((x*x).sum()),denominator**2) for x in [a,b,rho]]
    assert delta_square == Fraction(1,4) and purities == [Fraction(1,2)]*3
    print('256D rho, marginal and global purities:',purities,'squared residual:',delta_square)


def axis_tables():
    z = np.diag([1,-1])
    x = np.array([[0,1],[1,0]])
    j = np.array([[0,1],[-1,0]])
    return [np.kron(z,np.eye(2,dtype=int)),np.kron(x,np.eye(2,dtype=int)),
            np.kron(-j,j)]  # Im(Y) = -J in this convention


def conditional_states():
    # Bob's ideal Bell read gives the four unnormalized branches with weight 1/4.
    # All following AC states are normalized conditional states, numerator /8.
    for b1,b2 in product(range(2),repeat=2):
        pair = np.zeros(4,dtype=int)
        pair[b2],pair[2+(1-b2)] = 1,(-1)**b1
        state = np.kron(np.outer(pair,pair),flag_numerator(2)).reshape((2,)*8)
        yield (b1,b2),state.transpose(0,2,1,3,4,6,5,7).reshape(16,16)


def projective_read():
    axes = axis_tables()
    signed = 0
    for (b1,b2),state in conditional_states():
        s = [(-1)**b2,(-1)**b1,-(-1)**(b1+b2)]
        for j,k,polarity in neon.settings:
            c = axes[j]+polarity*axes[k]  # measured spectral observable c/sqrt(2)
            assert np.all(c@c == 2*np.eye(4)) and np.all(np.count_nonzero(c,axis=1)==2)
            for ax,weight in [(j,1),(k,polarity)]:
                signed += s[ax]*weight*np.trace(state @ np.kron(axes[ax],c))
    assert signed == 12*4*8
    print('Spectral measurement score = 12/sqrt(2) = 6*sqrt(2)')


def realify(matrix):
    j = np.array([[0,1],[-1,0]])
    re = np.array(matrix.applyfunc(lambda z:z.expand(complex=True).as_real_imag()[0]),dtype=int)
    im = np.array(matrix.applyfunc(lambda z:z.expand(complex=True).as_real_imag()[1]),dtype=int)
    return np.kron(re,np.eye(2,dtype=int))+np.kron(im,j)


def terminal_read():
    two_ticks,read = neon.local_check()
    frames = neon.clifford_frames(neon.axes)
    alice = [next((g,n) for g,n,_ in frames if neon.conjugate_read(g,neon.Z)==a*n)
             for a in neon.axes]
    # System+ancilla+flag. Input columns ancilla=0. End read is the data bit.
    measured = np.kron(np.diag([1,-1]),np.eye(4,dtype=int))
    charlie = []
    for j,k,sign in neon.settings:
        for g,n,_ in frames:
            obs = neon.conjugate_read(g,read)/n
            v = [((axis*obs).trace()/2).expand() for axis in neon.axes]
            if v[j]*3==2 and sign*v[k]*3==2:
                u = realify(two_ticks*kronecker_product(g,eye(2)))[:,[0,1,4,5]]
                charlie.append((u.T@measured@u,9*n,v))
                break
    assert len(charlie)==6
    for gate in (neon.A,neon.B,neon.H,neon.S,neon.cnot):
        u = realify(gate)
        degree = np.count_nonzero(u[0])
        assert np.isin(u,[-1,0,1]).all() and np.array_equal(u.T@u,degree*np.eye(len(u)))
    total = Fraction()
    entries = 0
    for (b1,b2),state in conditional_states():
        signs = [(-1)**b2,(-1)**b1,-(-1)**(b1+b2)]
        for x,(g,n) in enumerate(alice):
            ua = realify(g)
            oa = ua.T @ axis_tables()[0] @ ua
            for (j,k,polarity),(oc,nc,v) in zip(neon.settings,charlie):
                for a,c in product((1,-1),repeat=2):
                    pa = n*np.eye(4,dtype=int)+a*oa
                    pc = nc*np.eye(4,dtype=int)+c*oc
                    mass = Fraction(int(np.trace(state@np.kron(pa,pc))),128*n*nc)
                    assert mass == (1+a*c*signs[x]*v[x])/16
                    total += mass*a*c*signs[x]*(int(x==j)+polarity*int(x==k))
                    entries += 1
    assert total==8 and entries==288
    print('Native real terminal reads with joint flags:',entries,'entries, score',total)


def swap_trials():
    # Two flags per launch, one per source. Each source swaps its own two copies.
    basis = list(product(range(2),repeat=4))  # A1 B1 A2 B2
    indices = {v:i for i,v in enumerate(basis)}
    def permute(swap_a,swap_b):
        return [indices[(c if swap_a else a,d if swap_b else b,
                         a if swap_a else c,b if swap_b else d)] for a,b,c,d in basis]
    def signs(rho):
        def mean(sa,sb):
            return Fraction(int(rho[range(16),permute(sa,sb)].sum()),int(rho.trace()))
        a,b,ab = mean(True,False),mean(False,True),mean(True,True)
        return [(1+i*a+j*b+i*j*ab)/4 for i,j in product((1,-1),repeat=2)]
    iid = signs(np.kron(flag_numerator(2),flag_numerator(2)))
    product_iid = signs(np.eye(16,dtype=int))
    persistent = signs(flag_numerator(4))
    # u = |+Y,+Y>, v = conjugate(u); normalize each by 2.
    # In the two-launch basis uu,uv,vu,vv add the off-diagonal terms
    # -( |uv><vu| + |vu><uv| )/8. The physical matrix is real.
    u = np.array([1,1j,1j,-1])
    uv,vu = np.kron(u,u.conj()),np.kron(u.conj(),u)
    interference = np.outer(uv,vu.conj())+np.outer(vu,uv.conj())
    assert (interference.imag==0).all()
    paired = 8*np.kron(flag_numerator(2),flag_numerator(2))-interference.real.astype(int)
    assert np.array_equal(paired.reshape(4,4,4,4).trace(axis1=1,axis2=3),
                          32*flag_numerator(2))
    assert iid == [Fraction(v,8) for v in (5,1,1,1)]
    assert product_iid == [Fraction(v,16) for v in (9,3,3,1)]
    assert persistent == [1,0,0,0]
    assert signs(paired)==product_iid
    print('Local SWAP pairs (++,+-,-+,--):',iid,product_iid,persistent)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use Python with assertions enabled.')
    check_independence()
    projective_read()
    terminal_read()
    swap_trials()
