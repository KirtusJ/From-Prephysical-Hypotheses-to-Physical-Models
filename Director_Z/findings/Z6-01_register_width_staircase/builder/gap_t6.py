"""gap_t6.py -- decide exactly the t=6 instance(s) of upper_t6_400_1.5.json with alpha != ub.
Predicates fixed before run: G1 SAT (CaDiCaL, XOR chains) for b=alpha rows nonzero on Ubar: SAT -> w=alpha (kappa verified
on all of EE); UNSAT -> w>alpha.  G2 if UNSAT: is there a clique certificate (S, |S|=2^alpha+1, pairwise sums in Ubar)?
G3 exact w by exhaustive maxsub on the complement in Q (independent of SAT)."""
import json, z601b as Z
from pysat.solvers import Cadical153
D = json.load(open("upper_t6_400_1.5.json"))
P, idx, pairs = Z.setting(6); nP = len(P); EE = {p[0] for p in pairs}
res = []
for r in D['rows']:
    if r['ub'] == r['alpha']: continue
    M = frozenset(r['M']); B, Ubar = Z.quotient(M, EE - M); Uc, dq, free = Z.compress(Ubar, set(B), nP)
    b = r['alpha']; s = Cadical153(); nv = [0]
    def new(): nv[0] += 1; return nv[0]
    k = [[new() for j in range(dq)] for i in range(b)]
    def xor2(a, c):
        x = new(); s.add_clause([-a, -c, -x]); s.add_clause([a, c, -x]); s.add_clause([a, -c, x]); s.add_clause([-a, c, x]); return x
    for u in sorted(Uc):
        ps = []
        for i in range(b):
            lits = [k[i][j] for j in range(dq) if u >> j & 1]; x = lits[0]
            for l in lits[1:]: x = xor2(x, l)
            ps.append(x)
        s.add_clause(ps)
    sat = s.solve(); o = dict(M=[[P[i] for i in range(nP) if m >> i & 1] for m in sorted(M)], alpha=b, ub=r['ub'], SB=r['SB'], dimQ=dq, nUbar=len(Uc), SAT_at_alpha=sat)
    if sat:
        mod = set(l for l in s.get_model() if l > 0); rows = [sum(1 << j for j in range(dq) if k[i][j] in mod) for i in range(b)]
        def kappa(v):
            c = Z.reduce_(B, v); c = sum(((c >> f) & 1) << j for j, f in enumerate(free)); return tuple(bin(q & c).count('1') & 1 for q in rows)
        o['verified_merged_exactly_M'] = {e for e in EE if not any(kappa(e))} == set(M)
    else:
        cl, exh = Z.maxclique0(Uc, 1 << b, node_limit=5000000); o['clique_2^alpha+1'] = (cl is not None); o['clique_search_exhaustive'] = exh
        o['clique'] = cl
    dimL, _, exh, nodes = Z.maxsub(set(range(1, 1 << dq)) - Uc, node_limit=3000000)
    o['w_by_maxsub'] = dq - dimL if exh else None; o['maxsub_exhaustive'] = exh
    res.append(o); print(o, flush=True)
open("gap_t6.json", "x").write(json.dumps(res, indent=1))
