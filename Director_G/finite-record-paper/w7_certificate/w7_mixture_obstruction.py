"""Generate the Fourier sign constraints for mixtures at all static real fields."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

edges = {(t,x): 1 << i for i, (t,x) in enumerate(
    (t,x) for t in range(2,7) for x in range(2-t,t,2))}
cells = defaultdict(list)
for path in product((-1,1), repeat=7):
    x, rail, sign, formal = 0, 1, 1, 0
    visits = [0]*13
    for t, move in enumerate(path,1):
        visits[x+6] += 1
        x += move
        if move == -1:
            sign *= rail
            formal ^= edges.get((t,x),0)
        rail = move
    cells[x,rail].append((formal,sign,visits))

rows = defaultdict(Counter)
for (x,rail), paths in cells.items():
    for (a,s,v), (b,t,w) in combinations(paths,2):
        d = tuple(i-j for i,j in zip(v,w))
        if "--sweep" in sys.argv[2:]:
            residue = sum(v*w for v,w in zip(d[4:8], (13,3,14,42))) % 46
            frequency = min(residue, 46-residue)
        else:
            frequency = min(d, tuple(-i for i in d))
        rows[x,frequency][a^b] += s*t

forbidden = set()
while True:
    new = set()
    for row in rows.values():
        terms = {k:c for k,c in row.items() if c and k not in forbidden}
        if terms and (min(terms.values()) > 0 or max(terms.values()) < 0):
            new.update(terms)
    if not new:
        break
    forbidden.update(new)
    print('newly forced zero collision probabilities:', len(new))

# Each formal difference maps linearly to three physical register bits.
# Memoize XORs of the edge vectors. One positive clause excludes the zero tag.
bits = {1<<i: (3*i+1,3*i+2,3*i+3) for i in range(15)}
clauses = []
last = 45
def variables(mask):
    global last
    if mask not in bits:
        low = mask & -mask
        left, right = bits[low], variables(mask ^ low)
        result = []
        for a,b in zip(left,right):
            last += 1
            c = last
            clauses.extend(((-a,-b,-c),(a,b,-c),(-a,b,c),(a,-b,c)))
            result.append(c)
        bits[mask] = result
    return bits[mask]

assert len(forbidden) == (79 if "--sweep" in sys.argv[2:] else 155) and 0 not in forbidden
for k in sorted(forbidden):
    clauses.append(tuple(variables(k)))
with Path(sys.argv[1]).open('w', encoding='ascii', newline='\n') as out:
    print('p cnf',last,len(clauses),file=out)
    for clause in clauses:
        print(*clause,0,file=out)

if "--sweep" in sys.argv[2:]:
    from fractions import Fraction
    score_path = Path(__file__).with_name('w7_mixture_sweep_score.txt')
    weights = {}
    for line in score_path.read_text().splitlines():
        x, freq, weight = line.split()
        weights[int(x), int(freq)] = Fraction(weight)
    assert set(weights) <= rows.keys()
    for mask in set().union(*rows.values()):
        coefficient = sum(w*rows[key][mask] for key,w in weights.items())
        assert coefficient >= int(mask in forbidden)
    sensitivity = sum(abs(w)*(1 if freq in (0,23) else 2)
                      for (x,freq),w in weights.items())
    assert 1/(64*sensitivity) == Fraction(1,8352)
    print('Guaranteed TV margin on the sweep: at least 1/8352')
