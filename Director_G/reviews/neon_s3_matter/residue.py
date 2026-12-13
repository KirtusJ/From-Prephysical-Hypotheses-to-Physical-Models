"""Exact checker for the reduced three-adic residue of every effective μ8 word."""
from itertools import product
# Elements a+bi over F3, i²=-1, encoded as a+3b.
def add(x,y):
    return (x%3+y%3)%3+3*((x//3+y//3)%3)
def mul(x,y):
    a,b=x%3,x//3
    c,d=y%3,y//3
    return (a*c-b*d)%3+3*((a*d+b*c)%3)
def powr(x,n):
    ans=1
    for _ in range(n):ans=mul(ans,x)
    return ans
def total(xs):
    ans=0
    for x in xs:ans=add(ans,x)
    return ans
C=((1,1,2),(1,1,-1),(1,-1,0))
weights=(1,2,3)
energy=(0,3,2)
v=(1,1,2)
for t in (4,powr(4,7)):
    assert {powr(t,k) for k in range(8)}==set(range(1,9)) and powr(t,8)==1
    for m in range(1,8):
        scalar=add(1,mul(2,powr(t,3*m)))
        assert scalar
        for i,j in product(range(3),repeat=2):
            entry=total(mul((w*C[c][i]*C[c][j])%3,powr(t,energy[c]*m))
                        for c,w in enumerate(weights))
            assert entry==mul(scalar,mul(v[i],v[j]))
    for n in range(1,8):
        x=powr(t,n)
        middle=total([1,powr(x,2),x])
        assert middle==powr(add(x,2),2) and middle
    for a,b in product(range(1,9),repeat=2):assert mul(a,b)!=0
print("rank-one formula for 126 entries, 14 nonzero inter-gate contractions, and field products passed")
