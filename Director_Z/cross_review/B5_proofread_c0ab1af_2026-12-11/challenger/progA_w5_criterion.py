"""progA: thm:w5 proof (line 159) and Criterion proof (line 133).  Usage: progA_w5_criterion.py OUT SEED

PREDICATES (fixed before the first run; PASS/FAIL printed for each; expected outcome in brackets
is my prediction, not part of the predicate):

A1 (control)   #histories of length 5 ending at (1,+1) == 6.
A2 (orig 159, literal)  For every unordered pair of distinct histories (t=5) with the same end vertex:
               a_5 equal AND a_3+a_4 equal.  ["end vertex fixes a_5 and a_3+a_4"; predicted FAIL]
A3 (rev 159)   (i) for every pair with same end vertex: a_5 equal;
               (ii) for every pair with same end vertex AND same (a_1,a_2): a_3+a_4 equal;
               (iii) for all 32 histories a_3+a_4 == x_5-a_1-a_2-a_5.
A4 (159 next sentence, unchanged) over all 496 unordered pairs of distinct histories: same class of the
               thm:w5 register  <=>  [x_2=0, same a_1,a_2,a_5, {(a_3,a_4)} = {(+,-),(-,+)}].
A5             thm:w5 register: 28 classes; 4 merged pairs; end vertices of merged pairs = {(1,+),(-1,-)} two each;
               visited sites x_0..x_4 of each merged history = (0,a_1,0,+-1,0); n_h-n_h' = +-(delta_1-delta_-1);
               sign products -1 (prefix +-) and +1 (prefix -+) at (1,+); +1 and -1 at (-1,-).
A6             C_{(x,a)}(d)=0 for every end vertex and every d (thm:w5 register).
A7             direct simulation of S H M_V with the thm:w5 writes, V symbolic (Laurent polynomials in z_y):
               (i) amplitude at (x,a,c) == sum of sigma(h) z^{n_h} over histories with that end vertex and tag
                   (tag formula, all outcomes); (ii) 32*P(x,a) == number of histories to (x,a), identically in z.
A8 (identity used in Criterion proof) for the thm:w5 register and NR random registers (t=3,4,5; b=1..3; random
               predicates at every s=0..t, so bits are written more than once and W_0, W_t are nonempty):
               2^t(P(x)-B_t(x)) == sum over unordered same-class pairs at site x of sigma sigma' (z^d + z^-d)
               as Laurent polynomials (i.e. == 2 sum_{ {d,-d} incl. 0 } C_x(d) cos(d.V)), P from direct simulation.
A9 (rev 133)   t=5 and t=6: the functions 1 and cos(d.V), one per NONZERO pair {d,-d} among differences
               n_h-n_h' of histories with the same end site, are linearly independent: exact rank of the
               evaluation matrix at K = (#functions + 5) rational points of the torus
               (z_y = ((1-m^2)+2mi)/(1+m^2), m rational, seeded) equals #functions.
               Run with both choices of representative of {d,-d} (convention not fixed by the text).
A10 (orig 133, literal) the list "1" together with cos(d.V) for each pair {d,-d} INCLUDING d=0 (the reading the
               preceding sentence gives) is linearly independent: same rank test.  [predicted FAIL: cos(0)=1 twice]
A11            pairs of distinct histories with same end vertex and same visit vector: none for t<=4, some at t=5
               (so the d=0 class in A10 is actually populated at t=5).
"""
import random
import sys
from fractions import Fraction
from itertools import combinations

from common import (canon, canon_other, end_vertex, histories, open_new, padd, pconj, pmul, sigma, simulate,
                    sites, tag, visit, vneg, vsub, xs)

out = open_new(sys.argv[1])
seed = int(sys.argv[2])
rng = random.Random(seed)
results = []


def say(*a):
    line = " ".join(str(x) for x in a)
    print(line)
    out.write(line + "\n")
    out.flush()


def verdict(name, ok, detail=""):
    results.append((name, ok))
    say("%s: %s %s" % (name, "PASS" if ok else "FAIL", detail))


say("command:", " ".join(sys.argv), "seed", seed)
t = 5
H = histories(t)

# A1
n = sum(1 for h in H if end_vertex(h) == (1, +1))
verdict("A1", n == 6, "count=%d of %d histories" % (n, len(H)))

same_end = [(h, g) for h, g in combinations(H, 2) if end_vertex(h) == end_vertex(g)]
say("pairs of distinct histories with same end vertex: %d of %d" % (len(same_end), len(H) * (len(H) - 1) // 2))

# A2
bad = [(h, g) for h, g in same_end if not (h[4] == g[4] and h[2] + h[3] == g[2] + g[3])]
verdict("A2", not bad, "violating pairs %d of %d; first: %s" % (len(bad), len(same_end), bad[0] if bad else None))

# A3
i_ok = all(h[4] == g[4] for h, g in same_end)
sub = [(h, g) for h, g in same_end if h[:2] == g[:2]]
ii_bad = [(h, g) for h, g in sub if h[2] + h[3] != g[2] + g[3]]
iii_ok = all(h[2] + h[3] == sum(h) - h[0] - h[1] - h[4] for h in H)
verdict("A3", i_ok and not ii_bad and iii_ok,
        "(i) %s over %d pairs; (ii) violations %d of %d qualifying pairs; (iii) %s over 32" % (
            i_ok, len(same_end), len(ii_bad), len(sub), iii_ok))

# thm:w5 register
f_rail = {(x, -1): 1 for x in range(-6, 7)}
f3 = {(x, -1): 1 for x in range(-6, 7) if x != -1}
W5 = [(1, 0, f_rail), (2, 1, f_rail), (3, 2, f3)]


def cls(h, reg, b):
    return (end_vertex(h), tag(h, reg, b))


# A4
mism = 0
for h, g in combinations(H, 2):
    lhs = cls(h, W5, 3) == cls(g, W5, 3)
    rhs = (xs(h)[2] == 0 and xs(g)[2] == 0 and h[0] == g[0] and h[1] == g[1] and h[4] == g[4]
           and {(h[2], h[3]), (g[2], g[3])} == {(1, -1), (-1, 1)})
    if lhs != rhs:
        mism += 1
verdict("A4", mism == 0, "mismatches %d of 496 pairs" % mism)

# A5
classes = {}
for h in H:
    classes.setdefault(cls(h, W5, 3), []).append(h)
merged = [v for v in classes.values() if len(v) > 1]
pairs = [tuple(v) for v in merged if len(v) == 2]
ends = sorted(end_vertex(v[0]) for v in merged)
ok = len(classes) == 28 and len(merged) == 4 and len(pairs) == 4 and ends == [(-1, -1), (-1, -1), (1, 1), (1, 1)]
S = sites(t)
e1 = tuple(1 if y == 1 else (-1 if y == -1 else 0) for y in S)
expect_sign = {((1, 1), (1, -1)): -1, ((1, 1), (-1, 1)): 1, ((-1, -1), (1, -1)): 1, ((-1, -1), (-1, 1)): -1}
for h, g in pairs:
    for k in (h, g):
        x = xs(k)
        ok = ok and x[0] == 0 and x[1] == k[0] and x[2] == 0 and abs(x[3]) == 1 and x[4] == 0
    d = vsub(visit(h, t), visit(g, t))
    ok = ok and d in (e1, vneg(e1))
    sp = sigma(h) * sigma(g)
    ok = ok and expect_sign[(end_vertex(h), h[:2])] == sp
    say("  merged pair", h, g, "end", end_vertex(h), "mask bits", tag(h, W5, 3), "sign product", sp, "d(1),d(-1)=",
        d[S.index(1)], d[S.index(-1)])
verdict("A5", ok, "classes=%d merged classes=%d" % (len(classes), len(merged)))


def Ctable(t, reg, b, by="vertex"):
    """C_key(d) for key = end vertex or end site; d canonical rep of {d,-d}."""
    HH = histories(t)
    cl = {}
    for h in HH:
        cl.setdefault((end_vertex(h), tag(h, reg, b)), []).append(h)
    C = {}
    for (ev, _), v in cl.items():
        key = ev if by == "vertex" else ev[0]
        for h, g in combinations(v, 2):
            d = canon(vsub(visit(h, t), visit(g, t)))
            C[(key, d)] = C.get((key, d), 0) + sigma(h) * sigma(g)
    return C


# A6
C = Ctable(5, W5, 3, "vertex")
nz = {k: v for k, v in C.items() if v != 0}
verdict("A6", not nz, "nonzero C entries %d of %d (vertex,d) entries with at least one merged pair" % (len(nz), len(C)))


def check_tagformula_and_law(t, reg, b):
    st = simulate(t, reg, b)
    HH = histories(t)
    n = 2 * t + 1
    pred = {}
    for h in HH:
        key = (sum(h), h[-1], tag(h, reg, b))
        pred[key] = padd(pred.get(key, {}), {visit(h, t): sigma(h)})
    pred = {k: v for k, v in pred.items() if v}
    st = {k: v for k, v in st.items() if v}
    tag_ok = (pred == st)
    Pv = {}
    for (x, a, c), p in st.items():
        Pv[(x, a)] = padd(Pv.get((x, a), {}), pmul(p, pconj(p)))
    return tag_ok, Pv


# A7
tag_ok, Pv = check_tagformula_and_law(5, W5, 3)
zero = tuple([0] * 11)
cnt = {}
for h in H:
    cnt[end_vertex(h)] = cnt.get(end_vertex(h), 0) + 1
law_ok = all(Pv.get(v, {}) == {zero: c} for v, c in cnt.items()) and set(Pv) == set(cnt)
verdict("A7", tag_ok and law_ok, "(i) tag formula %s over %d outcomes; (ii) vertex law %s over %d end vertices" % (
    tag_ok, sum(1 for _ in Pv), law_ok, len(cnt)))


# A8
def random_reg(t, b):
    reg = []
    for s in range(0, t + 1):
        for j in range(b):
            f = {(x, a): rng.randint(0, 1) for x in range(-t, t + 1) for a in (1, -1)}
            reg.append((s, j, f))
    return reg


def check_identity(t, reg, b):
    tag_ok, Pv = check_tagformula_and_law(t, reg, b)
    n = 2 * t + 1
    zero = tuple([0] * n)
    HH = histories(t)
    cl = {}
    for h in HH:
        cl.setdefault((end_vertex(h), tag(h, reg, b)), []).append(h)
    ok = tag_ok
    merged_pairs = 0
    for x in range(-t, t + 1, 2):
        lhs = {}
        for a in (1, -1):
            lhs = padd(lhs, Pv.get((x, a), {}))
        nh = sum(1 for h in HH if sum(h) == x)
        lhs = padd(lhs, {zero: nh}, -1)
        rhs = {}
        for (ev, _), v in cl.items():
            if ev[0] != x:
                continue
            for h, g in combinations(v, 2):
                merged_pairs += 1
                d = vsub(visit(h, t), visit(g, t))
                s = sigma(h) * sigma(g)
                rhs = padd(rhs, {d: s})
                rhs = padd(rhs, {vneg(d): s})
        ok = ok and lhs == rhs
    return ok, merged_pairs


NR = 60
ok5, mp = check_identity(5, W5, 3)
allok = ok5
tot_mp = mp
nreg = 1
with_merge = 1 if mp else 0
for tt in (3, 4, 5):
    for b in (1, 2, 3):
        for _ in range(NR // 9 + 1):
            okk, mp = check_identity(tt, random_reg(tt, b), b)
            allok = allok and okk
            nreg += 1
            tot_mp += mp
            with_merge += 1 if mp else 0
verdict("A8", allok, "registers %d (of which %d merge at least one pair; %d merged pairs in all)" % (nreg, with_merge, tot_mp))


# A9 / A10
def gmul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def gpow(u, k):
    if k < 0:
        u = (u[0], -u[1])  # |u|=1 so inverse = conjugate
        k = -k
    r = (Fraction(1), Fraction(0))
    for _ in range(k):
        r = gmul(r, u)
    return r


def rank(rows):
    rows = [list(r) for r in rows]
    rk = 0
    ncol = len(rows[0])
    for c in range(ncol):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pv = rows[rk][c]
        for i in range(rk + 1, len(rows)):
            if rows[i][c] != 0:
                f = rows[i][c] / pv
                rows[i] = [p - f * q for p, q in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def dset(t, rep):
    HH = histories(t)
    ds = set()
    has0 = 0
    for h, g in combinations(HH, 2):
        if sum(h) == sum(g):
            d = vsub(visit(h, t), visit(g, t))
            if any(d):
                ds.add(rep(d))
            else:
                has0 += 1
    return sorted(ds), has0


def eval_matrix(t, dlist, K, include_zero_cos):
    n = 2 * t + 1
    rows = []
    for _ in range(K):
        z = []
        for _y in range(n):
            m = Fraction(rng.randint(1, 9), rng.randint(1, 9))
            z.append(((1 - m * m) / (1 + m * m), 2 * m / (1 + m * m)))
        row = [Fraction(1)]
        if include_zero_cos:
            row.append(Fraction(1))  # cos(0.V)
        for d in dlist:
            v = (Fraction(1), Fraction(0))
            for y in range(n):
                if d[y]:
                    v = gmul(v, gpow(z[y], d[y]))
            row.append(v[0])  # real part = cos(d.V)
        rows.append(row)
    return rows


for tt in (5, 6):
    for nm, rep in (("larger-rep", canon), ("smaller-rep", canon_other)):
        dl, has0 = dset(tt, rep)
        nf = 1 + len(dl)
        M = eval_matrix(tt, dl, nf + 5, False)
        rk = rank(M)
        verdict("A9[t=%d,%s]" % (tt, nm), rk == nf, "rank %d, functions %d (1 constant + %d nonzero pairs {d,-d}), points %d" % (
            rk, nf, len(dl), nf + 5))
    dl, has0 = dset(tt, canon)
    nf = 2 + len(dl)
    M = eval_matrix(tt, dl, nf + 5, True)
    rk = rank(M)
    verdict("A10[t=%d]" % tt, rk == nf, "rank %d, functions listed %d (1, cos(0.V), %d nonzero pairs); same-end-site pairs with d=0: %d" % (
        rk, nf, len(dl), has0))

# A11
res = {}
for tt in range(1, 8):
    HH = histories(tt)
    res[tt] = sum(1 for h, g in combinations(HH, 2) if end_vertex(h) == end_vertex(g) and visit(h, tt) == visit(g, tt))
verdict("A11", all(res[k] == 0 for k in (1, 2, 3, 4)) and res[5] > 0, "same-end-vertex pairs with equal visit vector by t: %s" % res)

say("SUMMARY:", ", ".join("%s=%s" % (n, "PASS" if o else "FAIL") for n, o in results))
out.close()
