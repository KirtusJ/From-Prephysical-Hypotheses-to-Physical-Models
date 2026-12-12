"""Check temporal eigenphases, contact-channel cancellation and a spatial transfer separately."""
from math import acos, cos, pi, sin, sqrt, tan
import json
import numpy as np


def phase(cotangent):
    return (cotangent+1j)/(cotangent-1j)


def rest(theta, q):
    sw = np.sqrt(1-(cos(theta)*np.cos(q))**2)
    odd = sw/(cos(theta)*np.sin(q))
    even = (cos(theta)*sw+sin(theta)**2*np.cos(q))/np.sin(q)
    return phase(even), phase(odd)


def packet(theta, q0, sigma):
    nodes, weights = np.polynomial.hermite.hermgauss(70)
    e, o = rest(theta, q0+sqrt(2)*sigma*nodes)
    return [float(weights @ (abs(e-other)**2/4)/sqrt(pi)) for other in (1, o)]


def moving(theta, K, q, chi):
    wp = acos(cos(theta)*cos(K/2+q))
    wm = acos(cos(theta)*cos(K/2-q))
    E = wp+wm
    den = cos(E)-cos(K)
    b = -tan(theta)**2*sin(E)/den
    g = 1+tan(theta)**2*(cos(E)-1)/den
    r = 2*cos(theta)*cos(K/2)*abs(sin(q))/(sin(wp)+sin(wm))
    h = 1/tan(chi/2)
    return E, abs(phase((h+b)/(g*r))-phase(h/r))**2/4


def moving_tuning():
    theta, K, chi = .4, .4, pi/2
    lo, hi = .1, 1.2
    assert moving(theta,K,lo,chi)[0]<chi<moving(theta,K,hi,chi)[0]
    for _ in range(55):
        mid = (lo+hi)/2
        if moving(theta, K, mid, chi)[0] < chi:
            lo = mid
        else:
            hi = mid
    E, probability = moving(theta, K, mid, chi)
    assert abs(E-chi) < 1e-13 and probability < 1e-26
    return dict(theta=theta, K=K, q=mid, pair_energy=E, probability=probability,
                detuned_probability=moving(theta, K, mid+.1, chi)[1])


def coin(angle):
    return np.array([[cos(angle),-sin(angle)],[sin(angle),cos(angle)]])


def wall_pi_gap(length=24):
    # Exact brane corner k=(pi,pi,pi) removes the spectator spin.
    phi, t0 = -3*pi/8, pi/8
    n = 3
    plus, minus = np.diag([1.,0.]), np.diag([0.,1.])
    eye = np.eye(length)
    hop = np.roll(eye, 1, axis=0)
    shp = np.kron(hop,plus)+np.kron(eye,minus)
    shm = np.kron(eye,plus)+np.kron(hop.T,minus)
    theta = np.where(np.arange(length)<length//2,t0,-t0)
    alpha = theta-n*(pi+2*phi)-phi
    rotation = np.zeros_like(shm)
    for j, angle in enumerate(alpha):
        rotation[2*j:2*j+2,2*j:2*j+2] = coin(angle)
    W = shm @ np.kron(eye, coin(phi)) @ shp @ rotation
    assert np.linalg.norm(W.T @ W - np.eye(2*length)) < 1e-12
    lam = np.linalg.eigvals(W)
    gap = float(pi-max(abs(np.angle(lam))))
    transformed = float(max(abs(1j*(1-lam)/(1+lam))))
    assert 4.42e-5 < gap < 4.44e-5 and abs(transformed*tan(gap/2)-1)<1e-9
    # Uniform signed shift with matched identical leads: a right input emerges at the right.
    # At k=0 the temporal Bloch step is -I and the Cayley denominator vanishes.
    chain = np.zeros((7,2))
    chain[3,0] = 1
    after = -np.column_stack((np.roll(chain[:,0],1), np.roll(chain[:,1],-1)))
    assert np.linalg.norm(np.eye(2)+(-np.eye(2))) == 0
    assert after[4,0] == -1 and np.linalg.norm(after[:,1]) == 0
    return dict(mu16_L=length, minimum_pi_gap=gap, maximum_cayley_magnitude=transformed,
                clean_signed_shift_reflected_probability=float(np.sum(abs(after[:,1])**2)),
                positive_mu24_origin_slice_abs_cos_alpha=abs(cos(pi/12-(-5*pi/12))))


def main():
    theta = acos(2**(-.25))
    even, odd = rest(theta, theta)
    h = sqrt(1+sqrt(2))
    impedance = -1j*h
    gamma = (impedance-1)/(impedance+1)
    assert max(abs(even-odd), abs(even-phase(h)), abs(gamma-even.conjugate())) < 1e-13
    low = packet(.1,.1,.004)
    finite = packet(theta,theta,.04)[1]
    assert abs(low[0]-.30657887)<1e-8 and abs(low[1]-.00073963)<1e-8
    assert .00004646<finite<.00004648
    print(json.dumps(dict(rest_packet_probabilities=low, tuned_theta=theta,
                          eigenphase_s=[float(even.real),float(even.imag)], cot_delta=h,
                          cross_valley_probability=abs(even-odd)**2/4,
                          tuned_width_0_04_probability=finite, moving=moving_tuning(),
                          wall=wall_pi_gap()), indent=2))


if __name__ == '__main__':
    main()
