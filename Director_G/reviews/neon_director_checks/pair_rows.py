"""Verify the two B5 rows, the direct T10 bound, and rank-unrestricted parity countermodels.

Usage: python -B pair_rows.py PATH/TO/Director_G/reviews/ten_step_width/eleven_step
The supplied physical rows use balanced radix 2*11+1=23 for occupation counts.
Run without -O; the script uses the Python standard library.
"""
from collections import Counter
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

eleven = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(eleven))
from marginal_rows import system
from row_probe import strip
from verify_kernels import span, initial_rows, check_tree

def hits(row, kernel):
    return sum(coefficient for mask, coefficient in row.items() if mask in kernel)

def sums(row, forbidden, candidate):
    constant = row.get(candidate, 0)
    possibilities = {constant}
    low = high = constant
    free = {}
    for mask, value in row.items():
        if mask == candidate or mask ^ candidate in forbidden:
            continue
        assert mask ^ candidate < (1 << 36)
        free[mask ^ candidate] = value
        low += min(0, value)
        high += max(0, value)
        possibilities |= {old + value for old in possibilities}
    return low, high, possibilities, free

h = 1 << 39
radix_frequency = 1797747836016
vertex = system(11, True, 11)
parent_rows = list(system(10, False, 11).values())
plus = vertex[((-3,-1), radix_frequency)]
minus = vertex[((-1,1), radix_frequency)]
assert len(vertex) == 16690 and len(parent_rows) == 5144
assert len(plus) == len(minus) == 94
assert plus[h] == 14 and minus[h] == -14
assert sum(abs(r.get(h, 0)) == 14 for r in vertex.values()) == 2
diff={k:plus.get(k,0)-minus.get(k,0) for k in set(plus)|set(minus) if plus.get(k,0)!=minus.get(k,0)}
assert len(diff)==58 and diff[h]==28 and all(k & h for k in diff)
sum_rows=Counter(plus);sum_rows.update(minus)
parent=system(10,False,11)[(-2,radix_frequency)]
assert {k:v for k,v in sum_rows.items() if v} == {k:2*v for k,v in parent.items()}
print('94+94 physical rows, difference 58 terms, h coefficient 28, sum = twice ten-tick parent.')

t10=json.loads(gzip.decompress((eleven/'t10_position.json.gz').read_bytes()))
_, residual, forbidden = initial_rows(10,'position')
for mask,chain in t10['exclusions']:
    assert mask not in forbidden
    check_tree(chain,{0,mask},residual,forbidden)
    forbidden.add(mask)
assert len(forbidden)==5733
lo,hi,ss,live = sums(diff,forbidden,h)
assert (lo,hi,len(live))==(24,34,4) and 0 not in ss
print('Raw row at h after T10 exclusions:',lo,hi,'free shifted terms',dict(sorted(live.items())))

upper=sorted(g for g in strip(11,-3) if g&h)
assert len(upper)==64
unblocked=[g for g in upper if 0 in sums(diff,forbidden,g)[2]]
assert len(unblocked)==63 and h not in unblocked
assert len(set(upper)&set(diff)) == 10
assert len(set(upper)&(set(plus)|set(minus)))==10
print('Only 10 of 64 high staircase masks occur in either row. 54 have kernel span(g) countermodels.')

for g in (h^8, h^72):
    for b in ([],[390,4244]):
        subspace=span(b+[g])
        assert all(hits(r,subspace)==0 for r in parent_rows)
        assert hits(plus,subspace)==hits(minus,subspace)==0
        print('g',g,hex(g),'basis',b+[g], 'all 5144 parent equations and both child rows pass')

stock=[([],{0})]+[(b,span(b)) for b in t10['kernels']]
missing=[];counts=Counter()
for g in upper:
    for basis,subspace in stock:
        candidate=subspace|{g^k for k in subspace}
        if hits(plus,candidate)==hits(minus,candidate)==0:
            assert all(hits(r,candidate)==0 for r in parent_rows)
            counts[len(basis)]+=1
            break
    else:
        missing.append(g)
assert sum(counts.values())==61 and missing==[h,0x8040000040,0x8040010000]
print('61 certified countermodels; used T10 ranks',dict(sorted(counts.items())), 'no stock example',list(map(hex,missing)))


# Impose a seven-bit limit as a separate control for the two selected rows.
sys.path.append(str(eleven.parent))
from check_witness import FLUX
from check_parity import linear_value
base = [v for layer in FLUX for v in layer]
assert len(base) == 36
image={0}
for v in base:
    image |= {k^v for k in image}
assert image == set(range(128))
assert all(sum(a for k,a in r.items() if linear_value(k,base)==0)==0 for r in parent_rows)
passing = []
for g in upper:
    labels=base+[0]*9
    labels[39]=linear_value(g^h,base)
    assert linear_value(g,labels)==0
    vals=[sum(a for k,a in r.items() if linear_value(k,labels)==0) for r in (plus,minus)]
    if vals==[0,0]:
        passing.append(g)
    if g==h^72:
        assert vals==[0,0] and labels[39]==23
        zero_image = {mask for row in vertex.values() for mask in row
                      if linear_value(mask,labels) == 0}
        failed_rows = sum(hits(row,zero_image) != 0 for row in vertex.values())
        assert failed_rows == 194
        print('Seven-bit control',g,'h maps to',labels[39],'both child residuals',vals)
assert len(passing)==39
print('Fixed ten-tick seven-bit witness extends through both specified rows on',len(passing),'of 64 high-mask hypotheses.')
