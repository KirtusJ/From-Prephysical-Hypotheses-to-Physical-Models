"""Exact upper bound for the zero-winding 3x2 W6 spectrum (Python and NumPy).

Reconstruct a candidate annihilator of M=729 W6 modulo split rational primes.
Only the final exact Horner test gives the upper bound. It checks every column.
Run with lower.py for the matching 91-root lower bound.
"""
import hashlib
from math import isqrt
import numpy as np
from lower import D, generator, geometry


def berlekamp_massey(seq, p):
    current, old = [1], [1]
    length, delay, old_error = 0, 1, 1
    for n, entry in enumerate(seq):
        error = (entry + sum(current[j]*seq[n-j] for j in range(1, length+1))) % p
        if error == 0:
            delay += 1
            continue
        saved = current[:]
        ratio = error*pow(old_error, -1, p) % p
        current.extend([0]*max(0, delay+len(old)-len(current)))
        for j, c in enumerate(old):
            current[delay+j] = (current[delay+j] - ratio*c) % p
        if 2*length <= n:
            length, old_error, old, delay = n+1-length, error, saved, 1
        else:
            delay += 1
    return current[:length+1]


def modular_candidate(p, w, energy, shifts):
    factors = np.array([1, pow(w, 2, p), w], dtype=np.int64)[energy % 3]
    left = np.array(generator(len(energy), 47, p), dtype=np.int64)
    vec = np.array(generator(len(energy), 31, p), dtype=np.int64)
    assert len(energy)*(p-1)**2 < 2**63
    seq = []
    for _ in range(2*D+8):
        seq.append(int(left @ vec) % p)
        vec = (factors*vec) % p
        for forward, back in shifts:
            vec = (vec - 2*(vec[forward]+vec[back])) % p
    return berlekamp_massey(seq, p)


def reconstruct(energy, shifts):
    modulus = 1
    a, b = [0]*(D+1), [0]*(D+1)
    count, p = 0, 10_000_000
    # Coefficients of a monic degree-D polynomial whose roots have radius 729
    # have modulus at most 730**D. The factor four allows signed coordinates.
    while modulus <= 4*730**D:
        p += 3
        if any(p % j == 0 for j in range(2, isqrt(p)+1)):
            continue
        assert p % 3 == 1
        w = next(z for j in range(2,p) if (z := pow(j, (p-1)//3, p)) != 1)
        conjugate = w*w % p
        assert (w*w+w+1) % p == 0
        first = modular_candidate(p,w,energy,shifts)
        second = modular_candidate(p,conjugate,energy,shifts)
        if len(first) != D+1 or len(second) != D+1:
            continue
        invert = pow(w-conjugate, -1, p)
        lift = pow(modulus, -1, p)
        for j, (x,y) in enumerate(zip(first,second)):
            bj = (x-y)*invert % p
            aj = (x-bj*w) % p
            a[j] += modulus*((aj-a[j])*lift % p)
            b[j] += modulus*((bj-b[j])*lift % p)
        modulus *= p
        count += 1
    coeffs = [(x if x <= modulus//2 else x-modulus,
               y if y <= modulus//2 else y-modulus) for x,y in zip(a,b)]
    assert coeffs[0] == (1,0)
    print(f"Reconstructed degree {D} using {count} split primes, {modulus.bit_length()} CRT bits.")
    return coeffs


def verify(coeffs, energy, shifts):
    dim = len(energy)
    index = np.arange(dim)
    a = np.eye(dim,dtype=int).astype(object)
    b = np.zeros((dim,dim),dtype=object)
    e = (energy % 3)[:,None]
    for x, y in coeffs[1:]:
        # (a+b*w)*w^(-e), using w^2=-1-w. All entries are Python integers.
        a, b = (np.where(e==0, a, np.where(e==1, b-a, -b)),
                np.where(e==0, b, np.where(e==1, -a, a-b)))
        for forward, back in shifts:
            a = a-2*(a[forward]+a[back])
            b = b-2*(b[forward]+b[back])
        a[index,index] += x
        b[index,index] += y
    assert not a.any() and not b.any()
    print(f"Exact Horner annihilation passed on all {dim} columns of M.")
    serial = "".join(f"{x},{y}\n" for x,y in coeffs)
    print("Polynomial SHA-256 (descending, two decimal coefficients per line):",
          hashlib.sha256(serial.encode("ascii")).hexdigest())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    e, pairs = geometry()
    e = np.array(e)
    pairs = [(np.array(f),np.array(b)) for f,b in pairs]
    verify(reconstruct(e,pairs), e, pairs)
