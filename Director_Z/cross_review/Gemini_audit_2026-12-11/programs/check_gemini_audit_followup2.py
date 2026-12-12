r"""check_gemini_audit_followup2.py OUT -- Director Z6, 11 December 2026.
One more sentence of the audit (its "crucial tensor-ordering check", Chapter 3), tested by simulation:
"rho_G x rho_G vs rho_S x rho_S ... differs in 16 of 256 cells, each by 1/4096 in magnitude. Their total variation
distance is 1/512", with the audit's explanation that station A receives (A1, A2) and station B receives (B1, B2)
while rho_G = (I + XZ/2 + ZX/2 + YY/4)/4 and rho_S = (I + XZ/2 + ZX/2)/4 are defined per copy (A_i, B_i).
Near-spacing effects E_uv as in check_gemini_audit_followup.py (two walkers two wells apart, three ticks, contact).
Numerical linear algebra in exact rationals after simplification (sympy); no float decides.

Predicates, fixed before the first run:
 T1 station grouping: the 256 probabilities tr[(E_ab x E_cd) rho], rho = copy-ordered state permuted to
    (A1, A2, B1, B2), differ between G x G and S x S in exactly 16 cells, each by 1/4096 in magnitude; TV = 1/512.
 T2 the 16 cells are the interior x interior ones (all four offsets in {+1, -1}).
 T3 the wrong grouping (each station given one copy, i.e. no permutation): reported, with the number of differing
    cells; predicate: it is NOT 16 (the audit says the count is larger without the regrouping; its figure 112 is
    reported beside the count found, and T3 does not test 112).
 T4 the audit's figure for the wrong grouping is 112: tested separately so that a failure is visible.
"""
import sys, os, json
import sympy as sp
from sympy import Rational as Q, sqrt, I as i
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
X = sp.Matrix([[0, 1], [1, 0]]); Y = sp.Matrix([[0, -i], [i, 0]]); Z = sp.Matrix([[1, 0], [0, -1]])
H = (X + Z) / sqrt(2); kron = sp.kronecker_product; I4 = sp.eye(4)
def effects(d, ticks=3):
    outs = []
    for c1 in (0, 1):
        for c2 in (0, 1):
            st = {(0, c1, d, c2): sp.Integer(1)}
            for _ in range(ticks):
                new = {}
                for (p1, a1, p2, a2), amp in st.items():
                    for b1 in (0, 1):
                        for b2 in (0, 1):
                            w = amp * H[b1, a1] * H[b2, a2]
                            if w == 0: continue
                            q1 = p1 + (1 if b1 == 0 else -1); q2 = p2 + (1 if b2 == 0 else -1)
                            if q1 == q2: w = -w
                            new[(q1, b1, q2, b2)] = new.get((q1, b1, q2, b2), 0) + w
                st = new
            outs.append(st)
    Eff = {}
    for k in set().union(*[set(o) for o in outs]):
        v = sp.Matrix([o.get(k, 0) for o in outs]); pos = (k[0], k[2] - d)
        Eff[pos] = Eff.get(pos, sp.zeros(4, 4)) + v * v.T
    return {k: sp.simplify(v) for k, v in Eff.items()}
E = effects(2)
XZ = kron(X, Z); ZX = kron(Z, X); YY = kron(Y, Y)
G = (I4 + XZ / 2 + ZX / 2 + YY / 4) / 4; S = (I4 + XZ / 2 + ZX / 2) / 4
def permute(M):   # copy order (A1,B1,A2,B2) -> station order (A1,A2,B1,B2): swap qubits 2 and 3
    N = sp.zeros(16, 16)
    def p(idx):
        b = [(idx >> k) & 1 for k in (3, 2, 1, 0)]; b[1], b[2] = b[2], b[1]
        return b[0] * 8 + b[1] * 4 + b[2] * 2 + b[3]
    for r in range(16):
        for c in range(16): N[p(r), p(c)] = M[r, c]
    return N
def table(rho):
    return {(a, b): sp.nsimplify(sp.simplify((kron(E[a], E[b]) * rho).trace())) for a in E for b in E}
GG, SS = kron(G, G), kron(S, S)
tg, ts = table(permute(GG)), table(permute(SS))
diff = {k: tg[k] - ts[k] for k in tg if tg[k] != ts[k]}
R = {}
tv = sum(abs(v) for v in diff.values()) / 2
R['T1'] = {"pass": len(tg) == 256 and len(diff) == 16 and all(abs(v) == Q(1, 4096) for v in diff.values()) and tv == Q(1, 512) and sum(tg.values()) == 1 and sum(ts.values()) == 1,
           "value": {"cells": len(tg), "differing": len(diff), "magnitudes": sorted({str(abs(v)) for v in diff.values()}), "TV": str(tv)}}
R['T2'] = {"pass": all(all(abs(o) == 1 for o in a + b) for (a, b) in diff), "value": sorted(str(k) for k in diff)}
tg2, ts2 = table(GG), table(SS)
diff2 = {k: tg2[k] - ts2[k] for k in tg2 if tg2[k] != ts2[k]}
R['T3'] = {"pass": len(diff2) != 16, "value": {"differing without regrouping": len(diff2), "TV": str(sum(abs(v) for v in diff2.values()) / 2)}}
R['T4'] = {"pass": len(diff2) == 112, "value": len(diff2)}
R['summary'] = {"predicates": 4, "passed": sum(1 for k in ('T1', 'T2', 'T3', 'T4') if R[k]["pass"]), "failed": [k for k in ('T1', 'T2', 'T3', 'T4') if not R[k]["pass"]]}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R['summary'])); print(json.dumps({k: R[k]["value"] for k in ('T1', 'T3', 'T4')}))
