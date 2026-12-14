"""Challenger program for Z6-05 STATEMENT.md (written from the statement text alone).

Model: bits indexed S=0, R1..Rk = 1..k, A = k+1 (convention for A's position varied: P10).
Phase = (q, cnot_targets). Step from (p,b): b_q := x in {0,1}, then b_Ri ^= b_S for each CNOT target; gain from
sign convention c=(o,n): gain -1 exactly when (old b_q, new b_q) == c. Text fixes c=(1,1); others are variations.
Square: amp vector propagated exactly (integers); w = amp^2 / 2^T. Count: w = (#walks)/2^T.

PREDICATES (fixed before first run; each can fail):
 P0  normalization: sum of square law == 1 and sum of count law == 1, every case.
 P1  Structure-carrier: on full vertex set (phase x bits), A^T A == 2 I (exact integers), each vertex has 2 distinct out-arcs.
 P2  Structure-SCC: number of SCCs == 2^max(u-1,0), u = k-|E|; every SCC closed (no arc leaves it).
 P3  F2: E proper subset: for every R-reading r with P(R=r)>0, P(S=0|R=r) == 1/2.  (P3b: conditioning on (R,A) too.)
 P4  F3: E full: P(S xor R1..Rk == s_S) == 1.
 P5  F5': extra copy R_{k+1} (CNOT target in phase 1, never H'd), every start bit of it: TV between square law of
     (S,R1..Rk) without and with the copy == 0 if E proper, == 1/2 if E full.
 P6  F6: count end law == uniform on {b: b_i^b_j == s_i^s_j for all untouched pairs}, 0 elsewhere.
 P7  Reading (count side, precise form): count end law == uniform on phase-0 slice of the start's SCC.
 P8  Reading probe (square side): S-marginal of square law: does it equal s_S w.p.1 for E full? (Predicate: P(S=s_S)==1
     for E full.) Expected to FAIL if 'undone' means S alone is restored; recorded either way.
 P9  Convention range: rerun P3,P4,P5 for sign conventions c in {(1,1),(0,1),(1,0),(0,0)} (same c in all phases) and
     random per-phase mixes; report whether F3's constant s_S changes (P9: F3 value == s_S under every convention).
 P10 A position: put A at index 0 instead (S,R shifted); P3-P6 unchanged.
 P11 E order: apply H_Ri phases in decreasing order; P3-P6 unchanged.
Usage: python3 challenge.py KMAX OUTFILE
"""
import sys, itertools, random
from fractions import Fraction
random.seed(20261211)

def phases(k, E, extra=0, order=+1):
    # bit layout: S=0, R1..R_{k+extra} = 1..k+extra, A = k+extra+1
    nR = k + extra; A = nR + 1
    ph = [(0, ())]
    ph.append((A, tuple(range(1, nR + 1))))
    for i in sorted(E, reverse=(order < 0)):
        ph.append((i, ()))
    ph.append((0, ()))
    return ph, nR + 2

def step_targets(b, q, tg):
    out = []
    for x in (0, 1):
        nb = (b & ~(1 << q)) | (x << q)
        s = (nb >> 0) & 1
        for t in tg:
            if s: nb ^= (1 << t)
        out.append((x, nb))
    return out

def gain(old, new, c):
    return -1 if (old, new) == c else 1

def run(k, E, s, extra=0, conv=None, order=+1):
    ph, n = phases(k, E, extra, order)
    if conv is None: conv = [(1, 1)] * len(ph)
    amp = {s: 1}; cnt = {s: 1}
    for p, (q, tg) in enumerate(ph):
        na, nc = {}, {}
        for b in amp:
            old = (b >> q) & 1
            for x, nb in step_targets(b, q, tg):
                na[nb] = na.get(nb, 0) + amp[b] * gain(old, x, conv[p])
        for b in cnt:
            for x, nb in step_targets(b, q, tg):
                nc[nb] = nc.get(nb, 0) + cnt[b]
        amp, cnt = na, nc
    T = len(ph)
    sq = {b: Fraction(a * a, 2 ** T) for b, a in amp.items() if a}
    co = {b: Fraction(c, 2 ** T) for b, c in cnt.items() if c}
    return sq, co, n

def bit(b, i): return (b >> i) & 1

def structure(k, E):
    ph, n = phases(k, E)
    P = len(ph); N = 1 << n
    verts = [(p, b) for p in range(P) for b in range(N)]
    idx = {v: i for i, v in enumerate(verts)}
    adj = {}
    col = {}
    ok_two = True
    for (p, b) in verts:
        q, tg = ph[p]; old = bit(b, q)
        outs = step_targets(b, q, tg)
        tgts = [((p + 1) % P, nb) for _, nb in outs]
        if tgts[0] == tgts[1]: ok_two = False
        adj[(p, b)] = tgts
        col[(p, b)] = {((p + 1) % P, nb): gain(old, x, (1, 1)) for x, nb in outs}
    # A^T A = 2I : column dot products
    ok_orth = True
    # group columns by targets for efficiency
    by_t = {}
    for v, c in col.items():
        for w in c: by_t.setdefault(w, []).append(v)
    for v, c in col.items():
        if sum(g * g for g in c.values()) != 2: ok_orth = False
        others = set(u for w in c for u in by_t[w] if u != v)
        for u in others:
            if sum(c[w] * col[u].get(w, 0) for w in c) != 0: ok_orth = False
    # SCC via Kosaraju
    order = []; seen = set()
    for v0 in verts:
        if v0 in seen: continue
        stack = [(v0, 0)]; seen.add(v0)
        while stack:
            v, i = stack.pop()
            if i < 2:
                stack.append((v, i + 1)); w = adj[v][i]
                if w not in seen: seen.add(w); stack.append((w, 0))
            else: order.append(v)
    radj = {v: [] for v in verts}
    for v in verts:
        for w in adj[v]: radj[w].append(v)
    comp = {}; nc = 0
    for v0 in reversed(order):
        if v0 in comp: continue
        st = [v0]; comp[v0] = nc
        while st:
            v = st.pop()
            for w in radj[v]:
                if w not in comp: comp[w] = nc; st.append(w)
        nc += 1
    closed = all(comp[w] == comp[v] for v in verts for w in adj[v])
    return ok_two, ok_orth, nc, closed, comp, n

def margR(law, k, withA=False, n=None):
    m = {}
    for b, w in law.items():
        key = tuple(bit(b, i) for i in range(1, k + 1)) + ((bit(b, n - 1),) if withA else ())
        m.setdefault(key, [Fraction(0), Fraction(0)])
        m[key][bit(b, 0)] += w
    return m

def marg_SR(law, k):
    m = {}
    for b, w in law.items():
        key = b & ((1 << (k + 1)) - 1)
        m[key] = m.get(key, 0) + w
    return m

def main():
    KMAX = int(sys.argv[1]); out = open(sys.argv[2], 'x')
    def log(*a):
        print(*a); print(*a, file=out); out.flush()
    tally = {}
    def rec(name, ok, detail=''):
        t = tally.setdefault(name, [0, 0, []]); t[0 if ok else 1] += 1
        if not ok and len(t[2]) < 3: t[2].append(detail)
    convs = [(1, 1), (0, 1), (1, 0), (0, 0)]
    F3vals = {}
    for k in range(1, KMAX + 1):
        full = set(range(1, k + 1))
        for r in range(k + 1):
            for E in itertools.combinations(range(1, k + 1), r):
                E = set(E); u = k - len(E); proper = E != full
                two, orth, nscc, closed, comp, n = structure(k, E)
                rec('P1', two and orth, (k, E))
                rec('P2', nscc == 2 ** max(u - 1, 0) and closed, (k, sorted(E), nscc, closed))
                for s in range(1 << n):
                    sq, co, n = run(k, E, s)
                    rec('P0', sum(sq.values()) == 1 and sum(co.values()) == 1, (k, E, s))
                    if proper:
                        for wa in (False, True):
                            m = margR(sq, k, wa, n)
                            ok = all(v[0] / (v[0] + v[1]) == Fraction(1, 2) for v in m.values() if v[0] + v[1] > 0)
                            rec('P3b' if wa else 'P3', ok, (k, sorted(E), s))
                    else:
                        val = sum(w for b, w in sq.items() if (sum(bit(b, i) for i in range(k + 1)) % 2) == bit(s, 0))
                        rec('P4', val == 1, (k, s, val))
                        pS = sum(w for b, w in sq.items() if bit(b, 0) == bit(s, 0))
                        rec('P8', pS == 1, (k, s, 'P(S=s_S)=%s' % pS))
                    # F5'
                    base = marg_SR(sq, k)
                    for ex in (0, 1):
                        s2 = (s & ((1 << (k + 1)) - 1)) | (ex << (k + 1)) | (bit(s, n - 1) << (k + 2))
                        sq2, _, _ = run(k, E, s2, extra=1)
                        m2 = marg_SR(sq2, k)
                        tv = sum(abs(base.get(x, 0) - m2.get(x, 0)) for x in set(base) | set(m2)) / 2
                        rec('P5', tv == (Fraction(1, 2) if not proper else 0), (k, sorted(E), s, ex, tv))
                    # F6
                    U = [i for i in range(1, k + 1) if i not in E]
                    supp = [b for b in range(1 << n) if all(bit(b, i) ^ bit(b, j) == bit(s, i) ^ bit(s, j) for i in U for j in U)]
                    rec('P6', co == {b: Fraction(1, len(supp)) for b in supp}, (k, sorted(E), s))
                    # Reading count side: uniform on phase-0 slice of SCC
                    c0 = comp[(0, s)]
                    sl = [b for b in range(1 << n) if comp[(0, b)] == c0]
                    rec('P7', co == {b: Fraction(1, len(sl)) for b in sl}, (k, sorted(E), s))
                    # P9 conventions (k<=4 full sweep of uniform conventions; random mixes)
                    if k <= 4:
                        nph = 3 + len(E)
                        cl = [[c] * nph for c in convs] + [[random.choice(convs) for _ in range(nph)] for _ in range(3)]
                        for ci, cv in enumerate(cl):
                            sqc, _, _ = run(k, E, s, conv=cv)
                            if proper:
                                m = margR(sqc, k, False, n)
                                ok = all(v[0] / (v[0] + v[1]) == Fraction(1, 2) for v in m.values() if v[0] + v[1] > 0)
                                rec('P9-F2', ok, (k, sorted(E), s, cv))
                            else:
                                par = {}
                                for b, w in sqc.items():
                                    pv = sum(bit(b, i) for i in range(k + 1)) % 2
                                    par[pv] = par.get(pv, 0) + w
                                det = any(v == 1 for v in par.values())
                                rec('P9-F3det', det, (k, s, cv, par))
                                rec('P9', par.get(bit(s, 0), 0) == 1, (k, s, cv, 'P(parity=s_S)=%s' % par.get(bit(s, 0), 0)))
                                key = (k, tuple(cv), 'uniform' if ci < 4 else 'mix')
                                F3vals.setdefault(key, set()).add((bit(s, 0), par.get(0, 0) == 1 and 0 or (par.get(1, 0) == 1 and 1) or None, tuple(bit(s, i) for i in range(1, k + 2))))
                        # P11 E order reversed
                        sqr, cor, _ = run(k, E, s, order=-1)
                        rec('P11', sqr == sq and cor == co, (k, sorted(E), s))
    for name in sorted(tally):
        p, f, ex = tally[name]
        log('%-8s pass %6d fail %6d  first failures: %s' % (name, p, f, ex))
    # F3 constant under conventions: is the parity a function of s_S only?
    log('F3 constant by convention (uniform conventions; value = parity as a function of start):')
    for key in sorted(F3vals):
        if key[2] != 'uniform': continue
        vals = F3vals[key]
        dep = {}
        for sS, pv, rest in vals: dep.setdefault(sS, set()).add(pv)
        log('  k=%d conv=%s : s_S -> parity values %s' % (key[0], key[1][0], {a: sorted(map(str, b)) for a, b in dep.items()}))
    out.close()

if __name__ == '__main__':
    main()
