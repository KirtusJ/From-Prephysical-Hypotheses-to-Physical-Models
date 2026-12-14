"""Z6-08: clocks with three states and arc gains in {0, 1, -1, i, -i}.

By Theorem 2 (under H'', d1 = d2) a clock is in the class iff
T1*T2 = 0 and T1*T1 + T2*T2 = kappa I. This program enumerates ALL pairs
(T1, T2) with those entries that satisfy the right-hand side, column by
column, for m = 2 (control) and m = 3. It does not form the joint step, so it
tests the right-hand side only; the equivalence with class membership is
Theorem 2 (checked exhaustively at m = 2 in clock_struct.py and by the
challenger).

A column is (t1, t2) in {0, +-1, +-i}^(2m), norm^2 = kappa.
Conditions on columns c, c':  <t1_c, t2_c'> = 0 for all c, c' (c = c'
included);  <t1_c, t1_c'> + <t2_c, t2_c'> = 0 for c != c'.
"Branches": some column has t1 != 0 and t2 != 0.

Predicates, fixed before the run:
 M2  control, m = 2: 768 clocks, of which 384 branch (the counts of
     clock_struct.py and clock_indep.py, obtained there by forming A*A).
 M3  m = 3, stated before the run as a conjecture from a hand argument for
     one rank pattern only: NO clock with three states branches.
 Reported: the number of three-state clocks satisfying the conditions, by
 kappa; and, if M3 fails, up to five branching examples.
"""
import sys, json, itertools
out = sys.argv[1]; fh = open(out, 'x'); R = {}
V = (0, 1, -1, 1j, -1j)
ip = lambda a, b: sum(x.conjugate() * y for x, y in zip(a, b))
def run(m):
    cols = {}
    for v in itertools.product(V, repeat=2 * m):
        t1, t2 = v[:m], v[m:]; k = sum(abs(x) ** 2 for x in v)
        if k == 0 or ip(t1, t2) != 0: continue
        cols.setdefault(int(round(k)), []).append((t1, t2))
    tot = {}; br = {}; ex = []
    for k, cs in cols.items():
        n = len(cs)
        comp = [[(ip(a[0], b[1]) == 0 and ip(b[0], a[1]) == 0 and ip(a[0], b[0]) + ip(a[1], b[1]) == 0) for b in cs] for a in cs]
        isb = [any(x != 0 for x in a[0]) and any(x != 0 for x in a[1]) for a in cs]
        t = b = 0
        def rec(sel):
            nonlocal t, b
            if len(sel) == m:
                t += 1
                if any(isb[i] for i in sel):
                    b += 1
                    if len(ex) < 5: ex.append([[[str(z) for z in cs[i][0]], [str(z) for z in cs[i][1]]] for i in sel])
                return
            for j in range(n):
                if all(comp[i][j] for i in sel): rec(sel + [j])
        rec([])
        if t: tot[k] = t; br[k] = b
    return tot, br, ex
t2, b2, _ = run(2); t3, b3, ex3 = run(3)
R['m2'] = {'by_kappa': t2, 'branching_by_kappa': b2}; R['m3'] = {'by_kappa': t3, 'branching_by_kappa': b3, 'examples': ex3}
R['M2'] = sum(t2.values()) == 768 and sum(b2.values()) == 384
R['M3'] = sum(b3.values()) == 0
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
