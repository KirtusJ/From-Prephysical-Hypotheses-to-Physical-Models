"""Finite checks for Holonomy.md. Doubled E8 coordinates. Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import need, payload, formal
from u30 import roots, add, dot
from u34 import HB, R, neg, mul


def read(s):
    if len(s) == 8:
        return tuple(1 if c == '+' else -1 for c in s)
    r = [0]*8
    for a in (s[:2], s[2:]):
        r[abs(int(a))-1] = 2 if a[0] == '+' else -2
    return tuple(r)


X = list(map(read, ('+3+4','-1-5','-2+5','--+-+---','++-++---','--++++++',
                     '--+-+-++','++-++-++','--++++--','--+++--+','--+++-+-')))
J = X[0]
D = [d+(0,)*3 for d in HB]
HEIGHT = (-2,0,-1,1,1,-1,0,0)
A = read('+6+7')
B = read('+6-7')
OMEGA = read('-1-3')
FULL = set(roots())


def char(r):
    a = [dot(r,z) for z in D+[R]]
    need(not any(x%2 for x in a), 'integral character')
    return tuple(x//2 for x in a[:4]), a[4]//2%2


def grade(r):
    return dot(r,HEIGHT)//2


def ambient(d, i, bit):
    # Signed monomial orbits. Laurent exponents on a negative factor
    # are d+1,...,-1. Interchanging homogeneous coordinates reverses
    # a Cech edge on each such factor.
    if -1 in d or sum(a < 0 for a in d) != i:
        return 0
    count = 0
    for v in product(*(range(a+1) if a>=0 else range(a+1,0) for a in d)):
        if sum(v)%2:
            continue
        w = add(d,neg(v))
        count += v < w or (v == w and (i+bit)%2 == 0)
    return count


def first(r):
    # No claim about the determinantal jump for J. The paper uses U43.
    need(r not in (J,neg(J)), 'central opposite pair')
    d,p = char(r)
    low = tuple(x-2 for x in d)
    a,b,c,l = (ambient(q,i,p) for q,i in ((low,1),(d,1),(low,2),(d,2)))
    need(a*b == c*l == 0 and a==0, 'unknown Koszul rank')
    return b+c


def closure(initial):
    current = set(initial)
    while True:
        yield len(current), current
        nxt = current | ({add(x,y) for x,y in combinations(current,2)} & FULL)
        if nxt == current:
            return
        current = nxt


def det(v):
    # Exact elimination with row swaps.
    d = F(1)
    m = [list(map(F,r)) for r in v]
    for j in range(8):
        i = next((k for k in range(j,8) if m[k][j]),None)
        if i is None:
            return 0
        if j!=i:
            d = -d
            m[i],m[j] = m[j],m[i]
        a = m[j][j]
        d *= a
        for k in range(j+1,8):
            c = m[k][j]/a
            m[k] = add(m[k],mul(-c,m[j]))
    need(d.denominator==1, 'integer determinant')
    return int(d)


def checks():
    need(len(FULL)==240 and {dot(x,x) for x in FULL}=={8},'E8')
    need(set(X)<=FULL and len(set(X))==11, 'support')
    need({r for r in FULL if char(r)==((0,)*4,0)}=={A,B,neg(A),neg(B)}, 'split roots')
    need(X[9]==add(X[5],neg(A)) and X[10]==add(X[8],neg(B)),'doublets')
    need([grade(x) for x in X]==[0]+[1]*8+[2,2], 'filtration')
    jd = char(J)[0]
    rows = []
    for i,x in enumerate(X):
        d,z = char(x)
        eq = [r for r in FULL if char(r)==(d,z)]
        n = first(x) if i else -1
        if i:
            need(any(jd[k]*d[l]!=jd[l]*d[k] for k,l in combinations(range(4),2)), 'central')
            need(first(neg(x))==0, 'extra input obstruction')
        rows.append([0,i,*d,z,n,grade(x),dot(x,A)//4,dot(x,B)//4,len(eq)])
    need([r[7] for r in rows]==[-1,1,3,1,1,3,1,1,3,3,3], 'first cohomology')
    need([r[-1] for r in rows]==[1,1,1,3,2,2,2,2,2,2,2], 'type multiplicities')
    need(len(set(map(char,X)))==9, 'distinct populated types')
    pos = list(closure(X+[neg(J)]))[-1][1]
    heights = Counter(map(grade,pos))
    need(heights=={0:2,1:10,2:10,3:5},'closure')
    targets = {r:first(neg(r)) for r in pos if grade(r)>0 and first(neg(r))}
    lookup = {add(X[i],neg(J)):i for i in (5,8,9,10)}
    need(targets=={OMEGA:3,**{r:1 for r in lookup}}, 'obstruction cohomology')
    rows.append([1,len(pos),*(heights[i] for i in range(4)),len(targets),sum(targets.values())])
    # Include repetitions and non-bracketable words before discarding by torus.
    hits = []
    for r,f in targets.items():
        for n in range(1,grade(r)+1):
            for w in combinations_with_replacement(range(1,11),n):
                remainder = add(r,neg(tuple(map(sum,zip(*(X[i] for i in w))))))
                if remainder[2]%2==0 and remainder == mul(remainder[2]//2,J):
                    hits.append([2,lookup.get(r,0),f,remainder[2]//2,*w])
    need(sorted(hits)==[[2,0,3,-1,1,b,b+1] for b in (4,7)]+
         [[2,i,1,-1,i] for i in (5,8,9,10)], 'all obstruction words')
    rows.extend(sorted(hits))
    for i in (4,7):
        basis = [X[k] for k in (0,1,2,5,8,9,10,i)]
        sizes = [n for n,_ in closure(basis+list(map(neg,basis)))]
        need(det(basis)==256 and sizes==[16,50,114,210,240], 'generation')
        rows.append([3,i,det(basis),*sizes])
        smaller = []
        for j in range(8):
            v = basis[:j]+basis[j+1:]
            smaller.append(list(closure(v+list(map(neg,v))))[-1][0])
        need(max(smaller)<240,'single deletion')
        rows.append([4,i,*smaller])
    n = missing = endpoints = weak = 0
    for p,e in product(range(2,7), repeat=2):
        for q in range(1,min(p,e)):
            for s in range(9):
                u = F(s,8)
                a,b = (e-q)*(1-u),(e-q)*u
                w = [-q,p-q,p-q,a,b,e,b,a,e,q,q]
                need(min(w[1:])>=0 and max(b,a)>=(e-q)/2, 'positive weights')
                v = tuple(sum(i*j for i,j in zip(w,col)) for col in zip(*X))
                free = add(mul(p,D[0]),mul(p+e,D[1]))
                need(v==mul(-2,free), 'hidden moment')
                missing += add(v,mul(q,J)) != mul(-2,free)
                endpoints += s in (0,8)
                weak += 2*max(b,a)==e-q
                n += 1
    need(missing==n, 'remove opposite-pair correction')
    rows.append([5,n,missing,endpoints,weak])
    return rows


if __name__ == '__main__':
    rows = checks()
    need(payload('U52_Holonomy')==[' '.join(map(str,r)) for r in rows],'guest rows')
    n = len(formal('HiddenHolonomy','U52'))
    print('PASS U52.',len(rows),'guest rows and',n,'recorded Lean declarations.')
