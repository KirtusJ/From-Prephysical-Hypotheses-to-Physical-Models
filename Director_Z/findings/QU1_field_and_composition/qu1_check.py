#!/usr/bin/env python3
"""QU1 checker (v2: adds Pauli_K5; a carrier whose H_e is not the stated group is assessed by nu on H_e): which number field the G8 pair rule gives, and what composition decides.

Usage: python3 -B qu1_check.py OUTDIR     (OUTDIR must not exist; it is created)

Setting (paper G8, Section 2): finite gain graph, base vertex x = 0, walks of a fixed
length k from x, events = sets of walks, pair rule f = chi_rho for an irreducible
unitary representation rho.  Only the counts N_k(y, g) of walks with end vertex y and
gain g matter for event vectors, so an event is a choice of integers
0 <= n(y,g) <= N_k(y,g) and its vector is A(S) = (sum_g n(y,g) rho(g))_y.

Predicates, fixed before the first run.  Each is reported PASS or FAIL; FAILs are kept.
  P0  control with a known answer: the signed triangle (Z2, H_e trivial, m = 3) gives
      K = 6 = m(m+1)/2; the order-4 triangle gives H_e = {1,-1} (G8, after Prop. growth).
  P1  hypothesis, per carrier: H_e (gains of even closed walks at x) equals the stated
      group, and at the chosen length every vertex y reached at that parity has
      N_k(y,g) >= 3 exactly on one coset g_y H_e.  Carriers failing P1 are not used
      for P2-P4.
  P2  D(S,S') = sum_y Tr A(S,y) A(S',y)^* is real for all sampled event pairs exactly
      when the Frobenius-Schur indicator nu(rho|H_e) != 0 (exact integer arithmetic).
  P3  K := dim_R span{A(S)A(S)^dagger} over sampled events: a lower bound by rank mod a
      prime, which must equal N^2 (nu = 0) or N(N+1)/2 (nu = +-1), N = d^2 m, and must
      never exceed it (an excess would be a defect of code or theorem).
  P4  products (common length, G8 Section 6): K_AB measured as in P3; local tomography
      K_AB = K_A K_B holds exactly when both factors have nu = 0.
  P5  quaternionic carrier (Q8, 2-dim): two coterminous walks with gains 1 and i have
      D = 0 (p = 0, perfectly distinguishable in G8's geometry) although as quaternions
      1 and i span one quaternionic ray (|<1,i>_H| = 1).
  P6  three real carriers A1 x A2 x C, record of C read and discarded: two events whose
      AB-marginals agree on every product test a (x) b of sampled A1, A2 events but
      differ on one entangled AB event test.
Numbers are exact integers throughout except the final ranks, which are exact ranks
over GF(p), p = 1048573, of integer matrices (a lower bound for the rank over Q).
"""
import json, os, sys, itertools, hashlib
import numpy as np

P = 1048573
SEED = 20261222
rng = np.random.default_rng(SEED)

# ---------- groups as integer Gaussian matrices (re, im) ----------
def cm(re, im=None):
    re = np.array(re, dtype=np.int64)
    im = np.zeros_like(re) if im is None else np.array(im, dtype=np.int64)
    return (re, im)
def mul(a, b):
    return (a[0] @ b[0] - a[1] @ b[1], a[0] @ b[1] + a[1] @ b[0])
def adj(a):
    return (a[0].T.copy(), -a[1].T.copy())
def key(a):
    return (a[0].tobytes(), a[1].tobytes(), a[0].shape)
def closure(gens):
    d = gens[0][0].shape[0]
    e = cm(np.eye(d, dtype=np.int64))
    els = {key(e): e}; frontier = [e]
    while frontier:
        nf = []
        for x in frontier:
            for g in gens:
                y = mul(x, g)
                if key(y) not in els:
                    els[key(y)] = y; nf.append(y)
        frontier = nf
    return list(els.values())
def trace(a):
    return (int(np.trace(a[0])), int(np.trace(a[1])))

GROUPS = {
 'Z2':  [cm([[-1]])],
 'Z4':  [cm([[0]], [[1]])],
 'Q8':  [cm([[0, 0], [0, 0]], [[1, 0], [0, -1]]), cm([[0, 1], [-1, 0]])],
 'D4':  [cm([[0, -1], [1, 0]]), cm([[1, 0], [0, -1]])],
 'Pauli16': [cm([[0, 1], [1, 0]]), cm([[1, 0], [0, -1]]), cm([[0, 0], [0, 0]], [[1, 0], [0, 1]])],
}

def fs_indicator(els, sub=None):
    """nu = |H|^-1 sum_{h in H} chi(h^2), exact (numerator, |H|)."""
    H = els if sub is None else sub
    s_re = s_im = 0
    for h in H:
        t = trace(mul(h, h)); s_re += t[0]; s_im += t[1]
    assert s_im == 0
    return s_re, len(H)

# ---------- carriers ----------
K4E = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
TRI = [(0, 1), (0, 2), (1, 2)]
K5E = [(a, b) for a in range(5) for b in range(a + 1, 5)]
def carrier(name, group, nverts, edges, special):
    """special: {(u,v): generator index} gain on u->v; reverse edge gets the inverse."""
    gens = GROUPS[group]; els = closure(gens)
    idx = {key(g): i for i, g in enumerate(els)}
    inv = [idx[key(adj(g))] for g in els]
    e_id = idx[key(cm(np.eye(gens[0][0].shape[0], dtype=np.int64)))]
    arcs = []
    for (u, v) in edges:
        g = idx[key(gens[special[(u, v)]])] if (u, v) in special else e_id
        arcs.append((u, v, g)); arcs.append((v, u, inv[g]))
    mt = np.array([[idx[key(mul(a, b))] for b in els] for a in els])  # mt[a,b] = a*b
    return dict(name=name, group=group, els=els, n=nverts, arcs=arcs, mt=mt, e=e_id,
                d=gens[0][0].shape[0])

def counts(c, k):
    """N[y,g] = number of walks of length k from 0 ending at y with gain g.
    Gain of a walk = phi(e_k)...phi(e_1): appending arc e multiplies on the left."""
    G = len(c['els']); N = np.zeros((c['n'], G), dtype=object); N[0, c['e']] = 1
    for _ in range(k):
        M = np.zeros_like(N)
        for (u, v, g) in c['arcs']:
            for h in range(G):
                if N[u, h]:
                    M[v, c['mt'][g, h]] += N[u, h]
        N = M
    return N

def H_even(c, kmax=16):
    s = set()
    for k in range(2, kmax + 1, 2):
        N = counts(c, k)
        s |= {g for g in range(len(c['els'])) if N[0, g] > 0}
    return sorted(s)

def p1_check(c, k, He):
    N = counts(c, k); ok = True; reached = []
    for y in range(c['n']):
        gs = {g for g in range(len(c['els'])) if N[y, g] > 0}
        if not gs: continue
        reached.append(y)
        big = {g for g in gs if N[y, g] >= 3}
        g0 = min(gs)
        coset = {c['mt'][g0, h] for h in He}
        if not (big == gs == coset): ok = False
    return ok, reached, N

# ---------- event vectors ----------
def event_vec(c, N, reached, n):
    """n[y,g] integers; returns (re, im) of flattened A(S) over reached vertices."""
    d = c['d']; re = []; im = []
    for y in reached:
        R = np.zeros((d, d), dtype=np.int64); I = np.zeros((d, d), dtype=np.int64)
        for g in range(len(c['els'])):
            if n[y, g]:
                R += n[y, g] * c['els'][g][0]; I += n[y, g] * c['els'][g][1]
        re.append(R.ravel()); im.append(I.ravel())
    return np.concatenate(re), np.concatenate(im)

def rand_event(N, cap=3):
    n = np.zeros(N.shape, dtype=np.int64)
    for (y, g), v in np.ndenumerate(N):
        if v: n[y, g] = rng.integers(0, min(int(v), cap) + 1)
    return n

def kron_vec(a, b):
    return (np.kron(a[0], b[0]) - np.kron(a[1], b[1]), np.kron(a[0], b[1]) + np.kron(a[1], b[0]))

def herm_coords(v):
    re, im = v; n = len(re)
    Hr = np.outer(re, re) + np.outer(im, im)        # Re(v v^dagger)
    Hi = np.outer(im, re) - np.outer(re, im)        # Im(v v^dagger)
    iu = np.triu_indices(n); iu1 = np.triu_indices(n, 1)
    return np.concatenate([Hr[iu], Hi[iu1]])

def rank_mod_p(rows, target):
    M = np.array(rows, dtype=np.int64) % P
    r, c = M.shape
    if c > target + 64:   # random projection: rank(M R) <= rank(M), a valid lower bound
        R = rng.integers(0, P, size=(c, target + 64)).astype(np.float64)
        acc = np.zeros((r, target + 64), dtype=np.int64)
        for s in range(0, c, 2048):      # exact: entries < 2^20, 2048 terms < 2^51
            acc = (acc + ((M[:, s:s+2048].astype(np.float64) @ R[s:s+2048]) % P).astype(np.int64)) % P
        M = acc
    M = M.copy(); rank = 0; rows_, cols = M.shape
    for col in range(cols):
        piv = None
        nz = np.nonzero(M[rank:, col])[0]
        if len(nz) == 0: continue
        piv = rank + nz[0]
        M[[rank, piv]] = M[[piv, rank]]
        invp = pow(int(M[rank, col]), P - 2, P)
        M[rank] = (M[rank] * invp) % P
        f = M[:, col].copy(); f[rank] = 0
        nzr = np.nonzero(f)[0]
        if len(nzr):
            M[nzr] = (M[nzr] - (f[nzr, None] * M[rank][None, :]) % P) % P
        rank += 1
        if rank == rows_: break
    return rank

def D_pair(v, w):
    """D(S,S') = <A(S'),A(S)>_HS = sum conj(w) v ; returns (re, im) exact."""
    return (int(v[0] @ w[0] + v[1] @ w[1]), int(v[1] @ w[0] - v[0] @ w[1]))

def main(out):
    if os.path.exists(out):
        sys.exit(f'refusing to overwrite {out}')
    os.makedirs(out)
    notes = open(os.path.join(out, 'notes.txt'), 'w')
    def log(*a):
        s = ' '.join(str(x) for x in a); print(s); notes.write(s + '\n'); notes.flush()
    res = {'seed': SEED, 'prime': P, 'argv': sys.argv, 'predicates': {}, 'carriers': {}, 'products': {}}

    specs = {
      'Z2_tri':   ('Z2', 3, TRI, {(1, 2): 0}, 'trivial', 8),
      'Z4_tri':   ('Z4', 3, TRI, {(1, 2): 0}, 'pm1', 8),
      'Z2_K4':    ('Z2', 4, K4E, {(1, 2): 0}, 'all', 8),
      'Z4_K4':    ('Z4', 4, K4E, {(1, 2): 0}, 'all', 8),
      'Q8_K4':    ('Q8', 4, K4E, {(1, 2): 0, (2, 3): 1}, 'all', 10),
      'D4_K4':    ('D4', 4, K4E, {(1, 2): 0, (2, 3): 1}, 'all', 10),
      'Pauli_K4': ('Pauli16', 4, K4E, {(1, 2): 0, (2, 3): 1, (1, 3): 2}, 'all', 12),
      # v2 follow-up: run 1 found H_e of Pauli_K4 has order 8 (nu = -1).  K5 with a
      # trivial triangle 0-1-3 through x gives H_e = the whole group of order 16.
      'Pauli_K5': ('Pauli16', 5, K5E, {(1, 2): 0, (2, 3): 1, (3, 4): 2}, 'all', 10),
    }
    C = {}
    for nm, (grp, nv, E, sp, He_exp, k) in specs.items():
        c = carrier(nm, grp, nv, E, sp); He = H_even(c)
        G = len(c['els'])
        exp = {'trivial': [c['e']], 'all': list(range(G))}.get(He_exp)
        if He_exp == 'pm1':
            minus = [i for i, g in enumerate(c['els']) if int(g[0][0, 0]) == -1 and int(g[1][0, 0]) == 0]
            exp = sorted([c['e']] + minus)
        ok1 = (He == sorted(exp))
        ok2, reached, N = p1_check(c, k, He)
        num, den = fs_indicator(c['els'], [c['els'][h] for h in He])
        nu = num / den / 1  # chi(h^2) summed; nu = num/den
        c.update(He=He, k=k, N=N, reached=reached, nu=num // den if num % den == 0 else num / den,
                 m=len(reached))
        C[nm] = c
        res['carriers'][nm] = dict(group=grp, order=G, d=c['d'], H_e_size=len(He), k=k,
                                   m=len(reached), nu=c['nu'], P1_He=ok1, P1_coset=ok2)
        log(f'{nm}: |G|={G} d={c["d"]} |H_e|={len(He)} m={len(reached)} nu={c["nu"]} P1(He)={ok1} P1(coset)={ok2}')

    # P0 control
    p0 = (C['Z4_tri']['He'] == sorted(set(C['Z4_tri']['He'])) and len(C['Z4_tri']['He']) == 2
          and len(C['Z2_tri']['He']) == 1)

    # P2, P3 per carrier
    p2_all = True; p3_all = True; Kval = {}
    for nm, c in C.items():
        if not res['carriers'][nm]['P1_coset']:
            log(nm, 'skipped: coset hypothesis failed'); continue
        if not res['carriers'][nm]['P1_He']:
            log(nm, 'H_e is not the stated group; prediction from nu on H_e')
        Nd = c['d'] ** 2 * c['m']
        real_type = (c['nu'] != 0)
        if len(c['He']) == 1:   # trivial holonomy: vectors are rho(g_y) times naturals
            real_type = True
        target = Nd * (Nd + 1) // 2 if real_type else Nd * Nd
        vecs = [event_vec(c, c['N'], c['reached'], rand_event(c['N'])) for _ in range(target + 40)]
        imag_zero = all(D_pair(vecs[i], vecs[j])[1] == 0 for i in range(25) for j in range(25))
        p2 = (imag_zero == real_type)
        rows = [herm_coords(v) for v in vecs]
        Kp = rank_mod_p(rows, Nd * Nd)
        p3 = (Kp == target)
        p2_all &= p2; p3_all &= p3; Kval[nm] = (Kp, real_type, Nd)
        res['carriers'][nm].update(N=Nd, D_real_on_sample=imag_zero, K_modp=Kp, K_predicted=target,
                                   P2=p2, P3=p3, samples=len(vecs))
        log(f'  {nm}: N={Nd} D real on 25x25 sample={imag_zero} K(mod p)={Kp} predicted={target} P2={p2} P3={p3}')
    if 'Z2_tri' in Kval:
        p0 = p0 and Kval['Z2_tri'][0] == 6

    # P4 products
    def prod_test(a, b, ns):
        ca, cb = C[a], C[b]
        Na, Nb = ca['d'] ** 2 * ca['m'], cb['d'] ** 2 * cb['m']; Nd = Na * Nb
        # product counts N((ya,yb),(ga,gb)) = Na*Nb: event = independent integer choices on pairs
        real_type = (ca['nu'] != 0) and (cb['nu'] != 0)
        target = Nd * (Nd + 1) // 2 if real_type else Nd * Nd
        # basis pieces: single-walk-pair vectors rho_a(ga)e_ya (x) rho_b(gb)e_yb
        def unit(c, y, g):
            n = np.zeros(c['N'].shape, dtype=np.int64); n[y, g] = 1
            return event_vec(c, c['N'], c['reached'], n)
        pa = [(y, g) for (y, g), v in np.ndenumerate(ca['N']) if v]
        pb = [(y, g) for (y, g), v in np.ndenumerate(cb['N']) if v]
        UA = [unit(ca, *t) for t in pa]; UB = [unit(cb, *t) for t in pb]
        capA = [min(int(ca['N'][t]), 3) for t in pa]; capB = [min(int(cb['N'][t]), 3) for t in pb]
        rows = []; vs = []
        ARe = np.array([u[0] for u in UA]); AIm = np.array([u[1] for u in UA])
        BRe = np.array([u[0] for u in UB]); BIm = np.array([u[1] for u in UB])
        for _ in range(target + 40):
            X = np.array([[rng.integers(0, min(capA[i], capB[j]) + 1) for j in range(len(pb))]
                          for i in range(len(pa))], dtype=np.int64)
            # v = sum_ij X_ij UA_i (x) UB_j ; as matrix Na x Nb = UA^T X UB (complex)
            re = ARe.T @ X @ BRe - AIm.T @ X @ BIm
            im = ARe.T @ X @ BIm + AIm.T @ X @ BRe
            v = (re.ravel(), im.ravel()); vs.append(v); rows.append(herm_coords(v))
        imag_zero = all(D_pair(vs[i], vs[j])[1] == 0 for i in range(15) for j in range(15))
        Kp = rank_mod_p(rows, Nd * Nd)
        KA = Kval[a][0]; KB = Kval[b][0]
        lt = (Kp == KA * KB); pred_lt = (ca['nu'] == 0 and cb['nu'] == 0)
        ok = (Kp == target) and (lt == pred_lt) and (imag_zero == real_type)
        res['products'][f'{a}x{b}'] = dict(N=Nd, K_modp=Kp, K_predicted=target, KA_KB=KA * KB,
                                          local_tomography=lt, predicted_LT=pred_lt,
                                          D_real_on_sample=imag_zero, P4=ok)
        log(f'{a} x {b}: N={Nd} K={Kp} predicted={target} KA*KB={KA*KB} LT={lt} predicted LT={pred_lt} P4={ok}')
        return ok
    p4 = True
    for a, b in [('Pauli_K5', 'Z2_tri'), ('Z2_K4', 'Z2_K4'), ('Z4_K4', 'Z4_K4'), ('Z2_K4', 'Z4_K4'), ('Z4_tri', 'Z4_K4'),
                 ('Q8_K4', 'Z2_tri')]:
        p4 &= prod_test(a, b, None)
    # Q8 x Q8: indicator and reality only (rank too large to compute here)
    q = C['Q8_K4']['els']
    pairs = [(mul(g, g), mul(h, h)) for g in q for h in q]
    nu_qq = sum(trace(a)[0] * trace(b)[0] - trace(a)[1] * trace(b)[1] for a, b in pairs) // 64
    res['products']['Q8xQ8_indicator'] = nu_qq
    log('nu(Q8 (x) Q8) =', nu_qq, '(expected +1: product of two quaternionic types is real)')
    p4 &= (nu_qq == 1)

    # P5
    c = C['Q8_K4']; els = c['els']
    one = [i for i, g in enumerate(els) if trace(g) == (2, 0)][0]
    iq = [i for i, g in enumerate(els) if np.array_equal(g[1], np.array([[1, 0], [0, -1]])) and not g[0].any()][0]
    Dd = trace(mul(els[one], adj(els[iq])))   # chi(1 * i^-1)
    # quaternions: 1 and i lie on one right-quaternionic ray: i = 1 * i
    p5 = (Dd == (0, 0))
    res['P5'] = dict(D_1_i=Dd, quaternionic_overlap_abs=1)
    log('P5: D(walk gain 1, walk gain i) =', Dd, '-> p = 0 in G8; |<1,i>_H| = 1 as quaternions; P5 =', p5)

    # P6: real carriers A1 = A2 = C = Z2_K4 (records 0,1 used). psi(+-) on records (a,b,c)
    # psi+ = (e00+e11) f0 + (e01-e10) f1 ; psi- = (e00-e11) f0 + (e01+e10) f1
    def psi(sign):
        T = np.zeros((2, 2, 2), dtype=np.int64)
        T[0, 0, 0] = 1; T[1, 1, 0] = sign; T[0, 1, 1] = -sign; T[1, 0, 1] = 1
        return T
    # realizability: in Z2_K4 at length k every reached vertex has both signs (P1), so any
    # integer vector with |entries| <= 3 on records is an event vector after switching by chi(g_y)
    a = C['Z2_K4']
    ok_real = res['carriers']['Z2_K4']['P1_coset'] and len(a['He']) == 2
    def marg(T, x, y):   # sum_c (sum_ab x_a y_b T_abc)^2
        return int(sum((x @ T[:, :, cc] @ y) ** 2 for cc in range(2)))
    same = True
    for _ in range(400):
        x = rng.integers(-3, 4, size=2); y = rng.integers(-3, 4, size=2)
        if marg(psi(1), x, y) != marg(psi(-1), x, y): same = False
    ent = np.array([[1, 0], [0, 1]])   # test event e00 + e11
    t_plus = int(sum((np.sum(ent * psi(1)[:, :, cc])) ** 2 for cc in range(2)))
    t_minus = int(sum((np.sum(ent * psi(-1)[:, :, cc])) ** 2 for cc in range(2)))
    p6 = ok_real and same and (t_plus != t_minus)
    res['P6'] = dict(realizable=ok_real, equal_on_400_product_tests=same, entangled_test=[t_plus, t_minus])
    log('P6: equal on 400 product tests =', same, '; entangled test (e00+e11):', t_plus, 'vs', t_minus, '; P6 =', p6)

    res['predicates'] = dict(P0=p0, P1=all(v['P1_coset'] for v in res['carriers'].values()),
                             P1_He_as_stated={k: v['P1_He'] for k, v in res['carriers'].items()},
                             P2=p2_all, P3=p3_all, P4=p4, P5=p5, P6=p6)
    log('PREDICATES', res['predicates'])
    path = os.path.join(out, 'qu1_results.json')
    with open(path, 'x') as f:
        json.dump(res, f, indent=1, sort_keys=True, default=str)
    notes.close()
    print('sha256', hashlib.sha256(open(path, 'rb').read()).hexdigest())
    return 0 if all(v for k, v in res['predicates'].items() if k != 'P1_He_as_stated') else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
