"""run_t9.py [TARGET] [NODELIMIT]   (exhaustive setting at t=9; no randomness; seed 20261113 set anyway)

Pattern M0 = the ten merged enclosed sets given in the brief (position law, t=9).
HYPOTHESES tested first (each reported): H1 every element of M0 is an enclosed set at t=9;
 H2 M0 is closed: span(M0) & EE == M0; H3 M0 passes the position law (convention: pairs with a
 common end vertex, keys (x_t,{d,-d})); H3v (reported only) passes the vertex law; H4 SB(M0)==5
 with shattered sets taken by definition.
PREDICATES (fixed before first run):
 Q1 there is a subspace A of F_2^P, dim A >= TARGET (default 6), with every nonzero element in U+span(M0).
    The found basis is re-verified by brute force in F_2^P (all 2^dim-1 elements, all of span(M0)).
 Q2 (upper bound) a 6-row matrix kappa with kappa(M0)=0 and kappa(u)!=0 for all u in U exists (SAT);
    verified directly on all of EE.  Q2' same with 5 rows: expected UNSAT if Q1 holds.
"""
import sys, json, random, itertools, time
import z601b as Z
random.seed(20261113)
TARGET = int(sys.argv[1]) if len(sys.argv) > 1 else 6
NL = int(sys.argv[2]) if len(sys.argv) > 2 else 3000000
SATB = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else []
T = 9
out = open(f"t9_target{TARGET}_nl{NL}_sat{'-'.join(map(str,SATB))}.json", "x")
M0p = [[(4,-1),(6,-1)], [(4,1),(6,1)], [(2,-1),(3,-2),(4,-1),(7,-2)], [(2,-1),(3,-2),(6,-1),(7,-2)],
       [(2,-1),(4,-1),(5,0),(7,0)], [(2,1),(4,1),(5,0),(7,0)], [(2,-1),(5,0),(6,-1),(7,0)],
       [(2,1),(5,0),(6,1),(7,0)], [(2,1),(3,2),(4,1),(7,2)], [(2,1),(3,2),(6,1),(7,2)]]
P, idx, pairs = Z.setting(T); nP = len(P)
EE = {p[0] for p in pairs}
M0 = frozenset(sum(1 << idx[p] for p in m) for m in M0p)
R = {}
R['H1'] = all(m in EE for m in M0)
V = Z.span(M0)
R['rankM'] = len(V).bit_length()-1
R['H2_closed'] = (EE & V == set(M0))
R['span_meet_EE_size'] = len(EE & V)
Kv, Kp = Z.keycoefs(pairs, 'vertex'), Z.keycoefs(pairs, 'position')
R['H3_pass_position'] = Z.passing(Kp, M0); R['H3v_pass_vertex'] = Z.passing(Kv, M0)
shat = Z.shattered_sets(nP, EE)
R['n_shattered'] = len(shat); R['SB'] = Z.SB(shat, M0); R['H4'] = (R['SB'] == 5)
U = EE - M0
B, Ubar = Z.quotient(M0, U)
Uc, dq, free = Z.compress(Ubar, set(B), nP)
R['dimQ'] = dq; R['Ubar_size'] = len(Uc); R['U_size'] = len(U)
print(R, flush=True)
t0 = time.time()
alpha, basis, exh, nodes = Z.maxsub(Uc, target=TARGET, node_limit=NL)
R['alpha_found'] = alpha; R['search_exhaustive'] = exh; R['nodes'] = nodes; R['secs'] = round(time.time()-t0, 1)
# lift basis to F_2^P (canonical reps: zero on pivots)
lift = [sum(((c >> j) & 1) << f for j, f in enumerate(free)) for c in basis]
# independent brute-force verification in F_2^P
ok = True; wit = []
for k in range(1, 1 << len(lift)):
    a = 0
    for i, b in enumerate(lift):
        if k >> i & 1: a ^= b
    ms = [m for m in V if (a ^ m) in U]
    if not ms: ok = False
    wit.append((a, ms[0] if ms else None))
R['Q1_verified_bruteforce'] = ok and len(Z.rref(lift)) == len(lift)
R['Q1'] = R['Q1_verified_bruteforce'] and alpha >= TARGET
toP = lambda v: [P[i] for i in range(nP) if v >> i & 1]
R['A_basis'] = [toP(b) for b in lift]
R['A_basis_int'] = lift
print({k: R[k] for k in ('alpha_found', 'search_exhaustive', 'nodes', 'secs', 'Q1_verified_bruteforce', 'Q1')}, flush=True)
for bb in SATB:
    from pysat.solvers import Cadical153
    s = Cadical153(); nv = [0]
    def new(): nv[0] += 1; return nv[0]
    k = [[new() for j in range(dq)] for i in range(bb)]
    def xor2(a, b):
        c = new(); s.add_clause([-a, -b, -c]); s.add_clause([a, b, -c]); s.add_clause([a, -b, c]); s.add_clause([-a, b, c]); return c
    for u in sorted(Uc):
        ps = []
        for i in range(bb):
            lits = [k[i][j] for j in range(dq) if u >> j & 1]
            x = lits[0]
            for l in lits[1:]: x = xor2(x, l)
            ps.append(x)
        s.add_clause(ps)
    t0 = time.time(); sat = s.solve(); R[f'SAT_b{bb}'] = sat; R[f'SAT_b{bb}_secs'] = round(time.time()-t0, 1)
    if sat:
        mod = set(l for l in s.get_model() if l > 0)
        rows = [sum(1 << j for j in range(dq) if k[i][j] in mod) for i in range(bb)]
        def kappa(v):
            c = Z.reduce_(B, v); c = sum(((c >> f) & 1) << j for j, f in enumerate(free))
            return tuple(bin(r & c).count('1') & 1 for r in rows)
        zero = tuple([0]*bb)
        R[f'SAT_b{bb}_verified'] = all(kappa(m) == zero for m in M0) and all(kappa(u) != zero for u in U)
        R[f'SAT_b{bb}_merged_exactly_M0'] = {e for e in EE if kappa(e) == zero} == set(M0)
        # kappa as rows on F_2^P : value on each plaquette
        R[f'SAT_b{bb}_kappa_plaquette_values'] = {str(P[i]): kappa(1 << i) for i in range(nP)}
    print({kk: R[kk] for kk in R if kk.startswith(f'SAT_b{bb}') and 'values' not in kk}, flush=True)
R['argv'] = sys.argv
out.write(json.dumps(R, indent=1)); out.close()
