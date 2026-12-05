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

assert len(forbidden) == 155 and 0 not in forbidden
for k in sorted(forbidden):
    clauses.append(tuple(variables(k)))
with Path(sys.argv[1]).open('w', encoding='ascii', newline='\n') as out:
    print('p cnf',last,len(clauses),file=out)
    for clause in clauses:
        print(*clause,0,file=out)
