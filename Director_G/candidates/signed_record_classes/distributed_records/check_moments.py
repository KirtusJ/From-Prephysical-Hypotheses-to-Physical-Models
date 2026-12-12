"""Exact moment and overlap checks for noisy, pairwise-independent records."""
from fractions import Fraction as Q
from itertools import product


def moment_panel(n):
    a = Q(1, 2)
    step = Q(2, n)
    beta = Q(3*n, 8*(n+2))
    eta = a / (a + beta*step)
    masses = {}
    for r, weight in [(a, 1-beta), (a+step, beta)]:
        for sign in (-1, 1):
            total = n*(1+sign*r)/2
            assert total.denominator == 1
            masses[int(total)] = weight*(1+sign*eta)/2
    mean = sum(w*Q(2*k-n, n) for k,w in masses.items())
    variance = sum(w*(Q(2*k-n,n)-mean)**2 for k,w in masses.items())
    joint = sum(w*Q(k*(k-1), n*(n-1)) for k,w in masses.items())
    assert sum(masses.values()) == 1 and mean == a and variance == Q(3,4*n)
    assert joint == Q(3,4)**2
    # Complementing the branch exchanges k with n-k. The paired layers
    # at each magnitude have the same number of words and uniform mass.
    for k, w in masses.items():
        other = masses[n-k]
        assert w*other == (1-eta**2)*((w+other)/2)**2
    assert (1-eta**2) <= Q(3,n+3)
    return 1-eta**2


def times(x, y):
    # GF(4) = GF(2)[t]/(t^2+t+1).
    raw = (x if y & 1 else 0) ^ ((x << 1) if y & 2 else 0)
    return raw ^ (7 if raw & 4 else 0)


def nested_panel(d):
    labels = list(product(range(4), repeat=d))
    n = len(labels)
    from collections import Counter
    counts = Counter()
    for u in range(4):
        for v in labels:
            word = 0
            for j, label in enumerate(labels):
                value = u
                for x,y in zip(label,v):
                    value ^= times(x,y)
                if value == 0:
                    word |= 1 << j
            counts[word] += 1
    total = 4*n
    full = (1<<n)-1
    assert counts[0] == 3 and counts[full] == 1
    assert {word for word in counts if full^word in counts} == {0,full}
    for i in range(n):
        assert sum(w for k,w in counts.items() if (k>>i)&1) == total//4
        for j in range(i):
            assert sum(w for k,w in counts.items() if k & (1<<i) and k & (1<<j)) == total//16
    assert Q(4*counts[0]*counts[full], total**2) == Q(3,4*n**2)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so all checks execute.")
    for n in range(4,1025,4):
        moment_panel(n)
    for d in (1,2,3):
        nested_panel(d)
    # Asymptotic coefficient from eta=(2n+4)/(2n+7).
    assert all(moment_panel(n) == Q(12*n+33,(2*n+7)**2) for n in (4,20,1000))
    print("Verified 256 finite panels and the first three nested field panels.")
