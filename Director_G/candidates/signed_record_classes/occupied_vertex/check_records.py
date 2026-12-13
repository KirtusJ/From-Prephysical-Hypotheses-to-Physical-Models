"""Independent exact history enumeration, ring-current read and memory functional."""
from fractions import Fraction as Q
from itertools import product
from math import log2

from sympy import I, Matrix, Rational, conjugate, eye, kronecker_product as kron, simplify, sqrt


words = list(product((0,1),repeat=4))


def verify_history(t):
    e = (1-t)/2
    r = e/(1-e)
    def step(old, new):
        if old:
            return 1-new
        return r if new else 1-r
    histories, markov = [dict(),dict()], [dict(),dict()]
    for word in words:
        a,b,c,d = word  # A0,B0,A1,B1
        u,m,w,v = a^b,c^b,a^d,1^c^d
        for order,middle in enumerate((m,w)):
            count = u+v+middle
            histories[order][word] = ((1-3*e) if count==0 else e if count==1 else Q(0))/2
            markov[order][word] = (e if u else 1-e)*step(u,middle)*step(middle,v)/2
    for laws in [histories,markov]:
        for order,law in enumerate(laws):
            assert sum(law.values())==1
            for j,k in [(0,0),((1,0) if order==0 else (0,1)),(1,1)]:
                for x,y in product((0,1),repeat=2):
                    mass = sum(p for word,p in law.items()
                               if word[2*j]==x and word[2*k+1]==y)
                    assert mass == (1+(-1)**(x^y^(j*k))*t)/4
    def distance(laws):
        return sum(abs(laws[0][s]-laws[1][s]) for s in words)/2
    assert distance(histories)==2*t-1
    assert distance(markov)==t*(3*t-1)/(1+t)
    def entropy(values):
        return -sum(float(x)*log2(float(x)) for x in values if x)
    memory = (1-e)*(2*entropy([r,1-r])-entropy([1-2*r,r,r]))
    print('t, history TV, Markov TV, required conditional information in bits:',
          t,distance(histories),distance(markov),float(memory))


def ring_check():
    # Units hbar=g=1. A cyclic real Hamiltonian and two stationary waves.
    shift = Matrix([[0,0,1],[1,0,0],[0,1,0]])
    h = -(shift+shift.T)
    omega = (-1+I*sqrt(3))/2
    for sign in (1,-1):
        state = Matrix([omega**(sign*j)/sqrt(3) for j in range(3)])
        assert (h*state-state).applyfunc(simplify)==Matrix.zeros(3,1)
        assert all(simplify(a*conjugate(a))==Rational(1,3) for a in state)
        currents = []
        for j in range(3):
            k = (j+1)%3
            oriented = conjugate(state[k])*h[k,j]*state[j]
            currents.append(simplify((oriented-conjugate(oriented))/I))
        assert all(simplify(x-sign/sqrt(3))==0 for x in currents)
        # Measure on bond 0->1. The third level gives output zero.
        current = Matrix([[0,-I,0],[I,0,0],[0,0,0]])
        for outcome in (-1,0,1):
            projector = eye(3)-current**2 if outcome==0 else (current**2+outcome*current)/2
            probability = simplify((state.H*projector*state)[0])
            expected = Rational(1,3) + (outcome*sign/(2*sqrt(3)) if outcome else 0)
            assert simplify(probability-expected)==0
        print('ring orientation',sign,'three equal site masses, bond read mean',currents[0])


def real_source():
    # One logical bit and two source spectators, followed by a Bell-state encoding.
    h = Matrix([[1,1],[1,-1]])/sqrt(2)
    u = eye(8)[:,0]
    def permute(cycles,vector):
        result=Matrix(vector)
        for cycle in cycles:
            for a,b in zip(cycle,cycle[1:]+cycle[:1]):
                result[b]=vector[a]
        return result
    u = kron(eye(2),h,h)*u
    for cycles in [[(3,4)],[(1,5)]]:
        u = kron(eye(4),h)*permute(cycles,u)
    u = permute([(1,4,6),(5,7)],u)
    assert u == Matrix([3,0,2,0,1,0,1,1])/4
    encoding=Matrix([[1,0],[0,1],[0,1],[-1,0]])/sqrt(2)
    state=kron(encoding,eye(4))*u
    for a,b in product(range(2),repeat=2):
        wave=kron(h**a,h**b,eye(4))*state
        for out in range(4):
            block=wave[4*out:4*out+4,:]
            parity=(out//2)^(out%2)^(a*b)
            assert (block.H*block)[0].simplify()==Rational(13 if parity==0 else 3,32)
    print('Real sharp-start source: all 16 binary setting/outcome masses verified.')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    for t in (Q(1,2),Q(5,8),Q(2,3),Q(3,4),Q(1)):
        verify_history(t)
    ring_check()
    real_source()
