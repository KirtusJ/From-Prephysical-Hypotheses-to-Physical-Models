"""Exact small checks for pages 8 and 9. Run with Python, no packages.

Every complex number is a pair of integers. Wavefunction units are 1/4.
Density units are 1/16. Witness vectors use units of 1/sqrt(8).
"""
from itertools import product

signs = tuple(product((1,-1), repeat=2))
labels = tuple(product(range(4), repeat=2))
fourth = ((1,0),(0,1),(-1,0),(0,-1))

def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)

def add(items):
    z = list(items)
    return tuple(sum(c*v[j] for c,v in z) for j in (0,1))

def density(h, local=False):
    left, right = h
    def exponent(a,b):
        l,r = signs[a]
        m,s = signs[b]
        # i to this power. Drop the scalar phase of the spectators.
        twice = (l+m)*right + (r+s)*left
        if not local:
            twice += (l+m)*(r+s)
        require(twice%2 == 0, 'exponent')
        return twice//2
    n = [exponent(a,b) for a,b in labels]
    return [[fourth[(s-t)%4] for t in n] for s in n]

def partial(r,x,y):
    a,b = labels[x]
    c,d = labels[y]
    return r[4*a+d][4*c+b]

def numerator(r,w):
    require(sum(t*t for t in w)==8, 'witness normalization')
    v = add((w[x]*w[y],partial(r,x,y)) for x,y in product(range(16),repeat=2))
    require(v[1]==0, 'reality')
    return v[0]  # denominator 128

def combine(terms):
    return [[add((n,r[x][y]) for n,r in terms) for y in range(16)] for x in range(16)]

def check():
    # The four rotations close modulo four independently in each charge.
    for x,y in product(range(4),repeat=2):
        if (x-y)%2:
            continue
        for i,j in labels:
            require(density((x,y))[4*i+j][4*i+j]==(1,0),'normalization')
        require(density((x+4,y))==density((x,y))==density((x,y+4)), 'period')
    u = [(signs[a][0]+signs[b][0])//2 for a,b in labels]
    t = [int(l==r) for l,r in signs]
    w = [1-t[a]-t[b] for a,b in labels]
    count = 0
    for h in product(range(-15,16),repeat=2):
        if (h[0]-h[1])%2:
            continue
        e = 2*max(map(abs,h))
        r = density(h)
        v1,v2 = numerator(r,u),numerator(r,w)
        if e == 0:
            require((v1,v2)==(-32,-32), 'vacuum')
        if h[0]%2:
            require((v1,v2)==(0,16), 'odd')
        require(v1<=-32+16*e and v2<=-32+24*e,'energy inequalities')
        count += 1
    odd = [(1,density(h)) for h in signs]
    require(combine(odd)==combine([(1,density(h,True)) for h in signs]), 'local mixture')

    # E/k=4/3 with 1/3 vacuum and 2/3 an equally weighted pair.
    r = combine([(2,density((0,0)))]+odd)
    # Compression to the code costs a further factor 1/4.
    # Units 1/(16*6*4)=1/384. Middle coherences give |B><B| / 6.
    keep = [[i for i,(a,b) in enumerate(labels) if (t[a],t[b])==s]
            for s in product((0,1),repeat=2)]
    for i,j in labels:
        ij = tuple(product(keep[i],keep[j]))
        value = add((1,r[x][y]) for x,y in ij)
        target = 32 if i==j or {i,j}=={1,2} else 0
        require(value==(target,0),'code block')
        pt = add((1,partial(r,x,y)) for x,y in ij)
        target = 32 if i==j or {i,j}=={0,3} else 0
        require(pt==(target,0),'transposed code')
    # The erroneous probability estimate is kept as a negative test.
    psi0 = density((0,0))
    psi1 = density((1,1))
    overlap = add((psi0[x][y][0],psi1[y][x]) for x,y in product(range(16),repeat=2))
    require(overlap==(16,0) and 4*overlap[0]!=256,'squared overlap')
    print('PASS',count,'charge sectors, 8 residue classes, both witnesses,')
    print('local mixture at 2k, code block at 4k/3, adverse overlap 1/16')
if __name__=='__main__':
    check()
