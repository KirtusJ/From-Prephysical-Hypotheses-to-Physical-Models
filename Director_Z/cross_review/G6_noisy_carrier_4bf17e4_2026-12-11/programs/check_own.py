"""Own check of G6's affine writer (noisy_carrier/README.md at 4bf17e4), written from the README's text only.
Model (README, 'One fixed transition'): d >= 1, n = 4^d marks indexed by i in F4^d; seed U in F4, V in F4^d, uniform
(4n seeds); arm b in {0,1}; mark W_i = b XOR [U + i.V = 0] on clean blanks. F4 = F2[t]/(t^2 + t + 1); element
a0 + a1 t stored as the integer a0 + 2 a1. Seed operation on arm 1 only. Overlap v = <E0|E1>, E_b the normalized
environment state (seed and words) of arm b. Exact rationals; no float decides a predicate.

Predicates, fixed before the first run, d = 1 and d = 2:
 A1 every mark has error probability 1/4 on each arm, every pair of distinct marks joint error 1/16.
 A2 number of errors (marks that differ from b): 0 on 3 seeds, n on 1 seed, n/4 on the other 4n - 4.
 A3 v = 0 (seed left alone), 1/(2n) (U translated by the field element 1), 3/(4n) (H x H on the two bits of U).
 A4 with the original U copied into fresh inaccessible bits before the seed operation, v = 0 for all three settings.
 A5 word-only coefficient sum_w sqrt(p0(w) p1(w)) = sqrt(3)/(2n) (computed in sympy, exact).
 A6 control with a forced answer: <E1|E1> = 1 for every setting (normalization; fails if amplitudes are wrong).
"""
import sys, json, itertools
from fractions import Fraction as Fr
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
def mul(a, b):
    r = 0
    for i in range(2):
        if (b >> i) & 1: r ^= a << i
    if r & 4: r ^= 0b111                      # t^2 = t + 1  ->  reduce x^2 + x + 1
    return r & 3
assert mul(2, 2) == 3 and mul(2, 3) == 1 and mul(3, 3) == 2
def dot(i, V):
    s = 0
    for a, b in zip(i, V): s ^= mul(a, b)
    return s
def arm_state(d, b, setting, copy):
    n = 4 ** d; idx = list(itertools.product(range(4), repeat=d)); st = {}
    amp0 = Fr(1)                               # implicit common factor 1/sqrt(4n) per arm
    for U in range(4):
        for V in itertools.product(range(4), repeat=d):
            W = tuple(b ^ int((U ^ dot(i, V)) == 0) for i in idx)
            tag = U if copy else None
            outs = [(U, amp0)]
            if b == 1 and setting == 'translate': outs = [(U ^ 1, amp0)]
            if b == 1 and setting == 'walsh':
                outs = [(u2, amp0 * Fr((-1) ** (bin(U & u2).count('1')), 2)) for u2 in range(4)]
            for u2, a in outs:
                key = (u2, V, W, tag); st[key] = st.get(key, 0) + a
    return st, n
def ip(s0, s1, n): return sum(a * s1.get(k, 0) for k, a in s0.items()) / (4 * n)
A1 = A2 = A3 = A4 = A6 = True; A5 = True; rec = {}
for d in (1, 2):
    n = 4 ** d; idx = list(itertools.product(range(4), repeat=d))
    errs = []
    for U in range(4):
        for V in itertools.product(range(4), repeat=d):
            errs.append([int((U ^ dot(i, V)) == 0) for i in idx])   # error on arm 0: W_i = 1
    S = len(errs)
    A1 &= all(Fr(sum(e[a] for e in errs), S) == Fr(1, 4) for a in range(n))
    A1 &= all(Fr(sum(e[a] * e[c] for e in errs), S) == Fr(1, 16) for a in range(n) for c in range(a + 1, n))
    cnt = sorted(sum(e) for e in errs)
    A2 &= cnt.count(0) == 3 and cnt.count(n) == 1 and cnt.count(n // 4) == 4 * n - 4 and S == 4 * n
    vals = {}
    for setting, target in (('leave', Fr(0)), ('translate', Fr(1, 2 * n)), ('walsh', Fr(3, 4 * n))):
        s0, _ = arm_state(d, 0, setting, False); s1, _ = arm_state(d, 1, setting, False)
        v = ip(s0, s1, n); vals[setting] = str(v); A3 &= (v == target)
        A6 &= ip(s1, s1, n) == 1 and ip(s0, s0, n) == 1
        c0, _ = arm_state(d, 0, setting, True); c1, _ = arm_state(d, 1, setting, True)
        vc = ip(c0, c1, n); vals[setting + '_copy'] = str(vc); A4 &= (vc == 0)
    p = [{}, {}]
    for b in (0, 1):
        for e in errs:
            w = tuple(b ^ x for x in e); p[b][w] = p[b].get(w, 0) + sp.Rational(1, S)
    F = sp.nsimplify(sum(sp.sqrt(p[0][w] * p[1][w]) for w in p[0] if w in p[1]))
    A5 &= sp.simplify(F - sp.sqrt(3) / (2 * n)) == 0; vals['word_coefficient'] = str(F)
    rec[d] = vals
R.update(A1=A1, A2=A2, A3=A3, A4=A4, A5=bool(A5), A6=A6, values=rec)
json.dump(R, fh, indent=1, default=str); fh.close(); print(json.dumps(R, default=str))
