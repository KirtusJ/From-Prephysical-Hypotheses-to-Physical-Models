#!/usr/bin/env python3
"""
Challenger program for Z6-08 Lemmas 1-5, Theorem 4, Example (STATEMENT.md, attempt4).
Usage: python3 chal.py <tag> <part>     part in {example, m2, m3, m4, all}
Writes result_<tag>_<part>.txt (mode 'x', never overwritten). Seed fixed: 20261211.

PREDICATES (fixed before the first run). "exact" = sympy, no float decides it.
"numerical" = float64, zero decided by TOL = 1e-9; the program prints the largest
magnitude treated as zero and the smallest treated as nonzero (measured separation).

 E1 (exact)  Example: T1*T2 = 0 and T1*T1+T2*T2 = I with conj(w) = 1/w.
 E2 (exact)  Example: from each of the 4 basis starts, for every n in 0..30, every
             component of P_n(z) (w symbolic) has at most one nonzero z-coefficient.
 E3 (exact)  Example: det M(1) = c*w with c in {1,-1}  (then M(1)^n = I forces
             w^n = +-1, impossible for w = e^i, n >= 1, as pi is irrational).
 E4 (numerical, finite prefix, NOT a proof) Example w = e^i: min over 1<=n<=20000
             of ||M(1)^n - I||_F is > 1e-6.
 E5 (numerical, finite prefix) Lemma 5 on Example, e = x: for eps in {0.5,0.2,0.1}
             the largest gap between consecutive return times n<=20000 is reported
             (predicate: at least 2 return times exist and largest gap < 20000/2).
Search parts (numerical).  Hypothesis test per instance: H = (T1*T2=0 and
T1*T1+T2*T2=I within 1e-12) AND (MP from the chosen start for all n in 0..30).
Counts printed: instances enumerated, passing the algebraic constraint, passing MP.
 m2: EXHAUSTIVE over all T1,T2 in S^(2x2), S = {0,1,-1,r,-r,i,-i}, r = 1/sqrt2
     (7^8 = 5764801 pairs), both starts.
 m3: EXHAUSTIVE over the structured family U = D*Perm*H (D phases in {1,-1,i,-i},
     H = identity or a Hadamard on one coordinate pair), T1 = Pi U, T2 = (1-Pi)U,
     Pi any coordinate projection (6*64*4*8 = 12288), all 3 starts.
 m4: SAMPLE of 3000 from the same family at m = 4 (H = identity, one pair, or two
     disjoint pairs), all 4 starts.  Non-coordinate Pi is NOT covered for m = 3,4.
 For every instance satisfying H (run continued to n = 60; MP re-tested to 60 and
 instances failing MP in 31..60 are counted separately and excluded from L*):
 L1 ||M(z)*M(z) - I|| < 1e-12 at z = e^{0.7i}, e^{2.1i}, -1 (all constraint-passers).
 L2 |sum_k q_n(k) - 1| < 1e-9 for all n <= 60 and |G_n(z) - sum q_n(k) z^k| < 1e-9
    at z = e^{0.7i}, n <= 60.
 L3 for every n in 0..30 with d := ||M(1)^n e - e|| < 1: component a at start is
    nonzero, |a-1| <= d + 1e-9, and for r in 0..30, z in {e^{0.7i}, e^{2.1i}}:
    ||P_{n+r}(z) - a z^K P_r(z)|| <= d + 1e-9.   (the lemma with eps -> d+)
 L4 same (n, r): max_k |q_{n+r}(k) - q_r(k-K)| <= 5 d + 1e-9.
 L4b (my sharper bound, to see whether 5 is needed) ... <= 2 d + 2 d^2 + 1e-9.
 T4 spread s(n) := max k - min k over counts with q_n(k) > 0.01.  Predicate:
    no H-instance has s(60) > s(40) > s(20).  Flagged instances are extended to
    n = 240 and their s(60), s(120), s(180), s(240) printed (a failure of T4 is a
    lead, not a refutation; refutation would need unbounded growth).
 T4b support: q_r(k) = 0 outside 0 <= k <= r (array shape enforces k<=r; reported).
"""
import sys, itertools, time
import numpy as np

TOL = 1e-9
SEED = 20261211
out = None
def pr(*a):
    s = ' '.join(str(x) for x in a)
    print(s); out.write(s + '\n'); out.flush()

# ---------------- exact example ----------------
def part_example():
    import sympy as sp
    w, z = sp.symbols('w z')
    r = 1/sp.sqrt(2)
    # order x,y,a,b ; columns = images
    U = sp.zeros(4, 4)
    X, Y, A, B = 0, 1, 2, 3
    U[A, X] = r; U[B, X] = r
    U[A, Y] = r; U[B, Y] = -r
    U[Y, A] = w
    U[X, B] = 1
    P1 = sp.diag(1, 0, 1, 0)   # span{a,x}
    P2 = sp.diag(0, 1, 0, 1)   # span{b,y}
    T1 = P1*U; T2 = P2*U
    def dag(Mx):
        return Mx.T.subs(w, 1/w) if True else None   # entries real except w; conj(w)=1/w
    e1a = (dag(T1)*T2).applyfunc(sp.simplify) == sp.zeros(4, 4)
    e1b = (dag(T1)*T1 + dag(T2)*T2).applyfunc(sp.simplify) == sp.eye(4)
    pr('E1 T1*T2=0:', e1a, ' T1*T1+T2*T2=I:', e1b, ' ->', 'PASS' if e1a and e1b else 'FAIL')
    M = z*T1 + T2
    ok = True; maxterms = 0; shown = 0
    for c0 in range(4):
        P = sp.zeros(4, 1); P[c0] = 1
        for n in range(0, 31):
            if n > 0:
                P = (M*P).applyfunc(sp.expand)
            for c in range(4):
                if P[c] == 0: continue
                co = sp.Poly(P[c], z).all_coeffs()
                nz = sum(1 for q in co if sp.expand(q) != 0)
                maxterms = max(maxterms, nz)
                if nz > 1:
                    ok = False
                    if shown < 5:
                        pr('  E2 violation start', c0, 'n', n, 'comp', c, P[c]); shown += 1
            if c0 == 0 and n in (1, 2, 3, 4, 5, 30):
                pr('  start x, n =', n, ' P_n =', [sp.factor(p) if n < 30 else sp.degree(p, z) if p != 0 else 0 for p in P])
    pr('E2 MP exact, 4 starts, n<=30, max number of z-terms in a component:', maxterms, '->', 'PASS' if ok else 'FAIL')
    d = sp.simplify(U.det())
    pr('E3 det M(1) =', d, ' ratio det/w =', sp.simplify(d/w), '->', 'PASS' if sp.simplify(d/w) in (1, -1) else 'FAIL')
    pr('   char poly of M(1):', sp.factor(U.charpoly().as_expr()))
    Un = np.array(U.subs(w, sp.exp(sp.I)).evalf(30), dtype=complex)
    Q = np.eye(4, dtype=complex); mn = 9e9; arg = 0
    e = np.zeros(4, complex); e[0] = 1; v = e.copy()
    dist = []
    for n in range(1, 20001):
        Q = Un @ Q; v = Un @ v
        f = np.linalg.norm(Q - np.eye(4))
        if f < mn: mn = f; arg = n
        dist.append(np.linalg.norm(v - e))
    pr('E4 min_{1<=n<=20000} ||M(1)^n - I||_F =', mn, 'at n =', arg, '->', 'PASS' if mn > 1e-6 else 'FAIL', '(finite prefix)')
    dist = np.array(dist)
    for eps in (0.5, 0.2, 0.1):
        t = np.concatenate([[0], np.nonzero(dist < eps)[0] + 1])
        gaps = np.diff(t)
        g = int(gaps.max()) if len(gaps) else -1
        pr('E5 eps', eps, 'returns', len(t), 'largest gap', g, 'first returns', t[:8].tolist(), '->',
           'PASS' if len(t) >= 2 and 0 < g < 10000 else 'FAIL', '(finite prefix)')
    # numerical lemma tests on the example at w = e^i and w = -1, w = 1, all starts
    st = Stats()
    for wv, name in ((np.exp(1j), 'e^i'), (1.0, '1'), (-1.0, '-1'), (np.exp(2j*np.pi/3), 'cube root')):
        Uw = np.array(U.subs(w, sp.sympify(complex(wv))).evalf(30), dtype=complex)
        Pi = np.diag([1, 0, 1, 0]).astype(complex)
        for c0 in range(4):
            run_instance(Pi @ Uw, (np.eye(4) - Pi) @ Uw, c0, st, label='example w=%s start %d' % (name, c0))
    st.report('example(numerical lemma tests)')

# ---------------- numerical machinery ----------------
class Stats:
    def __init__(s):
        s.enum = 0; s.alg = 0; s.mp30 = 0; s.mp60fail = 0; s.H = 0
        s.fail = {k: 0 for k in ('L1', 'L2', 'L3', 'L4', 'L4b', 'T4')}
        s.first = {}
        s.maxzero = 0.0; s.minnz = 9e9
        s.l4ratio = 0.0; s.l4b_ratio = 0.0; s.l3ratio = 0.0; s.l4cases = 0
        s.maxspread = 0; s.spreadhist = {}; s.flag = []; s.best = None
        s.trivial = 0
    def bad(s, k, info):
        s.fail[k] += 1
        if k not in s.first: s.first[k] = info
    def report(s, name):
        pr('--- part', name)
        pr(' instances (clock,start) enumerated:', s.enum, ' passing algebraic constraint:', s.alg,
           ' passing MP n<=30:', s.mp30, ' of those failing MP in 31..60 (excluded):', s.mp60fail, ' H-instances used:', s.H)
        pr(' of H-instances, with T1=0 or T2=0 (trivial):', s.trivial)
        pr(' zero decision: largest |coef| treated as zero', s.maxzero, ' smallest treated as nonzero', s.minnz)
        pr(' Lemma 3/4 (n,r) cases with 0<d<1 tested:', s.l4cases, ' max ||err||/d (L3):', s.l3ratio,
           ' max |dq|/d (L4, claim <=5):', s.l4ratio, ' max |dq|/(2d+2d^2) (L4b, <=1):', s.l4b_ratio)
        for k in s.fail:
            pr(' predicate', k, 'failures:', s.fail[k], '->', 'PASS' if s.fail[k] == 0 else 'FAIL', s.first.get(k, ''))
        pr(' spread (delta=0.01) max over n<=60:', s.maxspread, ' histogram {maxspread: instances}:', dict(sorted(s.spreadhist.items())))
        if s.best is not None: pr(' an instance with the max spread:', s.best)
        for f in s.flag[:10]: pr(' T4 flagged:', f)

ZS = [np.exp(0.7j), np.exp(2.1j), -1.0 + 0j]

def evolve(T1, T2, c0, N, st=None):
    """returns list Ps[n] = array (n+1, m) of coefficients, or (None, n) at first MP failure"""
    m = T1.shape[0]
    P = np.zeros((1, m), complex); P[0, c0] = 1
    Ps = [P]
    for n in range(1, N + 1):
        Q = np.zeros((n + 1, m), complex)
        Q[1:] += P @ T1.T
        Q[:-1] += P @ T2.T
        A = np.abs(Q)
        nzmask = A > TOL
        if st is not None:
            if (~nzmask).any():
                st.maxzero = max(st.maxzero, A[~nzmask].max())
            if nzmask.any():
                st.minnz = min(st.minnz, A[nzmask].min())
        if (nzmask.sum(axis=0) > 1).any():
            return None, n
        P = Q; Ps.append(P)
    return Ps, None

def qlaw(P):
    return (np.abs(P)**2).sum(axis=1)

def spread(q):
    ks = np.nonzero(q > 0.01)[0]
    return int(ks.max() - ks.min()) if len(ks) else 0

def run_instance(T1, T2, c0, st, label=''):
    st.enum += 1
    m = T1.shape[0]; I = np.eye(m)
    if np.abs(T1.conj().T @ T2).max() > 1e-12 or np.abs(T1.conj().T @ T1 + T2.conj().T @ T2 - I).max() > 1e-12:
        return
    st.alg += 1
    for z in ZS:
        Mz = z*T1 + T2
        if np.abs(Mz.conj().T @ Mz - I).max() > 1e-12: st.bad('L1', label)
    Ps, f = evolve(T1, T2, c0, 30, st)
    if Ps is None: return
    st.mp30 += 1
    Ps, f = evolve(T1, T2, c0, 60, st)
    if Ps is None:
        st.mp60fail += 1; return
    st.H += 1
    if np.abs(T1).max() < 1e-12 or np.abs(T2).max() < 1e-12: st.trivial += 1
    qs = [qlaw(P) for P in Ps]
    z = ZS[0]
    for n, (P, q) in enumerate(zip(Ps, qs)):
        if abs(q.sum() - 1) > 1e-9: st.bad('L2', (label, n, 'sum'))
        pw = z**np.arange(n + 1)
        Pz = pw @ P; P1 = P.sum(axis=0)
        if abs(np.vdot(P1, Pz) - (q*pw).sum()) > 1e-9: st.bad('L2', (label, n, 'G'))
    # Lemma 3 / 4
    e = np.zeros(m); e[c0] = 1
    for n in range(0, 31):
        P = Ps[n]; v = P.sum(axis=0)
        d = np.linalg.norm(v - e)
        if d >= 1: continue
        col = P[:, c0]; K = int(np.argmax(np.abs(col))); a = col[K]
        if abs(a) <= TOL or abs(a - 1) > d + 1e-9:
            st.bad('L3', (label, n, 'a', a, d)); continue
        for r in range(0, 31):
            if d > 1e-12: st.l4cases += 1
            for zz in ZS[:2]:
                pw_r = zz**np.arange(r + 1); pw_nr = zz**np.arange(n + r + 1)
                err = np.linalg.norm(pw_nr @ Ps[n + r] - a*zz**K*(pw_r @ Ps[r]))
                if err > d + 1e-9: st.bad('L3', (label, n, r, err, d))
                if d > 1e-12: st.l3ratio = max(st.l3ratio, err/d)
            qa = qs[n + r]; qb = np.zeros(n + r + 1 + K); qb[K:K + r + 1] = qs[r]
            L = max(len(qa), len(qb)); qa2 = np.zeros(L); qa2[:len(qa)] = qa; qb2 = np.zeros(L); qb2[:len(qb)] = qb
            dq = np.abs(qa2 - qb2).max()
            if dq > 5*d + 1e-9: st.bad('L4', (label, n, r, dq, d))
            if dq > 2*d + 2*d*d + 1e-9: st.bad('L4b', (label, n, r, dq, d))
            if d > 1e-12:
                st.l4ratio = max(st.l4ratio, dq/d); st.l4b_ratio = max(st.l4b_ratio, dq/(2*d + 2*d*d))
    sp_ = [spread(q) for q in qs]
    ms = max(sp_)
    st.spreadhist[ms] = st.spreadhist.get(ms, 0) + 1
    if ms > st.maxspread or st.best is None:
        st.maxspread = max(ms, st.maxspread)
        st.best = (label, 'T1', np.round(T1, 4).tolist(), 'T2', np.round(T2, 4).tolist(), 'start', c0,
                   's(10..60 step 10)', [sp_[i] for i in (10, 20, 30, 40, 50, 60)])
    if sp_[60] > sp_[40] > sp_[20]:
        st.bad('T4', label)
        Pl, f = evolve(T1, T2, c0, 240)
        ext = 'MP fails at n=%s' % f if Pl is None else [spread(qlaw(Pl[i])) for i in (60, 120, 180, 240)]
        st.flag.append((label, 'T1', np.round(T1, 4).tolist(), 'T2', np.round(T2, 4).tolist(), 'start', c0,
                        's(20,40,60)', (sp_[20], sp_[40], sp_[60]), 's(60,120,180,240)', ext))

def part_m2():
    r = 1/np.sqrt(2)
    S = np.array([0, 1, -1, r, -r, 1j, -1j])
    allm = np.array(list(itertools.product(S, repeat=4))).reshape(-1, 2, 2)   # 2401
    st = Stats(); pairs = 0; I = np.eye(2)
    gram = np.einsum('aki,akj->aij', allm.conj(), allm)   # T*T
    for i1 in range(len(allm)):
        T1 = allm[i1]
        c1 = np.abs(np.einsum('ki,akj->aij', T1.conj(), allm)).max(axis=(1, 2)) < 1e-12
        c2 = np.abs(gram[i1] + gram - I).max(axis=(1, 2)) < 1e-12
        pairs += len(allm)
        for i2 in np.nonzero(c1 & c2)[0]:
            for c0 in range(2):
                run_instance(T1, allm[i2], c0, st, label='m2 #%d,%d' % (i1, i2))
    pr(' m2 pairs (T1,T2) scanned:', pairs, '(expected 5764801); instances below = constraint-passing pairs x 2 starts')
    st.enum = pairs*2
    st.report('m2 exhaustive')

def family(m):
    r = 1/np.sqrt(2)
    Hs = [np.eye(m, dtype=complex)]
    pairsl = list(itertools.combinations(range(m), 2))
    for (i, j) in pairsl:
        H = np.eye(m, dtype=complex); H[i, i] = r; H[i, j] = r; H[j, i] = r; H[j, j] = -r; Hs.append(H)
    if m == 4:
        for (p, q) in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
            H = np.eye(m, dtype=complex)
            for (i, j) in (p, q):
                H[i, i] = r; H[i, j] = r; H[j, i] = r; H[j, j] = -r
            Hs.append(H)
    perms = list(itertools.permutations(range(m)))
    phases = list(itertools.product([1, -1, 1j, -1j], repeat=m))
    subsets = list(itertools.product([0, 1], repeat=m))
    return perms, phases, Hs, subsets

def build(m, perm, ph, H, sub):
    Pm = np.zeros((m, m), complex)
    for c, t in enumerate(perm): Pm[t, c] = 1
    U = np.diag(ph) @ Pm @ H
    Pi = np.diag(sub).astype(complex)
    return Pi @ U, (np.eye(m) - Pi) @ U

def part_m3():
    perms, phases, Hs, subsets = family(3); st = Stats(); cnt = 0
    for a, perm in enumerate(perms):
        for b, ph in enumerate(phases):
            for c, H in enumerate(Hs):
                for d, sub in enumerate(subsets):
                    cnt += 1
                    T1, T2 = build(3, perm, ph, H, sub)
                    for c0 in range(3):
                        run_instance(T1, T2, c0, st, label='m3 perm%d ph%d H%d sub%d' % (a, b, c, d))
    pr(' m3 clocks enumerated:', cnt, '(expected 12288)')
    st.report('m3 structured exhaustive')

def part_m4():
    perms, phases, Hs, subsets = family(4); st = Stats()
    rng = np.random.default_rng(SEED)
    for it in range(3000):
        a = int(rng.integers(len(perms))); b = int(rng.integers(len(phases))); c = int(rng.integers(len(Hs))); d = int(rng.integers(len(subsets)))
        T1, T2 = build(4, perms[a], phases[b], Hs[c], subsets[d])
        for c0 in range(4):
            run_instance(T1, T2, c0, st, label='m4 perm%d ph%d H%d sub%d' % (a, b, c, d))
    pr(' m4 clocks sampled: 3000 of', len(perms)*len(phases)*len(Hs)*len(subsets))
    st.report('m4 structured sample')

if __name__ == '__main__':
    tag, part = sys.argv[1], sys.argv[2]
    out = open('/tmp/claude-0/s/848288062034/scratchpad/z608_thm4_challenge/result_%s_%s.txt' % (tag, part), 'x')
    pr('command: python3 chal.py', tag, part, ' numpy', np.__version__, ' seed', SEED, ' TOL', TOL)
    t0 = time.time()
    if part in ('example', 'all'): part_example()
    if part in ('m2', 'all'): part_m2()
    if part in ('m3', 'all'): part_m3()
    if part in ('m4', 'all'): part_m4()
    pr('elapsed s (not part of compared output):', round(time.time() - t0, 1))
    out.close()
