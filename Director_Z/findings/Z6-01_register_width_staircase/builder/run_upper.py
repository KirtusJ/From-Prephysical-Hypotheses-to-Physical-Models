"""run_upper.py MODE ARGS  (seed 20261113; result file 'x')
 MODE t9 B SECS NL : (a) hill-climb (WalkSAT-like, numpy) for a B-row kappa-bar on Q=F_2^P/span(M0) nonzero on all of Ubar;
                     success is verified directly on F_2^P: kappa(m)=0 for the 10 m in M0, kappa(e)!=0 for all 2275 other
                     enclosed sets.  (b) maxsub target 7 with node limit NL (is alpha(M0) >= 7 ?).
 MODE t6 NS SECS   : NS random subspaces L of F_2^10 (dim uniform 0..10) plus L=0; pattern M=EE&L (closed by construction,
                     hypothesis rechecked); SB, alpha (exhaustive DFS) and an upper bound ub = least B<=4.. found by hill-climb
                     (each B tried SECS seconds).  PREDICATES fixed before run: R1 SB<=alpha (all); R2 alpha<=ub (all);
                     R3 alpha==ub (count; where it holds w=alpha exactly; where it fails w is in [alpha,ub], undecided).
A hill-climb failure proves nothing."""
import sys, json, random, time
import numpy as np
import z601b as Z
from run_t9_pattern import M0p
random.seed(20261113); rng = np.random.default_rng(20261113)
def hill(Uc, dq, b, secs):
    if not Uc: return []
    Um = np.array([[(u >> j) & 1 for j in range(dq)] for u in sorted(Uc)], dtype=np.int64)
    t0 = time.time()
    if b == 0: return None
    K = rng.integers(0, 2, size=(b, dq))
    def unc(K): return np.flatnonzero(~((Um @ K.T) & 1).any(axis=1))
    cur = unc(K)
    while len(cur) and time.time() - t0 < secs:
        u = Um[rng.choice(cur)]; i = rng.integers(b); j = rng.choice(np.flatnonzero(u))
        K[i, j] ^= 1; new = unc(K)
        if len(new) <= len(cur) or rng.random() < 0.02: cur = new
        else: K[i, j] ^= 1
    return None if len(cur) else [int(sum(int(K[i, j]) << j for j in range(dq))) for i in range(b)]
mode = sys.argv[1]
out = open("upper_" + "_".join(sys.argv[1:]) + ".json", "x")
if mode == 't9':
    Bw, secs, NL = int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    P, idx, pairs = Z.setting(9); nP = len(P); EE = {p[0] for p in pairs}
    M0 = frozenset(sum(1 << idx[p] for p in m) for m in M0p); U = EE - M0
    B, Ubar = Z.quotient(M0, U); Uc, dq, free = Z.compress(Ubar, set(B), nP)
    R = {}
    rows = hill(Uc, dq, Bw, secs); R['hill_found'] = rows is not None
    if rows:
        def kappa(v):
            c = Z.reduce_(B, v); c = sum(((c >> f) & 1) << j for j, f in enumerate(free))
            return tuple(bin(r & c).count('1') & 1 for r in rows)
        zero = tuple([0]*Bw)
        R['verified_merged_exactly_M0'] = {e for e in EE if kappa(e) == zero} == set(M0)
        R['kappa_plaquette_values'] = {str(P[i]): ''.join(map(str, kappa(1 << i))) for i in range(nP)}
    print({k: v for k, v in R.items() if 'values' not in k}, flush=True)
    a, basis, exh, nodes = Z.maxsub(Uc, target=7, node_limit=NL)
    R.update(alpha_target7_found=a, exhaustive=exh, nodes=nodes); R['argv'] = sys.argv
    print({k: v for k, v in R.items() if 'values' not in k}, flush=True)
    out.write(json.dumps(R, indent=1))
else:
    NS, secs = int(sys.argv[2]), float(sys.argv[3])
    P, idx, pairs = Z.setting(6); nP = len(P); EE = {p[0] for p in pairs}
    Kv, Kp = Z.keycoefs(pairs, 'vertex'), Z.keycoefs(pairs, 'position'); shat = Z.shattered_sets(nP, EE)
    pats = {frozenset()}
    for _ in range(NS):
        L = Z.span([random.randrange(1, 1 << nP) for _ in range(random.randint(0, nP))]); pats.add(frozenset(EE & L))
    st = dict(patterns=len(pats), qualify=0, R1_fail=0, R2_fail=0, R3_equal=0, R3_gap=0, SB_lt_alpha=0, pass_vertex=0, pass_position=0)
    dist = {}; rowsout = []
    for M in sorted(pats, key=lambda m: (len(m), sorted(m))):
        B, Ubar = Z.quotient(M, EE - M)
        if 0 in Ubar: continue
        st['qualify'] += 1
        Uc, dq, free = Z.compress(Ubar, set(B), nP)
        alpha, _, exh, _ = Z.maxsub(Uc); assert exh
        sb = Z.SB(shat, M); ub = None
        for b in range(alpha, 6):
            r = hill(Uc, dq, b, secs)
            if r is not None: ub = b; break
        pv, pp = Z.passing(Kv, M), Z.passing(Kp, M)
        st['R1_fail'] += sb > alpha; st['R2_fail'] += (ub is not None and alpha > ub)
        st['R3_equal'] += (ub == alpha); st['R3_gap'] += (ub != alpha); st['SB_lt_alpha'] += sb < alpha
        st['pass_vertex'] += pv; st['pass_position'] += pp
        k = f"SB{sb}_a{alpha}_ub{ub}" + ("_passV" if pv else "") + ("_passP" if pp else ""); dist[k] = dist.get(k, 0) + 1
        rowsout.append(dict(M=sorted(M), SB=sb, alpha=alpha, ub=ub, pv=pv, pp=pp))
    st['dist'] = dict(sorted(dist.items())); st['argv'] = sys.argv
    out.write(json.dumps(dict(summary=st, rows=rowsout))); print(json.dumps(st, indent=1))
out.close()
