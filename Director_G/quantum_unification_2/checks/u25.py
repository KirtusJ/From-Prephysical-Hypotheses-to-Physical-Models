"""Exact tests for the hidden gauge sector. See HiddenBundle.md for scope."""
from itertools import product, combinations, permutations
from collections import Counter
from pathlib import Path
from math import prod
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import need, formal, payload

V = [(1, 0, 0, -3), (0, -1, 2, 1), (0, 0, -1, 1), (1, -1, -3, 3),
     (-1, 0, 3, 0), (-1, 2, -1, -2)]
A, B, C = (1, 0, -1, -2), (-1, 0, 2, 1), (0, 0, -1, 1)
H = [A, B, C]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def diff(a, b):
    return tuple(x-y for x, y in zip(a, b, strict=True))


def units():
    return [[int(i == j) for j in range(4)] for i in range(4)]


def triple(a, b, c):
    return sum(2*a[i]*b[j]*c[k] for i, j, k in permutations(range(4), 3))


def geometry():
    out = []
    levels = []
    chern = []
    for t, (d, y) in enumerate([(V, [-1,-1,5,-1,-1,-1]), (H, [2,2,-4])]):
        need(not any(map(sum,zip(*d))) and not sum(y), 'trace')
        need(not any(dot(z, (3,3,1,1)) or sum(z) % 2 for z in d), 'wall or lift')
        # Work with c2 as a sum over unordered pairs, without using
        # the trace-zero diagonal simplification of the guest code.
        c = [sum(triple(u, i, j) for i, j in combinations(d, 2)) for u in units()]
        chern.append(c)
        c3 = sum(triple(i, j, k) for i, j, k in combinations(d, 3))
        need(c3 % 4 == 0, 'integral c3')
        m = list(map(lambda x: dot(x, y), zip(*d)))
        levels.append(m)
        out.append([0, t, dot(y,y), c3//4, *(z for w in zip(m,c) for z in w)])
    need(all(sum(i) == 24 for i in zip(*chern)), 'Bianchi')
    need(all(sum(i) == 0 for i in zip(*levels)) and levels[0] == [6*i for i in C], 'mass')
    need(all(dot(C,[x-12 for x in d]) == 0 for d in chern), 'constant weighted slope')
    need(sum(r[2] for r in out) == 18*3, 'level')
    # Compute the two adjoint trace restrictions from branching.
    def adj(z): return sum((a-b)**2 for a,b in permutations(z,2))
    def ext(z,k): return sum(sum(w)**2 for w in combinations(z,k))
    x,y = (1,-1,0,0,0,0),(1,-1,0)
    a = adj(x)+12*ext(x,1)+6*ext(x,2)+2*ext(x,3)
    b = adj(y)+54*ext(y,1)
    need(a == b == 120, 'embedding')
    out.append([1,a,b,sum(i*j for i in x for j in y)])
    return out


def topology():
    # Normalized bar equations over F2. This is a check of the signs.
    # The integral statement in the paper uses the Hopf exact sequence.
    pairs = list(product(range(1,4),repeat=2))
    def var(x,y): return 0 if not (x and y) else 1 << pairs.index((x,y))
    def kernel(rows):
        piv = {}
        for a in rows:
            while a and a.bit_length() in piv:
                a ^= piv[a.bit_length()]
            if a:
                piv[a.bit_length()] = a
        return 1 << (len(pairs)-len(piv))
    eq = [var(j,k)^var(i^j,k)^var(i,j^k)^var(i,j)
          for i,j,k in product(range(1,4),repeat=3)]
    n = kernel(eq)
    m = kernel(eq+[var(1,2)^var(2,1)])
    need(n == 16 and m == 8, 'commutator index')
    mask = sum(1<<i for i in range(16) if i.bit_count() % 2 == 0)
    # Symmetric cocycles can encode a nontrivial sign square.
    square = sum(var(i,j) for i,j in pairs if i&j&1)
    need(all((a & square).bit_count()%2 == 0 for a in eq) and
         square & var(1,1) and (square & var(1,2) == 0) and
         (square & var(2,1) == 0), 'symmetric cocycle')
    return [2,n,m,mask]


def sections(k):
    if -1 in k:
        return -1, []
    return sum(d < 0 for d in k), list(product(*(range(abs(d+1)) for d in k)))


def eigen(k, chi):
    # Simultaneous projections by the four signed operators.
    deg, ind = sections(k)
    used = set()
    out = []
    for v in ind:
        if v in used:
            continue
        row = Counter()
        for sign, swap in product(range(2),repeat=2):
            t = tuple(abs(a+1)-1-b for a,b in zip(k,v)) if swap else v
            exp = sign*(sum(t)+deg+(chi>>1))+swap*(deg+(chi&1))
            row[t] += (-1)**exp
            used.add(t)
        if row[v]:
            out.append({a:b//row[v] for a,b in row.items() if b})
    return out


def line_data():
    for z in H:
        for e in [z,tuple(-x for x in z)]:
            need(all(-1 in v for v in (e,diff(e,(2,)*4))), 'acyclic')
    for chi in range(4):
        for k, sizes in [(diff(B,A),(4,3)), (diff(A,C),(1,0)), (diff(C,B),(1,0))]:
            for j,want in enumerate(sizes):
                z = diff(k,(2*j,)*4)
                need(len(eigen(z,chi)) == want and (not want or sections(z)[0] == 1+j),
                     'graded dimensions')
    out = []
    for x,y in product(range(4),repeat=2):
        z = x^y
        # Multiply the two ambient classes before applying the Serre pairing.
        u, = eigen(diff(A,C),x^z)
        v, = eigen(diff(C,B),z^y)
        w = Counter()
        for i,j in product(u,v):
            mon = tuple(a+b for a,b in zip(i,j))
            w[mon] += u[i]*v[j]
        need(len(w)==4 and all(abs(a)==1 for a in w.values()), 'cup')
        E = eigen(diff(diff(B,A),(2,)*4),x^y)
        form = [sum(w[i]*c for i,c in h.items()) for h in E]
        need(sorted(map(abs,form))==[0,2,2], 'Serre image')
        # There are both nonzero kernel and nonzero image generators.
        out.append([3,x,y,*form])
    return out


def scheme():
    # Primary and higher exponent counts by total degree.
    n = 1+(32-2)//3
    rows = [[4,i,n,int(i!=0),2] for i in range(3)]
    # Normal form over F_5. Count vectors first, then projective extensions
    # separately. Six additional unrestricted coordinates are present.
    p = 5
    full = p**7
    lateral = (p-1)*p**6
    open_set = p**6
    boundary = sum(p**i for i in range(6))
    need((p-1)*(open_set+boundary) == full-1, 'projective split')
    rows.append([5, full+2*lateral, full, lateral, lateral, open_set, boundary])
    return rows


def main():
    rows = geometry()+[topology()]+line_data()+scheme()
    count = len(formal('HiddenArrows','U25'))
    need(payload('U25_Hidden') == [' '.join(map(str,row)) for row in rows], 'hidden evidence')
    print('PASS U25.',len(rows),'guest rows and',count,'recorded Lean declarations.')


if __name__ == '__main__':
    main()
