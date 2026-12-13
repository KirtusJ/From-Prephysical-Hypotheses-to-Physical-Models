"""Exact phase bookkeeping for color preparation, transport, and neutral orbit copy."""
from itertools import product
from check_gates import mul
from sympy import Matrix

G = range(6)                         # s^a r^k encoded as 3a+k
inv = [next(j for j in G if mul(i,j)==0) for i in G]


def conjugate(h,g):
    return mul(mul(h,g),inv[h])


def color(h,j):
    a,k = divmod(h,3)
    return j^a, (-1)**j*k % 3


def check_preparation():
    # The source carries trivial and sign on the two sharp labels; the
    # target stores the diagonal color-pair basis 00 and 11.
    for h,i,j in product(G,range(2),range(2)):
        a = h//3
        assert ((-1)**(a*j) * (-1)**((i^a)*j)) == (-1)**(i*j)
    assert sum((-1)**i for i in range(2))==0


def check_transport():
    for x,y,g,j in product(G,G,G,range(2)):
        # y·g and (y·g·x^-1)·x have the same action, phase included.
        a,p = color(g,j)
        b,q = color(y,a)
        c,r = color(x,j)
        e,t = color(mul(mul(y,g),inv[x]),c)
        assert (b,(p+q)%3)==(e,(r+t)%3)


def frequency(b,j):
    return [(3*b+l, -((-1)**j)*l % 3) for l in range(3)]


def check_readout():
    for i,j,h in product(range(2),range(2),G):
        ni,p = color(h,i)
        nj,q = color(h,j)
        permuted = {conjugate(h,g):phase for g,phase in frequency(i^j,j)}
        assert permuted == {g:(v+p-q)%3 for g,v in frequency(ni^nj,nj)}
    for b,h in product(range(2),G):
        assert {conjugate(h,3*b+k) for k in range(3)}==set(range(3*b,3*b+3))
    for b in range(2):
        columns = [frequency(b,j) for j in range(2)] + [[(3*b+k,0) for k in range(3)]]
        for i,col in enumerate(columns):
            for j,other in enumerate(columns):
                diff = sorted((x-y)%3 for (_,x),(_,y) in zip(col,other))
                assert diff == ([0,0,0] if i==j else [0,1,2])


def check_pointer():
    tuples = list(product(G,repeat=3))
    def orbit_name(t):
        return min(tuple(conjugate(h,g) for g in t) for h in G)
    names = sorted(set(map(orbit_name,tuples)))
    assert len(names)==49
    codes = {t:names.index(orbit_name(t)) for t in tuples}
    for t in tuples:
        for h in G:
            assert codes[t] == codes[tuple(conjugate(h,g) for g in t)]
        for z in range(49):
            assert ((z+codes[t])%49-codes[t])%49==z


def check_ternary_variant():
    # V†|e⟩ creates the two diagonal color modes plus a neutral padding mode.
    # After transport and V, count powers of omega in nine times each probability.
    columns = []
    for g in G:
        weights = []
        for h in G:
            terms = [0] if h//3==0 else []
            for j in range(2):
                i,p = color(g,j)
                for output,q in frequency(i^j,j):
                    if output==h:
                        terms.append((q+p)%3)
            n,m,k = (terms.count(t) for t in range(3))
            weights.append(n*n+m*m+k*k-n*m-n*k-m*k)
        assert sum(weights)==9
        columns.append(weights)
    T = Matrix(columns).T/9
    for g,h in product(G,repeat=2):
        if g<3:
            assert T[h,g] == int(h==g)
        else:
            assert 9*T[h,g] == (4 if h==g else 1)
        for f in G:
            assert T[conjugate(f,h),conjugate(f,g)] == T[h,g]
    assert T.det() != 0
    print("Padding-reference readout, determinant:", T.det())


if __name__=="__main__":
    check_preparation()
    check_transport()
    check_readout()
    check_pointer()
    check_ternary_variant()
    print("Preparation, 432 edge covariance cases, ternary readout and neutral orbit copy pass.")
