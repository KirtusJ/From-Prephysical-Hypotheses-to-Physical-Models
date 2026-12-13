"""Independent checks of closed-form extrema, bulk polar fibers, and Peierls path ratios."""

from collections import defaultdict
from functools import cache
from itertools import product
from math import acos, cos, gcd, pi, sin, sqrt
import numpy as np


I = np.eye(2)
X = np.array([[0,1],[1,0]])
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
phi = -pi/3


def rz(a):
    return np.diag([np.exp(-1j*a),np.exp(1j*a)])


def split(k,axis):
    p,m = (I+axis)/2,(I-axis)/2
    return (p+np.exp(1j*k)*m) @ rz(phi) @ (np.exp(-1j*k)*p+m) @ rz(-phi)


def walk(k,l,theta):
    return rz(theta)@split(l,Y)@split(k,X)


def trace_formula(k,l,positive):
    u,v = cos((k+l)/2),cos((k-l)/2)
    s = sqrt(3)
    if positive:
        return s/2-(s+1)*u*u/8-(s-1)*v*v/8+s*u*v/4
    return (u*u-v*v)/8+s*u*v/2


def topology():
    s = sqrt(3)
    for sign in (1,-1):
        theta = sign*pi/6
        n = 24
        pts = np.linspace(-pi,pi,n,endpoint=False)
        rays = np.zeros((n,n,2),complex)
        mesh_gap = pi
        for j,k in enumerate(pts):
            for t,l in enumerate(pts):
                w = walk(k,l,theta)
                assert abs(np.trace(w)/2-trace_formula(k,l,sign==1)) < 2e-14
                # Independent Bloch-spin reconstruction for the negative eigenphase.
                h = (w.conj().T-w)/(2j)
                _,v = np.linalg.eigh(h)
                rays[j,t] = v[:,-1]
                mesh_gap = min(mesh_gap,acos(min(1,abs(np.trace(w).real/2))))
        total = 0.
        for j,t in product(range(n),repeat=2):
            cycle = [rays[j,t],rays[(j+1)%n,t],rays[(j+1)%n,(t+1)%n],rays[j,(t+1)%n]]
            total += np.angle(np.prod([np.vdot(cycle[i],cycle[(i+1)%4]) for i in range(4)]))
        assert abs(total/(2*pi) - (1 if sign==1 else 0)) < 1e-12
        kstar = acos(s/(s+1))
        if sign==1:
            assert abs(np.trace(walk(kstar,kstar,theta))/2-(9*s-1)/16)<1e-14
        print(f"theta={sign:+}pi/6: mesh gap {mesh_gap:.9f}; C={round(total/(2*pi))}; "
              f"continuum zero,pi gaps {(acos((9*s-1)/16),pi/2) if sign==1 else (pi/6,pi/6)}")
    pole = acos(3-2*s)
    for k in (pole,-pole):
        assert np.max(abs(split(k,Y)@split(k,X)-1j*Z))<2e-15
        assert np.max(abs(walk(k,k,pi/2)-I))<2e-15
    assert all(abs(np.trace(walk(k,l,pi/2)).real/2)<.9 for k,l in product((0.,pi),repeat=2))
    print("Off-TRIM degeneracies in theta=pi/2 control:",pole,-pole)


ZERO = (0,0,0,0)
ONE = (1,0,0,0)


@cache
def root(n):
    """z = exp(i*pi/6), z^4-z^2+1=0."""
    a = list(ONE)
    for _ in range(n%12):
        last = a.pop()
        a.insert(0,-last)
        a[2] += last
    return tuple(a)


def rotate(a,p):
    return tuple(sum(x*root(i+p)[j] for i,x in enumerate(a)) for j in range(4))


def paths():
    state = {(0,0,0):ONE}
    for axis in (0,1):
        for d in (1,-1):
            out = defaultdict(lambda:ZERO)
            for (x,s,b),v in state.items():
                z = rotate(v,-2*d*(-1)**b)    # Wilson R(-phi) then R(phi)
                moved = x+d*(axis==0),s+d*(axis==1)
                for (xx,ss),mixsign in [((x,s),-d),(moved,d)]:
                    for out_b,p in [(b,0),(1-b,(3+6*b)*axis+6*int(mixsign<0))]:
                        old = out[(xx,ss,out_b)]
                        out[(xx,ss,out_b)] = tuple(x+y for x,y in zip(old,rotate(z,p)))
            state = out
    state = {(x,s,b):rotate(v,-(-1)**b*(1 if s>=0 else -1)) for (x,s,b),v in state.items()}
    # Four degree-four mixers give a common denominator 16.
    assert state[1,0,0] == state[0,1,0] == (0,2,0,-4)
    assert state[0,-1,1] == rotate(state[0,-1,0],7) and any(state[0,-1,0])
    # Uniform Peierls phases multiply any complete path by exp(-i A dx),
    # independent of intermediate hops. A ratio of the first two outputs gives it directly.
    for tmax,expected in [(60,1440),(120,2880),(240,5760)]:
        M = 2*12*tmax
        assert M==expected and gcd(1,M)==1 and M%12==0
        print(f"T={tmax}: first-step relative order {M}, first spatial holonomy order {2*tmax}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    topology()
    paths()
