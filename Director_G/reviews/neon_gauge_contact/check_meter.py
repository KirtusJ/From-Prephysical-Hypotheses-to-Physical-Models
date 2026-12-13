"""Strict real marker replay: H(address), then a system-controlled address-to-flag XOR."""

from collections import Counter
from fractions import Fraction as F
from math import isqrt, log2, sqrt


def environment(system, address, active):
    return address, (address & active) if system else 0


def measured_fragment(system, size):
    mask = (1 << size) - 1
    return Counter(environment(system, a, mask) for a in range(1 << size))


def erased_phase_read(n, erased, phase):
    """Probability of output 0 after undoing the first 'erased' XORs and H on S.

    phase=+1 or -1 is prepared on S before writing. State amplitudes all
    have the same denominator after the final H; accumulate integer numerators.
    """
    active = ((1 << n) - 1) ^ ((1 << erased) - 1)
    amplitudes = Counter()
    for address in range(1 << n):
        for s in (0, 1):
            amplitudes[environment(s, address, active)] += phase**s
    return F(sum(v*v for v in amplitudes.values()), 1 << (n+2))


def entropy(p):
    return -sum(x*log2(x) for x in (p,1-p) if x > 0)


for n in range(1,9):
    for f in range(n+1):
        h = F(1, 2**(n-f))
        assert erased_phase_read(n,f,+1) == (1+h)/2
        assert erased_phase_read(n,f,-1) == (1-h)/2
        left, right = measured_fragment(0,f), measured_fragment(1,f)
        assert sum((left & right).values()) == 1  # only (all-zero address, all-zero flags)
        assert len(left) == len(right) == 2**f
        if f:
            assert isqrt(4**f - 1)**2 < 4**f - 1  # Helstrom success is irrational
print("N=1..8: native unambiguous failure 2^-f; antipodal output TV 2^-(N-f)")

for g in (1/sqrt(2), 1/2):
    for f in (3,4):
        s = g**f
        holevo = entropy((1+s)/2)
        mutual = entropy((1+g**8)/2) + holevo - entropy((1+g**(8-f))/2)
        accessible = 1 - entropy((1-sqrt(1-s*s))/2)
        print(f"g={g:.9f}, f={f}: I_Q={mutual:.9f}, chi={holevo:.9f}, I_acc={accessible:.9f}")
