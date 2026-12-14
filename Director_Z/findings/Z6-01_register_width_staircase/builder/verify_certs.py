"""verify_certs.py -- independent brute-force re-verification in F_2^P of the certificates (no quotient code used for the test
itself: membership a in U+span(M) is tested as: exists m in span(M) with a^m in EE and a^m not in M).
C1 t=9: the 7 basis vectors of t9_target7_nl3000000_sat.json are independent and all 127 nonzero combinations lie in U+span(M0).
C2 t=9: the 7-row kappa of upper_t9_7_76_1000.json (given by plaquette values, extended linearly) vanishes on exactly M0 within EE.
C3 t=6: the clique of gap_t6.json lifted to F_2^P: 9 vectors (with 0), all 36 pairwise sums lie in U+span(M).
C4 t=5: list the patterns of small_t5_all.jsonl with SB<alpha; print the smallest."""
import json, itertools, z601b as Z
from run_t9_pattern import M0p
R = {}
P, idx, pairs = Z.setting(9); nP = len(P); EE = {p[0] for p in pairs}
M0 = {sum(1 << idx[p] for p in m) for m in M0p}; V = Z.span(M0)
inUV = lambda a, V, M, EE: any(((a ^ m) in EE and (a ^ m) not in M) for m in V)
D = json.load(open("t9_target7_nl3000000_sat.json")); A = [sum(1 << idx[tuple(p)] for p in b) for b in D['A_basis']]
R['C1_independent'] = len(Z.rref(A)) == 7
R['C1_all127'] = all(inUV(a, V, M0, EE) for a in (Z.span(A) - {0})) and len(Z.span(A)) == 128
R['C1_basis'] = D['A_basis']
D = json.load(open("upper_t9_7_76_1000.json")); kv = {eval(k): int(v, 2) for k, v in D['kappa_plaquette_values'].items()}
def kap(e):
    x = 0
    for i in range(nP):
        if e >> i & 1: x ^= kv[P[i]]
    return x
R['C2_kernel_meet_EE_equals_M0'] = {e for e in EE if kap(e) == 0} == M0
R['C2_kappa'] = D['kappa_plaquette_values']
P6, idx6, pairs6 = Z.setting(6); EE6 = {p[0] for p in pairs6}
G = json.load(open("gap_t6.json"))[0]; M6 = {sum(1 << idx6[tuple(p)] for p in m) for m in G['M']}; V6 = Z.span(M6)
B6 = Z.rref(M6); free = [i for i in range(len(P6)) if i not in B6]
S = [0] + [sum(((c >> j) & 1) << f for j, f in enumerate(free)) for c in G['clique']]
R['C3_size'] = len(set(S)); R['C3_pairs_ok'] = all(inUV(a ^ b, V6, M6, EE6) for a, b in itertools.combinations(S, 2))
R['C3_closed'] = (V6 & EE6 == M6)
R['C3_S'] = [[P6[i] for i in range(len(P6)) if s >> i & 1] for s in S]
P5 = Z.plaquettes(5)
rows = [json.loads(l) for l in open("small_t5_all.jsonl")][:-1]
lt = sorted([r for r in rows if r['SB'] < r['alpha']], key=lambda r: r['nM'])
R['C4_count'] = len(lt); R['C4_smallest'] = dict(M=[[P5[i] for i in range(6) if m >> i & 1] for m in lt[0]['M']], SB=lt[0]['SB'], alpha=lt[0]['alpha'], w=lt[0]['w'])
open("verify_certs.json", "x").write(json.dumps(R, indent=1)); print(json.dumps(R))
