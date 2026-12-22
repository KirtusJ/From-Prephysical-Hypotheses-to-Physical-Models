"""Deterministic tests of tile geometry and limiting Gaussian laws. No gauge configurations sampled."""
import json
from itertools import combinations, product
import math
import numpy as np
from scipy.special import roots_legendre, ive
from scipy.integrate import quad


def require(condition, msg):
    if not condition:
        raise ArithmeticError(msg)


def shift(x, i):
    return tuple(t + int(i == j) for j, t in enumerate(x))


def geometry(n):
    # A coordinate tree ends at x along its last nonzero coordinate.
    v = list(product(range(n), repeat=4))
    e = [(x, i) for x in v for i in range(4) if x[i] + 1 < n]
    tree = {(x, i) for x, i in e if not any(x[i+1:])}
    free = {z: k for k, z in enumerate(sorted(set(e) - tree))}
    d = []
    for x in v:
        for i, j in combinations(range(4), 2):
            if x[i] == n-1 or x[j] == n-1:
                continue
            row = [0] * len(free)
            for edge, sign in [((x, i), 1), ((shift(x, i), j), 1),
                               ((shift(x, j), i), -1), ((x, j), -1)]:
                if edge in free:
                    row[free[edge]] += sign
            d.append(row)
    # Rank over F2 certifies full column rank over R. Entries are integers.
    basis = {}
    for row in d:
        val = sum((entry & 1) << j for j, entry in enumerate(row))
        while val:
            lead = val.bit_length() - 1
            if lead not in basis:
                basis[lead] = val
                break
            val ^= basis[lead]
    require(len(tree) == n**4-1, "tree")
    require(len(basis) == len(free) == 3*n**4 - 4*n**3 + 1, "rank")
    require(2*len(free)-len(d) == 2*(2*n**3-3*n**2+1), "trace loss")
    return [n, len(d), len(free), len(free)-len(d)//2]


def cells():
    n = 4
    counts = {}
    for x in product(range(n), repeat=4):
        for ij in combinations(range(4), 2):
            # Disseminate the face at lower transverse coordinates.
            y = tuple(x[i] if i in ij else (x[i] + x[i] % 2) % n for i in range(4))
            counts[(y, ij)] = counts.get((y, ij), 0)+1
    require(len(counts) == 6*n**4//4 and set(counts.values()) == {4}, "reflections")
    return [len(counts), max(counts.values())]


def spectrum(s, nodes):
    # In the first octant use q = s*k. Beyond the numerical window the
    # exponential damping is large. These are convergence checks only.
    x, w = roots_legendre(nodes)
    stop = min(s*math.pi, 75.)
    q = (1+x)*stop/2
    k = q/s
    a = (2*s*np.sin(k/2))**2
    w = w * stop / (2*math.pi)
    D = (np.sinc(q/(2*math.pi))/np.sinc(k/(2*math.pi)))**2
    y, z = a[:, None], a[None, :]
    ww = w[:, None]*w[None, :]
    dd = D[:, None]*D[None, :]
    out = np.zeros(4)
    for i in range(nodes):
        theta = 2*np.arcsinh(np.sqrt(a[i]+y+z)/(2*s))
        base = w[i]*ww*(a[i]+y)/(2*s*np.sinh(theta))
        lag = np.exp(-s*theta)
        out[0] += np.sum(base*lag)
        pair = base*D[i]*dd*(np.expm1(-s*theta)/(s*np.expm1(-theta)))**2
        for j in (1, 2, 3):
            out[j] += np.sum(pair*lag**j)
    return out


def bessel(j):
    # Schwinger integral of the four-dimensional projection symbol.
    def f(t):
        i0, i1, ij = ive([0, 1, j], 2*t)
        return 4*(i0-i1)*i0*i0*ij
    val, err = quad(f, 0., np.inf, epsabs=1e-13, epsrel=3e-12, limit=300)
    require(err < 1e-10, "Bessel quadrature estimate")
    return val


def round9(v):
    return float(f"{v:.9g}")


def measure(s):
    mid, fine = spectrum(s, 76), spectrum(s, 124)
    require(np.max(abs(mid-fine)) < 2e-7, f"resolution at s={s}")
    x, c, d, e = fine
    require(0 < e < d < c < 0.5, "slab covariance ordering")
    if s <= 16:
        require(abs(x-s**4*bessel(s)) < 1e-7, f"Bessel at s={s}")
    # The hypercube variance is exactly 1/2 by permutation symmetry.
    delta = ((1-c*c)**(-1.5)-(1-d*d)**(-1.5))/8
    require(delta > 0, "three-color signal")
    return dict(s=s, scaled_axial=round9(x), slab=list(map(round9, fine[1:])),
                three_color_difference=round9(delta))


def link():
    report = []
    for beta in (1, 4, 16, 64, 256, 1024):
        t = 6*beta
        exact = ive(2, t)/ive(1, t)
        upper = math.sqrt(t/(1+t))
        require(0 < exact <= upper < 1, "fundamental condition")
        report.append([beta, round9(exact), round9(upper)])
    return report


if __name__ == "__main__":
    require(abs(bessel(0)-0.5) < 1e-11, "diagonal")
    grid = [measure(s) for s in (1, 2, 4, 8, 16, 64, 256, 1024)]
    require(abs(grid[-1]["scaled_axial"]-1/math.pi**2) < 1e-6, "asymptotic")
    print(json.dumps(dict(tiles=[geometry(n) for n in (2, 3, 4, 5)],
                          cells=cells(), spectral=grid, SU2_link=link()), indent=2))
