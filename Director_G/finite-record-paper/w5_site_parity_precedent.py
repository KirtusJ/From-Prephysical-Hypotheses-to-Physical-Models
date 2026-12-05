"""Compare an older site-visit parity register with B5 on the same path set."""
from collections import defaultdict
from itertools import product
from math import comb

def partition(schedule):
    cells = defaultdict(list)
    for word in product((-1,1),repeat=5):
        x = tag = 0
        for t,step in enumerate(word,1):
            if schedule == 'site parity':
                tag ^= 1 << (x+4)
            x += step
            if schedule == 'two bits':
                if t == 2 and x == 0:
                    tag ^= 1 | (2 if step == 1 else 0)
                if t == 3 and step == -1 and x != -1:
                    tag ^= 2
        cells[x,step,tag].append(''.join('R' if a==1 else 'L' for a in word))
    return {tuple(sorted(paths)) for paths in cells.values()}

def numerators(groups, quarter_turns):
    totals = defaultdict(int)
    for words in groups:
        real = imag = 0
        for word in words:
            x = visits = 0
            for step in word:
                visits += x == 1
                x += 1 if step == 'R' else -1
            sign = (-1)**sum(a == b == 'L' for a,b in zip(word,word[1:]))
            u,v = ((1,0),(0,-1),(-1,0),(0,1))[(visits*quarter_turns)%4]
            real += sign*u
            imag += sign*v
        totals[x] += real*real + imag*imag
    return tuple(totals[x] for x in range(-5,6,2))

older, proposed = partition('site parity'), partition('two bits')
target = tuple(comb(5,k) for k in range(6))
assert len(older) == len(proposed) == 28 and older != proposed
assert numerators(older,0) == numerators(proposed,0) == numerators(proposed,1) == target
assert numerators(older,1) != target
print('Binomial and two-bit at quarter-turn:', target)
print('Site parity at quarter-turn:', numerators(older,1))
# Source-convention cross-check, Eqs. 2-8. Translate the starting site
# to zero. The symmetric input is an eigenvector of the first coin, so
# the two first moves have the same phase. Each later turn contributes -i.
# The memory update -iX supplies the same global phase on every path.
def source_counts(t, eighth_turns):
    phase_histograms = defaultdict(lambda: [0]*8)
    for word in product((-1,1), repeat=t):
        x = tag = visits = 0
        for move in word:
            visits += x == 1
            tag ^= 1 << (x+t)
            x += move
        turns = sum(a != b for a,b in zip(word,word[1:]))
        exponent = (-2*turns-eighth_turns*visits) % 8
        phase_histograms[x,word[-1],tag][exponent] += 1
    total = defaultdict(lambda: [0]*8)
    for (x,rail,tag), hist in phase_histograms.items():
        for j,a in enumerate(hist):
            for k,b in enumerate(hist):
                total[x][(j-k)%8] += a*b
    counts = []
    for x in range(-t,t+1,2):
        c = total[x]
        # Real value is c0-c4 + (c1+c7-c3-c5)/sqrt(2).
        assert c[1]+c[7] == c[3]+c[5]
        counts.append(c[0]-c[4])
    assert sum(counts) == 2**t
    return tuple(counts)

# Second calculation: propagate zero-field Gaussian-integer amplitudes
# directly, retaining the two initial rails and the first coin operation.
def source_zero_recurrence(t):
    state = {(0,-1,0): 1, (0,1,0): 1}
    for _ in range(t):
        nxt = defaultdict(complex)
        for (x,r,tag), value in state.items():
            updated_tag = tag ^ (1 << (x+t))
            nxt[x+r,r,updated_tag] += value
            nxt[x-r,-r,updated_tag] -= 1j*value
        state = nxt
    totals = defaultdict(int)
    for (x,rail,tag), value in state.items():
        totals[x] += int(value.real)**2 + int(value.imag)**2
    assert all(value % 2 == 0 for value in totals.values())
    return tuple(totals[x]//2 for x in range(-t,t+1,2))

for t in range(1,8):
    zero = source_counts(t,0)
    assert zero == source_zero_recurrence(t)
    if t <= 6:
        assert zero == tuple(comb(t,k) for k in range(t+1))
assert zero == (1,7,23,33,33,23,7,1)
assert source_counts(5,1) == (1,5,12,8,5,1)
print('Source convention, zero field at seven:', zero)
print('Source convention, added pi/4 at +1 at five:', source_counts(5,1))

def cosine_coefficients(groups):
    """Position excess in units of 1/32, grouped by cos(k V(+1))."""
    coefficients = defaultdict(int)
    for words in groups:
        paths = []
        for word in words:
            x = visits = 0
            for step in word:
                visits += x == 1
                x += 1 if step == 'R' else -1
            sign = (-1)**sum(a == b == 'L' for a,b in zip(word,word[1:]))
            for previous_visits, previous_sign in paths:
                coefficients[x,abs(visits-previous_visits)] += 2*sign*previous_sign
            paths.append((visits,sign))
    return {key:value for key,value in coefficients.items() if value}

assert cosine_coefficients(proposed) == {}
assert cosine_coefficients(older) == {(-1,0):2, (-1,2):-2, (1,0):-2, (1,2):2}

def static_phase_signatures(groups):
    """Full signed departure-count differences for interfering path pairs."""
    histogram = defaultdict(int)
    for words in groups:
        if len(words) == 1:
            continue
        first, second = words
        difference = defaultdict(int)
        for word, weight in ((first, 1), (second, -1)):
            site = 0
            for move in word:
                difference[site] += weight
                site += 1 if move == "R" else -1
        signature = tuple(sorted((x, n) for x, n in difference.items() if n))
        histogram[signature] += 1
    return dict(histogram)


assert static_phase_signatures(proposed) == {((-1, 1), (1, -1)): 4}
assert static_phase_signatures(older) == {(): 2, ((-1, 2), (1, -2)): 2}
