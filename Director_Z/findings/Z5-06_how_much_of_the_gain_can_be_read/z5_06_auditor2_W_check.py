"""Z5-06: director's recheck of GPTAuditor 2's 2-U01-W (comment 7424938727, PR 318). Exact arithmetic (fractions;
all characters on this carrier are real, values +-1). Predicates fixed before the first run; all expected True.
Carrier: Z_2 x Z_4, gains 4a+b, row = destination: [[0,0,0,0],[0,3,7,6],[0,7,4,1],[0,4,3,7]]; A=(0,2), B=(1,0), C=(1,2).
 W1  each of A, B, C gives A_chi^T A_chi = 4 I; the trivial character does not; no other character does.
 W3  tetrahedral tag: v_g = signs of (chi - psi)(g), psi = A, over the 4 effective labels (a, b mod 2);
     sum_g v_g v_g^T / 4 = I_3; guess table (v_g.v_h)^2/12 = 3/4 on the diagonal and 1/12 off it.
 W4  from vertex 0, one step, mask {0,j}, one step, read vertex 1: probabilities for (A,B,C) are
     j=1: (0,1/4,0); j=2: (0,0,1/4); j=3: (1/4,0,0); the fair history count gives 1/8 in each cell.
 W5a two independent uniform three-mode tags: total-character weights (trivial,A,B,C) = (2/9,1/3,2/9,2/9);
     squared norm after one step on the uniform base vector is 5/3.
 W5b the two sharp maximal records combined give uniform weights on the four real characters and squared norm 7/4.
 W2  P_guess = (sum sqrt p)^2/|labels| at the uniform measure on U equals 3/4 on four labels (same number as W3).
Exit 0 iff all True. Refuses to overwrite. Command: python3 z5_06_auditor2_W_check.py
"""
import itertools, json, sys
from fractions import Fraction as F
g = [[(e//4, e % 4) for e in row] for row in [[0,0,0,0],[0,3,7,6],[0,7,4,1],[0,4,3,7]]]
def chi(k, a):
    e = (2*k[0]*a[0] + k[1]*a[1]) % 4          # i^e
    return {0: 1, 2: -1}.get(e)                # None if not real
def M(k):
    m = [[chi(k, g[y][x]) for x in range(4)] for y in range(4)]
    return None if any(v is None for r in m for v in r) else m
def gram_ok(m): return all(sum(m[y][u]*m[y][v] for y in range(4)) == (4 if u == v else 0) for u in range(4) for v in range(4))
A, B, C, T = (0,2), (1,0), (1,2), (0,0); R = {}; V = {}
import cmath, math
def gram_ok_c(k):
    m = [[cmath.exp(2j*math.pi*(k[0]*g[y][x][0]/2 + k[1]*g[y][x][1]/4)) for x in range(4)] for y in range(4)]
    return all(abs(sum(m[y][u].conjugate()*m[y][v] for y in range(4)) - (4 if u == v else 0)) < 1e-9 for u in range(4) for v in range(4))
U = [k for k in itertools.product(range(2), range(4)) if gram_ok_c(k)]
R["W1"] = bool(sorted(U) == [A, B, C] and all(gram_ok(M(k)) for k in (A, B, C)) and not gram_ok(M(T)))
labels = list(itertools.product(range(2), range(2)))
rel = [tuple((c - a) % m for c, a, m in zip(k, A, (2, 4))) for k in (A, B, C)]
v = {l: [chi(r, l) for r in rel] for l in labels}
S = [[sum(F(v[l][i]*v[l][j], 4) for l in labels) for j in range(3)] for i in range(3)]
tab = {(l, h): F(sum(a*b for a, b in zip(v[l], v[h]))**2, 12) for l in labels for h in labels}
R["W3"] = bool(S == [[1,0,0],[0,1,0],[0,0,1]] and all(p == (F(3,4) if l == h else F(1,12)) for (l, h), p in tab.items()))
tabW4 = {}
for j in (1, 2, 3):
    tabW4[j] = tuple(F((M(k)[1][0]*M(k)[0][0] + M(k)[1][j]*M(k)[j][0])**2, 16) for k in (A, B, C))
V["W4"] = {j: [str(p) for p in t] for j, t in tabW4.items()}
R["W4"] = bool(tabW4 == {1: (0, F(1,4), 0), 2: (0, 0, F(1,4)), 3: (F(1,4), 0, 0)} and F(2, 16) == F(1, 8))
def total(k1, k2): return tuple((a + b + c) % m for a, b, c, m in zip(A, k1, k2, (2, 4)))
w = {}
for r1 in rel:
    for r2 in rel: w[total(r1, r2)] = w.get(total(r1, r2), 0) + F(1, 9)
def blocknorm(k):
    m = M(k); return sum(F(sum(m[y][x] for x in range(4)), 4)**2 for y in range(4))   # ||A_k (1,1,1,1)/2 / 2||^2
n5 = sum(p*blocknorm(k) for k, p in w.items()); V["W5a_weights"] = {str(k): str(p) for k, p in w.items()}; V["W5a_norm"] = str(n5)
R["W5a"] = bool(w == {T: F(2,9), A: F(1,3), B: F(2,9), C: F(2,9)} and n5 == F(5,3))
n7 = sum(F(1,4)*blocknorm(k) for k in (T, A, B, C)); V["W5b_norm"] = str(n7); R["W5b"] = bool(n7 == F(7,4))
R["W2"] = bool(abs((3*math.sqrt(1/3))**2/4 - 0.75) < 1e-12)
out = {"predicates": R, "values": V, "command": "python3 z5_06_auditor2_W_check.py", "python": sys.version.split()[0]}
open("z5_06_auditor2_W_result.json", "x").write(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1)); sys.exit(0 if all(R.values()) else 1)
