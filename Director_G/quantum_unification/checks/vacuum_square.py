"""Optional floating-point comparison of square determinants, not probabilities.

Run with one BLAS thread. Numpy, roughly 120 MB at the largest matrix.
"""
from math import log, pi
import numpy as np


def slope(a, size):
    b = 2 - a
    n = np.arange(1, size+1, dtype=float).reshape(-1, 1)
    m = n.T
    kernel = ((a-b)/(2*pi))*np.sqrt(n*m)/((n+a*m)*(n+b*m))
    pair = kernel*(1-(-1)**n*np.exp(1j*pi*a*m))
    gram = np.eye(size) + pair @ pair.conj().T
    return np.log(np.diagonal(np.linalg.cholesky(gram)).real).sum()


def main():
    for a in (0.5, 0.1, 0.98, 1.0):
        d = log(a/(2-a))/2
        expected = d*d/(6*(pi*pi+d*d))
        last = slope(a, 32)
        for n in (64, 128, 256, 512, 1024):
            now = slope(a, n)
            observed = (now-last)/log(2)
            print(a, n, observed, expected, now-expected*log(n))
            last = now
        if not abs(observed-expected) <= 0.002*expected:
            raise RuntimeError((a, observed, expected))
    print("PASS four finite square determinant comparisons")


if __name__ == "__main__":
    main()
