"""An admissible XOR record with a nonzero constant Fourier coefficient."""
from collections import defaultdict, Counter
from itertools import product

def trajectory(word):
    x = 0
    events = []
    for t, step in enumerate(word, 1):
        x += 1 if step == 'R' else -1
        events.append((t,x,step))
    return events

words = [''.join(w) for w in product('LR', repeat=5)]
events = sorted({e for word in words for e in trajectory(word)})
basis = {e: 1 << j for j,e in enumerate(events)}
def raw(word):
    return sum(basis[e] for e in trajectory(word))
difference = raw('LRRLL') ^ raw('RLLRL')
pivot = 1 << (difference.bit_length()-1)
# Each event triggers a predetermined XOR mask. The pivot event writes the
# combination of the remaining difference events, making the pair collide.
def mask(event):
    bit = basis[event]
    return bit ^ difference if bit == pivot else bit

groups = defaultdict(list)
for word in words:
    tag = 0
    for e in trajectory(word):
        tag ^= mask(e)
    _,site,rail = trajectory(word)[-1]
    groups[site,rail,tag].append(word)
residual = Counter()
pairs = []
for (site,rail,tag), group in groups.items():
    if len(group) == 1:
        continue
    assert len(group) == 2
    u,v = group
    def visits(w):
        return sorted([0] + [x for _,x,_ in trajectory(w)[:-1]])
    def sign(w):
        return (-1)**sum(a==b=='L' for a,b in zip(w,w[1:]))
    frequency = tuple(Counter(visits(u))[x]-Counter(visits(v))[x] for x in range(-4,5))
    residual[site,frequency] += sign(u)*sign(v)
    residual[site,tuple(-d for d in frequency)] += sign(u)*sign(v)
    pairs.append((u,v))
zero = (0,)*9
assert len(groups) == 28
for site in (-1,1):
    assert abs(residual[site,zero]) == 2
    assert sum(a for (x,d),a in residual.items() if x==site)==0
    print('site',site,'constant coefficient in units of 1/32:', residual[site,zero])
print('Colliding pairs:', pairs)
