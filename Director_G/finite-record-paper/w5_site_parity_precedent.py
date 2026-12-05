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