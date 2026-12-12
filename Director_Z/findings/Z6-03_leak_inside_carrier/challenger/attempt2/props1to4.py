"""Challenger program for Propositions 1-4 (written from STATEMENT.md only).
Usage: python3 props1to4.py OUTFILE T2 T3 T4
  T2: max t for explicit-vertex check of Prop 2 (tree stored vertex by vertex)
  T3: max t for brute-force history enumeration (Prop 3)
  T4: max T for Prop 4
Vertices: ('L',x,a) line, ('T',w) tree; ('F',x,a) full-line vertices of the measured walk.
All arithmetic exact (int, Fraction) except the final printing of 2/pi - a_T (mpmath, 50 digits).

Predicates (fixed before first run):
 P1a: on the truncation x<=X1, tree depth<=K1, every vertex has exactly 2 distinct successors (no parallel arcs).
 P1b: every pair of distinct columns in that truncation has inner product 0 (exact ints); column norm^2 = 2.
 P2a: for m in {--,++}, a in {+1,-1}, 1<=t<=T2, 0<=k<=t-1: sum_{|w|=k} v(T(w))^2/2^t == P_stop(t-k) (unnormalized reading).
 P2b: no tree vertex of depth >= t is reached at time t (so k range 0..t-1 is exhaustive).
 P2c: line square weight == 1 - sum_{s<=t} P_stop(s).
 P2d (alternative reading, renormalized conditional stop probability q(s)=P_stop(s)/(1-sum_{r<s}P_stop(r))): reported, not
      a predicate of the statement; we record whether depth-k weight equals q(t-k) for all cases (expected False).
 P3a: for t<=T3 by enumeration of all 2^t histories: #histories ending at T(w) (|w|=k>=1) == #histories ending at root at time t-k.
 P3b: the earliest tick at which the root receives histories of both gains equals 5 (each m, a separately).
 P3c: there is a tick t<=T3 and a tree vertex receiving >=2 histories (path on the line not kept); earliest such reported.
 P4a: for 1<=T<=T4: c_T (computed by count propagation, not by formula) == 1 - C(T,floor(T/2))/2^T exactly.
 P4b: a_T nondecreasing in T for 1<=T<=T4 (exact), and a_T < 2/pi (50-digit mpmath).
 P4c: for T in {100,200,400,800} (if <=T4): 2/pi - a_T rounded to 3 significant digits equals 3.12e-5, 7.88e-6, 1.98e-6, 4.96e-7.
 P4d: a_T is identical (exact) across the four (m,a) combos for every T<=T4.
"""
import sys, os, itertools
from fractions import Fraction
from math import comb
import mpmath
mpmath.mp.dps = 50

def succ_D(v, m):
    if v[0] == 'T':
        return [(('T', v[1] + '0'), 1), (('T', v[1] + '1'), 1)]
    _, x, a = v
    right = ('L', x + 1, 1)
    left = ('L', x - 1, -1) if x >= 2 else ('T', '')
    gr = -1 if (m == '++' and a == 1) else 1
    gl = -1 if (m == '--' and a == -1) else 1
    return [(right, gr), (left, gl)]

def succ_F(v, m):
    _, x, a = v
    gr = -1 if (m == '++' and a == 1) else 1
    gl = -1 if (m == '--' and a == -1) else 1
    return [(('F', x + 1, 1), gr), (('F', x - 1, -1), gl)]

def measured(m, a, T):
    """P_stop(s), s=1..T, unnormalized. u = sqrt2^t * psi (integers)."""
    u = {('F', 1, a): 1}; P = [None]
    for t in range(1, T + 1):
        nu = {}
        for v, amp in u.items():
            for w, g in succ_F(v, m):
                nu[w] = nu.get(w, 0) + g * amp
        stop = sum(val * val for w, val in nu.items() if w[1] == 0)
        P.append(Fraction(stop, 2 ** t))
        u = {w: val for w, val in nu.items() if w[1] != 0 and val != 0}
    return P

def main():
    out, T2, T3, T4 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    f = open(out, 'x')
    def say(*s):
        line = ' '.join(str(z) for z in s); print(line); f.write(line + '\n'); f.flush()
    say('argv', sys.argv)
    combos = [(m, a) for m in ('--', '++') for a in (1, -1)]
    # ---- Prop 1
    X1, K1 = 25, 6
    for m in ('--', '++'):
        verts = [('L', x, a) for x in range(1, X1 + 1) for a in (1, -1)] + \
                [('T', ''.join(b)) for k in range(K1 + 1) for b in itertools.product('01', repeat=k)]
        cols = {v: dict() for v in verts}
        ok_a = True
        for v in verts:
            s = succ_D(v, m)
            if len(s) != 2 or s[0][0] == s[1][0]: ok_a = False
            for w, g in s: cols[v][w] = cols[v].get(w, 0) + g
        bad = 0; npairs = 0; normok = all(sum(g * g for g in c.values()) == 2 for c in cols.values())
        for i, v in enumerate(verts):
            for w in verts[i + 1:]:
                npairs += 1
                ip = sum(g * cols[w].get(r, 0) for r, g in cols[v].items())
                if ip != 0: bad += 1; say('P1b FAIL pair', m, v, w, ip)
        say('P1', m, 'vertices', len(verts), 'P1a', ok_a, 'P1b pairs', npairs, 'nonzero', bad, 'norm2', normok)
    # ---- Prop 2
    P = {c: measured(c[0], c[1], max(T2, T4)) for c in combos}
    for (m, a) in combos:
        v = {('L', 1, a): 1}
        n2a = n2b = n2c = 0; f2a = f2b = f2c = 0; d_alt_all = True
        Pm = P[(m, a)]
        for t in range(1, T2 + 1):
            nv = {}
            for x, amp in v.items():
                for w, g in succ_D(x, m):
                    nv[w] = nv.get(w, 0) + g * amp
            v = nv
            depthw = {}
            for w, amp in v.items():
                if w[0] == 'T':
                    depthw[len(w[1])] = depthw.get(len(w[1]), 0) + amp * amp
            n2b += 1
            if any(k >= t for k in depthw): f2b += 1; say('P2b FAIL', m, a, t)
            for k in range(t):
                n2a += 1
                lhs = Fraction(depthw.get(k, 0), 2 ** t)
                if lhs != Pm[t - k]: f2a += 1; say('P2a FAIL', m, a, t, k, lhs, Pm[t - k])
                surv = 1 - sum(Pm[1:t - k])
                if surv != 0:
                    q = Pm[t - k] / surv
                    if lhs != q: d_alt_all = False
            line = Fraction(sum(amp * amp for w, amp in v.items() if w[0] == 'L'), 2 ** t)
            n2c += 1
            if line != 1 - sum(Pm[1:t + 1]): f2c += 1; say('P2c FAIL', m, a, t)
        say('P2', m, a, 'P2a fails', f2a, 'of', n2a, '| P2b fails', f2b, 'of', n2b, '| P2c fails', f2c, 'of', n2c,
            '| P2d renormalized reading holds for all:', d_alt_all)
        say('  P_stop(1..12)', [str(z) for z in Pm[1:13]])
    # ---- Prop 3 (brute force)
    for (m, a) in combos:
        first_mixed = None; first_merge = None; f3a = n3a = 0
        roothist = {}
        for t in range(1, T3 + 1):
            cnt = {}; gains = {}
            for bits in itertools.product((0, 1), repeat=t):
                cur = ('L', 1, a); g = 1
                for b in bits:
                    cur, gg = succ_D(cur, m)[b]; g *= gg
                if cur[0] == 'T':
                    cnt[cur] = cnt.get(cur, 0) + 1
                    gains.setdefault(cur, set()).add(g)
            roothist[t] = cnt.get(('T', ''), 0)
            if first_mixed is None and gains.get(('T', ''), set()) == {1, -1}: first_mixed = t
            if first_merge is None and any(c >= 2 for c in cnt.values()): first_merge = t
            for w, c in cnt.items():
                k = len(w[1])
                if k >= 1:
                    n3a += 1
                    if c != roothist.get(t - k, 0): f3a += 1; say('P3a FAIL', m, a, t, w, c)
        say('P3', m, a, 'P3a fails', f3a, 'of', n3a, '| first tick with both root gains', first_mixed,
            '(P3b', first_mixed == 5, ') | first tick a tree vertex gets >=2 histories', first_merge,
            '| root counts', [roothist[t] for t in range(1, T3 + 1)])
    # ---- Prop 4
    two_pi = 2 / mpmath.pi
    targets = {100: '3.12e-5', 200: '7.88e-6', 400: '1.98e-6', 800: '4.96e-7'}
    aT_all = {}
    for (m, a) in combos:
        u = {('L', 1, a): 1}; cnt = {('L', 1, a): 1}
        tree_sq = Fraction(0); tree_count = 0  # tree_count = #histories on tree at time T
        f4a = f4b = 0; prev = Fraction(-1); aT = {}
        for T in range(1, T4 + 1):
            nu = {}; nc = {}; root_amp = 0; root_cnt = 0
            for x, amp in u.items():
                for w, g in succ_D(x, m):
                    if w[0] == 'T': root_amp += g * amp
                    else: nu[w] = nu.get(w, 0) + g * amp
            for x, c in cnt.items():
                for w, g in succ_D(x, m):
                    if w[0] == 'T': root_cnt += c
                    else: nc[w] = nc.get(w, 0) + c
            u, cnt = nu, nc
            # tree vertices have in-degree 1 (only arc into T(w), w nonempty, is from T(w[:-1])), so the
            # square weight of the whole tree at T is sum_s root_amp(s)^2 * 2^(T-s) / 2^T and counts double each tick.
            tree_sq += Fraction(root_amp * root_amp, 2 ** T)
            tree_count = 2 * tree_count + root_cnt
            cT = Fraction(tree_count, 2 ** T)
            if cT != 1 - Fraction(comb(T, T // 2), 2 ** T): f4a += 1; say('P4a FAIL', m, a, T)
            # cross-check with the line: line square weight = 1 - a_T
            lin = Fraction(sum(z * z for z in u.values()), 2 ** T)
            if lin + tree_sq != 1: say('P4 cross-check FAIL', m, a, T)
            if tree_sq < prev or not (mpmath.mpf(tree_sq.numerator) / tree_sq.denominator < two_pi): f4b += 1; say('P4b FAIL', m, a, T)
            prev = tree_sq; aT[T] = tree_sq
            if T in targets:
                d = two_pi - mpmath.mpf(tree_sq.numerator) / tree_sq.denominator
                s = mpmath.nstr(d, 3, min_fixed=1, max_fixed=0)
                s2 = '%.2e' % float(d)
                s2n = s2.replace('e-0', 'e-')
                say('P4c', m, a, 'T', T, '2/pi-a_T =', mpmath.nstr(d, 8), 'rounded', s2n, 'target', targets[T], 'match', s2n == targets[T])
        aT_all[(m, a)] = aT
        say('P4', m, a, 'P4a fails', f4a, 'of', T4, '| P4b fails', f4b, 'of', T4, '| a_T for T=1..10', [str(aT[T]) for T in range(1, 11)])
    same = all(aT_all[c][T] == aT_all[combos[0]][T] for c in combos for T in range(1, T4 + 1))
    say('P4d a_T identical across combos for all T<=T4:', same)
    if not same:
        for T in (1, 2, 3, 4, 5, 6, 10, 100):
            if T <= T4: say('  T', T, [str(aT_all[c][T]) for c in combos])
    f.close()
main()
