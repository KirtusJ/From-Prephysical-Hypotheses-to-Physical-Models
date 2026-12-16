"""Exact tests for the adjoint torus and sharp comparison. No PDE discretization."""
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import formal, need


def square(a):
    # Matrix of X -> |[a,X]|^2 in a unit-bracket basis.
    v = sum(x*x for x in a)
    return [[(i==j)*v-x*y for j,y in enumerate(a)] for i,x in enumerate(a)]


def combine(a,b):
    return [[x+y for x,y in zip(u,v)] for u,v in zip(a,b)]


def block(e,c,k):
    # e^2+c^2=1. Half-angle parametrization for another rational circle.
    d = e*e
    q = e*c*2*k/(1+k*k)
    s = e*c*(1-k*k)/(1+k*k)
    w = q*q
    need(q>0 and s>0 and w+s*s+d*d==d,'perturbation size')
    need(w<min(d*d/4,F(1,8)), 'Fourier gap')
    ax = (-d,0,0)
    orbit = [(s,q,0),(s,0,q),(s,-q,0),(s,0,-q)]
    # Four equally spaced samples integrate trigonometric degree two exactly.
    blocks = [combine(square(ax),square(y)) for y in orbit]
    b = [[sum(g[i][j] for g in blocks)/4 for j in range(3)] for i in range(3)]
    need(b==[[w,0,0],[0,d-w/2,0],[0,0,d-w/2]],'constant Gram')
    # Rotate by angle x into the frame in which the y-connection is constant.
    h = combine(square((1+ax[0],0,0)),square(orbit[0]))
    need(h[0][2]==h[1][2]==0 and h[2][2]==1-d,'orthogonal mode')
    a,t,m = h[0][0], h[1][1], h[0][1]
    need(a+t==1-d and a*t-m*m==w*(1-d)**2,'characteristic polynomial')
    test = lambda z: (a-z)*(t-z)-m*m
    lo = (1-d)*w
    hi = lo*(1+2*w)
    need(0<lo<hi<w and test(lo)>0>test(hi),'relative bracket')
    need(a-m*m/t==w*(1-d)**2/(1-d-w),'static elimination')
    trial = q*s/(1-d)
    rayleigh = (a + 2*m*trial+t*trial*trial)/(1+trial*trial)
    need(lo<=rayleigh<=w*(1-d+w+w*w/(1-d)**2),'trial bound')
    return hi < (1-d/2)*w


def crossing():
    # z+z^2+z^3-1 is strictly increasing.
    a,b = F(1,2),F(1)
    for _ in range(90):
        z = (a+b)/2
        if z**3+z**2+z<1:
            a=z
        else:
            b=z
    need(F(543689012692076,10**15) < a < b < F(543689012692077,10**15),'switch')
    return a,b


def main():
    a,b = crossing()
    count = higher = earlier = 0
    for i in range(1,40):
        p = F(i,40)
        e,c = 2*p/(1+p*p),(1-p*p)/(1+p*p)
        d=e*e
        for r in (8,32,4096,2**192):
            need(block(e,c,e/r),'half coefficient escaped')
            count+=1
        # Fourier eigenvalues of the flat constant connection on two charged lines.
        weight = min((n-e)**2 for n in range(-2,3))
        if e>b:
            need(weight==(1-e)**2 < (1-d)*d,'mode exchange')
            higher+=1
        else:
            need(e<a and weight>=(1-d)*d,'uncrossed estimate')
            earlier+=1
    need(earlier and higher and count==156,'sample counts')
    n = len(formal('SmallSpectrum','U56'))
    print('PASS U56.',count,'rotating cases.',earlier,'and',higher,'constant cases.',
          n,'recorded Lean declarations.')


if __name__ == '__main__':
    main()
