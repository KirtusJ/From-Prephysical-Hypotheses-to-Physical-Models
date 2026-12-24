#!/usr/bin/env python3
"""Checker for QU3 (shared orientation from independent preparations).

Usage: python3 -B qu3_check.py OUTDIR      (OUTDIR/result.json must not exist)

The predicates P1-P6, E1-E3 and the report R1 are those of COMMISSION.md, fixed before
the first run; E4 and P7 are those of its addendum, fixed before run 2;
E5, P8, R2 and the extensions of E3, E4, P4, P7 are those of its second addendum, fixed before run 3. All data are real. Complex numbers occur only in spectral projections.
Seed 20261224.
"""
import itertools, json, math, os, sys
import numpy as np
from scipy.linalg import expm
from scipy.sparse import csr_matrix, bmat
from scipy.stats import binom

SEED, TOL = 20261224, 1e-9
rng = np.random.default_rng(SEED)
J2 = np.array([[0., -1.], [1., 0.]])
I2 = np.eye(2)


def kron(*ms):
    out = np.eye(1)
    for m in ms:
        out = np.kron(out, m)
    return out


def rot(c):
    return math.cos(c) * I2 + math.sin(c) * J2


def J_at(j, n):
    return kron(*[J2 if i == j else I2 for i in range(n)])


def sector_projections(n):
    """Real projections on the classes {s, -s} of sign strings, keyed by s with s_1 = +1."""
    d = 2 ** n
    K = [-J_at(0, n) @ J_at(j, n) for j in range(1, n)]
    out = {}
    for s in itertools.product([1, -1], repeat=n - 1):
        P = np.eye(d)
        for k, e in zip(K, s):
            P = P @ (np.eye(d) + e * k) / 2
        out[(1,) + s] = P
    return out


def random_real_state(d):
    a = rng.normal(size=(d, d if rng.random() < .5 else 1))
    r = a @ a.T
    return r / np.trace(r)


def product_state(n):
    return kron(*[random_real_state(2) for _ in range(n)])


def binomial_weight(n, q):
    return sum(math.comb(n, p) for p in range(n + 1) if abs(n - 2 * p) == q) / 2 ** n


def bound(n, m):
    return sum(math.comb(n, p) for p in range(n + 1) if max(p, n - p) >= m) / 2 ** n


def commuting_orthogonal(A, scale):
    """exp of a random skew matrix projected on the commutant of the orthogonal matrix A."""
    w, v = np.linalg.eig(A)
    keys = np.round(np.angle(w) / 1e-7).astype(int)
    keys[keys == -round(math.pi / 1e-7)] = round(math.pi / 1e-7)
    g = rng.normal(size=A.shape)
    g = g - g.T
    G = np.zeros(A.shape, complex)
    for k in set(keys):
        q, _ = np.linalg.qr(v[:, keys == k])
        P = q @ q.conj().T
        G += P @ g @ P
    assert np.abs(G.imag).max() < 1e-8
    G = G.real
    return expm(scale * (G - G.T) / 2)


def p1_p2():
    worst, worst_comm, least_move, excess, viol = 0, 0, 9, -1, 0
    for n in (2, 3, 4, 5):
        F, d = 2, 2 ** n
        A = np.kron(kron(*[rot(1.0)] * n), np.eye(F))
        secs = sector_projections(n)
        P = {}
        for s, p in secs.items():
            P[abs(sum(s))] = P.get(abs(sum(s)), 0) + p
        agree = {m: sum(p for s, p in secs.items() if len(set(s[:m])) == 1) for m in range(2, n + 1)}
        for _ in range(40):
            V = commuting_orthogonal(A, 1.0)
            worst_comm = max(worst_comm, np.abs(V @ A - A @ V).max(), np.abs(V.T @ V - np.eye(d * F)).max())
            rho = np.kron(product_state(n), random_real_state(F))
            out = V @ rho @ V.T
            least_move = min(least_move, np.abs(np.linalg.eigvalsh(out - rho)).sum() / 2)
            red = np.einsum('iaja->ij', out.reshape(d, F, d, F))
            for q, p in P.items():
                worst = max(worst, abs(np.trace(p @ red) - binomial_weight(n, q)))
            for m, p in agree.items():
                e = np.trace(p @ red) - bound(n, m)
                excess = max(excess, e)
    # the sorting map
    sort_err, sort_comm = 0, 0
    for n in (2, 3, 4, 5):
        d, secs = 2 ** n, sector_projections(n)
        F = len(secs)
        write = np.zeros((d * F, d * F)); route = np.zeros((d * F, d * F))
        for i, (s, p) in enumerate(secs.items()):
            write += np.kron(p, np.roll(np.eye(F), i, axis=0))
            maj = 1 if sum(s) >= 0 else -1
            order = [j for j in range(n) if s[j] == maj] + [j for j in range(n) if s[j] != maj]
            perm = np.zeros((d, d))
            for x in itertools.product([0, 1], repeat=n):
                y = [x[j] for j in order]
                perm[int(''.join(map(str, y)), 2), int(''.join(map(str, x)), 2)] = 1
            e = np.zeros((F, F)); e[i, i] = 1
            route += np.kron(perm, e)
        V = route @ write
        A = np.kron(kron(*[rot(1.0)] * n), np.eye(F))
        sort_comm = max(sort_comm, np.abs(V @ A - A @ V).max(), np.abs(V.T @ V - np.eye(d * F)).max())
        f0 = np.zeros((F, F)); f0[0, 0] = 1
        for _ in range(10):
            out = V @ np.kron(product_state(n), f0) @ V.T
            red = np.einsum('iaja->ij', out.reshape(d, F, d, F))
            for m in range(2, n + 1):
                pm = sum(p for s, p in secs.items() if len(set(s[:m])) == 1)
                sort_err = max(sort_err, abs(np.trace(pm @ red) - bound(n, m)))
    r1 = dict(worst_weight_change=worst, worst_commutator=worst_comm, least_trace_distance_moved=least_move,
              ok=bool(worst < TOL and worst_comm < TOL and least_move > .1))
    r2 = dict(largest_excess_over_bound=excess, sorter_error=sort_err, sorter_commutator=sort_comm,
              bounds={f'{n},{m}': bound(n, m) for n in range(2, 6) for m in range(2, n + 1)},
              ok=bool(excess < TOL and sort_err < TOL and sort_comm < TOL))
    return r1, r2


def p3():
    n, d, F = 3, 8, 4
    A = kron(*[rot(math.pi / 2)] * n)
    up, dn = np.array([1, -1j]) / math.sqrt(2), np.array([1, 1j]) / math.sqrt(2)   # J = +i, -i
    assert np.allclose(J2 @ up, 1j * up)
    vec = lambda s: np.kron(np.kron(*[up if x > 0 else dn for x in s[:2]]), up if s[2] > 0 else dn)
    e = [vec(s) for s in ((1, 1, -1), (1, -1, 1), (-1, 1, 1))]
    g = vec((-1, -1, -1))
    f = np.eye(F)
    a = [np.kron(x, f[0]) for x in e]
    b = [np.kron(g, f[i + 1]) for i in range(3)]
    S = np.zeros((d * F, d * F), complex)
    for x, y in zip(a, b):
        S += np.outer(y, x.conj()) + np.outer(x, y.conj()) - np.outer(x, x.conj()) - np.outer(y, y.conj())
    V = np.eye(d * F) + S + S.conj()
    im = np.abs(V.imag).max(); V = V.real
    AF = np.kron(A, np.eye(F))
    err = max(np.abs(V @ AF - AF @ V).max(), np.abs(V.T @ V - np.eye(d * F)).max(), im)
    P = sector_projections(3)[(1, 1, 1)]
    f0 = np.zeros((F, F)); f0[0, 0] = 1
    w = [np.trace(np.kron(P, np.eye(F)) @ V @ np.kron(product_state(3), f0) @ V.T) for _ in range(20)]
    return dict(least_aligned=min(w), generic_bound=bound(3, 3), error=err, ok=bool(min(w) > 1 - TOL and err < TOL))


def random_step(n):
    q, _ = np.linalg.qr(rng.normal(size=(2 * n, 2 * n)))
    th = rng.uniform(.05, math.pi - .05, n)
    D = np.zeros((2 * n, 2 * n)); JD = D.copy()
    for i, t in enumerate(th):
        D[2*i:2*i+2, 2*i:2*i+2] = rot(t); JD[2*i:2*i+2, 2*i:2*i+2] = J2
    return q @ D @ q.T, q @ JD @ q.T


def p4():
    H = np.array([[1., 1.], [1., -1.]]) / math.sqrt(2)
    worst_p, worst_c, worst_s = 0, 0, 0
    for n1, n2 in itertools.product((1, 2, 3), repeat=2):
        for _ in range(5):
            U1, Ja = random_step(n1); U2, Jb = random_step(n2)
            d1, d2 = 2 * n1, 2 * n2; D = d1 * d2
            p0, p1 = np.diag([1., 0]), np.diag([0., 1])
            # messenger state 1: the part it is with waits; the other part takes its tick
            t1 = np.kron(p0, np.kron(U1, U2)) + np.kron(p1, np.kron(np.eye(d1), U2))
            t2 = np.kron(p0, np.kron(U1, U2)) + np.kron(p1, np.kron(U1, np.eye(d2)))
            W = np.kron(H, np.eye(D)) @ t2 @ t1 @ np.kron(H, np.eye(D))
            B0, B1 = W[:D, :D], W[D:, :D]
            rho = random_real_state(D)
            Us = np.kron(U1, U2)
            # joint phase Phi: cos Phi is the symmetric part of the joint step
            pred = np.trace(rho @ (np.eye(D) - (Us + Us.T) / 2)) / 2
            worst_p = max(worst_p, abs(np.trace(B1 @ rho @ B1.T) - pred))
            s1 = np.kron(H, np.eye(D)) @ t1 @ np.kron(H, np.eye(D))
            worst_s = max(worst_s, abs(np.trace(s1[D:, :D] @ rho @ s1[D:, :D].T)
                                       - np.trace(rho @ (np.eye(D) - np.kron((U1 + U1.T) / 2, np.eye(d2)))) / 2))
            K = -np.kron(Ja, Jb)
            worst_c = max(worst_c, np.abs(B0 @ K - K @ B0).max(), np.abs(B1 @ K - K @ B1).max())
    return dict(probability_error=worst_p, solo_probability_error=worst_s, commutator_with_K=worst_c,
                ok=bool(max(worst_p, worst_c, worst_s) < TOL))


def exact_error(t1, t2, r):
    """Largest error over K = +1, -1 of the rule 'K = +1 iff c12 < c1 c2', exact binomial sums."""
    k = np.arange(r + 1)
    c = 1 - 2 * k / r
    w1, w2 = binom.pmf(k, r, (1 - math.cos(t1)) / 2), binom.pmf(k, r, (1 - math.cos(t2)) / 2)
    thr = np.outer(c, c)                     # c12 < thr  <=>  k12 > r (1 - thr) / 2
    x = np.floor(r * (1 - thr) / 2 + 1e-9)
    W = np.outer(w1, w2)
    plus = (W * binom.cdf(x, r, (1 - math.cos(t1 + t2)) / 2)).sum()       # K=+1 read as -1
    minus = (W * binom.sf(x, r, (1 - math.cos(t1 - t2)) / 2)).sum()       # K=-1 read as +1
    return max(plus, minus)


def p5():
    viol, informative, worst_ratio, rows = 0, 0, 0, []
    for i in range(200):
        t1, t2 = rng.uniform(.1, math.pi - .1, 2)
        s = math.sin(t1) * math.sin(t2)
        for r in (50, 200, 800):
            e, b = exact_error(t1, t2, r), 6 * math.exp(-r * s * s / 18)
            viol += e > b
            if b < 1:
                informative += 1; worst_ratio = max(worst_ratio, e / b)
    return dict(instances=600, bound_below_one=informative, violations=int(viol), largest_error_over_bound=worst_ratio,
                ok=bool(viol == 0 and informative > 100))


def p6():
    need, smin = {}, 9
    for N in range(3, 41):
        th = sorted({round(math.acos(math.cos(2 * math.pi * k / N) / math.sqrt(2)), 12) for k in range(N)})
        pairs = [(a, b) for i, a in enumerate(th) for b in th[i:]]
        smin = min(smin, min(math.sin(a) * math.sin(b) for a, b in pairs))
        for r in (25, 50, 75, 100, 125, 150, 200, 300, 400):
            e = max(exact_error(a, b, r) for a, b in pairs)
            if e < 1e-3:
                need[N] = (r, e); break
        else:
            need[N] = (None, e)
    tail = {need[N][0] for N in range(8, 41)}
    return dict(least_s=smin, passes_needed={str(k): v for k, v in need.items()},
                ok=bool(smin >= .5 - 1e-12 and None not in tail and max(tail) <= need[8][0]))


# ---- the exact carrier: registers part1, part2, part3, pa, qa, pb, qb, each two-valued ----
U = np.array([[1, -1], [1, 1]]); S = np.array([[1, 1], [1, -1]]); E = np.eye(2, dtype=int)
Z0, Z1 = np.diag([1, 0]), np.diag([0, 1])


def ikron(ms):
    out = np.eye(1, dtype=np.int64)
    for m in ms:
        out = np.kron(out, m)
    return out


def gates(route=True):
    def tick(part_a=None, part_b=None):
        """All parts step; the part met by a messenger in state p=1 performs S instead. q-coins toss."""
        tot = 0
        for a, b in itertools.product((0, 1), repeat=2):
            ops = [U, U, U]
            if a and part_a is not None: ops[part_a] = S
            if b and part_b is not None: ops[part_b] = S
            tot = tot + ikron(ops + [(Z0, Z1)[a], S, (Z0, Z1)[b], S])
        return tot
    toss = ikron([U, U, U, S, E, S, E])
    perm = np.zeros((128, 128), dtype=np.int64)
    for x in itertools.product((0, 1), repeat=7):
        y = list(x)
        if x[3] == 0 and x[5] == 1: y[1], y[2] = x[2], x[1]      # 1 and 3 agree
        if x[3] == 0 and x[5] == 0: y[0], y[2] = x[2], x[0]      # 2 and 3 agree
        perm[int(''.join(map(str, y)), 2), int(''.join(map(str, x)), 2)] = 1
    free = tick()
    seq = [toss, tick(0, 2), tick(0, 2), tick(1, 0), tick(1, 0), toss, free @ perm if route else free, free, free, free]
    return seq


def e123():
    g = gates()
    d = 32
    e1 = all(set(np.unique(a)) <= {-1, 0, 1} and (np.abs(a).sum(0) == d).all() and (np.abs(a).sum(1) == d).all()
             and (a.T @ a == d * np.eye(128, dtype=int)).all() for a in g)
    T = len(g)
    V = bmat([[csr_matrix(g[s]) if t == (s + 1) % T else None for s in range(T)] for t in range(T)]).tocsr()
    G = (V.T @ V - d * csr_matrix(np.eye(128 * T, dtype=int)))
    e1 = e1 and abs(G).sum() == 0
    JJ = np.array([[0, -1], [1, 0]])
    K12 = -ikron([JJ, JJ, E, E, E, E, E]); K13 = -ikron([JJ, E, JJ, E, E, E, E])
    start = ikron([E, E, E, [[1], [0]], [[1], [0]], [[1], [0]], [[1], [0]]])
    one = np.eye(128, dtype=np.int64)

    def run(seq, copy_a=False, copy_b=False):
        """list of integer branch matrices; a copied record splits the branches after tick 3 (index 2)"""
        br = [start]
        for i, a in enumerate(seq):
            br = [a @ b for b in br]
            if i == 2:
                if copy_a: br = [ikron([E]*3 + [z, E, E, E]) @ b for b in br for z in (Z0, Z1)]
                if copy_b: br = [ikron([E]*3 + [E, E, z, E]) @ b for b in br for z in (Z0, Z1)]
        return br
    amp = [int(np.abs((one - K12) @ b).max()) for b in run(g)]
    # weight of K12=-1 from product states: average over real basis products equals it for every product state
    # iff the effect has no Sym x Sym part beyond a constant; tested on random products below
    scale = d ** len(g)

    def weight(br, psi):
        return sum(float((((one - K12) @ b @ psi) / 2 / math.sqrt(scale)) @ (((one - K12) @ b @ psi) / 2 / math.sqrt(scale))) for b in br)
    psis = [kron(*[rng.normal(size=(2, 1)) for _ in range(3)])[:, 0] for _ in range(20)]
    psis = [p / np.linalg.norm(p) for p in psis]
    br_n, br_a, br_ab = run(gates(route=False)), run(g, copy_a=True), run(g, copy_a=True, copy_b=True)
    br_b = run(g, copy_b=True)
    w = lambda br: [min(weight(br, p) for p in psis), max(weight(br, p) for p in psis)]
    wn, wa, wab, wok, wb = w(br_n), w(br_a), w(br_ab), w(run(g)), w(br_b)
    # outcome law of the messengers and state left on parts 1, 2
    rE1 = dict(gates=T, vertices=128 * T, degree=d, ok=bool(e1))
    rE2 = dict(largest_entry_of_misaligned_component=max(amp), ok=max(amp) == 0)
    rE3 = dict(no_routing=wn, copied_a=wa, copied_b=wb, copied_both=wab, unchanged=wok,
               ok=bool(max(abs(np.array(wn) - .5)) < TOL and max(abs(np.array(wa) - .375)) < TOL
                       and max(abs(np.array(wb) - .25)) < TOL
                       and max(abs(np.array(wab) - .5)) < TOL and max(wok) < TOL))
    total = one
    for a in g: total = a.astype(object) @ total
    F3 = ikron([U, U, U, E, E, E, E]).astype(object)
    rE4 = dict(whole_commutes=bool((F3 @ total == total @ F3).all()),
               waiting_ticks_that_commute=[i + 1 for i in (1, 2, 3, 4) if (F3 @ g[i] == g[i] @ F3).all()])
    rE4['ok'] = rE4['whole_commutes'] and not rE4['waiting_ticks_that_commute']
    return rE1, rE2, rE3, rE4


def star(n):
    """Part 1 is compared with parts 2..n in turn, one messenger (p, q) each; a disagreeing part is reflected.
    Eight ticks per messenger; the other messengers idle on q. Degree 2^(2n-1)."""
    seq = []
    for j in range(1, n):
        def tick(p_coin=False, wait=None, reflect=False):
            tot = 0
            for a in (0, 1):
                ops = [U] * n
                if wait is not None and a == 1: ops[wait] = S
                if reflect and a == 0: ops[j] = S
                mess = []
                for i in range(1, n):
                    mess += ([S, E] if p_coin else [(Z0, Z1)[a], S]) if i == j else [E, S]
                tot = tot + ikron(ops + mess)
                if p_coin: break
            return tot
        seq += [tick(p_coin=True), tick(wait=0), tick(wait=0), tick(wait=j), tick(wait=j), tick(p_coin=True),
                tick(reflect=True), tick()]
    return seq


def e5():
    out, ok = {}, True
    JJ = np.array([[0, -1], [1, 0]])
    for n in (2, 3):
        g, r = star(n), 3 * n - 2
        dim, d = 2 ** r, 2 ** (2 * n - 1)
        one = np.eye(dim, dtype=object)
        legal = all(set(np.unique(a)) <= {-1, 0, 1} and (np.abs(a).sum(0) == d).all() and (np.abs(a).sum(1) == d).all()
                    and (a.T @ a == d * np.eye(dim, dtype=int)).all() for a in g)
        tot = one
        for a in g: tot = a.astype(object) @ tot
        start = ikron([E] * n + [np.array([[1], [0]])] * (2 * n - 2)).astype(object)
        bad = 0
        for j in range(1, n):
            K = -ikron([JJ if i in (0, j) else E for i in range(n)] + [E] * (2 * n - 2)).astype(object)
            bad = max(bad, int(np.abs((one - K) @ tot @ start).max()))
        F = ikron([U] * n + [E] * (2 * n - 2)).astype(object)
        com = bool((F @ tot == tot @ F).all())
        out[f'n={n}'] = dict(vertices=dim * len(g), degree=d, legal=bool(legal), largest_misaligned_entry=bad,
                             commutes_with_free_step=com)
        ok = ok and legal and bad == 0 and not com
    out['ok'] = bool(ok)
    return out


def ring_step(N):
    """vertices (x,R) = 2x, (x,L) = 2x+1; second signing: gain -1 on (x,L) -> (x+1,R)"""
    r = 1 / math.sqrt(2)
    Us = np.zeros((2 * N, 2 * N))
    for x in range(N):
        Us[2 * ((x + 1) % N), 2 * x] = r; Us[2 * ((x - 1) % N) + 1, 2 * x] = r
        Us[2 * ((x + 1) % N), 2 * x + 1] = -r; Us[2 * ((x - 1) % N) + 1, 2 * x + 1] = r
    return Us


def p7():
    Us = ring_step(3)
    w, v = np.linalg.eig(Us)
    ph = np.angle(w)
    vals = sorted(set(np.round(ph, 9)))
    proj = {}
    for a in vals:
        q, _ = np.linalg.qr(v[:, np.abs(ph - a) < 1e-6]); proj[a] = q @ q.conj().T
    out, ok = {}, True
    mags = sorted({round(abs(a), 9) for a in vals})
    near = lambda x: min(vals, key=lambda a: abs(a - x))
    for r in (100, 400, 800):
        k = np.arange(r + 1); c = 1 - 2 * k / r
        pm = lambda t: binom.pmf(k, r, (1 - math.cos(t)) / 2)
        x = np.floor(r * (1 - np.outer(c, c)) / 2 + 1e-9)
        yes = {(a, b): binom.sf(x, r, (1 - math.cos(a + b)) / 2) @ pm(b) for a in vals for b in vals}
        no = {(a, b): binom.cdf(x, r, (1 - math.cos(a + b)) / 2) @ pm(b) for a in vals for b in vals}
        worst = 0.
        for m in itertools.product(mags, repeat=3):
            tot = 0.
            for sg in itertools.product((1, -1), repeat=3):
                a, b, e = (near(u * v) for u, v in zip(m, sg))
                w1 = pm(a)
                if sg[0] != sg[1]: tot += (w1 * yes[a, b]).sum()                    # ports hold 1, 2
                if sg[0] != sg[2]: tot += (w1 * no[a, b] * yes[a, e]).sum()         # ports hold 1, 3
                if sg[1] != sg[2]: tot += (w1 * no[a, b] * no[a, e]).sum()          # ports hold 3, 2
            worst = max(worst, tot / 8)
        out[str(r)] = dict(worst_misaligned_over_products=worst, bound=10 * math.exp(-r / 72))
        ok &= worst < 1e-3 if r == 100 else worst <= 10 * math.exp(-r / 72)
    out['ok'] = bool(ok)
    return out


def p8():
    c = math.pi / 4
    U1, U2 = np.kron(rot(c), I2), np.kron(I2, rot(c))
    K, R = -np.kron(J2, J2), np.kron(np.diag([1., -1.]), I2)
    Pp, Pm = (np.eye(4) + K) / 2, (np.eye(4) - K) / 2
    kr = [Pp] + [R @ np.linalg.matrix_power(U1, t) @ Pm / math.sqrt(8) for t in range(8)]
    L = lambda rho: sum(a @ rho @ a.T for a in kr)
    W = U1 @ U2
    cov = al = 0
    for i in range(4):
        for j in range(4):
            e = np.zeros((4, 4)); e[i, j] = 1
            cov = max(cov, np.abs(L(W @ e @ W.T) - W @ L(e) @ W.T).max())
    for _ in range(20):
        al = max(al, abs(np.trace(Pp @ L(product_state(2))) - 1))
    return dict(state_covariance_error=cov, misaligned=al, reflection_operator_commutator=np.abs(R @ W - W @ R).max(),
                ok=bool(cov < TOL and al < TOL and np.abs(R @ W - W @ R).max() > .1))


def meeting(N, x1, x2, steps, spread):
    d = 2 * N
    Us = ring_step(N)
    C, K = (Us + Us.T) / 2, (Us - Us.T) / 2
    w, v = np.linalg.eigh(K.T @ K)
    J = K @ v @ np.diag(w ** -.5) @ v.T
    site = np.arange(d) // 2
    contact = np.where(site[:, None] == site[None, :], -1., 1.)
    out = {}
    for name in ('product', 'aligned'):
        psi = np.zeros((d, d)); psi[2 * x1, 2 * x2 + 1] = 1          # R at x1, L at x2
        if spread: psi[:, :] = 0; psi[np.ix_([2 * x1, 2 * x1 - 1], [2 * x2 + 1, 2 * x2 + 2])] = .5
        if name == 'aligned':
            psi = psi - J @ psi @ J.T; psi /= np.linalg.norm(psi)
        rec, free = [], psi.copy()
        ov = []
        for t in range(steps + 1):
            m = (psi + J @ psi @ J.T) / 2                              # K=-1 part of psi (K = -J x J)
            rec.append(float((m ** 2).sum())); ov.append(float((psi * free).sum()))
            psi = contact * (Us @ psi @ Us.T); free = Us @ free @ Us.T
        out[name] = dict(weight_K_minus=[round(x, 6) for x in rec], final_overlap_with_free=ov[-1])
    return out


def r1(): return meeting(48, 12, 20, 28, False)


def r2(): return meeting(121, 56, 64, 75, True)


def main():
    od = sys.argv[1]; os.makedirs(od, exist_ok=True)
    fn = os.path.join(od, 'result.json')
    if os.path.exists(fn): sys.exit('refusing to overwrite ' + fn)
    res = {}
    res['P1'], res['P2'] = p1_p2()
    res['P3'] = p3(); res['P4'] = p4(); res['P5'] = p5(); res['P6'] = p6(); res['P7'] = p7(); res['P8'] = p8()
    res['E1'], res['E2'], res['E3'], res['E4'] = e123()
    res['E5'] = e5()
    res['R1'] = r1(); res['R2'] = r2()
    ok = all(v['ok'] for k, v in res.items() if 'ok' in v)
    res['all_pass'] = ok
    with open(fn, 'x') as f:
        json.dump(res, f, indent=1, default=float)
    for k, v in res.items():
        if isinstance(v, dict): print(k, 'pass' if v.get('ok') else ('report' if 'ok' not in v else 'FAIL'))
    sys.exit(0 if ok else 1)


main()
