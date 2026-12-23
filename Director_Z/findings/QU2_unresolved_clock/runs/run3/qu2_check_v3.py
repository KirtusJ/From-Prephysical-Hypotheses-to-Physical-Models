"""QU2 checker. Usage: python3 -B qu2_check.py OUTDIR   (OUTDIR must not exist)

Predicates P1 to P9 are fixed in COMMISSION.md (committed before the first run).
All input data are real. The complex structure J is computed from the step.
"""
import itertools, json, os, sys
import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog

SEED = 20261223
TOL = 1e-9
rng = np.random.default_rng(SEED)


def ring_step(N, signing):
    """G9 Section 7. Basis (x,R)=2x, (x,L)=2x+1. signing 1: -1 on (x,L)->(x-1,L); 2: -1 on (x,L)->(x+1,R)."""
    U = np.zeros((2 * N, 2 * N))
    for x in range(N):
        r, l = 2 * ((x + 1) % N), 2 * ((x - 1) % N) + 1
        U[r, 2 * x] += 1
        U[l, 2 * x] += 1
        U[r, 2 * x + 1] += 1 if signing == 1 else -1
        U[l, 2 * x + 1] += -1 if signing == 1 else 1
    return U / np.sqrt(2)


def polar(U):
    """(J, eigenphases with multiplicity n, isometry Q: C^n -> C^{2n} onto the +i space of J)."""
    K = (U - U.T) / 2
    w, V = np.linalg.eigh(K.T @ K)
    if w.min() < 1e-12:
        return None
    J = K @ V @ np.diag(w ** -0.5) @ V.T
    # i(+) eigenspace of J, then diagonalise U on it
    e, X = np.linalg.eigh(-1j * J)
    P = X[:, e > 0.5]
    lam, Y = np.linalg.eig(P.conj().T @ U @ P)
    Q, _ = np.linalg.qr(P)
    return J, np.sort(np.angle(lam)), Q


def lin(X, J):
    return (X - J @ X @ J) / 2


def anti(X, J):
    return (X + J @ X @ J) / 2


def uniq(a, tol=1e-9):
    a = np.sort(np.asarray(a, float))
    return a[np.concatenate([[True], np.diff(a) > tol])]


def circ(a):
    return np.abs((np.asarray(a) + np.pi) % (2 * np.pi) - np.pi)


def ds_sets(th):
    t = uniq(th)
    D = uniq(circ((t[:, None] - t[None, :]).ravel()))
    S = uniq(circ((t[:, None] + t[None, :]).ravel()))
    return D, S


def separation(D, S):
    return float(np.min(np.abs(D[:, None] - S[None, :])))


def clock(D, S, M):
    """Symmetric probability w on -M..M with w^(s)=0 on S, maximising the least w^(d) on D."""
    t = np.arange(0, M + 1)
    mult = np.where(t == 0, 1.0, 2.0)
    CD, CS = np.cos(np.outer(D, t)) * mult, np.cos(np.outer(S, t)) * mult
    c = np.zeros(M + 2); c[-1] = -1
    Aeq = np.vstack([np.append(mult, 0), np.hstack([CS, np.zeros((len(S), 1))])])
    beq = np.append(1.0, np.zeros(len(S)))
    Aub = np.hstack([-CD, np.ones((len(D), 1))])
    r = linprog(c, A_ub=Aub, b_ub=np.zeros(len(D)), A_eq=Aeq, b_eq=beq,
                bounds=[(1e-6, None)] * (M + 1) + [(None, None)], method="highs")
    if r.status != 0:
        return None, None
    # the solver meets equalities only to about 1e-7: least-norm correction, weights must stay non-negative
    w = r.x[:-1]
    for _ in range(3):
        w = w + np.linalg.pinv(Aeq[:, :-1], rcond=1e-11) @ (beq - Aeq[:, :-1] @ w)
    if w.min() < 0:
        return None, None
    return w, float((CD @ w).min())


def average(X, U, w):
    out = w[0] * X
    P = np.eye(len(U))
    for a in w[1:]:
        P = P @ U
        if a:
            out = out + a * (P.T @ X @ P + P @ X @ P.T)
    return out


def rank_gap(rows):
    s = np.linalg.svd(np.asarray(rows), compute_uv=False)
    r = int((s > 1e-8 * s[0]).sum())
    return r, float(s[r - 1] / s[0]), float(s[r] / s[0]) if r < len(s) else 0.0


def rsym(n):
    A = rng.normal(size=(n, n)); return (A + A.T) / 2


def rstate(n):
    A = rng.normal(size=(n, n)); A = A @ A.T; return A / np.trace(A)


def band_step(phases):
    """Real orthogonal step with the given eigenphases, in a random real basis."""
    n = len(phases); U = np.zeros((2 * n, 2 * n))
    for j, a in enumerate(phases):
        U[2*j:2*j+2, 2*j:2*j+2] = [[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]
    O, _ = np.linalg.qr(rng.normal(size=(2 * n, 2 * n)))
    return O @ U @ O.T


def main(out):
    os.makedirs(out)
    R, ok = {}, {}

    # P1
    rows = []; good = True
    for N in (3, 5, 7, 9, 11):
        U = ring_step(N, 2); J, th, _ = polar(U)
        D, S = ds_sets(th); sep = separation(D, S)
        for M in (20, 40, 80, 160, 320):
            w, z = clock(D, S, M)
            if w is not None and z > 1e-3: break
        a = max(np.abs(average(anti(X, J), U, w)).max() for X in (rsym(2 * N) for _ in range(5)))
        cnt = N * (2 * N + 1)
        iu = np.triu_indices(2 * N)
        sharp, avg = [], []
        for _ in range(cnt + 5):
            X = rsym(2 * N); sharp.append(X[iu]); avg.append(average(X, U, w)[iu])
        r, lo, hi = rank_gap(avg); rs = rank_gap(sharp)[0]
        g = sep > 1e-9 and a < TOL and r == N * N and rs == cnt
        good &= g
        rows.append(dict(N=N, theta_min=th.min(), theta_max=th.max(), separation=sep, window=M, least_multiplier=z,
                         antilinear_left=a, rank=r, expected=N*N, sv_kept=lo, sv_dropped=hi, sharp_rank=rs, ok=bool(g)))
    R["P1"], ok["P1"] = rows, good

    # P2
    rows = []; good = True
    for N in (4, 6, 8):
        J, th, _ = polar(ring_step(N, 2)); D, S = ds_sets(th)
        w, z = clock(D, S, 160); sep = separation(D, S)
        g = sep < 1e-12 and (w is None or z < 1e-9)
        good &= g; rows.append(dict(N=N, separation=sep, best_least_multiplier=z, ok=bool(g)))
    ph = [0.4, 0.5, 1.6]                      # planted: 1.6 - 0.4 ... D has 1.2, 1.1; add 0.6 so that 0.6+0.6 = 1.2
    ph.append(0.6)
    J, th, _ = polar(band_step(ph)); D, S = ds_sets(th); w, z = clock(D, S, 160)
    g = separation(D, S) < 1e-9 and (w is None or z < 1e-9); good &= g
    rows.append(dict(planted=ph, separation=separation(D, S), best_least_multiplier=z, ok=bool(g)))
    R["P2"], ok["P2"] = rows, bool(good)

    # P3
    rows = []; good = True; last = None
    for N in range(3, 12):
        e1 = np.linalg.eigvals(ring_step(N, 1)); ang = np.sort(circ(np.angle(e1)))
        dist = np.minimum(ang, np.pi - ang)
        has = dist.min() < 1e-9; nz = dist[dist > 1e-9].min()
        th = polar(ring_step(N, 2))[1]
        inb = th.min() >= np.pi/4 - 1e-9 and th.max() <= 3*np.pi/4 + 1e-9
        rows.append(dict(N=N, first_has_pm1=bool(has), first_least_nonzero=float(nz), second_in_band=bool(inb)))
        good &= has and inb
    for p in (0, 1):
        s = [r["first_least_nonzero"] for r in rows if r["N"] % 2 == p]
        good &= all(b < a for a, b in zip(s, s[1:]))
    R["P3"], ok["P3"] = rows, bool(good)

    # P4
    worst = 0; errs = []
    for _ in range(200):
        n = int(rng.integers(2, 6)); c = rng.uniform(0.3, np.pi - 0.3); Dl = 10 ** rng.uniform(-4, -1)
        ph = c + Dl * rng.uniform(-0.5, 0.5, n); T = int(rng.integers(2, 200))
        U = band_step(ph); J = polar(U)[0]
        q = rng.normal(size=(2*n, 2*n)); q, _ = np.linalg.qr(q); X = q @ np.diag(rng.uniform(0, 1, 2*n)) @ q.T
        rho = rstate(2 * n); avg = np.zeros_like(X); P = np.eye(2*n)
        for t in range(T):
            avg += P.T @ X @ P / T; P = P @ U
        err = np.linalg.norm(avg - lin(X, J), 2); bound = (1/T + Dl)/np.sin(c) + Dl*T/2
        errs.append(err / bound); worst = max(worst, err / bound)
    R["P4"], ok["P4"] = dict(largest_ratio=worst, median_ratio=float(np.median(errs))), bool(worst <= 1)

    # P5
    rows = []; good = True
    for n1, n2 in ((2, 2), (2, 3)):
        parts = []
        for n in (n1, n2):
            ph = np.sort(rng.uniform(0.9, 1.3, n)); U = band_step(ph); J = polar(U)[0]
            D, S = ds_sets(ph); w, z = clock(D, S, 40)
            I = np.eye(4*n*n); L = np.zeros((4*n*n, 4*n*n))   # superoperator of the averaging
            for k in range(4*n*n):
                L[:, k] = average(I[:, k].reshape(2*n, 2*n), U, w).ravel()
            parts.append((n, U, J, L))
        (a, Ua, Ja, La), (b, Ub, Jb, Lb) = parts
        da, db = 2*a, 2*b
        J1, J2 = np.kron(Ja, np.eye(db)), np.kron(np.eye(da), Jb); K = -J1 @ J2
        def joint(X):
            T4 = X.reshape(da, db, da, db).transpose(0, 2, 1, 3).reshape(da*da, db*db)
            T4 = La @ T4 @ Lb.T
            return T4.reshape(da, da, db, db).transpose(0, 2, 1, 3).reshape(da*db, da*db)
        iu = np.triu_indices(da * db); J_rows, P_rows, comm = [], [], 0
        for _ in range(2*a*a*b*b + 40):
            Y = joint(rsym(da * db)); J_rows.append(Y[iu])
            comm = max(comm, np.abs(Y@J1-J1@Y).max(), np.abs(Y@J2-J2@Y).max())
            P_rows.append(joint(np.kron(rsym(da), rsym(db)))[iu])
        rj, rp = rank_gap(J_rows), rank_gap(P_rows)
        Id = np.eye(da*db)/(da*db); sp, sm = Id + K/(da*db), Id - K/(da*db)
        dprod = max(abs(np.trace((sp-sm) @ np.kron(rsym(da), rsym(db)))) for _ in range(50))
        dK = float(np.trace((sp-sm) @ K))
        # inside K=+1 product effects are complete (complex local tomography)
        Pp = (np.eye(da*db)+K)/2
        rplus = rank_gap([(Pp @ joint(np.kron(rsym(da), rsym(db))) @ Pp)[iu] for _ in range(a*a*b*b+20)])
        g = rj[0] == 2*a*a*b*b and rp[0] == a*a*b*b and rplus[0] == a*a*b*b and comm < TOL and dprod < TOL and abs(dK-2) < TOL
        good &= g
        rows.append(dict(n=(a, b), joint_rank=rj, product_rank=rp, plus_sector_product_rank=rplus, commutator=comm,
                         product_difference=dprod, K_difference=dK, ok=bool(g)))
    R["P5"], ok["P5"] = rows, bool(good)

    # P6
    n = 3; U = band_step([0.9, 1.1, 1.3]); J = polar(U)[0]; d = 2*n
    J1, J2 = np.kron(J, np.eye(d)), np.kron(np.eye(d), J); K = -J1 @ J2; Pp, Pm = (np.eye(d*d)+K)/2, (np.eye(d*d)-K)/2
    m = max(abs(np.trace(K @ np.kron(rstate(d), rstate(d)))) for _ in range(50)); flips = []; gen = 0
    for _ in range(50):
        A = rng.normal(size=(d*d, d*d)); rho = Pp @ A @ A.T @ Pp
        rho = (rho - J1 @ rho @ J1)/2; rho /= np.trace(rho)            # aligned and J-linear
        v = rng.normal(size=d); v /= np.linalg.norm(v); E = np.kron(np.outer(v, v), np.eye(d))
        post = E @ rho @ E; flips.append(np.trace(Pm @ post) / np.trace(post))
        q, _ = np.linalg.qr(rng.normal(size=(d, 3))); E1 = q @ q.T; Lq = np.kron(lin(E1, J), np.eye(d)); E = np.kron(E1, np.eye(d))
        post = E @ rho @ E
        gen = max(gen, abs(np.trace(Pm @ post) - np.trace(rho @ (Lq - Lq @ Lq))))
    g = m < TOL and max(abs(f - 0.5) for f in flips) < TOL and gen < TOL
    R["P6"], ok["P6"] = dict(product_K=m, flip_min=min(flips), flip_max=max(flips), rank3_formula_error=gen), bool(g)

    # P7
    th = polar(ring_step(4, 2))[1]
    q = min((circ(a+b+c+d), (a, b, c, d)) for a, b, c, d in itertools.product(uniq(th), repeat=4))
    # explicit joint effect: J-antilinear on K=+1, fixed by the common step
    U = ring_step(4, 2); J = polar(U)[0]; dd = 8
    J1, J2 = np.kron(J, np.eye(dd)), np.kron(np.eye(dd), J); K = -J1 @ J2; Pp = (np.eye(dd*dd)+K)/2
    V = np.kron(U, U); X = Pp @ rsym(dd*dd) @ Pp; X = (X + J1 @ X @ J1)/2
    for p in range(12):                                             # average over 2^12 steps
        X = (X + V.T @ X @ V)/2; V = V @ V
    U2 = np.kron(U, U); res = np.abs(U2.T @ X @ U2 - X).max(); size = np.abs(X).max()
    R["P7"], ok["P7"] = dict(least_quadruple_sum_mod_2pi=float(q[0]), quadruple=[float(x) for x in q[1]],
                             fixed_component=size, defect=res), bool(q[0] < 1e-9 and size > 1e-3 and res < 1e-9*max(1, 1/size))

    # P8
    rows = []; good = True; c, Dl = 1.0, 0.05; n = 2
    for eps in (1e-3, 3e-3, 1e-2, 3e-2, 1e-1):
        ph = lambda: c + Dl*np.array([-0.5, 0.5])
        Ua, Ub = band_step(ph()), band_step(ph()); Ja, Jb = polar(Ua)[0], polar(Ub)[0]; d = 4
        K = -np.kron(Ja, np.eye(d)) @ np.kron(np.eye(d), Jb); Pp, Pm = (np.eye(16)+K)/2, (np.eye(16)-K)/2
        G = rng.normal(size=(16, 16)); G = G - G.T; G /= np.linalg.norm(G, 2)
        V0 = np.kron(Ua, Ub); V = V0 @ expm(eps * G); e = np.linalg.norm(V - V0, 2)
        r_, R_ = 2*np.sin(Dl/2), 2*min(np.sin(c-Dl/2), np.sin(c+Dl/2)); eta = e/(R_-r_-e)
        X = Pp.copy(); worst = 0
        for t in range(100000):
            X = V @ X
            if t % 7 == 0 or t < 2000: worst = max(worst, np.linalg.norm(Pm @ X, 2))
        # drift of the running product from orthogonality
        g = worst <= 2*eta; good &= g
        rows.append(dict(eps=eps, norm=e, leak_norm=worst, bound=2*eta, leak_probability=worst**2, ok=bool(g)))
    R["P8"], ok["P8"] = rows, bool(good)

    # P9
    pa, pb = 1.0 + np.array([-0.02, 0.01]), 1.0 + np.array([-0.015, 0.02]); Om = np.array([1.99, 2.01])
    Ua, Ub, U0 = band_step(pa), band_step(pb), band_step(Om)
    Ja, Jb, J0 = (polar(u)[0] for u in (Ua, Ub, U0)); d = 4
    J1, J2 = np.kron(Ja, np.eye(d)), np.kron(np.eye(d), Jb); K = -J1 @ J2; Pp, Pm = (np.eye(16)+K)/2, (np.eye(16)-K)/2
    sums = (pa[:, None]+pb[None, :]).ravel(); dif = (pa[:, None]-pb[None, :]).ravel()
    Dp = uniq(circ((sums[:, None]-Om[None, :]).ravel()))
    Sp = uniq(circ(np.concatenate([(sums[:, None]+Om[None, :]).ravel(), (dif[:, None]-Om[None, :]).ravel(), (dif[:, None]+Om[None, :]).ravel()])))
    for M in (60, 120, 240, 480, 960):
        w, z = clock(Dp, Sp, M)
        if w is not None and z > 1e-3: break
    V = np.kron(Ua, Ub); W = rng.normal(size=(16, 4)); out_ = w[0]*W; A, B = np.eye(16), np.eye(4)
    for a in w[1:]:
        A, B = A @ V, B @ U0; out_ = out_ + a*(A.T @ W @ B + A @ W @ B.T)
    q1, q2, q3 = np.abs(Pm @ out_).max(), np.abs(J1 @ out_ - out_ @ J0).max(), np.abs(out_).max()
    R["P9"], ok["P9"] = dict(least_multiplier=z, minus_part=q1, nonlinearity=q2, size=q3), bool(q1 < TOL and q2 < TOL and q3 > 1e-2)

    # numbers used in the note
    R["numbers"] = dict(pair_phase_2mc2_over_h_Hz_electron=2*0.51099895e6*1.602176634e-19/6.62607015e-34)
    with open(os.path.join(out, "qu2_results.json"), "x") as f:
        json.dump(dict(seed=SEED, predicates=ok, results=R), f, indent=1, default=float)
    for k in ok: print(k, "PASS" if ok[k] else "FAIL")
    return 0 if all(ok.values()) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
