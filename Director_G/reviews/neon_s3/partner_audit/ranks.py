"""Exact ranks and minimum traversal panels of full-class signed words on S3^3."""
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


sign = [1 if c else -1 for c in char]
def rows(elements):
    return tuple(char[e] for e in elements), tuple(sign[e] for e in elements)
def parity(word):
    return tuple(word.lower().count(g) % 2 for g in 'abc')
def evaluate(word):
    v = bytes(len(reps))
    for c in word:
        v = bytes(mul[x][y] for x,y in zip(v,gens[alphabet.index(c)]))
    return v
def run(augmented):
    basis.clear()
    pivots.clear()
    signs = ['','a','b','c','ab','bc','ac','abc']
    if augmented:
        for w in signs:
            insert(list(rows(evaluate(w))[1]),'sign:'+w)
    zero = evaluate('')
    frontier = [(zero,'')]
    visited = {zero}
    records = []
    seen = set()
    for k in range(10):
        for e,w in frontier:
            for label,row in zip(('standard:','sign:'),rows(e)):
                if row not in seen:
                    insert(list(row),label+w)
                    seen.add(row)
        kernel = nullspace()
        assert all(sum(x*y for x,y in zip(row,v))==0 for row in seen for v in kernel)
        records.append(dict(length=k,rank=len(basis),kernel=kernel,basis_words=pivots[:]))
        if len(basis)==49: break
        nxt=[]
        for e,w in frontier:
            for c, gen in zip(alphabet,gens):
                child=bytes(mul[x][y] for x,y in zip(e,gen))
                if child not in visited:
                    visited.add(child)
                    nxt.append((child,w+c))
        frontier=nxt
    return records
actual=run(False)
lower=run(True)
panel=[v.split(':')[1] for v in lower[-1]['basis_words'] if v.startswith('standard:')]
print('ranks', [r['rank'] for r in actual], 'augmented', [r['rank'] for r in lower])
print('panel',len(panel),sum(map(len,panel)),set(map(parity,panel)))
basis.clear()
pivots.clear()
insert([1]*49,'normalization')
for word in panel:
    for row in rows(evaluate(word)):
        insert(list(row),word)
print('achieved rank',len(basis))
assert len(basis)==49
orbit_sizes = [len({tuple(mul[mul[h][g]][inv[h]] for g in r) for h in range(6)}) for r in reps]
f = [sign[a]*sign[b]*char[c] for a,b,c in reps]
positive = [(2+weight)*size for weight,size in zip(f,orbit_sizes)]
negative = [(2-weight)*size for weight,size in zip(f,orbit_sizes)]
assert sum(positive)==sum(negative)==432
def difference(row):
    return sum((p-q)*v for p,q,v in zip(positive,negative,row))
for entry in actual[4]['basis_words']:
    label,w = entry.split(':')
    assert difference(rows(evaluate(w))[label=='sign'])==0
assert difference(rows(evaluate('aabbc'))[0])==108
Path(__file__).with_name('certificate.json').write_text(json.dumps(dict(
    reps=reps,group=group,actual=actual,lower=lower,panel=panel,achieved=len(basis),
    witness=dict(denominator=432,positive=positive,negative=negative,word='aabbc',
                 standard_difference_numerator=108)),indent=1))
