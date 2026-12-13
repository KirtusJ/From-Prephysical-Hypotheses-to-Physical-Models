"""Local modular gauge swaps, total-number sectors, and a strict two-tick dilation."""
from collections import Counter
from itertools import product
from math import comb, cos, pi, sin, sqrt
import numpy as np


def defects(n, e):
    return tuple((e[j]-e[j-1] - n[j] + j % 2) % 3 for j in range(len(n)))


def target(n, e, j):
    k = (j+1) % len(n)
    if n[j] == n[k]:
        return None
    new_n = list(n)
    new_n[j], new_n[k] = n[k], n[j]
    new_e = list(e)
    new_e[j] = (e[j] - n[j]+n[k]) % 3
    return tuple(new_n), tuple(new_e)


def gauge():
    sites = 4
    neutral = Counter()
    bare_syndrome_changes = 0
    for n, e in product(product(range(2), repeat=sites), product(range(3), repeat=sites)):
        syndrome = defects(n, e)
        if not any(syndrome):
            neutral[sum(n)] += 1
        for j in range(sites):
            out = target(n, e, j)
            if out:
                assert defects(*out) == syndrome and target(*out, j) == (n, e)
                assert defects(out[0], e) != syndrome
                bare_syndrome_changes += 1
    assert neutral == {2:18}
    allowed = {n:comb(10, n) for n in range(11) if (n-5) % 3 == 0}
    assert sum(allowed.values()) == 342
    # For fixed exterior fluxes all internal link residues are determined successively.
    print(f"four-site ring neutral counts {dict(neutral)}, {bare_syndrome_changes} "
          f"undressed active bond columns change syndrome; open ten-site sectors {allowed}")


def compile_bond(tau):
    # Use local matter+link coordinates (n_left,n_right,e) and a neutral spectator bit.
    local = list(product(range(2), range(2), range(3), range(2)))
    index = {state:i for i, state in enumerate(local)}
    H = np.array([[1, 1], [1, -1]])/sqrt(2)
    a = np.zeros((len(local), len(local)), complex)
    desired = np.zeros_like(a)
    diagonal = np.ones(len(local), complex)
    for e, flag in product(range(3), range(2)):
        pair = [index[(1,0,e,flag)],index[(0,1,(e-1)%3,flag)]]
        a[np.ix_(pair, pair)] = H
        diagonal[pair] = [np.exp(-1j*tau), np.exp(1j*tau)]
        desired[np.ix_(pair, pair)] = [[cos(tau),-1j*sin(tau)],[-1j*sin(tau),cos(tau)]]
    for n, e in product(range(2), range(3)):
        idle = [index[(n,n,e,i)] for i in range(2)]
        a[np.ix_(idle, idle)] = H
        desired[np.ix_(idle, idle)] = np.eye(2)
    b = diagonal[:, None]*a
    for layer in [a,b]:
        assert np.all((abs(layer)>0).sum(axis=0)==2)
        assert np.all((abs(layer)>0).sum(axis=1)==2)
        assert np.allclose(layer.conj().T @ layer, np.eye(len(layer)), atol=1e-14)
    assert np.allclose(a @ b, desired, atol=1e-14)
    return np.max(np.abs(a @ b-desired))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    gauge()
    for angle in [pi/4, pi/12]:
        print(f"two-tick dilation at tau={angle:.10g}, residual {compile_bond(angle):.3g}")
