"""Check the finite-rank cutting, folding and symmetry used in the proof.

Compression onto a reflection-symmetric interval preserves the identities.
The proof on the infinite line is in rational_string_walk.md.
"""
from math import sqrt
import numpy as np


def matrices(parity, radius=16, q=32):
    spin_flip = np.array([[0, 1], [1, 0]], complex)
    coin = (np.eye(2) - 1j * spin_flip) / sqrt(2)
    p = coin[0, 1] + parity * coin[0, 0]
    cut_coin = np.array([[0, p], [-np.conj(p), 0]])
    x = np.arange(-radius, radius + 1)
    n = 2 * len(x)

    def index(pos, spin):
        return 2 * (pos + radius) + spin

    shift = np.zeros((n, n), complex)
    for pos in x:
        for s, step in enumerate([1, -1]):
            if abs(pos + step) <= radius:
                shift[index(pos + step, s), index(pos, s)] = 1
    bulk = np.kron(np.eye(len(x)), coin)
    change = bulk.copy()
    origin = slice(index(0, 0), index(0, 1) + 1)
    change[origin, origin] = cut_coin
    phase = np.diag(np.repeat(np.exp(-2j*np.pi*x/q), 2))
    cusp = np.diag(np.repeat(np.exp(-2j*np.pi*abs(x)/q), 2)) @ shift @ bulk
    linear = phase @ shift @ bulk
    cut = phase @ shift @ change
    reflect = np.kron(np.eye(len(x))[::-1], spin_flip)
    j = np.kron(np.eye(len(x)), np.diag([1, -1])) @ reflect

    # The boundary basis is followed by both spin directions for x=1,2,...
    h = np.eye(n)[:, index(0, 1):]
    f = (h + parity * reflect @ h) / sqrt(2)
    errors = {'cusp reflection': reflect @ cusp - cusp @ reflect,
              'antiunitary commutation': j @ cut.conj() - cut @ j,
              'positive half invariance': (np.eye(n) - h @ h.T) @ cut @ h,
              'exact folded intertwining': cusp @ f - f @ (h.T @ cut @ h)}
    rank = np.linalg.matrix_rank(linear - cut, tol=1e-11)
    assert rank <= 2
    print(f'parity {parity:+d}, cut rank = {rank}')
    for name, error in errors.items():
        residual = np.linalg.norm(error, ord=2)
        print(f'{name}: {residual:.3g}')
        assert residual < 1e-12


if __name__ == '__main__':
    for parity in (1, -1):
        matrices(parity)
