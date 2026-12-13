"""Exact ranks of signed word characters for simultaneous conjugacy in S3^3."""
from itertools import permutations, product
from functools import reduce
from math import gcd
from pathlib import Path
import json

group = list(permutations(range(3)))
mul = [[group.index(tuple(g[h[i]] for i in range(3))) for h in group] for g in group]
inv = [row.index(0) for row in mul]
char = [sum(v == i for i, v in enumerate(g)) - 1 for g in group]
reps = [t for t in product(range(6), repeat=3) if t == min(
    tuple(mul[mul[h][g]][inv[h]] for g in t) for h in range(6))]
assert len(reps) == 49
gens = [[r[j] if s == 1 else inv[r[j]] for r in reps]
        for j in range(3) for s in (1,-1)]
alphabet = 'aAbBcC'

def primitive(row):
    divisor = reduce(gcd, row, 0)
    if divisor:
        return [v // divisor for v in row]
    return row

basis = {}
pivots = []
def insert(row, word):
    for i in range(len(row)):
        if not row[i]:
            continue
        if i not in basis:
            basis[i] = primitive(row)
            pivots.append(word)
            return
        pivot = basis[i]
        row = primitive([pivot[i]*x - row[i]*y for x,y in zip(row,pivot)])

def nullspace():
    result = []
    for free in sorted(set(range(len(reps))) - basis.keys()):
        v = [int(i == free) for i in range(len(reps))]
        for i in sorted(basis, reverse=True):
            pivot = basis[i]
            residual = sum(x*y for x,y in zip(pivot,v))
            if residual:
                v = [n*pivot[i] for n in v]
                v[i] = -residual
                v = primitive(v)
        assert all(sum(x*y for x,y in zip(row,v)) == 0 for row in basis.values())
        result.append(v)
    return result

zero = bytes(len(reps))
frontier = [(zero,'')]
visited = {zero}
distinct_rows = set()
certs = []
for k in range(10):
    for elements, word in frontier:
        row = tuple(char[e] for e in elements)
        if row not in distinct_rows:
            distinct_rows.add(row)
            insert(list(row),word)
    kernel = nullspace()
    assert all(sum(x*y for x,y in zip(row,v)) == 0 for row in distinct_rows for v in kernel)
    certs.append(dict(length=k, rank=len(basis), nullspace=kernel, independent_words=pivots[:],
                      evaluation_count=len(visited), character_count=len(distinct_rows)))
    print(k,len(basis),len(visited),len(distinct_rows),flush=True)
    if len(basis)==len(reps) or not frontier:
        break
    following = []
    for elements, word in frontier:
        for sym, generator in zip(alphabet,gens):
            child = bytes(mul[x][y] for x,y in zip(elements,generator))
            if child not in visited:
                visited.add(child)
                following.append((child,word+sym))
    frontier = following
Path(__file__).with_name('certificate.json').write_text(json.dumps(
    dict(group=group,reps=reps,certificates=certs),indent=1)+'\n')
