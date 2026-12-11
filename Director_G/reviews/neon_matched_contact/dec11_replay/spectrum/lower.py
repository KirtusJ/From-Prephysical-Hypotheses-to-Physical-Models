"""Exact lower bound on distinct eigenvalues of the zero-winding Z3 torus step.

Standard Python. Each column is indexed by six plaquette heights mod 3, with
the final height fixed to zero.  M=3**6 W6 has Eisenstein integer entries.
The six real magnetic factors are I-2X-2X^-1; the electric diagonal on the
right is omega^(-e), where e counts nonzero edges. The global phase is one.
"""
from itertools import product
from math import isqrt

P = 1_000_003
D = 91


def geometry():
    states = [h + (0,) for h in product(range(3), repeat=5)]
    index = {h: i for i, h in enumerate(states)}
    electric = []
    for h in states:
        energy = sum(h[3*y+x] != h[3*((y-1) % 2)+x] for y in range(2) for x in range(3))
        energy += sum(h[3*y+x] != h[3*y+(x-1) % 3] for y in range(2) for x in range(3))
        electric.append(energy)
    shifts = []
    for k in range(6):
        f = []
        for h in states:
            a = list(h)
            a[k] += 1
            f.append(index[tuple((x-a[-1]) % 3 for x in a)])
        back = [f[f[i]] for i in range(len(f))]
        assert [f[back[i]] for i in range(len(f))] == list(range(len(f)))
        shifts.append((f, back))
    return electric, shifts


def generator(n, seed, p):
    # Independent-of-P fixed integer sequences, reduced only at the last step.
    out = []
    for _ in range(n):
        seed = (1664525*seed + 1013904223) % 2**32
        out.append(seed % p)
    return out


def det_mod(matrix, p):
    a = [row.copy() for row in matrix]
    det = 1
    for j in range(len(a)):
        k = next((i for i in range(j,len(a)) if a[i][j] % p), None)
        if k is None:
            return 0
        if j != k:
            a[j], a[k] = a[k], a[j]
            det = -det
        det = det*a[j][j] % p
        inv = pow(a[j][j], -1, p)
        for i in range(j+1, len(a)):
            multiplier = a[i][j]*inv % p
            for k in range(j+1,len(a)):
                a[i][k] = (a[i][k] - multiplier*a[j][k]) % p
    return det


def certificate(p=P):
    assert p % 3 == 1 and all(p % k for k in range(2, isqrt(p)+1))
    omega = next(r for b in range(2,p) if (r := pow(b, (p-1)//3, p)) != 1)
    assert (omega*omega + omega + 1) % p == 0
    electric, shifts = geometry()
    diagonal = [pow(omega, (-e) % 3, p) for e in electric]
    right = generator(len(diagonal), 31, p)
    left = generator(len(diagonal), 47, p)
    sequence = []
    for _ in range(2*D-1):
        sequence.append(sum(a*b for a,b in zip(left,right)) % p)
        right = [(u*a) % p for a,u in zip(right,diagonal)]
        for f,b in shifts:
            right = [(x - 2*right[i] - 2*right[j]) % p for x,i,j in zip(right,f,b)]
    hankel = [sequence[i:i+D] for i in range(D)]
    return omega, det_mod(hankel, p)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    root, det = certificate()
    assert det != 0
    print(f"F_{P}, omega={root}, order-{D} Hankel determinant={det}")
    print(f"At least {D} distinct eigenvalues over C (unitarity).")
