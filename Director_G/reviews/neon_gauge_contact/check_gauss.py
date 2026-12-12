"""Exact signed/third-root checks for a 4-site modular Gauss ring, including adverse controls."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd

L, m = 4, 3
# Paired integers represent a+b*z, z=exp(i*pi/3), z^2=z-1.
root6 = [(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]


def syndrome(state, background):
    x, _, e = state
    return tuple((e[i] - e[i-1] + int(i == x) - int(background and i == 0)) % m
                 for i in range(L))


def hop(state, direction, update=1):
    """update=1 is dressed; 0 omits its link and -1 reverses its sign."""
    x, _, e = state
    dx = 1 if direction == 0 else -1
    i = (x if dx == 1 else x-1) % L
    links = list(e)
    links[i] = (links[i] + update*dx) % m
    return (x+dx) % L, direction, tuple(links)


states = list(product(range(L), range(2), product(range(m), repeat=L)))
zero = (0,) * L
assert len(states) == 648
for background in (False, True):
    counts = Counter(syndrome(s,background) for s in states)
    assert len(counts) == m**(L-1) and set(counts.values()) == {2*L*m}
    assert counts[zero] == (24 if background else 0)
    print("static opposite charge:",background,"syndrome count:",len(counts),"Gauss-zero:",counts[zero])

rows = defaultdict(list)
bad_edges = Counter()
for j, state in enumerate(states):
    for out_spin in (0,1):
        target = hop(state,out_spin)
        energy = sum(n*n for n in target[2])
        phase = (3*state[1]*out_spin - 2*energy) % 6  # H sign, final electric kick
        rows[target].append((j,phase))
        for background in (False,True):
            assert syndrome(target,background) == syndrome(state,background)
        for update in (0,-1):
            bad_edges[update] += syndrome(hop(state,out_spin,update),True) != syndrome(state,True)
assert len(rows) == 648 and all(len(edges) == 2 for edges in rows.values())
for bad in bad_edges.values():
    assert bad == 2*len(states)
gram = defaultdict(lambda:[0,0])
for entries in rows.values():
    for a,phase_a in entries:
        for b,phase_b in entries:
            x,y=root6[(phase_b-phase_a)%6]
            gram[a,b][0] += x
            gram[a,b][1] += y
assert all(pair == ([2,0] if i == j else [0,0]) for (i,j),pair in gram.items())
assert all((i,i) in gram for i in range(len(states)))
print("Hadamard plus dressed shift plus electric kick: exact unitarity and commutators on 648 states")
print("undressed and wrong-sign hop:",dict(bad_edges),"syndrome-changing edges out of 1296")

# A distinct pure-third-root control uses a stay mode and the 3-by-3 Fourier coin.
three_mode_states = list(product(range(L), range(3), product(range(m), repeat=L)))
three_mode_rows = defaultdict(list)
for j, state in enumerate(three_mode_states):
    for out_spin in range(3):
        target = (state[0], 2, state[2]) if out_spin == 2 else hop(state, out_spin)
        phase = (state[1]*out_spin - sum(e*e for e in target[2])) % 3
        assert syndrome(target, True) == syndrome(state, True)
        three_mode_rows[target].append((j, phase))
assert len(three_mode_rows) == len(three_mode_states) == 972
three_gram = defaultdict(lambda: [0, 0, 0])
for arrivals in three_mode_rows.values():
    assert len(arrivals) == 3
    for a, left in arrivals:
        for b, right in arrivals:
            three_gram[a, b][(right-left) % 3] += 1
assert all(three_gram[j,j] == [3,0,0] for j in range(972))
assert all(counts[0] == counts[1] == counts[2]
           for (j,k), counts in three_gram.items() if j != k)
print("Strict third-root stay/left/right control: 972 states, exact Gram and Gauss tests")


def lifted(j, spin):
    w,x = divmod(j % (m*L),L)
    return x,spin,tuple((w+int(i<x)) % m for i in range(L))


neutral = {s for s in states if syndrome(s,True) == zero}
assert neutral == {lifted(j,b) for j in range(m*L) for b in (0,1)}
for j in range(m*L):
    w,x = divmod(j,L)
    for b in (0,1):
        s=lifted(j,b)
        assert hop(s,b) == lifted(j+(1 if b==0 else -1),b)
        assert sum(n*n for n in s[2]) == (L-x)*w*w+x*((w+1)%m)**2
assert lifted(0,0)[2] == zero and lifted(L,0)[2] == (1,)*L
assert lifted(3,0)[2] == (1,1,1,0) and lifted(-1,0)[2] == (0,0,0,2)
print("electric exponents for j=0..11:",[sum(n*n for n in lifted(j,0)[2])%3 for j in range(12)])

for modulus, phase_order in product(range(2,9),range(2,33)):
    periodic = all(((e+modulus)**2-e*e) % phase_order == 0 for e in range(modulus))
    assert periodic == ((modulus*gcd(modulus,2)) % phase_order == 0)
print("m=3: q=2,4,8,16,32 each requires a declared integer representative")

# H, controlled L complete dressed right hops, one electric kick, undo hops, H.
# Electric branches are (all zero) vs (all one), with relative phase exp(-2*pi*i*L/q).
for ring, phase_order, expected in ((4,3,F(3,4)),(3,2,F(1)),(4,2,F(0))):
    a,b=root6[(-ring*(6//phase_order))%6]
    real = a+F(b,2)
    assert (1-real)/2 == expected
    print("winding echo P(-), (L,q) =", (ring,phase_order), expected)
