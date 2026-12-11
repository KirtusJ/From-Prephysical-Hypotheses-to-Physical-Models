"""Follow-up (written after run 2; run 2 kept as results_attack_run2.txt).
P7b  F1 both directions, with the checker's agreement test corrected: run 2 counted
     agreement as changed == cond, which is the negation of F1 (checker error, kept).
     Agreement is (not changed) == cond.
P8c  F2 on the run-2 failures: recheck each with the FULL set of degree-2 4th-root steps on
     N=4 (all 3 pairings x 64 x 64 blocks, and row permutations within pairs absorbed since
     the 64 blocks already include row swaps).  PASS iff every changed instance is seen.
"""
import importlib.util, sys, os, numpy as np, itertools
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'attack.py')).read()
# reuse definitions only (up to P7-P9 loop)
CUTMARK = 1
src = src.replace("OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results_attack_run2.txt')",
                  "OUT = os.path.join(%r, '..', 'results_followup.txt')" % here)
src = src.replace("TXT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'text')", "TXT = os.path.join(%r, '..', 'text')" % here)
cut = src.index("tot = {'n': 0")
g = {'__file__': os.path.join(here, 'attack.py')}
exec(compile(src[:cut], 'attack_defs', 'exec'), g)
log = g['log']; B4 = g['B4']; reduced_after = g['reduced_after']; instr = g['instr']
full = []
for pairing in ([(0,1),(2,3)], [(0,2),(1,3)], [(0,3),(1,2)]):
    for b1 in B4:
        for b2 in B4:
            X = np.zeros((4,4), dtype=complex); (a,b),(c,e) = pairing
            X[np.ix_([a,b],[a,b])] = b1; X[np.ix_([c,e],[c,e])] = b2; full.append(X)
n = agree = ch = f2fail = 0; examples = []
for A, N in [(a, 2) for a in g['walk2']] + [(a, 4) for a in g['walk4']]:
    D2 = g['deg2_2'] if N == 2 else full
    for k in range(4):
        for C0, C1 in instr:
            psi, rho, rhop, cv, dC = reduced_after(A, k, C0, C1, N); n += 1
            changed = not np.array_equal(rho, rhop)
            cond = all(np.allclose(cv[x], cv[y]) for x in range(N) for y in range(N) if abs(rho[x, y]) > 0.5)
            agree += ((not changed) == cond)
            if not changed: continue
            ch += 1
            D = rhop - rho
            seen = False
            for Bm in D2:
                if not np.allclose(np.diag(Bm @ D @ Bm.conj().T), 0): seen = True; break
            if not seen:
                f2fail += 1
                if len(examples) < 2: examples.append((N, A, k, D))
log('P7b instances', n, 'F1 agree', agree)
log('P8c changed', ch, 'F2 unseen with full degree-2 set', f2fail)
for e in examples: log('example N', e[0], 'A', e[1].tolist(), 'k', e[2], 'Delta', e[3].tolist())
log('SUMMARY P7b:%s P8c:%s' % ('PASS' if agree == n else 'FAIL', 'PASS' if f2fail == 0 else 'FAIL'))
