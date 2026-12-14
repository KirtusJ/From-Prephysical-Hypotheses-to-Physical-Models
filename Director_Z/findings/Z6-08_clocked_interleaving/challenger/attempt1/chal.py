"""Challenger program for Theorem 2 / Corollary 4 (joint step A = A1(x)I(x)T1 + I(x)A2(x)T2).
PREDICATES (fixed before first run). Seed 20261211.
P1  expansion: A*A == d1 I(x)I(x)T1*T1 + d2 I(x)I(x)T2*T2 + M(x)X + M*(x)X*, M=A1*(x)A2 (kron order
    factor1,factor2,clock), X=T1*T2. Random float instances, rel tol 1e-10 (double rounding of ~20x20 products).
P2  (my own claim, not in the statement) (H'') holds  <=>  M has >= 3 distinct eigenvalues. Float; H'' residual
    r = ||M0* - lam M0||/||M0||, lam=<M0,M0*>/||M0||^2 (r:=0 if M0=0); H'' := r > 1e-8; eigen-distinctness
    gap 1e-6. Report the measured separation of r, no reliance on threshold if gap is wide.
P3  EXACT, exhaustive: for Gaussian-integer factor pairs with (H'') (tested exactly per pair), all m=2 clocks
    with entries in {0,1,-1,i,-i} (5^8 = 390625): LHS := (A*A == g I, g>0), RHS := (X==0 and
    d1T1*T1+d2T2*T2 == g' I, g'>0). Predicate: LHS == RHS for every clock, and g == g' when both.
P3r same with m=3,4, 200000 random sparse clocks each (P(entry=0)=0.6), exact.
P3s float: random Haar factor pairs with (H'') (count reported), structured clocks T_i=sqrt(d/d_i) Pi_i U,
    m=2,3,4: LHS holds (rel tol 1e-9). Perturbed (one entry of T1 += 0.1): both LHS and RHS fail (>1e-6).
P4  Corollary, d1 != d2: structured clock => RHS holds and T' = sqrt(d) U exactly that U; conversely for
    RHS-true clocks found in P3 (exact) and structured ones: T'/sqrt(d) unitary, Pi_i := projector on
    range(T_i) complementary, T_i = sqrt(d/d_i) Pi_i U (tol 1e-9).
P5  outside (H''): exhaustive m=2 on Gaussian-integer pairs FAILING (H''): expect some LHS-true & RHS-false
    (theorem fails there); and RHS-true & LHS-false expected 0 (converse needs no hypothesis).
P6  sharpness: for EVERY sampled pair failing (H'') (M0 = u*Hermitian or 0) the 1-state clock T1=1,
    T2 = i*conj(u) gives A*A scalar with X != 0. (If true, (H'') excludes exactly the failing pairs.)
P7  key lemma: sigma_min of [vec M0, vec M0*] > 1e-8*||M0||  <=>  (H'') on all sampled pairs.
P8  boundary: 1x1 factors; A1 scalar; T1 = 0; d = 0 (A = 0 with (H'') forces T1=T2=0? test T=0 only).
"""
import numpy as np, itertools, json, sys, hashlib
rng = np.random.default_rng(20261211)
out = {}
def ct(a): return np.conj(np.swapaxes(a, -1, -2))
def haar(n):
    z = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); q, r = np.linalg.qr(z)
    return q*(np.diag(r)/abs(np.diag(r)))
def joint(A1, A2, T1, T2):
    return np.kron(np.kron(A1, np.eye(len(A2))), T1) + np.kron(np.kron(np.eye(len(A1)), A2), T2)
def M0of(A1, A2):
    M = np.kron(ct(A1), A2); return M, M - np.trace(M)/len(M)*np.eye(len(M))
def hres(M0):
    n = np.linalg.norm(M0)
    if n < 1e-12: return 0.0, 1.0
    lam = np.vdot(M0, ct(M0))/n**2
    return np.linalg.norm(ct(M0)-lam*M0)/n, lam
def ndist(M, gap=1e-6):
    ev = np.linalg.eigvals(M); reps = []
    for e in ev:
        if all(abs(e-r) > gap for r in reps): reps.append(e)
    return len(reps)
def randfactor(kind, n, d):
    if kind == 'haar': U = haar(n)
    elif kind == 'scalar': U = np.exp(1j*rng.uniform(0, 6.28))*np.eye(n)
    else:  # reflection-type: two eigenvalues
        V = haar(n); k = rng.integers(1, n) if n > 1 else 0
        ph = np.exp(1j*rng.uniform(0, 6.28, 2)); U = V@np.diag([ph[0]]*k+[ph[1]]*(n-k))@ct(V)
    return np.sqrt(d)*U
def structured(m, d, d1, d2):
    U = haar(m); V = haar(m); k = rng.integers(0, m+1)
    P1 = V[:, :k]@ct(V[:, :k]); P2 = np.eye(m)-P1
    return np.sqrt(d/d1)*P1@U, np.sqrt(d/d2)*P2@U, U

# ---- P1
bad = 0; N1 = 2000; worst = 0
for _ in range(N1):
    n1, n2, m = rng.integers(1, 4), rng.integers(1, 4), rng.integers(1, 5)
    d1, d2 = rng.uniform(.2, 5, 2); A1, A2 = np.sqrt(d1)*haar(n1), np.sqrt(d2)*haar(n2)
    T1, T2 = [rng.normal(size=(m, m))+1j*rng.normal(size=(m, m)) for _ in 'ab']
    A = joint(A1, A2, T1, T2); M, _ = M0of(A1, A2); X = ct(T1)@T2; I = np.eye(n1*n2)
    R = d1*np.kron(I, ct(T1)@T1)+d2*np.kron(I, ct(T2)@T2)+np.kron(M, X)+np.kron(ct(M), ct(X))
    e = np.linalg.norm(ct(A)@A-R)/np.linalg.norm(R); worst = max(worst, e); bad += e > 1e-10
out['P1'] = dict(instances=N1, fail=int(bad), worst_rel_err=worst)

# ---- P2, P6, P7, P3s, P4 float over random pairs
kinds = ['haar', 'scalar', 'refl']; pairs = []
for _ in range(3000):
    n1, n2 = rng.integers(1, 4), rng.integers(1, 4); d1, d2 = rng.uniform(.2, 5, 2)
    pairs.append((randfactor(kinds[rng.integers(3)], n1, d1), randfactor(kinds[rng.integers(3)], n2, d2), d1, d2))
q = 0; p2bad = 0; p6bad = 0; p6n = 0; p7bad = 0; rq = []; rn = []
p3s = dict(struct=0, struct_fail=0, pert=0, pert_fail=0); p4 = dict(n=0, fail=0, d1_ne_d2=0)
for A1, A2, d1, d2 in pairs:
    M, M0 = M0of(A1, A2); r, lam = hres(M0); H = r > 1e-8; q += H; (rq if H else rn).append(r)
    p2bad += (ndist(M) >= 3) != H
    nm = np.linalg.norm(M0)
    sm = 0 if nm < 1e-12 else np.linalg.svd(np.stack([M0.ravel(), ct(M0).ravel()], 1), compute_uv=False)[-1]/nm
    p7bad += (sm > 1e-8) != H
    if not H:
        p6n += 1; u = 1.0 if nm < 1e-12 else np.conj(np.sqrt(lam+0j))  # M0* = lam M0, M0 = u*Herm, u^2=conj(lam)
        T1 = np.array([[1.0+0j]]); T2 = np.array([[1j*np.conj(u)]])
        A = joint(A1, A2, T1, T2); G = ct(A)@A; g = G[0, 0].real
        p6bad += not (np.linalg.norm(G-g*np.eye(len(G))) < 1e-9*abs(g) and g > 0 and abs((ct(T1)@T2)[0, 0]) > .5)
    else:
        for m in (2, 3, 4):
            d = rng.uniform(.2, 5); T1, T2, U = structured(m, d, d1, d2)
            A = joint(A1, A2, T1, T2); G = ct(A)@A
            p3s['struct'] += 1; p3s['struct_fail'] += not np.linalg.norm(G-d*np.eye(len(G))) < 1e-9*d
            # P4
            p4['n'] += 1; p4['d1_ne_d2'] += abs(d1-d2) > 1e-3
            rhs = np.linalg.norm(ct(T1)@T2) < 1e-9 and np.linalg.norm(d1*ct(T1)@T1+d2*ct(T2)@T2-d*np.eye(m)) < 1e-9*d
            Tp = np.sqrt(d1)*T1+np.sqrt(d2)*T2; Uc = Tp/np.sqrt(d)
            def proj(T):
                u_, s_, _ = np.linalg.svd(T); k = int((s_ > 1e-9).sum()); return u_[:, :k]@ct(u_[:, :k])
            Q1, Q2 = proj(T1), proj(T2)
            ok = rhs and np.linalg.norm(Uc-U) < 1e-9 and np.linalg.norm(Q1+Q2-np.eye(m)) < 1e-9 and np.linalg.norm(Q1@Q2) < 1e-9 \
                and np.linalg.norm(T1-np.sqrt(d/d1)*Q1@Uc) < 1e-9 and np.linalg.norm(T2-np.sqrt(d/d2)*Q2@Uc) < 1e-9
            p4['fail'] += not ok
            T1p = T1.copy(); T1p[0, 0] += 0.1
            A = joint(A1, A2, T1p, T2); G = ct(A)@A; g = np.trace(G).real/len(G)
            lhs = np.linalg.norm(G-g*np.eye(len(G))) < 1e-6
            rhsp = np.linalg.norm(ct(T1p)@T2) < 1e-6 and np.linalg.norm((lambda D: D-np.trace(D)/m*np.eye(m))(d1*ct(T1p)@T1p+d2*ct(T2)@T2)) < 1e-6
            p3s['pert'] += 1; p3s['pert_fail'] += (lhs or rhsp)
out['pairs_float'] = dict(pairs=len(pairs), satisfy_Hpp=int(q), min_r_qualifying=min(rq), max_r_nonqualifying=max(rn))
out['P2'] = dict(fail=int(p2bad), of=len(pairs)); out['P6'] = dict(nonHpp_pairs=p6n, fail=int(p6bad))
out['P7'] = dict(fail=int(p7bad), of=len(pairs)); out['P3s'] = {k: int(v) for k, v in p3s.items()}; out['P4_struct'] = {k: int(v) for k, v in p4.items()}

# ---- exact part
Hd = np.array([[1, 1], [1, -1]], complex); Dg = np.diag([1, 1j]); S = np.array([[1, 1j], [1j, 1]]); Z = np.diag([1, -1+0j])
I2 = np.eye(2, dtype=complex); P3c = np.roll(np.eye(3, dtype=complex), 1, 0); one = np.array([[1+0j]])
named = {'H': (Hd, 2), 'diag(1,i)': (Dg, 1), '[[1,i],[i,1]]': (S, 2), 'diag(1,-1)': (Z, 1), 'I2': (I2, 1), 'shift3': (P3c, 1), '[1]': (one, 1), '2*diag(1,i)': (2*Dg, 4)}
def Hpp_exact(A1, A2):
    M = np.kron(ct(A1), A2); n = len(M); Zm = n*M-np.trace(M)*np.eye(n)
    nz = np.argwhere(Zm != 0)
    if len(nz) == 0: return False
    i, j = nz[0]; p = Zm[i, j]; qq = np.conj(Zm[j, i])
    return not (abs(p)**2 == abs(qq)**2 and np.array_equal(p*ct(Zm), qq*Zm))
vals = np.array([0, 1, -1, 1j, -1j])
def evalclocks(A1, d1, A2, d2, T1, T2):
    n1, n2, m = len(A1), len(A2), T1.shape[-1]; B = len(T1)
    K1 = np.kron(A1, np.eye(n2)); K2 = np.kron(np.eye(n1), A2); N = n1*n2*m
    A = (np.einsum('ij,bkl->bikjl', K1, T1)+np.einsum('ij,bkl->bikjl', K2, T2)).reshape(B, N, N)
    G = ct(A)@A; g = G[:, 0, 0]
    lhs = (G == g[:, None, None]*np.eye(N)).all((1, 2)) & (g.real > 0)
    X = ct(T1)@T2; D = d1*ct(T1)@T1+d2*ct(T2)@T2; gp = D[:, 0, 0]
    rhs = (X == 0).all((1, 2)) & (D == gp[:, None, None]*np.eye(m)).all((1, 2)) & (gp.real > 0)
    return lhs, rhs, g, gp
def allclocks2():
    idx = np.array(list(itertools.product(range(5), repeat=8)), dtype=np.int8); T = vals[idx]
    return T[:, :4].reshape(-1, 2, 2), T[:, 4:].reshape(-1, 2, 2)
T1a, T2a = allclocks2()
plist = [('diag(1,i)', 'diag(1,-1)'), ('H', 'diag(1,i)'), ('H', '[[1,i],[i,1]]'), ('diag(1,i)', 'shift3'), ('I2', 'shift3'), ('2*diag(1,i)', 'diag(1,-1)'), ('[1]', 'shift3'),
         ('H', 'H'), ('I2', 'H'), ('[1]', '[1]'), ('I2', 'I2'), ('[1]', 'diag(1,i)'), ('H', 'diag(1,-1)'), ('diag(1,i)', 'diag(1,i)')]
ex = []; examples = []; rhs_solutions = []
for a, b in plist:
    (A1, d1), (A2, d2) = named[a], named[b]; assert np.array_equal(ct(A1)@A1, d1*np.eye(len(A1))) and np.array_equal(ct(A2)@A2, d2*np.eye(len(A2)))
    hp = bool(Hpp_exact(A1, A2)); rec = dict(pair=[a, b], d1=d1, d2=d2, Hpp=hp)
    c = dict(n=0, lhs=0, rhs=0, lhs_not_rhs=0, rhs_not_lhs=0, g_mismatch=0)
    for s in range(0, len(T1a), 15625):
        t1, t2 = T1a[s:s+15625], T2a[s:s+15625]; l, r, g, gp = evalclocks(A1, d1, A2, d2, t1, t2)
        c['n'] += len(l); c['lhs'] += int(l.sum()); c['rhs'] += int(r.sum()); c['lhs_not_rhs'] += int((l & ~r).sum()); c['rhs_not_lhs'] += int((r & ~l).sum())
        c['g_mismatch'] += int((l & r & (g != gp)).sum())
        w = np.argwhere(l & ~r)
        if len(w) and not any(e['pair'] == [a, b] for e in examples):
            k = w[0, 0]; examples.append(dict(pair=[a, b], T1=str(t1[k].tolist()), T2=str(t2[k].tolist()), d=float(g[k].real)))
        if hp and d1 != d2:
            for k in np.argwhere(r)[:, 0]: rhs_solutions.append((d1, d2, t1[k], t2[k], gp[k].real))
    rec['m2_exhaustive'] = c
    if hp:
        for m in (3, 4):
            B = 200000; cc = dict(n=0, lhs=0, rhs=0, mismatch=0)
            for s in range(0, B, 10000):
                idx = np.where(rng.random((10000, 2, m, m)) < .6, 0, rng.integers(1, 5, (10000, 2, m, m))); T = vals[idx]
                l, r, g, gp = evalclocks(A1, d1, A2, d2, T[:, 0], T[:, 1])
                cc['n'] += len(l); cc['lhs'] += int(l.sum()); cc['rhs'] += int(r.sum()); cc['mismatch'] += int((l != r).sum())+int((l & r & (g != gp)).sum())
            rec['m%d_random' % m] = cc
    ex.append(rec); print(json.dumps(rec), flush=True)
out['exact_pairs'] = ex; out['outside_Hpp_examples'] = examples
# P4 converse on exact RHS-true clocks with d1 != d2
f = 0; nontriv = 0
for d1, d2, T1, T2, d in rhs_solutions:
    Uc = (np.sqrt(d1)*T1+np.sqrt(d2)*T2)/np.sqrt(d)
    def proj(T):
        u_, s_, _ = np.linalg.svd(T); k = int((s_ > 1e-9).sum()); return u_[:, :k]@ct(u_[:, :k])
    Q1, Q2 = proj(T1), proj(T2); nontriv += 0 < np.linalg.matrix_rank(T1) < 2
    f += not (np.linalg.norm(ct(Uc)@Uc-np.eye(2)) < 1e-9 and np.linalg.norm(Q1+Q2-np.eye(2)) < 1e-9 and np.linalg.norm(Q1@Q2) < 1e-9
              and np.linalg.norm(T1-np.sqrt(d/d1)*Q1@Uc) < 1e-9 and np.linalg.norm(T2-np.sqrt(d/d2)*Q2@Uc) < 1e-9)
out['P4_exact_converse'] = dict(rhs_true_clocks_d1_ne_d2=len(rhs_solutions), both_T_nonzero=int(nontriv), fail=int(f))
# P8 boundary: T1 = 0 on an H'' pair; A=0
A1, A2 = Dg, P3c; T2 = haar(3)*np.sqrt(1.7); A = joint(A1, A2, np.zeros((3, 3)), T2); G = ct(A)@A
out['P8'] = dict(T1_zero_T2_scaled_unitary_lhs=bool(np.linalg.norm(G-1.7*np.eye(18)) < 1e-9),
                 note='1x1 factors, scalar A1, d<=0 covered by exact pairs and LHS/RHS g>0 requirement (T1=T2=0 counted false on both sides)')
s = json.dumps(out, indent=1, default=float)
with open(sys.argv[1], 'x') as fh: fh.write(s)
print(s)
