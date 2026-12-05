#!/usr/bin/env python3
"""sqproof.py RESULT.json -- checks of every step of the proof of the converse of Z5-10 4b. Seed 20261113. Exact.

Setting (Z5-10 Parts 2-4): start (0,+1), a_0 = +1; history h = (a_1..a_t), x_s = x_{s-1} + a_s;
sigma(h) = (-1)^{#s: a_{s-1}=a_s=-1}; amplitude 2^{-t/2} sigma(h) prod_{s=0}^{t-1} z_{x_s}, z_y = e^{-iV(y)};
n_h(y) = #{s in 0..t-1 : x_s = y}.  Tag F(h) = sum_s g_s(x_s,a_s) in F_2^b.  Plaquette (s,y), 1<=s<=t-2,
y = s-1 mod 2, |y| <= s-1; kappa(s,y) = g_s(y+1,+) + g_{s+1}(y,-) + g_s(y-1,-) + g_{s+1}(y,+).
Diagonal coordinates: node (s,x) <-> (i,j) = ((s+x)/2,(s-x)/2); plaquette (s,y) <-> square (i,j) = ((s-1+y)/2,(s-1-y)/2)
("row j").  For J = 1..t-2, I = t-J, end site x = I-J = t-2J.  For a history to (x,+): T_h = time of its last
left step (in J..t-1).  B_T = set of histories to (x,+) with T_h = T.  D_x = sum over ordered pairs (h,h') with the
same end vertex at site x and different tags of sigma sigma' z^{n_h - n_h'} (= 2^t (register weight - square)).
Lex order on visit vectors: sites in increasing order, larger exponent first (Python tuple max, sites ascending).

PREDICATES (fixed before the first run):
C0 control: t = 3, V = 0: walker weights (kappa = 0) are {3:1/8, 1:5/8, -1:1/8, -3:1/8}; with a pi-flux on the
   one plaquette {3:1/8, 1:1/8, -1:5/8, -3:1/8}; the kappa = 1 register = average = {1/8, 3/8, 3/8, 1/8};
   the register weights computed from the tag (Theorem 4) agree with the average (Theorem 10(c)).
P1 (isolation) t = 3..11, J = 1..t-2: among all histories ending at site x (either rail), exactly one visits site
   I-1 at a time in 0..t-1; it visits it once; it is R^{I-1} L^J R (ends at (x,+), T = t-1).
P2 (Lemma A) t = 3..11, J = 1..t-2, T = J..t-1: in B_T the lex-max visit vector is attained by exactly one history,
   which is L^J R^{t-J} if T = J and L^{J-1} R^{T-J} L R^{t-T} if T > J; the lex-max vectors of the B_T are
   pairwise distinct.  (Each B_T nonempty.)
P3 (geometry) t = 3..10, J = 1..t-2: (a) a pair ending at (x,-) encloses no square of row >= J-1; (b) a pair ending
   at (x,+) encloses no square of row >= J, and its enclosed squares of row J-1 are exactly (i,J-1) with
   min(i_h,i_h') <= i < max(i_h,i_h'), i_h = T_h - J.  Enclosure as in Theorem 10(a) (centres strictly between,
   same parity as x_{s-1}).
P4 (Theorem 10(a) recheck) t = 2..8, 100 random 2-bit g each: F(h)+F(h') = sum of kappa over enclosed plaquettes.
P5 (conclusion, exact) t = 3..8, random sparse multi-bit g (b = 1..3), 400 per t: hypothesis tested first: tag
   non-constant on the histories to some end vertex (report number qualifying).  For each qualifying g: J0 = least
   row with a nonzero kappa exists; at x = t-2J0, D_x has a nonzero coefficient on some monomial with exponent +1 at
   site I-1; and D_x != 0.  For each non-qualifying g: kappa = 0 everywhere and all D_x = 0.
K1 (kept boundary: "every V" cannot be replaced by V = 0): t = 3, [x = 0] written into a fresh bit after each tick:
   tag non-constant on some end vertex; at V = 0 the position weights equal the square; D_x != 0 for some x.
"""
import sys, json, itertools, random
from fractions import Fraction as Fr
random.seed(20261113)
out = open(sys.argv[1], 'x'); R = {"argv": sys.argv, "seed": 20261113}

def hist(t): return list(itertools.product((1, -1), repeat=t))
def walk(h):
    xs = [0]
    for a in h: xs.append(xs[-1] + a)
    return xs
def sig(h):
    p = 1; sg = 1
    for a in h:
        if a == -1 and p == -1: sg = -sg
        p = a
    return sg
def visits(h, t):
    xs = walk(h); v = [0] * (2 * t + 1)
    for s in range(t): v[xs[s] + t] += 1
    return tuple(v)
def lastleft(h):
    return max(s for s, a in enumerate(h, 1) if a == -1)
def word(*parts):
    w = []
    for c, k in parts: w += [1 if c == 'R' else -1] * k
    return tuple(w)
def enclosed(h, k, t):
    xs, ys = walk(h), walk(k); S = set()
    for s in range(1, t - 1):
        lo, hi = sorted((xs[s], ys[s]))
        for y in range(lo + 1, hi):
            if (y - s + 1) % 2 == 0: S.add((s, y))
    return S
def sq(p): s, y = p; return ((s - 1 + y) // 2, (s - 1 - y) // 2)
def plaqs(t): return [(s, y) for s in range(1, t - 1) for y in range(-(s - 1), s, 2)]
def verts(t): return [(s, x, a) for s in range(1, t + 1) for x in range(-s, s + 1) for a in (1, -1)]
def kappa(g, s, y, b):
    z = 0
    for v in ((s, y + 1, 1), (s + 1, y, -1), (s, y - 1, -1), (s + 1, y, 1)): z ^= g.get(v, 0)
    return z
def tag(g, h):
    xs = walk(h); z = 0
    for s in range(1, len(h) + 1): z ^= g.get((s, xs[s], h[s - 1]), 0)
    return z
def Dx(t, x, tg):
    H = [h for h in hist(t) if walk(h)[-1] == x]; P = {}
    for h in H:
        for k in H:
            if h[-1] != k[-1] or tg[h] == tg[k]: continue
            d = tuple(a - b for a, b in zip(visits(h, t), visits(k, t)))
            P[d] = P.get(d, 0) + sig(h) * sig(k)
    return {d: c for d, c in P.items() if c}

# C0
def weights_V0(t, flux, classes=None):
    W = {}
    ends = {}
    for h in hist(t): ends.setdefault((walk(h)[-1], h[-1]), []).append(h)
    for (x, a), L in ends.items():
        if classes is None:
            ref = L[0]
            amp = sum(sig(h) * (-1) ** sum(flux.get(p, 0) for p in enclosed(h, ref, t)) for h in L)
            W[x] = W.get(x, 0) + Fr(amp * amp, 2 ** t)
        else:
            cl = {}
            for h in L: cl[classes(h)] = cl.get(classes(h), 0) + sig(h)
            W[x] = W.get(x, 0) + sum(Fr(c * c, 2 ** t) for c in cl.values())
    return {k: W[k] for k in sorted(W, reverse=True)}
w0 = weights_V0(3, {}); w1 = weights_V0(3, {(1, 0): 1}); avg = {x: (w0[x] + w1[x]) / 2 for x in w0}
g1 = {(1, 1, 1): 1}  # kappa(1,0) = g_1(1,+) + ... = 1
assert kappa(g1, 1, 0, 1) == 1
reg = weights_V0(3, {}, classes=lambda h: tag(g1, h))
C0 = (w0 == {3: Fr(1, 8), 1: Fr(5, 8), -1: Fr(1, 8), -3: Fr(1, 8)} and w1 == {3: Fr(1, 8), 1: Fr(1, 8), -1: Fr(5, 8), -3: Fr(1, 8)}
      and avg == {3: Fr(1, 8), 1: Fr(3, 8), -1: Fr(3, 8), -3: Fr(1, 8)} and reg == avg)
R["C0"] = {"holds": C0, "kappa0": {k: str(v) for k, v in w0.items()}, "flux_pi": {k: str(v) for k, v in w1.items()},
           "register_kappa1": {k: str(v) for k, v in reg.items()}}
print("C0", R["C0"], flush=True)

# P1, P2
p1 = {}; p2 = {}
for t in range(3, 12):
    H = hist(t); Wk = {h: walk(h) for h in H}; Vs = {h: visits(h, t) for h in H}
    for J in range(1, t - 1):
        I = t - J; x = I - J
        Hx = [h for h in H if Wk[h][-1] == x]
        vis = [h for h in Hx if Vs[h][I - 1 + t] > 0]
        ok1 = len(vis) == 1 and Vs[vis[0]][I - 1 + t] == 1 and vis[0] == word(('R', I - 1), ('L', J), ('R', 1))
        p1[f"{t},{J}"] = ok1
        Hp = [h for h in Hx if h[-1] == 1]; lead = {}; ok2 = True
        for T in range(J, t):
            B = [h for h in Hp if lastleft(h) == T]
            if not B: ok2 = False; continue
            m = max(Vs[h] for h in B); arg = [h for h in B if Vs[h] == m]
            exp = word(('L', J), ('R', t - J)) if T == J else word(('L', J - 1), ('R', T - J), ('L', 1), ('R', t - T))
            ok2 &= len(arg) == 1 and arg[0] == exp; lead[T] = m
        ok2 &= len(set(lead.values())) == len(lead)
        p2[f"{t},{J}"] = ok2
R["P1"] = {"all": all(p1.values()), "cases": len(p1), "failed": [k for k, v in p1.items() if not v]}
R["P2"] = {"all": all(p2.values()), "cases": len(p2), "failed": [k for k, v in p2.items() if not v]}
print("P1", R["P1"], "\nP2", R["P2"], flush=True)

# P3
p3 = {}; npairs = 0
for t in range(3, 11):
    H = hist(t)
    for J in range(1, t - 1):
        I = t - J; x = I - J; ok = True
        Hx = [h for h in H if walk(h)[-1] == x]
        for h, k in itertools.combinations(Hx, 2):
            if h[-1] != k[-1]: continue
            npairs += 1; S = {sq(p) for p in enclosed(h, k, t)}
            if h[-1] == -1:
                ok &= all(j < J - 1 for i, j in S)
            else:
                ih, ik = lastleft(h) - J, lastleft(k) - J
                ok &= all(j <= J - 1 for i, j in S)
                ok &= {i for i, j in S if j == J - 1} == set(range(min(ih, ik), max(ih, ik)))
        p3[f"{t},{J}"] = ok
R["P3"] = {"all": all(p3.values()), "cases": len(p3), "pairs": npairs, "failed": [k for k, v in p3.items() if not v]}
print("P3", R["P3"], flush=True)

# P4
p4 = {}
for t in range(2, 9):
    H = hist(t); viol = 0; pairs = 0
    ends = {}
    for h in H: ends.setdefault((walk(h)[-1], h[-1]), []).append(h)
    for _ in range(100):
        g = {v: random.randint(0, 3) for v in verts(t)}
        K = {p: kappa(g, *p, 2) for p in plaqs(t)}
        for L in ends.values():
            for h, k in itertools.combinations(L, 2):
                pairs += 1; f = 0
                for p in enclosed(h, k, t): f ^= K[p]
                if f != tag(g, h) ^ tag(g, k): viol += 1
    p4[t] = {"pairs": pairs, "violations": viol}
R["P4"] = p4; print("P4", p4, flush=True)

# P5
p5 = {}
for t in range(3, 9):
    H = hist(t); ends = {}
    for h in H: ends.setdefault((walk(h)[-1], h[-1]), []).append(h)
    q = 0; nq = 0; fail = []; rows = {}
    for n in range(400):
        b = random.randint(1, 3); pr = random.choice((0.02, 0.05, 0.1, 0.3))
        g = {v: random.randint(1, 2 ** b - 1) for v in verts(t) if random.random() < pr}
        tg = {h: tag(g, h) for h in H}
        K = {p: kappa(g, *p, b) for p in plaqs(t)}
        qual = any(len({tg[h] for h in L}) > 1 for L in ends.values())
        if qual:
            q += 1
            nz = [sq(p)[1] for p in K if K[p]]
            if not nz: fail.append(("no nonzero kappa", n)); continue
            J0 = min(nz) + 1; I = t - J0; x = I - J0; rows[J0] = rows.get(J0, 0) + 1
            P = Dx(t, x, tg)
            if not any(d[I - 1 + t] == 1 for d in P): fail.append(("coef z_{I-1}^1 zero", n, J0))
            if not P: fail.append(("Dx zero", n))
        else:
            nq += 1
            if any(K.values()): fail.append(("kappa nonzero but constant tag", n))
            for xx in range(-t, t + 1, 2):
                if Dx(t, xx, tg): fail.append(("Dx nonzero for constant tag", n)); break
    p5[t] = {"qualifying": q, "non_qualifying": nq, "first_nonzero_row_J0_counts": rows, "failures": fail[:5], "nfail": len(fail)}
    print("P5", t, p5[t], flush=True)
R["P5"] = p5

# K1
t = 3; H = hist(t)
gk = {(s, 0, a): 1 << (s - 1) for s in range(1, t + 1) for a in (1, -1)}
tg = {h: tag(gk, h) for h in H}
ends = {}
for h in H: ends.setdefault((walk(h)[-1], h[-1]), []).append(h)
nonconst = any(len({tg[h] for h in L}) > 1 for L in ends.values())
regw = weights_V0(t, {}, classes=lambda h: tg[h]); sqw = weights_V0(t, {})
Dnz = [xx for xx in range(-t, t + 1, 2) if Dx(t, xx, tg)]
R["K1"] = {"tag_nonconstant": nonconst, "equal_square_at_V0": regw == sqw, "sites_with_Dx_nonzero": Dnz,
           "holds": nonconst and regw == sqw and bool(Dnz)}
print("K1", R["K1"], flush=True)
json.dump(R, out, indent=1, default=str); out.close()
