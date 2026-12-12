"""Gauge-orbit readout and a class-sum electric control on three based loops."""
from collections import defaultdict
from itertools import permutations, product
from fractions import Fraction


G = tuple(permutations(range(3)))
identity = G[0]


def mul(a,b):
    return tuple(a[i] for i in b)


def inverse(a):
    return tuple(a.index(i) for i in identity)


def char(a):
    # Permutation representation minus its one-dimensional invariant subspace.
    return sum(i == value for i, value in enumerate(a)) - 1


def signature(word):
    return (tuple(map(char, word)),
            tuple(char(mul(inverse(a), b)) for i,a in enumerate(word) for b in word[i+1:]))


def orbit(word):
    return {tuple(mul(mul(k,a),inverse(k)) for a in word) for k in G}


def oriented_probe(word):
    for i,a in enumerate(word):
        for b in word[i+1:]:
            if char(a) == char(b) == 0 and a != b:
                for c in word:
                    if char(c) == -1:
                        return char(mul(mul(a,b),c))
    return None


def audit(n):
    pairs = defaultdict(set)
    full = defaultdict(set)
    for word in product(G, repeat=n):
        label = min(orbit(word))
        response = signature(word)
        pairs[response].add(label)
        full[response,oriented_probe(word)].add(label)
    assert all(len(group) == 1 for group in full.values())
    for labels in pairs.values():
        rep = next(iter(labels))
        reflected = min(orbit(tuple(map(inverse,rep))))
        assert labels == {rep,reflected}
        assert (len(labels)==2) == (oriented_probe(rep) is not None)
    return len(full),len(pairs)


def electric_entry(left, right, cycles):
    # Matrix element between normalized uniform orbits of equal size.
    assert len(left) == len(right)
    count = sum((a,b,mul(k,c)) in left for a,b,c in right for k in cycles)
    return Fraction(count, len(right)*len(cycles))


if __name__ == "__main__":
    for n in range(1,5):
        print(n, "orbit count, pair signatures:", audit(n))
    r = (1,2,0)
    s = (0,2,1)
    w = (s,mul(r,s),r)
    v = (s,mul(r,s),inverse(r))
    A,B = orbit(w),orbit(v)
    assert A.isdisjoint(B) and signature(w)==signature(v)
    assert (oriented_probe(w),oriented_probe(v))==(2,-1)
    matrix=[[electric_entry(left,right,(r,inverse(r))) for right in (A,B)] for left in (A,B)]
    assert matrix == [[0,Fraction(1,2)],[Fraction(1,2),0]]
    print("Electric observable compressed to the two invariant orbit states:", matrix)
    C = orbit((w[0],w[1],identity))
    basis = (A,B,C)
    # Electric reflection I-2(I+L_r+L_r²)/3. Compute matrix elements
    # between the three invariant orbit states directly from permutations.
    pulse = [[int(f==g)-2*electric_entry(f,g,(identity,r,inverse(r)))
              for g in basis] for f in basis]
    at,bt = pulse[2][:2]
    outputs = ((at+bt)**2/2,(at-bt)**2/2,(at**2+bt**2)/2)
    assert outputs == (Fraction(8,9),0,Fraction(4,9))
    print("After electric reflection, identity-loop probabilities (+, -, mixture):", outputs)
