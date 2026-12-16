"""Equality Gram classes and single-root degree projections in the marked torus case.
Uses only the standard library. Importing u4d selects the reviewed U4A arithmetic.
The arithmetic is finite. The embedding in E8 is proved in the accompanying text.
"""
import math
import sys
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "checks"))
from u4d import v, dot, need, dual, span, e8_twice
from evidence import payload, formal


def mats(t):
    p, q, r, d, a, b, c = t
    return ((p,a,b,c), (a,q,c,b), (b,c,r,a), (c,b,a,d))


def determinant(M):
    if not M:
        return 1
    return sum((-1)**i*m*determinant([r[:i]+r[i+1:] for r in M[1:]])
               for i,m in enumerate(M[0]) if m)


def principal(M, subset):
    return [[M[i][j] for j in subset] for i in subset]


def psd_rank(M):
    rank = 0
    for n in range(1, len(M)+1):
        for s in combinations(range(len(M)), n):
            d = determinant(principal(M, s))
            need(d >= 0, "negative principal minor")
            if d:
                rank = n
    return rank


def interior(mat, rank):
    # Average all vertices of h_i in [0,1/2], sum h_i=1, Gram times h zero.
    # Basis rows and the sum have rank r+1 when feasible.
    S = range(4)
    I = next(ix for ix in combinations(S, rank) if determinant(principal(mat, ix)))
    rows = [mat[i] for i in I]+[(1,1,1,1)]
    vertices = set()
    for fix in combinations(S, 3-rank):
        A = rows+[tuple(int(j==i) for j in S) for i in fix]
        d = determinant(A)
        if not d:
            continue
        for b in product((0,1), repeat=3-rank):
            target = (0,)*rank+(2,)+b
            x = tuple(F(determinant([r[:i]+(t,)+r[i+1:] for r,t in zip(A,target)]),d)
                      for i in S)
            if min(x)>=0 and max(x)<=1 and not any(dot(w,x) for w in mat):
                vertices.add(x)
    need(vertices, "empty")
    h = tuple(map(sum,zip(*vertices)))
    scale = math.lcm(*(t.denominator for t in h))
    u = tuple(int(t*scale) for t in h)
    h = tuple(t//math.gcd(*u) for t in u)
    need(min(h)>0 and 2*max(h)<sum(h) and not any(dot(w,h) for w in mat), "boundary")
    return h


def all_grams():
    out = set()
    for g in v.grams():
        d = v.det(g)
        t = v.equality(g, v.upper(g,d)[0], d)
        if t and sum(t[:4]) % 8 == 0:
            out.add(t)
    need(len(out) == 383, "U4A filter")
    return sorted(out)


def prepare(t):
    h = mats(t)
    need(t[0] > 0 and all(x%2==0 for x in t[:4]), "diagonal")
    need(sum(t[4:]) == -12 and all(sum(r)%2==0 for r in h)
         and sum(map(sum,h))%8==0, "even extension")
    r = psd_rank(h)
    need(1 <= r <= 3 and v.canonical(t)==t, "orbit")
    return t+interior(h,r)


def lines(t):
    """Project on a maximal independent principal block. Complete remaining coordinates."""
    M = mats(t)
    for ix in combinations(range(4), 3):
        i,j,k = ix
        G = M[i][i], M[j][j], M[k][k], M[i][j], M[i][k], M[j][k]
        d = v.det(G)
        if d > 0:
            missing = 6-i-j-k
            x = [dot(r, [M[s][missing] for s in ix]) for r in v.adjugate(G)]
            for z in dual(G):
                y, rem = divmod(dot(x, z), d)
                if not rem and (y+sum(z))%2 == 0:
                    yield z[:missing]+(y,)+z[missing:]
            return
    for i,j in combinations(range(4), 2):
        p,q,a = M[i][i], M[j][j], M[i][j]
        m = p*q-a*a
        if not m:
            continue
        for x,y in product(span(2*p), span(2*q)):
            if q*x*x-2*a*x*y+p*y*y > 2*m:
                continue
            z = tuple((q*x-a*y)*s+(p*y-a*x)*r for s,r in zip(M[i],M[j]))
            if all(u%m==0 for u in z) and sum(z)%(2*m)==0:
                yield tuple(u//m for u in z)
        return
    p = M[0][0]
    for x in span(2*p):
        z = tuple(x*m for m in M[0])
        if all(u%p==0 for u in z) and sum(z)%(2*p)==0:
            yield tuple(u//p for u in z)


def euler(z):
    return math.prod(i+1 for i in z)-math.prod(i-1 for i in z)


def sorted_lines(t):
    # Check full four-by-four PSD independently of completing the last degree.
    B = mats(t)
    zlist = sorted(lines(t))
    need(len(zlist)==len(set(zlist)) and zlist, "multiplicity")
    for z in zlist:
        h = tuple(tuple(2*B[i][j]-x*y for j,y in enumerate(z)) for i,x in enumerate(z))
        need(sum(z)%2==0 and euler(z)%4==0, "parity/index")
        # det h=0 from the explicit common null-vector relation. Check all
        # remaining principal minors, including ones that use the last coordinate.
        for i,x in enumerate(z):
            need(h[i][i]>=0, "diagonal projection")
            for j in range(i):
                need(h[i][i]*h[j][j]>=h[i][j]**2, "pair projection")
                for k in range(j):
                    need(v.det((h[i][i],h[j][j],h[k][k],h[i][j],h[i][k],h[j][k]))>=0,
                         "triple projection")
    return zlist



def acyclic_test(z):
    return -1 in z and 1 in z


def guests(i, zs):
    degrees = [max(map(abs, z)) for z in zs]
    index = [euler(z)//4 for z in zs]
    return (i, len(zs), max(degrees), max(map(abs, index)),
            max([0]+[d for d,j in zip(degrees,index) if j]),
            index.count(3), max([0]+[d for d,j in zip(degrees,index) if j==3]),
            max([0]+[d for d,z in zip(degrees,zs) if not acyclic_test(z)]),
            sum(j*j for j in index))


def table(groups, data):
    cols = ("index", "k1", "k2", "k3", "k4", "marked_count", "grams",
            "p", "q", "r", "d", "a", "b", "c", "h1", "h2", "h3", "h4",
            "z1", "z2", "z3", "z4")
    yield "\t".join(cols)
    packed = {}
    for row, zs in zip(groups, data, strict=True):
        for z in zs:
            packed.setdefault(tuple(sorted(z)), []).append((row, z))
    for k, examples in sorted(packed.items(), key=lambda it: (euler(it[0]),it[0])):
        row, z = examples[0]
        entries = (euler(k)//4, *k, len(examples), len(set(p[0] for p in examples)), *row, *z)
        need(len(entries) == len(cols), "columns")
        yield "\t".join(map(str, entries))


def checks(groups, data):
    triples, distinct, top, big = set(), set(), set(), set()
    count = number = 0
    for group, zs in zip(groups, data, strict=True):
        found = False
        for z in zs:
            need(not dot(z, group[-4:]), "incompatible row")
            distinct.add(z)
            j = euler(z)//4
            size = max(map(abs,z))
            need(abs(j) <= 180 and size <= 61, "degree or index")
            if size >= 50:
                need(acyclic_test(z), "acyclicity")
                big.add(tuple(sorted(z if sum(z)<0 else tuple(-a for a in z))))
            if j == 3:
                count += 1
                found = True
                triples.add(tuple(sorted(z)))
            if j == 180:
                top.add(tuple(sorted(z)))
        number += found
    need((sum(map(len,data)), len(distinct), len(set(tuple(sorted(z)) for z in distinct)))
         == (40489,3513,1224), "counts")
    need(top == {(-29,-1,-1,7)} and big == {(-61,-1,1,1),(-54,-1,0,1)}, "extrema")
    need((len(triples), count, number) == (22,2709,324), "index three")
    need({u for u in triples if max(map(abs,u)) >= 10} ==
         {(-10,-2,3,3),(-4,0,0,10)}, "two patterns")
    print("40,489 marked pairs. 1,224 sorted degrees. 22 patterns at index +3.")


def explicit(cols, h, root_vector, target):
    state = v.data(cols, h)
    need(state[3:] == (0,24,24,24,24), "parity and four caps")
    need(dot(root_vector,root_vector) == 2 and sum(root_vector) == 0, "E8 root")
    z = tuple(dot(root_vector,X) for X in cols)
    need(z == target and euler(z)%4==0, "root line")
    print("example", z, "downstairs index", euler(z)//4)


def examples():
    explicit(((-1,0,0,1), (0,-1,1,0), (3,3,-2,-4), (20,-14,-21,15)),
             (125,91,35,1), (0,1,0,-1), (-1,-1,7,-29))
    explicit(((-2,0,1,1), (2,1,-2,-1), (1,-3,2,0), (-3,14,19,-30)),
             (205,175,63,1), (0,0,-1,1), (0,1,-2,-49))
    explicit(((-2,0,1,1), (2,-1,-1,0), (4,1,1,-6), (-4,6,-1,-1)),
             (7,7,1,1), (-1,0,0,1), (3,-2,-10,3))


def dyadic():
    # Independence is in E8/2E8, not in the eight coordinates reduced mod 2.
    B = ((1,1,1,1,0,0,0,0), (1,1,0,0,1,1,0,0), (1,0,1,0,1,0,1,0),
         (2,0,0,0,0,0,0,0))
    need(all(e8_twice(tuple(2*z for z in w)) for w in B), "E8")
    need(all(dot(w,w)%4==0 for w in B) and
         all(dot(w,u)%2==0 for w,u in combinations(B,2)), "mod 2 quadratic form")
    for s in product((0,1), repeat=4):
        t = tuple(dot(s,c) for c in zip(*B))
        need(e8_twice(t) == (not any(s)), "saturated mod 2")
    bad = (1,)*8
    need(e8_twice(bad) and any(i%2 for i in bad), "coordinate trap")


def main():
    dyadic()
    groups = [prepare(g) for g in all_grams()]
    need(tuple(sum(psd_rank(mats(g[:7])) == r for g in groups) for r in (1,2,3)) == (1,29,353),
         "rank counts")
    limits = (12,16,122,2070,16,16,16,211,211,211,211)
    need(all(all(abs(x)<=b for x,b in zip(w,limits,strict=True)) for w in groups),
         "guest domain")
    source = (root/"guest/U4F_Indices.c").read_text(encoding="utf8")
    block = source.split("static const I cases[][11] = {\n")[1].split("};")[0]
    need(block == "".join("  {"+",".join(map(str,t))+"},\n" for t in groups), "input table")
    data = [sorted_lines(g[:7]) for g in groups]
    checks(groups, data)
    examples()
    printed = "\n".join(table(groups,data))+"\n"
    need(printed == (root/"catalogue/RootIndex.tsv").read_text(encoding="utf8"), "catalogue")
    rows = [tuple(map(int,t.split())) for t in payload("U4F_Indices")]
    need(rows == [guests(i, zs) for i,zs in enumerate(data)], "guest mismatch")
    names = formal("RootIndex","U4F")
    need(names == ("block_schur kernel_unchanged integer_half even_square lifting_step "
                   "expand_index opposite factor_zero even_triple index_divisible extremal_values").split(),
         "Lean coverage")
    print("PASS U4F. 383 Gram orbits and guest summaries. 11 archived Lean results.")


if __name__ == "__main__":
    main()
