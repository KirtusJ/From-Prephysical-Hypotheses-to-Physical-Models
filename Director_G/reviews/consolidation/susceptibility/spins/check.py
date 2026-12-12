"""Compare full spin Hamiltonians, static response, and sequential excitation."""
import numpy as np
from scipy.linalg import eigh, expm

lower = np.array([[0.,1.],[0.,0.]])
one = np.eye(2)


def at_site(op, index, count):
    result = np.ones((1,1))
    for site in range(count):
        result = np.kron(result, op if site == index else one)
    return result


def audit(a, b, omega=1.3):
    count = len(a)
    lowers = [at_site(lower,i,count) for i in range(count)]
    A, B = (sum(w*op for w,op in zip(port,lowers)) for port in (a,b))
    free = omega*sum(op.T@op for op in lowers)
    Qa,Qb = A+A.T,B+B.T
    vac = np.eye(2**count)[:,0]
    wave = A.T@vac
    r, overlap = a@b, (a*a)@(b*b)
    pair = B.T@wave
    curvature = pair@pair
    assert np.isclose(curvature, 1+r*r-2*overlap)
    def response(bias):
        energies, states = eigh(free-bias*Qa)
        amplitudes = states[:,1:].T @ Qb @ states[:,0]
        value = 2*sum(amplitudes**2/(energies[1:]-energies[0]))
        factor = omega**2/(omega**2+4*bias**2*a*a)**1.5
        assert np.isclose(value, 2*(b*b)@factor)
        return value
    h=.001
    apparent = omega**3*(response(0)-response(h))/(12*h*h)
    assert -1e-8 <= overlap-apparent <= 5*(h/omega)**2 + 1e-8
    H = np.kron(lower,B.T)+np.kron(lower.T,B)
    start = np.kron([0.,1.],wave)
    def emission(t):
        ket=expm(-1j*t*H)@start
        return float(np.sum(abs(ket[:2**count])**2))
    assert abs(emission(.0001)/1e-8 - curvature) < 2e-7
    if count==2 and abs(r)<1e-10:
        assert abs(emission(np.pi/2)-curvature)<1e-12
    return curvature, emission(np.pi/2), apparent

for theta in (0.,np.pi/8,np.pi/4):
    a = np.array([np.cos(theta),np.sin(theta)])
    b = np.array([-a[1],a[0]])
    print("theta",theta,"curvature, half-swap emission, bias estimate", audit(a,b))
rng = np.random.default_rng(321)
for n in (2,3,4):
    a,b=rng.normal(size=(2,n))
    audit(a/np.linalg.norm(a),b/np.linalg.norm(b))
print("three random-profile checks passed")
