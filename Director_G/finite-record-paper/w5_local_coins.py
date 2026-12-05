"""Exact Gaussian-rational controls for five-step cancellation with local coins."""
from collections import defaultdict
from itertools import product
from sympy import I, Matrix, Rational, conjugate, diag, eye, simplify, sqrt

# Rail order is R, L. Each tuple is a Pythagorean triple.
def coin(a,b,c):
    return Matrix([[Rational(a,c),Rational(b,c)], [Rational(b,c),-Rational(a,c)]])

def norm2(z):
    return simplify(z*conjugate(z))

def check(equal_return, phase, width, closed=False, maximize=False, full_return=False):
    U = {(t,x): diag(I**((x+t)%4),1)*coin(5,12,13)*diag(1,I**(t%4))
         for t in range(1,6) for x in range(1-t,t,2)}
    U[1,0] = coin(3,4,5)
    U[2,-1] = coin(4,3,5) if equal_return else coin(3,4,5)
    U[2,1] = coin(3,4,5)
    if closed:
        U[4,1] = eye(2)
    if maximize:
        splitter = Matrix([[1,1],[1,-1]])/sqrt(2)
        mirror = Matrix([[0,1],[1,0]])
        U[3,0] = U[5,0] = splitter
        U[4,-1] = U[4,1] = mirror
        if full_return:
            U[1,0] = splitter
            U[2,-1] = U[2,1] = mirror
    classical_joint = defaultdict(int)
    amplitudes, classical = defaultdict(int), defaultdict(int)
    for word in product((1,-1),repeat=5):
        x, rail, tag, amp = 0,1,0,1
        for t,step in enumerate(word,1):
            amp *= U[t,x][int(step==-1),int(rail==-1)]
            if (t,x,step)==(3,0,1):
                amp *= phase
            x += step
            if width == 2 and t == 2 and x == 0:
                tag ^= 1 | (2 if step == 1 else 0)
            if width == 3 and t in (1,2) and step == -1:
                tag ^= 1 << (t-1)
            if t == 3 and x != -1 and step == -1:
                tag ^= 1 << (width-1)
            rail = step
        amplitudes[x,rail,tag] += amp
        classical_joint[x,rail,tag] += norm2(amp)
        classical[x,rail] += norm2(amp)
    observed = defaultdict(int)
    for (x,rail,tag), amp in amplitudes.items():
        observed[x,rail] += norm2(amp)
    a = norm2(U[1,0][1,0]*U[2,-1][0,1])
    b = norm2(U[1,0][0,0]*U[2,1][1,0])
    delta = {}
    for vertex in classical:
        x,r = vertex
        predicted = 0
        if x == r:
            j = int(r==-1)
            z = (phase*U[3,0][0,0]*conjugate(U[3,0][1,0])*
                 U[4,1][1,0]*conjugate(U[4,-1][0,1])*
                 U[5,0][j,1]*conjugate(U[5,0][j,0]))
            predicted = (a-b)*(z+conjugate(z))
            if r == 1:
                visibility = abs(simplify(z+conjugate(z)))
        delta[vertex] = simplify(observed[vertex]-classical[vertex])
        assert simplify(delta[vertex]-predicted)==0
    joint_tv = sum(abs(norm2(amp)-classical_joint[key]) for key,amp in amplitudes.items())/2
    position_tv = sum(abs(change) for change in delta.values())/2
    assert simplify(joint_tv-(a+b)*visibility)==0
    assert simplify(position_tv-abs(a-b)*visibility)==0
    if maximize and phase == 1:
        assert visibility == Rational(1,2)
    if full_return:
        assert position_tv == 0 and joint_tv == Rational(1,2)
    return delta[1,1]

for width in (2,3):
    for phase in (1,I,-1,-I):
        assert check(True,phase,width)==0
        assert check(False,phase,width,closed=True)==0
    residuals = [check(False,p,width) for p in (1,I,-1,-I)]
    assert any(residuals) and sum(residuals)==0
    print('width',width,'open unequal-return discrepancies at (1,R):',residuals)
    check(False,1,width,maximize=True)
    check(True,1,width,maximize=True,full_return=True)
    print("Matched positions and resolved TV 1/2 at full return.")
