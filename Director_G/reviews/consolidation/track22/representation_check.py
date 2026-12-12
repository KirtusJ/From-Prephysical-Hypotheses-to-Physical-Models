"""Exact S3 representation checks using integer group-algebra coefficients."""
from itertools import product
from fractions import Fraction as F

G = range(6)  # r^0,r,r^2,s,sr,sr^2
def mul(x,y):
    return 3*((x//3+y//3)%2)+((x if y<3 else -x)+y)%3
def convolve(x,y):
    z=[0]*6
    for i,j in product(G,repeat=2):
        z[mul(i,j)] += x[i]*y[j]
    return tuple(z)
def scale(n,x): return tuple(n*a for a in x)
def addrows(rows): return tuple(map(sum,zip(*rows)))
def character_inner(x,y): return F(sum(a*b for a,b in zip(x,y)),6)

irreps=[(1,1,1,1,1,1),(1,1,1,-1,-1,-1),(2,-1,-1,0,0,0)]
dims=[c[0] for c in irreps]
multiplicity=[12,12,24]
# Each dχ is six times a central idempotent since all characters are real.
projectors=[scale(d,c) for d,c in zip(dims,irreps)]
identity=(1,0,0,0,0,0)
for i,j in product(range(3),repeat=2):
    assert convolve(projectors[i],projectors[j])==scale(6 if i==j else 0,projectors[i])
assert addrows(projectors)==scale(6,identity)
half_char=addrows([scale(m,c) for m,c in zip(multiplicity,irreps)])
assert half_char==(72,0,0,0,0,0)
assert [character_inner(half_char,c) for c in irreps]==multiplicity
assert character_inner(half_char,half_char)==sum(m*m for m in multiplicity)==864
# 4C is the unique central group-algebra element with eigenvalues 0,12,9.
fourC=(8,-1,-1,-2,-2,-2)
for p,eigen in zip(projectors,[0,12,9]):
    assert convolve(fourC,p)==scale(eigen,p)
# Fixed standard edge Bell state vs trivial/sign mixture with same <C>.
assert F(3,4)*3 == F(9,4)
assert F(3,4)*9 - F(9,4)**2 == F(27,16)
# ν standard-edge copies share one diagonal S3 per lab. The local state
# of the ν Bell halves is I/2^ν, so P(sector α) = dα mα / 2^ν.
for power,expected in enumerate([(0,0,1),(1,1,1),(1,1,3)],1):
    character=tuple(v**power for v in irreps[2])
    ms=tuple(character_inner(character,c) for c in irreps)
    assert ms==expected
    probs=[F(d*m,2**power) for d,m in zip(dims,ms)]
    print("copies",power,"multiplicities",ms,"sector probabilities",probs)
    if power==3: assert probs[-1]==F(3,4)
print("72=12 Reg, 864 diagonal singlets; isotypic dimensions 12,12,48")
print("4C=8 identity - 2 sum(transpositions) - sum(nontrivial rotations)")
