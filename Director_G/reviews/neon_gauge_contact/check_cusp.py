"""Balanced Dirac-coin walk with a rational cusp potential, no periodic wrap.

Truncation uses an absorbing box. The sum of outgoing boundary norms is a
Duhamel bound on missed state norm in exact arithmetic. Values below use
double precision; this truncation bound does not include roundoff.
"""
import numpy as np


def propagate(q, radius, times):
    x = np.arange(-radius, radius+1)
    phase = np.ones(len(x), complex) if q == 0 else np.exp(-2j*np.pi*(np.abs(x)%q)/q)
    inv = 1/np.sqrt(2)
    right = np.zeros(len(x), complex)
    left = np.zeros_like(right)
    right[radius], left[radius] = inv, inv
    lost = 0.0
    radii = []
    for t in range(1,max(times)+1):
        rout = (right-1j*left)*inv
        lout = (left-1j*right)*inv
        lost += np.hypot(abs(rout[-1]), abs(lout[0]))
        right[1:] = phase[1:] * rout[:-1]
        left[:-1] = phase[:-1] * lout[1:]
        right[0], left[-1] = 0, 0
        if t in times:
            prob = abs(right)**2 + abs(left)**2
            rms = np.sqrt(np.dot(x*x,prob))
            tail = np.sum(prob[np.abs(x)>20])
            radii.append(rms)
            print(f"q={q:2d} t={t:6d} norm2={sum(prob):.12f} box RMS={rms:.8f} "
                  f"Pr[|x|>20]={tail:.8f} sum omitted norms={lost:.3g}")
    return radii


def bulk(q=32):
    m = q//2
    a = 1/np.sqrt(2)
    coin = np.array([[a,-1j*a],[-1j*a,a]])
    field = 2*np.pi/q
    for k in np.linspace(0, np.pi, 23):
        half = np.eye(2, dtype=complex)
        full = half.copy()
        for j in range(q):
            p = k + j*field
            full = (np.diag([np.exp(1j*p),np.exp(-1j*p)]) @ coin) @ full
            if j == m-1:
                half = full.copy()
        assert np.allclose(full, (-1)**m*half@half, atol=1e-13,rtol=0)
        expected = a**m*np.cos(m*k + field*m*(m-1)/2)
        assert abs(np.trace(half)/2-expected) < 2e-13
    speed = a**m
    rms = speed/np.sqrt(1+np.sqrt(1-speed*speed))
    print(f"bulk maximum={speed:.12f} sharp-launch bulk RMS coefficient={rms:.12f}")


if __name__ == '__main__':
    bulk()
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    for q, last, targets in [(0,150,(54.12,81.18)), (2,150,(54.12,81.18)),
                             (4,150,(23.41,35.07)), (8,500,(7.62,35.85)),
                             (16,500,(1.87,3.89)), (32,500,(3.07,2.07))]:
        actual = propagate(q, last+1, (100, last))
        assert np.allclose(actual, targets, atol=0.005, rtol=0)
    times = (4096, 16384, 65536, 131072, 262144)
    long_run = propagate(32, 1536, times)
    assert abs(long_run[-1] - 19.76474) < 0.0001
    for q, expected in [(0, 270.5990), (1024, 66.7310), (4096, 224.8724),
                        (65536, 268.2264), (1000000, 270.4462)]:
        assert abs(propagate(q, 501, (500,))[0]-expected) < 0.001
