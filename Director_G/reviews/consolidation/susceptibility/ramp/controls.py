"""Exact moment bounds, finite ramps, and a two-state detector comparison."""
from fractions import Fraction as Q
from itertools import product
from math import cos, exp, sin, sqrt

import numpy as np
from scipy.linalg import expm

g, p = Q(1), Q(5, 16)
x = sum(Q(1, 2)/(b+p) for b in (1, 4))
lo, hi = x/(1-p*x), (1+p/g)*x
assert (x,lo,hi) == (Q(80,161),Q(10,17),Q(15,23))
assert lo < Q(5,8) < hi
assert 1/(1/x-p) == lo
for hard in (16, 256, 4096):
    w = (x-1/(hard+p))/(1/(g+p)-1/(hard+p))
    assert 0 < w < 1 and w/(g+p)+(1-w)/(hard+p)==x
    print("fixed reading, high pole", hard, "static", float(w/g+(1-w)/hard))

# Autonomous augmented flow computes the finite ramp independently of quadrature.
rate, duration = 0.25, 32
def response(b, gamma):
    evolution = np.array([[0,1,0],[-b,-gamma,1],[0,0,rate]])
    return (expm(duration*evolution) @ [0,0,exp(-rate*duration)])[0]

for gamma, b in product((0,1,2,5),(1,4)):
    infinite = 1/(b+rate*rate+rate*gamma)
    assert abs(response(b,gamma)-infinite) <= exp(-rate*duration)/(rate*sqrt(b))
observed = (response(1,1)+response(4,1))/2
tail = exp(-rate*duration)/rate
print("two-mode reading", observed, "static interval",
      (observed-tail)/(1-float(p)*(observed-tail)), (1+float(p))*(observed+tail))

# Couple an initially excited or ground two-level probe to a fresh oscillator.
# Exact exponentiation in excitation sectors; an upper cutoff only enters this replay.
r, time = 1/3, 0.73
up, down = 0., 0.
for n in range(40):
    weight=(1-r)*r**n
    for initial, block in (("up",n),("down",n+1)):
        h=np.array([[0,sqrt(block)],[sqrt(block),0]])
        transition=abs(expm(-1j*time*h)[0,1])**2
        if initial=="up":
            up+=weight*transition
        else:
            down+=weight*transition
assert abs(up-r*down) < 1e-14
print("thermal probe", up,down, "ratio", up/down)

# Classical stationary real oscillator with uniform phase, matched vacuum
# symmetrized correlation in units with zero-point position variance 1.
for t in (0,0.17,0.9,2.7):
    angles=np.arange(64)*2*np.pi/64
    assert abs(2*np.mean(np.cos(angles+t)*np.cos(angles))-cos(t))<1e-14
    qubit=expm(-1j*np.array([[.3,1+.2j],[1-.2j,-.4]])*t)
    assert abs(abs(qubit[0,1])**2-abs(qubit[1,0])**2)<1e-14
assert abs(sin(np.pi/2)**2-1)<1e-14

half_flip = sin(np.pi/4)**2
memoryless = 2*half_flip*(1-half_flip)
coherent = sin(2*np.pi/4)**2
assert abs(memoryless-0.5)<1e-14 and abs(coherent-1)<1e-14
print("two unobserved half pulses: coherent",coherent,"memoryless",memoryless)
