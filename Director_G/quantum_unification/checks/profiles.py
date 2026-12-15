"""Finite, doubled covariances. Laurent product versus a real matrix on a ring.
A check of the completion and support algebra, without continuum asymptotics.
All arithmetic is integral until the specified powers of h are restored.
"""
from pathlib import Path
from collections import defaultdict
import argparse, json

def need(test, msg):
    if not test:
        raise RuntimeError(msg)

def mul(f, g):
    out = defaultdict(int)
    for i, a in f.items():
        for j, b in g.items():
            out[i + j] += a * b
    return {i: a for i, a in out.items() if a}

def add(f, g, a=1, b=1):
    terms = {i: a*f.get(i, 0) + b*g.get(i, 0) for i in f.keys() | g.keys()}
    return {i: x for i, x in terms.items() if x}

def tr(A):
    return [list(row) for row in zip(*A, strict=True)]

def mm(A, B):
    need(len(A[0]) == len(B), 'matrix size')
    cols = tr(B)
    return [[sum(a*b for a, b in zip(row, col, strict=True)) for col in cols] for row in A]

def linear(A, B, a, b):
    return [[a*x + b*y for x, y in zip(row, col, strict=True)]
            for row, col in zip(A, B, strict=True)]

def blocks(A, B, C, D):
    return [r+s for r, s in zip(A+C, B+D, strict=True)]

def test(h, a, b, c, d, n):
    need(n > 12 and b*d != 0 and h > 0, 'disjoint images')
    # Route 1. Translation-invariant exact Laurent polynomials.
    X, Y = {0: a, 1: b, -1: b}, {0: c, 1: d, -1: d}
    D = add(mul(X, Y), {0: -h*h})
    G = mul(Y, add({0: h*h}, D, 1, -1))
    Q = add(mul(X, X), mul(D, D), h*h, 1)
    C = mul(D, add(G, X, 1, -h*h))
    P = add(mul(D, D), mul(G, G), h*h, 1)
    need(add(mul(Q, P), mul(C, C), 1, -1) == {0: h**10}, 'purity')
    need(mul(Q, P) != {0: h**10}, 'dropping mixed entry must lose purity')
    need([max(map(abs, v)) for v in (Q, C, P)] == [4, 5, 6], 'radii')
    # Route 2. Propagate actual coordinate rows in 2n dimensions.
    I = [[int(i == j) for j in range(n)] for i in range(n)]
    L = [[int((i-j) % n in (1, n-1)) for j in range(n)] for i in range(n)]
    O = [[0]*n for _ in I]
    U, V = linear(I, L, a, b), linear(I, L, c, d)
    W = linear(mm(U, V), I, 1, -h*h)
    Z = mm(V, linear(I, W, h*h, -1))
    M = blocks(linear(U, O, h*h, 0), linear(W, O, h, 0), linear(W, O, -h, 0), Z)
    J = blocks(O, I, linear(O, I, 0, -1), O)
    need(mm(mm(M, J), tr(M)) == linear(J, J, h**6, 0), 'canonical relation')
    def ring(f, scale):
        return [[scale*sum(v for k, v in f.items() if (i-j-k) % n == 0)
                 for j in range(n)] for i in range(n)]
    predicted = blocks(ring(Q, h*h), ring(C, h), ring(C, h), ring(P, 1))
    need(mm(M, tr(M)) == predicted, 'coordinate Gram')
    return [[v.get(i, 0) for i in range(n//2+1)] for v in (Q, C, P)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--save', type=Path)
    args = ap.parse_args()
    profiles = [(4,4,1,4,-1), (4,4,1,3,-1), (3,2,-1,4,1), (2,1,1,3,-1)]
    sizes = [13, 17, 26, 29]
    results = {(h,a,b,c,d,n): test(h,a,b,c,d,n) for h,a,b,c,d in profiles for n in sizes}
    cover = results[(*profiles[0],17)]
    need(cover[0][3] == 0 and cover[0][4] == 1, 'isolated zero')
    data = dict(cases=len(results), sizes=sizes, profiles=profiles, ring=17,
                doubled_denominators=[4**4, 4**5, 4**6], signed_numerators=cover,
                checked_gram_entries=sum(4*n*n for n in sizes)*len(profiles))
    if args.save:
        args.save.write_bytes((json.dumps(data, indent=2)+'\n').encode())
    print('PASS Q13B profiles', data['cases'], 'rings,', data['checked_gram_entries'],
          'Gram entries and independent symplectic comparisons')

if __name__ == '__main__':
    main()
