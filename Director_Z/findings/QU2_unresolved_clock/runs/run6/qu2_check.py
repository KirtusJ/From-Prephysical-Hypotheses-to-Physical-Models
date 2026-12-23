"""QU2 checker. Usage: python3 -B qu2_check.py OUTDIR   (OUTDIR must not exist)

Predicates P1 to P9 are fixed in COMMISSION.md (committed before the first run), P10 to P14 in its
addendum (committed before run 4), P15 to P17 in its second addendum (committed before run 6).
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

    worst_p4 = worst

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

    # P10 (same instances as P4: the P4 bound divided by 2)
    R["P10"], ok["P10"] = dict(largest_ratio=2*worst_p4), bool(2*worst_p4 <= 1)

    # P11
    def lin2(X, J1, J2):
        Y = (X - J1 @ X @ J1)/2
        return (Y - J2 @ Y @ J2)/2
    ratio = 0
    def window(X, U1, U2, T1, T2):
        X = sum(np.linalg.matrix_power(U1, t).T @ X @ np.linalg.matrix_power(U1, t) for t in range(T1))/T1
        return sum(np.linalg.matrix_power(U2, t).T @ X @ np.linalg.matrix_power(U2, t) for t in range(T2))/T2
    for _ in range(50):
        be, us, js, ts = 0, [], [], []
        for _ in range(2):
            c = rng.uniform(0.4, np.pi-0.4); Dl = 10**rng.uniform(-4, -1.5); T = int(rng.integers(5, 40))
            u = band_step(c + Dl*np.array([-0.5, 0.5])); us.append(u); js.append(polar(u)[0]); ts.append(T)
            be += ((1/T+Dl)/np.sin(c) + Dl*T/2)/2
        I4 = np.eye(4); A1, A2 = np.kron(us[0], I4), np.kron(I4, us[1]); j1, j2 = np.kron(js[0], I4), np.kron(I4, js[1])
        q, _ = np.linalg.qr(rng.normal(size=(16, 16))); X = q @ np.diag(rng.uniform(0, 1, 16)) @ q.T
        ratio = max(ratio, np.linalg.norm(window(X, A1, A2, *ts) - lin2(X, j1, j2), 2)/be)
    c, Dl = 1.0, 1e-6; T = int(np.sqrt(2/(Dl*np.sin(c))))
    def cell(p):                       # eigenbasis: vectors u1, J u1, u2, J u2
        U = np.zeros((4, 4))
        for j, a in enumerate(p): U[2*j:2*j+2, 2*j:2*j+2] = [[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]
        return U
    U = cell(c + Dl*np.array([-0.5, 0.5])); real = lambda M: np.kron(M.real, np.eye(2)) + np.kron(M.imag, np.array([[0., -1], [1, 0]]))
    sx, sy = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]])
    def avg1(X):
        out, P = np.zeros_like(X), np.eye(4)
        for _ in range(T): out += P.T @ X @ P/T; P = P @ U
        return out
    # aligned maximally entangled vector (u1 u1 + u2 u2) in the K=+1 space
    e = np.eye(4); J = real(np.array([[1j, 0], [0, 1j]]))
    psi = sum(np.kron(e[2*j], e[2*j]) - np.kron(J @ e[2*j], J @ e[2*j]) for j in (0, 1)); psi /= np.linalg.norm(psi)
    A = [avg1(real(sx)), avg1(real(sy))]; B = [avg1(real((sx-sy)/np.sqrt(2))), avg1(real((sx+sy)/np.sqrt(2)))]
    ex = lambda a, b: psi @ np.kron(a, b) @ psi
    ch = abs(ex(A[0], B[0]) + ex(A[0], B[1]) + ex(A[1], B[0]) - ex(A[1], B[1]))
    R["P11"], ok["P11"] = dict(largest_ratio=ratio, window=T, chsh=ch, quantum=2*np.sqrt(2)), bool(ratio <= 1 and ch >= 2.82)

    # P12
    j2 = np.array([[0., -1], [1, 0]]); I2 = np.eye(2)
    def three(phs):
        us = [cell(p) if len(p) == 2 else np.cos(p[0])*I2 + np.sin(p[0])*j2 for p in phs]
        d = len(us[0]); Id = np.eye(d); Jd = np.kron(np.eye(d//2), j2)
        kr = lambda a, b, c: np.kron(a, np.kron(b, c))
        V0 = kr(*us); K12, K13 = -kr(Jd, Jd, Id), -kr(Jd, Id, Jd); N3 = d**3
        return V0, (np.eye(N3)+K12) @ (np.eye(N3)+K13)/4
    rows = []; good = True; c, Dl, m = 1.0, 0.02, 3
    for eps in (1e-3, 1e-2, 5e-2):
        V0, Pa = three([c + Dl*np.array([-0.5, 0.5])]*3); G = rng.normal(size=V0.shape); G = G-G.T; G /= np.linalg.norm(G, 2)
        V = V0 @ expm(eps*G); e_ = np.linalg.norm(V-V0, 2)
        dm = 2*min(abs(np.sin(j*c)) for j in range(1, m)) - 4*np.sin(m*Dl/4); bound = 8*e_**2/(dm-e_)**2
        X = Pa.copy(); Po = np.eye(len(V0))-Pa; w_ = 0
        for t in range(20000):
            X = V @ X
            if t < 500 or t % 23 == 0: w_ = max(w_, np.linalg.norm(Po @ X, 2)**2)
        g = e_ < dm/2 and w_ <= bound; good &= g
        rows.append(dict(eps=eps, delta3=dm, leak_probability=w_, bound=bound, ok=bool(g)))
    V0, Pa = three([[np.pi/2]]*3); Z = np.diag([1., -1]); G = np.kron(Z, np.kron(Z, j2)); V = V0 @ expm(0.01*G)
    X = Pa.copy(); w_ = 0
    for t in range(200):
        X = V @ X; w_ = max(w_, np.linalg.norm((np.eye(8)-Pa) @ X, 2)**2)
    good &= w_ > 0.99; rows.append(dict(control_c="pi/2", leak_probability=w_))
    R["P12"], ok["P12"] = rows, bool(good)

    # P13
    a = 1.0; u = np.cos(a)*I2 + np.sin(a)*j2; U = np.kron(u, u); G = np.kron(Z, j2); K = -np.kron(j2, j2); Pp, Pm = (np.eye(4)+K)/2, (np.eye(4)-K)/2
    X = Pp.copy(); w_ = 0; kick = expm(0.01*G); Ut = np.eye(4)
    for t in range(200):
        X = U @ Ut @ kick @ Ut.T @ X; Ut = U @ Ut; w_ = max(w_, np.linalg.norm(Pm @ X, 2)**2)
    R["P13"], ok["P13"] = dict(leak_probability=w_), bool(w_ > 0.99)

    # P14
    best = 0
    for d in (0.1, 0.3, 0.4, 0.7, 1.0, 1.4):
        t = np.arange(0, 401); mult = np.where(t == 0, 1., 2.)
        S = uniq(circ([2*d, 3*d, 4*d]))
        r = linprog(-np.cos(d*t)*mult, A_eq=np.vstack([mult, np.cos(np.outer(S, t))*mult]), b_eq=np.append(1., 0*S), bounds=(0, None), method="highs")
        best = max(best, -r.fun)
    R["P14"], ok["P14"] = dict(largest_multiplier=best, cap=1/np.sqrt(2)), bool(best <= 1/np.sqrt(2) + 1e-6)

    # P15
    def on(op, i, dims):
        M = np.eye(1)
        for k, d in enumerate(dims): M = np.kron(M, op if k == i else np.eye(d))
        return M
    dims = [4, 2, 2]; Js = [np.kron(np.eye(d//2), j2) for d in dims]; JJ = [on(Js[i], i, dims) for i in range(3)]
    N3 = 16; Kab, Kac = -JJ[0] @ JJ[1], -JJ[0] @ JJ[2]; dev = 0; runs = 0
    for _ in range(100):
        rho = np.zeros((N3, N3))
        for p in rng.dirichlet([1, 1, 1]): rho += p*np.kron(np.kron(rstate(4), rstate(2)), rstate(2))
        for _ in range(6):                                 # next part and record depend on the last outcome
            i = int(rng.integers(3)); A = rng.normal(size=(dims[i], dims[i])); A /= np.linalg.norm(A, 2)
            w_, V_ = np.linalg.eigh(np.eye(dims[i]) - A.T @ A); B = V_ @ np.diag(np.sqrt(np.clip(w_, 0, None))) @ V_.T
            Ma, Mb = on(A, i, dims), on(B, i, dims); pa_ = np.trace(Ma @ rho @ Ma.T)/np.trace(rho)
            M = Ma if rng.random() < pa_ else Mb
            rho = M @ rho @ M.T; rho /= np.trace(rho)
        for s1 in (1, -1):
            for s2 in (1, -1):
                q_ = np.trace((np.eye(N3)+s1*Kab) @ (np.eye(N3)+s2*Kac) @ rho)/4; dev = max(dev, abs(q_-0.25))
        runs += 1
    R["P15"], ok["P15"] = dict(runs=runs, largest_deviation=dev), bool(dev < TOL)

    # P16
    def rot(a): return np.cos(a)*I2 + np.sin(a)*j2
    rows = []; good = True
    for trial in range(20):
        c = np.pi/2 if trial % 4 == 0 else rng.uniform(0.5, np.pi-0.5); Dl = 0.02; f = lambda: c + Dl*np.array([-0.5, 0.5])
        U12 = np.kron(cell(f()), cell(f())); U0 = cell(2*c + Dl*rng.uniform(-1, 1, 2)); V0 = np.zeros((20, 20)); V0[:16, :16] = U12; V0[16:, 16:] = U0
        Jd = np.kron(I2, j2); K = -np.kron(Jd, Jd); Pmin = np.zeros((20, 20)); Pmin[:16, :16] = (np.eye(16)-K)/2; Pone = np.diag([0.]*16+[1.]*4)
        G = np.zeros((20, 20)); W = rng.normal(size=(16, 4)); G[:16, 16:] = W; G[16:, :16] = -W.T; G /= np.linalg.norm(G, 2)
        V = V0 @ expm(0.02*G); e_ = np.linalg.norm(V-V0, 2); r_ = 2*np.sin(Dl/2)
        dd_ = 2*min(np.sin(c-Dl/2), np.sin(c+Dl/2)) - r_; eta = e_/(dd_-e_); X = Pmin.copy(); w_ = 0
        for t in range(5000):
            X = V @ X; w_ = max(w_, np.linalg.norm(Pone @ X, 2)**2)
        g = e_ < dd_/2 and w_ <= 4*eta**2; good &= g; rows.append(w_/(4*eta**2))
    R["P16"], ok["P16"] = dict(largest_ratio=max(rows), couplings=len(rows)), bool(good)

    # P17. One-plane parts (n=1). Space of a contact (1,j): (E1 x Ej) + E0, spectator carried along.
    def contact(c, g, W):
        V0 = np.zeros((6, 6)); V0[:4, :4] = np.kron(rot(c), rot(c)); V0[4:, 4:] = rot(2*c)
        G = np.zeros((6, 6)); G[:4, 4:] = W; G[4:, :4] = -W.T; V = V0 @ expm(g*G)
        # slow part of W by averaging over the common period structure: solve the fixed-point projection exactly
        L = np.kron(V0[:4, :4], V0[4:, 4:]) - np.eye(8)
        u_, s_, vt = np.linalg.svd(L); Nl = vt[s_ < 1e-9]; Wb = (Nl.T @ (Nl @ W.ravel())).reshape(4, 2)
        k = np.linalg.norm(Wb, 2); T = int(round(np.pi/(2*g*k))); return np.linalg.matrix_power(V, T)
    refl = np.diag([1., -1.])
    def run(rho, VT, spect):                                # rho on (E1 x Ej) x spect; returns state, failure weight
        S = np.eye(spect); two = np.kron(np.eye(6)[:4], S); one = np.kron(np.eye(6)[4:], S); VV = np.kron(VT, S)
        full = VV @ two.T @ rho @ two @ VV.T
        a = two @ full @ two.T; Cj = np.kron(np.kron(I2, refl), S); a = Cj @ a @ Cj.T
        b = VV @ one.T @ (one @ full @ one.T) @ one @ VV.T
        return a + two @ b @ two.T, float(np.trace(one @ b @ one.T))
    def protocol(c, g, m, Ws):
        kk = -np.kron(j2, j2); rho = np.kron(rstate(2), rstate(2))
        if m == 2:
            out_, fail = run(rho, contact(c, g, Ws[0]), 1)
            return float(np.trace((np.eye(4)-kk)/2 @ out_)) + fail
        rho = np.kron(rho, rstate(2)); out_, f1 = run(rho, contact(c, g, Ws[0]), 2)
        P = np.zeros((8, 8))                                 # swap parts 2 and 3
        for x, y, z in itertools.product(range(2), repeat=3): P[4*x+2*z+y, 4*x+2*y+z] = 1
        out_, f2 = run(P @ out_ @ P.T, contact(c, g, Ws[1]), 2); out_ = P.T @ out_ @ P
        k12, k13 = -np.kron(np.kron(j2, j2), I2), -np.kron(np.kron(j2, I2), j2)
        return float(1 - np.trace((np.eye(8)+k12) @ (np.eye(8)+k13) @ out_)/4)
    rows = []; good = True
    for _ in range(10):
        Ws = [rng.normal(size=(4, 2)) for _ in range(2)]
        a_, b_ = protocol(1.0, 0.002, 2, Ws), protocol(1.0, 0.002, 3, Ws); cc = protocol(np.pi/2, 0.002, 3, Ws)
        good &= a_ < 0.01 and b_ < 0.01 and cc > 0.1; rows.append(dict(two=a_, three=b_, control_half_pi=cc))
    R["P17"], ok["P17"] = rows, bool(good)

    # numbers used in the note
    R["numbers"] = dict(pair_phase_2mc2_over_h_Hz_electron=2*0.51099895e6*1.602176634e-19/6.62607015e-34)
    with open(os.path.join(out, "qu2_results.json"), "x") as f:
        json.dump(dict(seed=SEED, predicates=ok, results=R), f, indent=1, default=float)
    for k in ok: print(k, "PASS" if ok[k] else "FAIL")
    return 0 if all(ok.values()) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
