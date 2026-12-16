"""Equivariant phase checks for Descent.md. Integer Walsh convolution."""
from pathlib import Path
from collections import Counter
from itertools import product, combinations
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import need, payload, formal

# All lattice coordinates in this file are doubled after input.
VISIBLE = [(-1,-1,0,2),(-1,0,1,0),(0,0,1,-1),(0,2,-1,-1),(2,-1,-1,0)]
HIDDEN = [(0,0,1,1,2),(0,1,0,1,-2),(-1,1,-1,-2,1),(1,-2,0,0,-1)]
ZERO = (0,)*8
R = (0,0,0,0,0,2,-2,0)
S = (0,2,-2,2,0,-2,2,2)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def add(x,y):
    return tuple(a+b for a,b in zip(x,y,strict=True))


def q(x):
    v = dot(x,x)
    need(v%8==0, 'not even')
    return (v//8)%2


# A spinor, e1+e2 and six differences. The bit number of an
# E8 class below uses its pairings with these simple roots.
basis = [(1,-1,-1,-1,-1,-1,-1,1), (2,2,0,0,0,0,0,0)]
basis.extend(tuple(2*((j==i+1)-(j==i)) for j in range(8)) for i in range(6))


def single(x):
    need(len(x)==8 and sum(x)%4==0 and len({j%2 for j in x})==1, 'not E8')
    out = 0
    for b in basis:
        out = 2*out + (dot(x,b)//4)%2
    return out


def pair(x):
    return (single(x[:8])<<8) ^ single(x[8:])


def table():
    e = {0: ZERO}
    for b in basis:
        e.update({i^single(b):add(x,b) for i,x in list(e.items())})
    need(len(e)==256 and all(single(x)==i for i,x in e.items()), 'basis')
    f = [q(e[i]) for i in range(256)]
    need(f.count(0)==136, 'Gauss sign')
    return e,[a^b for a in f for b in f]


def cases():
    cfg = []
    for a,b in zip(zip(*VISIBLE,strict=True),HIDDEN,strict=True):
        cfg.append(tuple(2*i for i in (*a,0,0,0,*b,0,0,0)))
    u = (4,4,4,0,0,0,0,0)
    un = tuple(-x for x in u)
    return [cfg,[u+ZERO,un+ZERO,ZERO+u,ZERO+un]]


def walsh(a):
    d = 1
    while d<len(a):
        for i in range(0,len(a),2*d):
            for j in range(i,i+d):
                a[j],a[j+d] = a[j]+a[j+d],a[j]-a[j+d]
        d *= 2
    return a


def fixed(cols,k,Q):
    # c counts failures over fixed points when the target is zero.
    g = tuple(sum(x)//2 for x in zip(*cols,strict=True))
    need(tuple(2*x for x in g)==tuple(map(sum,zip(*cols,strict=True))), 'halves')
    p = pair(g)
    need(Q[p]==q(g), 'norm')
    masks = [0]
    for x in cols:
        a = pair(x)
        masks += [j^a for j in masks]
    c = [sum(Q[i^a] for a in masks) for i in range(65536)]
    n = c.count(0)+c.count(16)
    need(n*len(set(masks))==65536,'affine test size')
    F = walsh([int(v==0) for v in c])
    G = walsh([int(v==16*k) for v in c])
    total = sum((-1)**((p&i).bit_count()%2)*a*b*b for i,(a,b) in enumerate(zip(F,G,strict=True)))
    r = 1-2*k
    s = 1-2*q(g)
    need(total%65536==0 and total//8192==n*n+(1+2*r)*256*n+(1+2*r+s)*65536,'census')
    return [1,k,n,total//65536],c,p


def roots():
    # Coordinate recursion in the two cosets of D8.
    def walk(v,d,parity):
        if len(v)==8:
            if d==0 and sum(v)%4==0:
                yield v
            return
        for j in range(-2+parity,3,2):
            if j*j<=d:
                yield from walk(v+(j,),d-j*j,parity)
    return list(walk((),8,0))+list(walk((),8,1))


def checks():
    e,Q = table()
    rr = roots()
    need(len(rr)==240 and len(set(map(single,rr)))==120, 'root count')
    rows = [[0,len(rr),sum(1-2*q(u) for u in e.values())]]
    tests = []
    for k,cols in enumerate(cases()):
        for i,x in enumerate(cols):
            for j,y in enumerate(cols):
                target = 12 if i==j else (-12 if i//2==j//2 else 0) if k else -4
                need(dot(x,y)==4*target, 'Gram')
        row,c,p = fixed(cols,k,Q)
        rows.append(row)
        need(p==0 and row[-1]==[9207808,33030144][k], 'baseline')
        # A changed half sum. This control tests lifts only and
        # changes a diagonal, so the common HYM solution is lost.
        new = [add(cols[0],add(R+ZERO,R+ZERO))]+cols[1:]
        alt,_,p2 = fixed(new,k,Q)
        need(Q[p2]==1 and alt[-1]==row[-1]-16384, 'sign change')
        def violations(a,b):
            return [c[a],abs(16*k-c[b]),abs(16*k-c[a^b^p])]
        if k==0:
            h = [u for u in rr if all(dot(u,v[8:])==0 for v in cols)]
            def kept(i,j):
                return sum(dot(x,e[i])%8==0 and dot(x,e[j])%8==0 for x in h)
            cnt = Counter()
            for i,j in product(e,repeat=2):
                if not any(violations(i,(single(R)<<8)+j)):
                    cnt[kept(i,j)] += 1
            need(len(h)==12 and cnt=={2:72,4:36,6:24,12:4}, 'residual roots')
            rows.append([2,len(h),sum(cnt.values()),*(cnt[n] for n in range(13))])

        for i,v in enumerate([ZERO,R]):
            for j,t in enumerate([ZERO,R,S][:3-k]):
                errs = violations(0,pair(v+t))
                tests.append([3,k,i,j,*errs,-1 if k else kept(0,single(t))])
    return rows+tests


def main():
    count = len(formal('DeckLift','U30'))
    recorded = payload('U30_Lifts')
    rows = checks()
    need(recorded==[' '.join(map(str,row)) for row in rows], 'lift evidence')
    print('PASS U30.',len(rows),'guest rows and',count,'recorded Lean declarations.')


if __name__ == '__main__':
    main()
