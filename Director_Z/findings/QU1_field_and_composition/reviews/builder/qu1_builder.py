#!/usr/bin/env python3
"""QU1 builder check. Exact arithmetic in Q(zeta12) = Q(sqrt3) + i Q(sqrt3). d = 1 rules only.

Usage: python3 qu1_builder.py OUTFILE      (OUTFILE is opened with mode 'x'; never overwritten)
Seed 20261113. All predicates are fixed here before the first run; failures are reported, not removed.

Setting (G8): graph, gains in Z_n (n | 12), chi(g) = zeta_n^g, base vertex 0, walks of length k,
an event is a set of walks; only the counts per (end vertex, gain) matter, 0 <= count <= multiplicity.
Event vector a_y = sum of chi over walks of the event ending at y. D(S,S') = sum_y a_y conj(a'_y).
Product carriers: walks are tuples of walks of common length k; chi multiplies.

HYPOTHESIS TEST (per carrier, before every predicate): H_e = gains of closed walks of even length at 0
(lengths 2..LH); (H) holds iff chi is non-trivial on H_e (d=1: irreducible automatically). nu = 1 if chi real
on H_e, else 0. The number of carriers qualifying is reported. Carriers used as C in P3 need not satisfy (H);
that is recorded per case.

P0 (control): rank_R span{v v^T : v random in Z^3} = 6.
P1 (hypothesis): report (H), |H_e|, nu for each carrier. No pass/fail beyond the expected type table:
     R2K4 nu=1, R4odd nu=1, C3K4 nu=0, C4K4 nu=0, TRIV fails (H). Mismatch = FAIL.
P2 (d=1 span criterion): for each carrier satisfying (H) and k = 2..KMAX, the sampled rank r_s of
     span_R{a a^dag} (exact, over Q(sqrt3); a lower bound) equals the predicted rank
     r_p = m + sum_{y<y'} (1 if col(y) and col(y') else 2), col(y) = all chi values of walks to y on one real line
     (an upper bound, proved in NOTES). r_s < r_p is reported as FAIL (could be sampling; kept).
     Also report Full_k = (r_p == m^2) and the least k0 with Full_k for all k0 <= k <= KMAX.
P3 (marginal locality violation on A x A x C, A real type): for A in {R2K4, R4odd}, C in {A, TRIV, C3K4} where
     the alphabet permits, for k = KLO..KHI where m_A>=2 and m_C>=2:
     (a) psi+- = (e0e0 +- e1e1) f0 + (e0e1 -+ e1e0) f1 are realizable as events (exact search, counts 0..min(mult,2) per distinct value: a found witness is a proof, "not found" is only a failed search);
     (b) q(psi+;a_i (x) a_j) == q(psi-;a_i (x) a_j) for all pairs from a sampled basis a_i whose aa^dag span
         has rank m(m+1)/2 (= all of S_A);
     (c) q(psi+;T) != q(psi-;T) for T = e0e0 + e1e1 (realizable).
P4 (pure-event locality violation on A x B, A real, B complex): psi+- = e0 (x) b +- e1 (x) c, c = (s - conj s) b,
     s = chi_B(h) non-real, h in H_e(B):
     (a) realizable; (b) |D(psi+, a_i (x) t_j)|^2 == |D(psi-, a_i (x) t_j)|^2 for spanning bases of S_A, S_B,
     and mu(psi+) == mu(psi-); (c) p(psi+,psi+) = 1 > p(psi-,psi+).
P5 (same-field control for P4): with B replaced by a real carrier, no c with c = lambda*b*i exists among
     realizable values at the chosen vertex (all values on one line) -> construction unavailable (expected).
"""
import sys, random
from fractions import Fraction as F
from itertools import product as iprod

SEED = 20261113
KMAX = 7
LH = 8

# ---- Q(sqrt3): (p,q) = p + q sqrt3 ----
def radd(a, b): return (a[0]+b[0], a[1]+b[1])
def rsub(a, b): return (a[0]-b[0], a[1]-b[1])
def rmul(a, b): return (a[0]*b[0]+3*a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def rinv(a):
    n = a[0]*a[0]-3*a[1]*a[1]
    return (F(a[0])/n, F(-a[1])/n)
RZ = (F(0), F(0)); RO = (F(1), F(0))
def riszero(a): return a[0] == 0 and a[1] == 0
# ---- complex: (re, im) with re, im in Q(sqrt3) ----
CZ = (RZ, RZ); C1 = (RO, RZ)
def cadd(x, y): return (radd(x[0], y[0]), radd(x[1], y[1]))
def csub(x, y): return (rsub(x[0], y[0]), rsub(x[1], y[1]))
def cmul(x, y): return (rsub(rmul(x[0], y[0]), rmul(x[1], y[1])), radd(rmul(x[0], y[1]), rmul(x[1], y[0])))
def cconj(x): return (x[0], (-x[1][0], -x[1][1]))
def cscal(n, x): return ((n*x[0][0], n*x[0][1]), (n*x[1][0], n*x[1][1]))
def ciszero(x): return riszero(x[0]) and riszero(x[1])
def cabs2(x): return radd(rmul(x[0], x[0]), rmul(x[1], x[1]))
H = F(1, 2)
# zeta12^j table
Z12 = []
cosv = [(F(1),F(0)),(F(0),H),(H,F(0)),(F(0),F(0)),(-H,F(0)),(F(0),-H)]  # cos(30 j deg), j=0..5
sinv = [(F(0),F(0)),(H,F(0)),(F(0),H),(F(1),F(0)),(F(0),H),(H,F(0))]
for j in range(12):
    jj = j % 12
    if jj < 6: c, s = cosv[jj], sinv[jj]
    else: c, s = ((-cosv[jj-6][0], -cosv[jj-6][1]), (-sinv[jj-6][0], -sinv[jj-6][1]))
    Z12.append((c, s))
def chi(n, g): return Z12[(12//n)*(g % n)]
def creal_line_same(x, y):  # x, y nonzero: x * conj(y) real?
    return riszero(cmul(x, cconj(y))[1])

# ---- exact rank over Q(sqrt3) ----
def rank_rows(rows):
    rows = [list(r) for r in rows]
    rk = 0; ncol = len(rows[0]) if rows else 0
    basis_idx = []
    piv_rows = []
    for idx, r in enumerate(rows):
        r = list(r)
        for (pc, pr) in piv_rows:
            if not riszero(r[pc]):
                f = rmul(r[pc], rinv(pr[pc]))
                r = [rsub(r[j], rmul(f, pr[j])) for j in range(ncol)]
        nz = [j for j in range(ncol) if not riszero(r[j])]
        if nz:
            piv_rows.append((nz[0], r)); basis_idx.append(idx)
    return len(piv_rows), basis_idx

def herm_vec(a):  # real coordinates of a a^dag
    m = len(a); out = []
    for i in range(m):
        out.append(cabs2(a[i]))
        for j in range(i+1, m):
            z = cmul(a[i], cconj(a[j])); out.append(z[0]); out.append(z[1])
    return out

# ---- carriers ----
def K4(edgegain):  # edges of K4 with gain on edge (0,1) direction 0->1
    E = {}
    for u in range(4):
        for v in range(4):
            if u != v: E[(u, v)] = 0
    for (u, v), g in edgegain.items(): E[(u, v)] = g; E[(v, u)] = -g
    return E
def mk(name, n, nv, E): return dict(name=name, n=n, nv=nv, E=E)
CARRIERS = {}
CARRIERS['R2K4'] = mk('R2K4', 2, 4, K4({(0, 1): 1}))
e = {}
for u in range(4):
    for v in range(u+1, 4): e[(u, v)] = 1
CARRIERS['R4odd'] = mk('R4odd', 4, 4, K4(e))
CARRIERS['C3K4'] = mk('C3K4', 3, 4, K4({(0, 1): 1}))
CARRIERS['C4K4'] = mk('C4K4', 4, 4, K4({(0, 1): 1}))
CARRIERS['TRIV'] = mk('TRIV', 2, 4, K4({}))
EXPECT = {'R2K4': (True, 1), 'R4odd': (True, 1), 'C3K4': (True, 0), 'C4K4': (True, 0), 'TRIV': (False, None)}

def mults(c, k):  # dict (y,g) -> count
    cur = {(0, 0): 1}
    for _ in range(k):
        nxt = {}
        for (y, g), cnt in cur.items():
            for (u, v), gg in c['E'].items():
                if u == y:
                    key = (v, (g+gg) % c['n']); nxt[key] = nxt.get(key, 0)+cnt
        cur = nxt
    return cur
def hyp(c):
    He = set()
    for L in range(2, LH+1, 2):
        for (y, g), cnt in mults(c, L).items():
            if y == 0: He.add(g)
    vals = [chi(c['n'], h) for h in He]
    nontriv = any(not ciszero(csub(v, C1)) for v in vals)
    real = all(riszero(v[1]) for v in vals)
    return nontriv, (1 if real else 0), sorted(He)

def vertices(M): return sorted({y for (y, g) in M})
def random_event_vec(c, M, V, rng):
    a = {y: CZ for y in V}
    for (y, g), cnt in M.items():
        t = rng.randint(0, cnt)
        if t: a[y] = cadd(a[y], cscal(t, chi(c['n'], g)))
    return [a[y] for y in V]

def span_basis(c, k, rng, nsamp, target):
    M = mults(c, k); V = vertices(M)
    vecs = []; rows = []
    best = (0, [])
    for s in range(nsamp):
        a = random_event_vec(c, M, V, rng)
        vecs.append(a); rows.append(herm_vec(a))
        if (s+1) % 10 == 0 or s == nsamp-1:
            r, idx = rank_rows(rows)
            best = (r, [vecs[i] for i in idx])
            if r >= target: break
    return M, V, best

def predicted_rank(c, M, V):
    col = {}
    for y in V:
        vals = [chi(c['n'], g) for (yy, g) in M if yy == y]
        col[y] = all(creal_line_same(vals[0], v) for v in vals)
    m = len(V); r = m
    for i in range(m):
        for j in range(i+1, m): r += 1 if (col[V[i]] and col[V[j]]) else 2
    return r, col

# ---- product events: vectors as dict over tuples of end vertices ----
def realizable(cs, Ms, target):
    """target: dict tuple(y) -> complex value. Feasible iff each component is sum_g cnt_g chi(g), 0<=cnt<=mult."""
    for ys, val in target.items():
        byval = {}
        for gs in iprod(*[[g for (y, g) in Ms[i] if y == ys[i]] for i in range(len(cs))]):
            mult = 1; v = C1
            for i, g in enumerate(gs):
                mult *= Ms[i][(ys[i], g)]; v = cmul(v, chi(cs[i]['n'], g))
            byval[v] = byval.get(v, 0) + mult
        opts = [(min(mu, 2), v) for v, mu in byval.items()]
        found = False
        for cnts in iprod(*[range(o[0]+1) for o in opts]):
            s = CZ
            for t, o in zip(cnts, opts):
                if t: s = cadd(s, cscal(t, o[1]))
            if s == val or ciszero(csub(s, val)): found = True; break
        if not found: return False, ys
    return True, None

def D(u, v):  # dict vectors
    s = CZ
    for key, x in u.items():
        if key in v: s = cadd(s, cmul(x, cconj(v[key])))
    return s
def tens(*vs):
    out = {}
    for parts in iprod(*[list(v.items()) for v in vs]):
        key = tuple(p[0] for p in parts); x = C1
        for p in parts: x = cmul(x, p[1])
        out[key] = x
    return out
def lin(*terms):
    out = {}
    for coef, v in terms:
        for key, x in v.items(): out[key] = cadd(out.get(key, CZ), cmul(coef, x))
    return {k: x for k, x in out.items() if not ciszero(x)}
def lst2dict(a, V): return {(V[i],): a[i] for i in range(len(V)) if not ciszero(a[i])}
def flat(v): return {tuple(x for part in k for x in (part if isinstance(part, tuple) else (part,))): x for k, x in v.items()}

def q(psi, T, cC, MC, VC):
    s = RZ
    for yC in VC:
        g = min(g for (y, g) in MC if y == yC)
        w = {(yC,): chi(cC['n'], g)}
        s = radd(s, cabs2(D(psi, flat(tens(T, w)))))
    return s

def single(c, M, y):
    g = min(g for (yy, g) in M if yy == y); return {(y,): chi(c['n'], g)}

def main():
    out = open(sys.argv[1], 'x')
    def W(*a):
        s = ' '.join(str(x) for x in a); print(s); out.write(s+'\n'); out.flush()
    rng = random.Random(SEED); fails = 0
    W('command:', ' '.join(sys.argv), 'seed', SEED, 'KMAX', KMAX, 'LH', LH)
    # P0
    rows = []
    for _ in range(12):
        v = [(F(rng.randint(-5, 5)), F(0)) for _ in range(3)]
        rows.append(herm_vec([(x, RZ) for x in v]))
    r0, _ = rank_rows(rows)
    W('P0 control rank span vv^T in R^3 =', r0, 'PASS' if r0 == 6 else 'FAIL'); fails += r0 != 6
    # P1
    HY = {}
    for nm, c in CARRIERS.items():
        nt, nu, He = hyp(c); HY[nm] = (nt, nu)
        ok = (nt, nu if nt else None) == EXPECT[nm]
        W('P1', nm, 'n', c['n'], '(H)', nt, 'H_e', He, 'nu', nu if nt else '-', 'PASS' if ok else 'FAIL'); fails += not ok
    W('P1 carriers satisfying (H):', sum(1 for v in HY.values() if v[0]), 'of', len(HY))
    # P2
    for nm, c in CARRIERS.items():
        if not HY[nm][0]: W('P2', nm, 'skipped: (H) fails'); continue
        fullks = []
        for k in range(2, KMAX+1):
            M0 = mults(c, k); V0 = vertices(M0)
            rp, col = predicted_rank(c, M0, V0)
            M, V, (rs, _) = span_basis(c, k, rng, 400, rp)
            ok = rs == rp; fails += not ok
            full = rp == len(V)**2; fullks.append((k, full))
            W('P2', nm, 'k', k, 'm', len(V), 'collinear', sum(col.values()), 'pred', rp, 'sampled', rs, 'm^2', len(V)**2,
              'Full', full, 'PASS' if ok else 'FAIL')
        k0 = None
        for k, fu in fullks:
            if all(f for kk, f in fullks if kk >= k): k0 = k; break
        W('P2', nm, 'least k0 with Full_k for k0..KMAX:', k0)
    # P3
    for Anm, Cnm in [('R2K4', 'R2K4'), ('R2K4', 'TRIV'), ('R2K4', 'C3K4'), ('R4odd', 'R4odd'), ('R4odd', 'TRIV'), ('R4odd', 'C4K4')]:
        A = CARRIERS[Anm]; Cc = CARRIERS[Cnm]
        for k in (4, 5, 6):
            MA = mults(A, k); VA = vertices(MA); MC = mults(Cc, k); VC = vertices(MC)
            if len(VA) < 2 or len(VC) < 2: W('P3', Anm, Cnm, k, 'skipped m<2'); continue
            e0 = single(A, MA, VA[0]); e1 = single(A, MA, VA[1])
            f0 = single(Cc, MC, VC[0]); f1 = single(Cc, MC, VC[1])
            m1 = cscal(-1, C1)
            res = {}
            for sgn in (1, -1):
                sg = C1 if sgn == 1 else m1
                psi = lin((C1, flat(tens(e0, e0, f0))), (sg, flat(tens(e1, e1, f0))),
                          (C1, flat(tens(e0, e1, f1))), (cscal(-sgn, C1), flat(tens(e1, e0, f1))))
                res[sgn] = psi
            okr = all(realizable([A, A, Cc], [MA, MA, MC], res[s])[0] for s in (1, -1))
            rp = len(VA)*(len(VA)+1)//2
            _, _, (rs, basis) = span_basis(A, k, rng, 400, rp)
            bd = [lst2dict(a, VA) for a in basis]
            okb = rs == rp
            for ai in bd:
                for aj in bd:
                    T = flat(tens(ai, aj))
                    if q(res[1], T, Cc, MC, VC) != q(res[-1], T, Cc, MC, VC): okb = False
            T = lin((C1, flat(tens(e0, e0))), (C1, flat(tens(e1, e1))))
            okT = realizable([A, A], [MA, MA], T)[0]
            qp, qm = q(res[1], T, Cc, MC, VC), q(res[-1], T, Cc, MC, VC)
            okc = okT and qp != qm
            ok = okr and okb and okc; fails += not ok
            W('P3', Anm, 'C=', Cnm, 'C(H)', HY[Cnm][0], 'k', k, 'realizable', okr, 'S_A rank', rs, '/', rp,
              'product tests agree on', len(bd)**2, 'pairs:', okb, 'entangled T:', qp, 'vs', qm, 'PASS' if ok else 'FAIL')
    # P4
    for Anm, Bnm in [('R2K4', 'C3K4'), ('R2K4', 'C4K4'), ('R4odd', 'C4K4'), ('R4odd', 'C3K4')]:
        A = CARRIERS[Anm]; B = CARRIERS[Bnm]
        _, _, HeB = hyp(B); s = next(chi(B['n'], h) for h in HeB if not riszero(chi(B['n'], h)[1]))
        sm = csub(s, cconj(s))
        for k in (4, 5, 6):
            MA = mults(A, k); VA = vertices(MA); MB = mults(B, k); VB = vertices(MB)
            e0 = single(A, MA, VA[0]); e1 = single(A, MA, VA[1]); b = single(B, MB, VB[0])
            c = {key: cmul(sm, x) for key, x in b.items()}
            psi = {sg: lin((C1, flat(tens(e0, b))), (cscal(sg, C1), flat(tens(e1, c)))) for sg in (1, -1)}
            okr = all(realizable([A, B], [MA, MB], psi[sg])[0] for sg in (1, -1))
            rA = len(VA)*(len(VA)+1)//2
            _, _, (rsA, basA) = span_basis(A, k, rng, 400, rA)
            rpB, _ = predicted_rank(B, MB, VB)
            _, _, (rsB, basB) = span_basis(B, k, rng, 400, rpB)
            okb = rsA == rA and rsB == rpB
            for ai in basA:
                for tj in basB:
                    P = flat(tens(lst2dict(ai, VA), lst2dict(tj, VB)))
                    if cabs2(D(psi[1], P)) != cabs2(D(psi[-1], P)): okb = False
            mu_p, mu_m = D(psi[1], psi[1]), D(psi[-1], psi[-1])
            okb = okb and mu_p == mu_m
            pp = cabs2(D(psi[1], psi[1])); pm = cabs2(D(psi[-1], psi[1]))
            okc = pm != pp  # p = |D|^2/(mu mu): equal mu, so compare |D|^2
            ok = okr and okb and okc; fails += not ok
            W('P4', Anm, 'x', Bnm, 'k', k, 'realizable', okr, 'S_A', rsA, '/', rA, 'S_B', rsB, '/', rpB,
              'products agree:', okb, '|D(psi+,psi+)|^2', pp, '|D(psi-,psi+)|^2', pm, 'PASS' if ok else 'FAIL')
    # P5
    for Bnm in ('R2K4', 'R4odd'):
        B = CARRIERS[Bnm]; MB = mults(B, 5); VB = vertices(MB)
        vals = [chi(B['n'], g) for (y, g) in MB if y == VB[0]]
        allcol = all(creal_line_same(vals[0], v) for v in vals)
        W('P5', Bnm, 'k 5 values at first vertex collinear (no i*lambda*b available):', allcol, 'PASS' if allcol else 'FAIL')
        fails += not allcol
    W('TOTAL FAIL', fails)
    out.close()
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
