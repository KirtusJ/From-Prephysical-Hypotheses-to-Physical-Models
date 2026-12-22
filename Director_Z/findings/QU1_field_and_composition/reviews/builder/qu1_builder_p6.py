#!/usr/bin/env python3
"""QU1 builder, P6 (necessity of Full_k). Usage: python3 qu1_builder_p6.py OUTFILE (mode 'x'). Seed 20261113.
Imports arithmetic and carriers from qu1_builder.py in the same folder (sha256 recorded in NOTES.txt).

HYPOTHESIS TEST per case: A satisfies (H) and nu_A = 0 (complex type); at length k, Full_k(A) is false by the predicted
rank (two or more vertices with collinear value sets); C = R2K4 has two records c0,c1 at length k each reached by walks
of both character values +1 and -1. Cases failing the test are reported and skipped; the count qualifying is reported.
P6: for A in {C3K4, C4K4}, k in {2}, with y0,y1 the first two collinear vertices, p_j = a value at y_j:
  psi+- = e0e0 (x) f0 +- e1e1 (x) f0 + e0e1 (x) f1 -+ e1e0 (x) f1, where e_j = single walk of value p_j, and the
  sign -1 is carried by a C-walk of value -chi(w_c) at c (w_c the fixed lowest-gain walk used in q).
  (a) realizable (witness search as in qu1_builder.py); (b) q(psi+;a_i(x)a_j) == q(psi-;a_i(x)a_j) for a sampled basis
  of S_A with rank equal to the predicted rank; (c) q differs on T = e0e0 + e1e1. All three = PASS.
"""
import sys, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from qu1_builder import *
def main():
    out = open(sys.argv[1], 'x')
    def W(*a):
        s = ' '.join(str(x) for x in a); print(s); out.write(s+'\n'); out.flush()
    rng = random.Random(SEED); fails = 0; qual = 0
    W('command:', ' '.join(sys.argv), 'seed', SEED)
    Cc = CARRIERS['R2K4']
    for Anm in ('C3K4', 'C4K4'):
        A = CARRIERS[Anm]
        for k in (2,):
            nt, nu, _ = hyp(A)
            MA = mults(A, k); VA = vertices(MA); rp, col = predicted_rank(A, MA, VA)
            colv = [y for y in VA if col[y]]
            MC = mults(Cc, k); VC = vertices(MC)
            signed = [y for y in VC if {chi(2, g) for (yy, g) in MC if yy == y} == {chi(2, 0), chi(2, 1)}]
            ok_h = nt and nu == 0 and rp < len(VA)**2 and len(colv) >= 2 and len(signed) >= 2
            W('P6 hyp', Anm, 'k', k, '(H)', nt, 'nu', nu, 'pred rank', rp, 'm^2', len(VA)**2, 'collinear', colv,
              'C signed records', signed, 'qualifies', ok_h)
            if not ok_h: continue
            qual += 1
            y0, y1 = colv[0], colv[1]; c0, c1 = signed[0], signed[1]
            e0 = single(A, MA, y0); e1 = single(A, MA, y1)
            # fixed walks used by q are lowest gain (gain 0 -> value +1); the -1 walk has gain 1
            fpos = {c: {(c,): chi(2, 0)} for c in (c0, c1)}
            fneg = {c: {(c,): chi(2, 1)} for c in (c0, c1)}
            assert min(g for (yy, g) in MC if yy == c0) == 0 and min(g for (yy, g) in MC if yy == c1) == 0
            psi = {}
            for sg in (1, -1):
                psi[sg] = lin((C1, flat(tens(e0, e0, fpos[c0]))), (C1, flat(tens(e1, e1, fpos[c0] if sg == 1 else fneg[c0]))),
                              (C1, flat(tens(e0, e1, fpos[c1]))), (C1, flat(tens(e1, e0, fneg[c1] if sg == 1 else fpos[c1]))))
            okr = all(realizable([A, A, Cc], [MA, MA, MC], psi[s])[0] for s in (1, -1))
            _, _, (rs, basis) = span_basis(A, k, rng, 400, rp)
            bd = [lst2dict(a, VA) for a in basis]; okb = rs == rp
            for ai in bd:
                for aj in bd:
                    T = flat(tens(ai, aj))
                    if q(psi[1], T, Cc, MC, VC) != q(psi[-1], T, Cc, MC, VC): okb = False
            T = lin((C1, flat(tens(e0, e0))), (C1, flat(tens(e1, e1))))
            okT = realizable([A, A], [MA, MA], T)[0]
            qp, qm = q(psi[1], T, Cc, MC, VC), q(psi[-1], T, Cc, MC, VC)
            ok = okr and okb and okT and qp != qm; fails += not ok
            W('P6', Anm, 'k', k, 'y0,y1', y0, y1, 'c0,c1', c0, c1, 'realizable', okr, 'S_A', rs, '/', rp,
              'products agree on', len(bd)**2, ':', okb, 'T realizable', okT, 'q', qp, 'vs', qm, 'PASS' if ok else 'FAIL')
    W('qualifying cases', qual, 'TOTAL FAIL', fails)
    out.close(); sys.exit(1 if fails else 0)
if __name__ == '__main__':
    main()
