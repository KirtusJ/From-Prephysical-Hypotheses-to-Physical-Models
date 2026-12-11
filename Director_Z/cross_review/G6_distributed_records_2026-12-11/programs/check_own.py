"""Own check of the two constructions in Director G6's "When many surviving records suppress a phase"
(commit ba2a059, Director_G/candidates/signed_record_classes/distributed_records/README.md). Written from the
note's text; G6's checker not read. Exact (fractions; square roots compared by squaring).

Predicates, fixed before the first run. "Branch" s = +1 or -1; a reader is correct when its sign equals s.
 D1  product model, n = 1..6: B^2 = (3/4)^n by enumeration of all 2^n words.
 D2  first construction, n = 4, 8, 12 (all 2^n words enumerated): on each branch every reader is correct with
     probability 3/4; every pair of readers has product expectation 1/4 (so signs are pairwise independent);
     B^2 = (12n+33)/(2n+7)^2; and B^2 <= 3/(n+3) (the moment ceiling).
 D3  second construction over the field of four elements, n = 4 and 16 (all U, V enumerated): every reader's
     error probability is 1/4; every pair of distinct readers' errors are independent; B^2 = 3/(4 n^2).
 D4  the ceiling formula: with Delta = 1 and sigma_+ = sigma_- = sqrt(3/(4n)), the bound
     (s+ + s-)^2 / (Delta^2 + (s+ + s-)^2) equals 3/(n+3) (symbolic in n).
 D5  control that D2's pairwise test can fail: the "common noisy bit" model (all readers repeat one bit, correct
     with probability 3/4) has pair product expectation 1, not 1/4, and B^2 = 3/4 for n = 4.
"""
import sys, json, itertools
from fractions import Fraction as Fr
from math import comb
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
def B2(Pp, Pm):
    # (sum sqrt(p q))^2 computed exactly when all p*q are rational squares times a common factor: use sympy
    return sp.nsimplify(sum(sp.sqrt(sp.Rational(Pp[w].numerator, Pp[w].denominator)*sp.Rational(Pm[w].numerator, Pm[w].denominator)) for w in Pp if w in Pm)**2)
def stats(P, s, n):
    corr = [sum(p for w, p in P.items() if w[i] == s) for i in range(n)]
    pair = {(i, j): sum(p*w[i]*w[j] for w, p in P.items()) for i in range(n) for j in range(i + 1, n)}
    return corr, pair
ok = True
for n in range(1, 7):
    Pp = {w: Fr(1) for w in itertools.product((1, -1), repeat=n)}
    for w in Pp: Pp[w] = Fr(3, 4)**sum(1 for x in w if x == 1)*Fr(1, 4)**sum(1 for x in w if x == -1)
    Pm = {w: Pp[tuple(-x for x in w)] for w in Pp}
    ok &= sp.simplify(B2(Pp, Pm) - sp.Rational(3, 4)**n) == 0
R['D1'] = bool(ok)
d2 = {}
for n in (4, 8, 12):
    beta = Fr(3*n, 8*(n + 2)); eta = Fr(2*n + 4, 2*n + 7)
    def law(s):
        P = {}
        for S, pS in ((1, (1 + s*eta)/2), (-1, (1 - s*eta)/2)):
            for Rv, pR in ((Fr(1, 2) + Fr(2, n), beta), (Fr(1, 2), 1 - beta)):
                tot = S*Rv*n; assert tot.denominator == 1
                plus = (n + int(tot))//2; assert 2*plus - n == int(tot) and 0 <= plus <= n
                cnt = comb(n, plus)
                for pos in itertools.combinations(range(n), plus):
                    w = tuple(1 if i in pos else -1 for i in range(n)); P[w] = P.get(w, 0) + pS*pR/cnt
        return P
    Pp, Pm = law(1), law(-1)
    c, pr = stats(Pp, 1, n); c2, pr2 = stats(Pm, -1, n)
    b2 = B2(Pp, Pm)
    d2[n] = dict(total=str(sum(Pp.values())), correct=all(x == Fr(3, 4) for x in c + c2), pair=all(v == Fr(1, 4) for v in list(pr.values()) + list(pr2.values())),
                 B2=str(b2), B2_ok=bool(sp.simplify(b2 - sp.Rational(12*n + 33, (2*n + 7)**2)) == 0), ceiling=bool(sp.Rational(12*n + 33, (2*n + 7)**2) <= sp.Rational(3, n + 3)))
R['D2'] = bool(all(v['correct'] and v['pair'] and v['B2_ok'] and v['ceiling'] and v['total'] == '1' for v in d2.values())); R['D2_detail'] = {str(k): v for k, v in d2.items()}
# GF(4) = {0,1,2,3}: addition XOR; multiplication table with 2 = x, 3 = x+1, x^2 = x+1
MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
d3 = {}
for d in (1, 2):
    n = 4**d; labels = list(itertools.product(range(4), repeat=d)); E = {}
    for U in range(4):
        for V in itertools.product(range(4), repeat=d):
            e = []
            for lab in labels:
                acc = U
                for li, vi in zip(lab, V): acc ^= MUL[li][vi]
                e.append(1 if acc == 0 else 0)
            e = tuple(e); E[e] = E.get(e, 0) + Fr(1, 4**(d + 1))
    perr = [sum(p for e, p in E.items() if e[i]) for i in range(n)]
    indep = all(sum(p for e, p in E.items() if e[i] and e[j]) == Fr(1, 16) for i in range(n) for j in range(i + 1, n))
    Pp = {tuple(-1 if x else 1 for x in e): p for e, p in E.items()}      # branch +: sign = + flipped on error
    Pm = {tuple(1 if x else -1 for x in e): p for e, p in E.items()}      # branch -: sign = - flipped on error
    b2 = B2(Pp, Pm)
    d3[n] = dict(err=all(x == Fr(1, 4) for x in perr), indep=bool(indep), B2=str(b2), B2_ok=bool(sp.simplify(b2 - sp.Rational(3, 4*n*n)) == 0))
R['D3'] = bool(all(v['err'] and v['indep'] and v['B2_ok'] for v in d3.values())); R['D3_detail'] = {str(k): v for k, v in d3.items()}
nn = sp.Symbol('n', positive=True); sg = sp.sqrt(sp.Rational(3, 4)/nn)
R['D4'] = bool(sp.simplify((2*sg)**2/(1 + (2*sg)**2) - 3/(nn + 3)) == 0)
n = 4; Pp = {tuple([1]*n): Fr(3, 4), tuple([-1]*n): Fr(1, 4)}; Pm = {tuple([-1]*n): Fr(3, 4), tuple([1]*n): Fr(1, 4)}
c, pr = stats(Pp, 1, n)
R['D5'] = bool(all(v == 1 for v in pr.values()) and sp.simplify(B2(Pp, Pm) - sp.Rational(3, 4)) == 0)
json.dump(R, fh, indent=1); fh.close(); print({k: v for k, v in R.items() if len(k) == 2}); print(R['D2_detail'], R['D3_detail'])
