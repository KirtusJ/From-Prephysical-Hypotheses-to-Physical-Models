#!/usr/bin/env python3
"""Checker for QU4 (aligning independent planes by moving messengers, without a stage).

Usage: python3 -B qu4_check.py OUTDIR      (OUTDIR/result.json must not exist)

Predicates E1-E3 and P1-P5 are those of COMMISSION.md, fixed before the first run, with the changes to P3 and
P4 recorded in its addendum, fixed before run 3. All data are real apart from one probe in P4;
complex numbers occur only in spectral projections and Fourier transforms. Seed 20261225.

Registers: parts 1..n (planes), then (p_j, q_j) for messengers j = 2..n. A messenger at site y moves to
y + 1 in every tick. Sites: 0 coin on p; 1 next to part 1; 2 next to part j; 3 coin on p; 4 next to part j.
"""
import itertools, json, math, os, sys
import numpy as np
from scipy.linalg import expm

SEED, TOL = 20261225, 1e-9
rng = np.random.default_rng(SEED)
U = np.array([[1, -1], [1, 1]]); B = U.T                 # step and backward step, times sqrt 2
S = np.array([[1, 1], [1, -1]]); E = np.eye(2, dtype=np.int64)
J = np.array([[0, -1], [1, 0]]); Z = (np.diag([1, 0]), np.diag([0, 1]))


def kron(ms):
    out = np.eye(1, dtype=np.asarray(ms[0]).dtype)
    for m in ms:
        out = np.kron(out, m)
    return out


def gate(n, sites, reflect=True):
    """Integer gate (times sqrt(2)^(2n-1)) for messengers j = 2..n at the given sites."""
    tot = 0
    choices = [(None,) if y in (0, 3) else (0, 1) for y in sites]
    for a in itertools.product(*choices):
        k = sum(1 for y, s in zip(sites, a) if y == 1 and s == 1)
        one = U @ np.linalg.matrix_power(-J, k)           # U^(1-2k): J = U^2
        ops, mess = [one], []
        for y, s in zip(sites, a):
            ops.append(B if (y == 2 and s == 1) else S if (y == 4 and s == 0 and reflect) else U)
            mess += [S, E] if s is None else [Z[s], S]
        tot = tot + kron(ops + mess)
    return tot


def reduce(M):
    g = np.gcd.reduce(np.abs(M), axis=None)
    return M // g if g > 1 else M


def passage(n, delays, extra=0, start=None, reflect=True, copy=False):
    """Integer matrix (up to a positive factor) from states of the parts to the final registers."""
    M = start if start is not None else kron([E] * n + [np.array([[1], [0]])] * (2 * n - 2))
    out = []
    T = max(delays) + 5
    br = [M]
    for t in range(T + extra):
        G = gate(n, [t - d for d in delays], reflect)
        br = [reduce(G @ m) if not copy else G @ m for m in br]
        if copy and t - delays[0] == 1:                   # record of p copied between the two contacts
            br = [kron([E] * n + [z, E]) @ m for m in br for z in Z]
        if t >= T - 1: out.append(br if copy else br[0])
    return out


def Kop(n, j):
    return -kron([J if i in (0, j) else E for i in range(n)] + [E] * (2 * n - 2))


def e1():
    res, ok = {}, True
    for n in (2, 3):
        d, c = 2 ** (2 * n - 1), 0
        for sites in itertools.product((-1, 0, 1, 2, 3, 4), repeat=n - 1):
            G = gate(n, sites); c += 1
            good = set(np.unique(G)) <= {-1, 0, 1} and (np.abs(G).sum(0) == d).all() and (np.abs(G).sum(1) == d).all() \
                and (G.T @ G == d * np.eye(len(G), dtype=int)).all()
            ok &= bool(good)
        res[f'n={n}'] = dict(configurations=c, degree=d)
    res['ok'] = bool(ok)
    return res


def e2():
    res, ok = {}, True
    for n in (2, 3):
        one, worst, cases = np.eye(2 ** (3 * n - 2), dtype=np.int64), 0, 0
        for delays in itertools.product(range(8), repeat=n - 1):
            for M in passage(n, delays, extra=10):
                assert np.abs(M).max() > 0
                for j in range(1, n):
                    worst = max(worst, int(np.abs((one - Kop(n, j)) @ M).max()))
            cases += 1
        res[f'n={n}'] = dict(launches=cases, largest_misaligned_entry=worst)
        ok &= worst == 0
    res['ok'] = bool(ok)
    return res


def product_vec(n):
    v = np.ones(1)
    for _ in range(n):
        a = rng.normal(size=2); v = np.kron(v, a / np.linalg.norm(a))
    return v


def mis(brs, v):
    P = (np.eye(16) - Kop(2, 1)) / 2
    num = sum(np.linalg.norm(P @ (m @ v)) ** 2 for m in brs); den = sum(np.linalg.norm(m @ v) ** 2 for m in brs)
    return float(num / den)


def e3():
    e0, e1_ = np.array([[1], [0]]), np.array([[0], [1]])
    st1 = kron([E, E, e1_, e0])
    vs = [product_vec(2) for _ in range(20)]
    a = [passage(2, (0,))[0]]; b = [passage(2, (0,), start=st1)[0]]
    c = passage(2, (0,), copy=True)[0]; r = [passage(2, (0,), reflect=False)[0]]
    ext = lambda f: [min(map(f, vs)), max(map(f, vs))]
    out = dict(start_0=ext(lambda v: mis(a, v)), start_1=ext(lambda v: mis(b, v)),
               start_mixed=ext(lambda v: (mis(a, v) + mis(b, v)) / 2), copied=ext(lambda v: mis(c, v)),
               no_last_contact=ext(lambda v: mis(r, v)))
    want = dict(start_0=0, start_1=1, start_mixed=.5, copied=.5, no_last_contact=.5)
    out['ok'] = bool(all(max(abs(x - want[k]) for x in v) < TOL for k, v in out.items()))
    return out


def ring(N, signing):
    A = np.zeros((2 * N, 2 * N), dtype=np.int64)          # (x,R) = 2x, (x,L) = 2x+1
    for x in range(N):
        R, L = 2 * ((x + 1) % N), 2 * ((x - 1) % N) + 1
        A[R, 2 * x] += 1; A[L, 2 * x] += 1
        A[R, 2 * x + 1] += -1 if signing == 2 else 1
        A[L, 2 * x + 1] += 1 if signing == 2 else -1
    return A


def p1():
    ok, ctrl = True, True
    for N in range(3, 13):
        C = np.kron(np.eye(N, dtype=np.int64), S)
        A2, A1 = ring(N, 2), ring(N, 1)
        ok &= bool((A2.T @ A2 == 2 * np.eye(2 * N, dtype=int)).all() and (C @ A2 @ C == 2 * A2.T).all())
        ctrl &= not (C @ A1 @ C == 2 * A1.T).all()
    return dict(second_signing=bool(ok), first_signing_fails=bool(ctrl), ok=bool(ok and ctrl))


def polar(Us):
    C, K = (Us + Us.T) / 2, (Us - Us.T) / 2
    w, v = np.linalg.eigh(K.T @ K)
    return K @ v @ np.diag(w ** -.5) @ v.T


def walkers(N, psi, Us=None, Jr=None):
    """One messenger passes two ring walkers in the joint real state psi (2N x 2N); misaligned weight."""
    C = np.kron(np.eye(N), S / math.sqrt(2)); Bk = Us.T
    b0 = b1 = psi / math.sqrt(2)
    b0, b1 = Us @ b0 @ Us.T, Us @ b1 @ Us.T                       # site 0 (the coin has been applied)
    b0, b1 = Us @ b0 @ Us.T, Bk @ b1 @ Us.T                       # site 1
    b0, b1 = Us @ b0 @ Us.T, Us @ b1 @ Bk.T                       # site 2
    b0, b1 = Us @ (b0 + b1) @ Us.T / math.sqrt(2), Us @ (b0 - b1) @ Us.T / math.sqrt(2)      # site 3
    b0, b1 = Us @ b0 @ C.T, Us @ b1 @ Us.T                        # site 4
    m = lambda x: ((x + Jr @ x @ Jr.T) / 2 ** 1) ** 2             # K = -1 part: (x + J x J^T)/2
    return float((m(b0) + m(b1)).sum())


def low_state(N, m, joint):
    k = np.abs(np.fft.fftfreq(N, 1 / N)) <= m
    F = np.fft.fft(np.eye(N)); P = (np.linalg.inv(F) @ np.diag(k.astype(float)) @ F).real
    P = np.kron(P, np.eye(2))
    if joint: x = P @ rng.normal(size=(2 * N, 2 * N)) @ P
    else: x = np.outer(P @ rng.normal(size=2 * N), P @ rng.normal(size=2 * N))
    return x / np.linalg.norm(x)


def p2():
    zero = 0
    for N in range(3, 9):
        Us = ring(N, 2) / math.sqrt(2); Jr = polar(Us)
        for i in range(10): zero = max(zero, walkers(N, low_state(N, 0, i % 2), Us, Jr))
    N = 64; Us = ring(N, 2) / math.sqrt(2); Jr = polar(Us); rows, ok = {}, zero < TOL
    for m in range(1, 7):
        kap = 2 * math.pi * m / N
        w = max(walkers(N, low_state(N, m, i % 2), Us, Jr) for i in range(20))
        rows[str(m)] = dict(kappa=kap, worst=w, bound=kap ** 4); ok &= w <= kap ** 4
    full = [walkers(N, low_state(N, N, i % 2), Us, Jr) for i in range(10)]
    return dict(zero_momentum=zero, slow=rows, all_momenta=[min(full), max(full)], ok=bool(ok))


def entropy(r):
    w = np.linalg.eigvalsh(r); w = w[w > 1e-14]
    return float(-(w * np.log2(w)).sum())


def h(e):
    return 0. if e <= 0 or e >= 1 else -e * math.log2(e) - (1 - e) * math.log2(1 - e)


def p3():
    out, ok = {}, True
    for n, delays in ((2, (0,)), (3, (0, 3))):
        M = passage(n, delays)[0].astype(float)
        M /= math.sqrt((M ** 2).sum()); D, f = 2 ** n, 4 ** (n - 1)
        X = M.reshape(D, f, D)
        s = entropy(np.einsum('iaj,ibj->ab', X, X)); out[f'n={n}'] = s; ok &= abs(s - (n - 1)) < TOL
    K = -np.kron(J, J).astype(float); Pm, Pp = (np.eye(4) - K) / 2, (np.eye(4) + K) / 2
    X4 = np.roll(np.eye(4), 1, axis=0)
    f1 = np.diag([0., 1., 0., 0.])                        # write K into the remainder, then reflect part 2 if K = -1
    good = (np.kron(np.eye(4), np.eye(4) - f1) + np.kron(np.kron(E, np.diag([1., -1.])), f1)) @ (np.kron(Pp, np.eye(4)) + np.kron(Pm, X4))
    assert np.allclose(good.T @ good, np.eye(16))
    viol, sharp, inform, least, leasts = 0, 0, [0, 0], 9, 9
    for i in range(400):
        g = rng.normal(size=(16, 16)); g = g - g.T
        V = expm(g) if i < 200 else expm(rng.uniform(0, .12) * g) @ good
        f0 = rng.normal(size=4); f0 /= np.linalg.norm(f0)
        if i >= 200: f0 = np.eye(4)[0]
        out_ = V @ np.kron(np.eye(4) / 4, np.outer(f0, f0)) @ V.T
        R = out_.reshape(4, 4, 4, 4)
        eps = np.trace(Pm @ np.einsum('iaja->ij', R)); dS = entropy(np.einsum('iaib->ab', R))
        rhs = (1 - eps) - h(eps); viol += dS < rhs - TOL; inform[i >= 200] += rhs > 0; least = min(least, dS - rhs)
        sharp += dS < 1 - h(eps) - TOL; leasts = min(leasts, dS - 1 + h(eps))
    out.update(maps='200 random, 200 near aligning', bound_positive=inform, violations=int(viol), least_margin=least,
               sharp_violations=int(sharp), sharp_least_margin=leasts)
    out['ok'] = bool(ok and viol == 0 and sharp == 0 and inform[1] > 50)
    return out


def p4():
    L, worst = 64, 0
    Ms = []
    for y0 in range(L):                                   # launched y0 sites upstream; same final time
        M = passage(2, (y0,), extra=L - 1 - y0)[-1].astype(float)
        Ms.append(M / math.sqrt((M ** 2).sum() / 4))
    for _ in range(10):
        v = product_vec(2); phi = rng.normal(size=L); phi /= np.linalg.norm(phi)
        psi = np.array([phi[y] * (Ms[y] @ v) for y in range(L)]).reshape(L, 4, 2, 2)
        F = (np.abs(np.fft.fft(psi, axis=0)) ** 2).sum(axis=(1, 3)) / L        # (momentum, p)
        P0 = np.abs(np.fft.fft(phi)) ** 2 / L
        a, b = F[:, 1] / F[:, 1].sum(), F[:, 0] / F[:, 0].sum()
        worst = max(worst, np.abs(a - P0).max(), np.abs(b - (np.roll(P0, L // 4) + np.roll(P0, -L // 4)) / 2).max())
    probe = 0
    for s in (1, -1):                                     # J u = s i u; launch index is -y, so k -> k - s pi/2 reads + here
        u = np.array([1, -1j * s]) / math.sqrt(2)
        assert np.allclose(J @ u, 1j * s * u)
        for _ in range(5):
            a = rng.normal(size=2); v = np.kron(a / np.linalg.norm(a), u)
            phi = rng.normal(size=L); phi /= np.linalg.norm(phi)
            psi = np.array([phi[y] * (Ms[y] @ v) for y in range(L)]).reshape(L, 4, 2, 2)
            F = (np.abs(np.fft.fft(psi, axis=0)) ** 2).sum(axis=(1, 3)) / L
            P0 = np.abs(np.fft.fft(phi)) ** 2 / L
            probe = max(probe, np.abs(F[:, 0] / F[:, 0].sum() - np.roll(P0, s * L // 4)).max())
    return dict(largest_difference=worst, direction_difference=probe, ok=bool(max(worst, probe) < TOL))


def rot(c): return math.cos(c) * np.eye(2) + math.sin(c) * J


def commuting(A):
    w, v = np.linalg.eig(A); ang = np.angle(w); g = rng.normal(size=A.shape); g = g - g.T
    G, left = np.zeros(A.shape, complex), list(range(len(w)))
    while left:
        idx = [i for i in left if abs(np.exp(1j * ang[i]) - np.exp(1j * ang[left[0]])) < 1e-7]
        left = [i for i in left if i not in idx]
        q, _ = np.linalg.qr(v[:, idx]); P = q @ q.conj().T; G += P @ g @ P
    assert np.abs(G.imag).max() < 1e-7
    return expm((G.real - G.real.T) / 2)


def p5():
    from scipy.linalg import block_diag
    UU = np.kron(rot(1.), rot(1.)); K = -np.kron(J, J).astype(float); worst, move = 0, 9
    A = np.kron(UU, block_diag(rot(.5), rot(.5), rot(.9)))
    for _ in range(40):
        V = commuting(A)
        assert np.abs(V @ A - A @ V).max() < TOL and np.abs(V.T @ V - np.eye(24)).max() < TOL
        x = rng.normal(size=24); x /= np.linalg.norm(x); y = V @ x
        worst = max(worst, abs(y @ np.kron(K, np.eye(6)) @ y - x @ np.kron(K, np.eye(6)) @ x)); move = min(move, np.linalg.norm(y - x))
    A = np.kron(UU, block_diag(np.eye(2), rot(2.)))
    w, v = np.linalg.eigh(K); a = v[:, w < 0]              # K = -1, joint phase 0
    up = np.array([1, -1j]) / math.sqrt(2); f = np.eye(4)
    fm = f[2] + 1j * f[3]; fm = fm / math.sqrt(2)          # eigenvalue e^{-2i} of rot(2)
    z = np.kron(np.kron(up, up), fm); z2 = [math.sqrt(2) * z.real, math.sqrt(2) * z.imag]
    V = np.eye(16)
    for i in range(2):
        x = np.kron(a[:, i], f[0]); y = z2[i]
        V += np.outer(x, y) + np.outer(y, x) - np.outer(x, x) - np.outer(y, y)
    err = max(np.abs(V @ A - A @ V).max(), np.abs(V.T @ V - np.eye(16)).max())
    al = 1.
    for _ in range(20):
        y = V @ np.kron(product_vec(2), f[0]); al = min(al, (1 + y @ np.kron(K, np.eye(4)) @ y) / 2)
    return dict(largest_change=worst, least_move=move, control_error=err, control_least_aligned=al,
                ok=bool(worst < TOL and move > .1 and err < TOL and al > 1 - TOL))


def main():
    od = sys.argv[1]; os.makedirs(od, exist_ok=True); fn = os.path.join(od, 'result.json')
    if os.path.exists(fn): sys.exit('refusing to overwrite ' + fn)
    res = {}
    for name, f in (('E1', e1), ('E2', e2), ('E3', e3), ('P1', p1), ('P2', p2), ('P3', p3), ('P4', p4), ('P5', p5)):
        try: res[name] = f()
        except Exception as x: res[name] = dict(ok=False, exception=repr(x))
        print(name, 'pass' if res[name]['ok'] else 'FAIL', flush=True)
    res['all_pass'] = all(v['ok'] for v in res.values())
    with open(fn, 'x') as f: json.dump(res, f, indent=1, default=float)
    sys.exit(0 if res['all_pass'] else 1)


if __name__ == '__main__':
    main()
