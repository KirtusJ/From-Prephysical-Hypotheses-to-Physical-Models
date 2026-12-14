#!/usr/bin/env python3
"""Follow-up 2 (written after reading the note's checker and stored results).  Exact arithmetic (sympy Rational,
int64 with stated denominators).  Usage: python3 -I own_followup2.py <result.json>  (refuses to overwrite).
Imports my own own_check.py from this file's directory for the walk and helpers (not the note's code).

PREDICATES (fixed before the first run)
 Stored result line "Near/near, near/far, far/near, far/far science TV distances: 1/64, 1/64, 1/64, 0."
  G.1 near/near: counterfeit vs graph differ in 64/256 bins, TV 1/64
  G.2 A near/B far: differ in 16/256 bins, TV 1/64
  G.3 A far/B near: differ in 64/256 bins, TV 1/64
  G.4 far/far: differ in 0/256 bins, TV 0
  G.5 far/near score 4 x(uA1) x(uA2) s(vB1) s(vB2): counterfeit minus graph = -1/2 (unprinted checker predicate)
 Source-detector independence in the PASSIVE section ("What can be established by adding only two spacing
 settings"), which does not restate it.  Instance: fair label t shared by source and detector;
 source_t = F(x)F[I + t C(x)C/16]; station A nominal; station B near effects E_uv + t uv (2/3) YY/64 (interior).
  G.6a hypothesis: both conditional sources PSD, trace 1, marginals F (PPT); B effects PSD (32/32) and complete;
       mean B effects nominal (16/16), i.e. the nine local calibrations at each station are nominal
  G.6b hypothesis: detector is, for each t, a product of real symmetric local effects (64/64 real symmetric)
  G.6c hypothesis: raw four-sign mean on the 81 real product probes is 0 for t=+1, t=-1 (162/162)
  G.6d far operators: sum x(u)e_u = X, sum z(u)e_u = Z, sum e_u = I; science V = 0, d1 = d2 = 1, B = 0
  G.6e all 18 mixed science means m_NQ, m_QN are 0 (18/18)
  G.6f the science raw near/near mean m_NN is NONZERO (value reported): then the displayed passive inequality
       |m_NN| <= |V| + B + (4/g_min) sum(|m_NQ|+|m_QN|) = 0 is violated although both marginals are separable,
       so source-detector independence is used by that section.
 Item 7
  G.7 the 13 lines printed by my run of the note's checker equal the 13 stored strings (compared here again)
"""
import sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
import numpy as np, sympy as sp
import own_check as oc
R = sp.Rational
res = []
def pred(i, s, ok, d=None):
    res.append({'id': i, 'statement': s, 'pass': bool(ok), 'detail': d}); print(('PASS ' if ok else 'FAIL ') + i + ' ' + s + ('' if d is None else ' | ' + str(d))); sys.stdout.flush()
outp = sys.argv[1]
if os.path.exists(outp): print('refusing to overwrite'); sys.exit(3)
storedp, minep = sys.argv[2], sys.argv[3]

En = oc.walk_effects(2); Ef = oc.walk_effects(4)
Om = oc.omega(R(1, 8)); Om_st = oc.to_station(Om); GG_st = oc.to_station(oc.kron(oc.G, oc.G))
EA = {t: oc.modified(En, t, R(2, 3), oc.YY) for t in (1, -1)}; EB = {t: oc.modified(En, t, 3, oc.ZZ) for t in (1, -1)}
sA, sB = 192, 64
Om_i = oc.to_int(Om_st, 64); GG_i = oc.to_int(GG_st, 256)
def dist(setA, setB):
    """returns (counterfeit probs, graph probs) as lists of Rational over 256 outcomes"""
    hc = sum(oc.hist_int(oc.joint_int(EA[t] if setA == 'N' else Ef, EB[t] if setB == 'N' else Ef, sA, sB), Om_i) for t in (1, -1))
    hg = oc.hist_int(oc.joint_int(En if setA == 'N' else Ef, En if setB == 'N' else Ef, sA, sB), GG_i)
    return [R(int(x), 2 * sA * sB * 64) for x in hc], [R(int(x), sA * sB * 256) for x in hg]
want = {('N', 'N'): (64, R(1, 64)), ('N', 'F'): (16, R(1, 64)), ('F', 'N'): (64, R(1, 64)), ('F', 'F'): (0, 0)}
dists = {}
for n, (key, (cnt, tv)) in enumerate(want.items(), 1):
    pc, pg = dist(*key); dists[key] = (pc, pg)
    df = [a - b for a, b in zip(pc, pg)]; nz = sum(1 for x in df if x != 0); tvv = sum(abs(x) for x in df) / 2
    pred('G.%d' % n, 'setting %s/%s: differing bins %d/256 and TV %s' % (key[0], key[1], cnt, tv), nz == cnt and tvv == tv and sum(pc) == 1 and sum(pg) == 1,
         'differing %d/256, TV %s, |diff| values %s' % (nz, tvv, sorted(set(abs(x) for x in df if x != 0))))
xs = lambda u: 4 * ((u == 3) - (u == -3))
pc, pg = dists[('F', 'N')]
sc = [4 * xs(a) * xs(b) * oc.sgn(c) * oc.sgn(d) for (a, b, c, d) in oc.OUTS]
val = sum(s * (a - b) for s, a, b in zip(sc, pc, pg))
pred('G.5', 'far/near score 4 x x s s: counterfeit minus graph = -1/2', val == R(-1, 2), str(val))

# ---- G.6 shared label against the passive bound
I4, I16 = oc.I4, oc.I16
src = {t: oc.to_station(oc.kron(oc.F, oc.F) * (I16 + t * oc.kron(oc.C, oc.C) / 16)) for t in (1, -1)}
src_copy = {t: oc.kron(oc.F, oc.F) * (I16 + t * oc.kron(oc.C, oc.C) / 16) for t in (1, -1)}
EBt = {t: oc.modified(En, t, R(2, 3), oc.YY) for t in (1, -1)}
okS = all(oc.is_psd(src_copy[t]) and src_copy[t].trace() == 1 and oc.ptrace(src_copy[t], 0) == oc.F and oc.ptrace(src_copy[t], 1) == oc.F for t in (1, -1)) and oc.is_psd(oc.ptrans(oc.F))
npsd = sum(oc.is_psd(e) for t in (1, -1) for e in EBt[t].values())
comp = all(sum(EBt[t].values(), sp.zeros(4, 4)) == I4 for t in (1, -1))
mean_nom = sum((EBt[1][k] + EBt[-1][k]) / 2 == En[k] for k in En)
pred('G.6a', 'conditional sources PSD, trace 1, marginals F (PPT); B effects PSD and complete; mean B effects nominal',
     okS and npsd == 32 and comp and mean_nom == 16, 'sources ok=%s; B effects PSD %d/32; complete=%s; mean nominal %d/16' % (okS, npsd, comp, mean_nom))
nreal = sum(1 for t in (1, -1) for st in (En, EBt[t]) for e in st.values() if e == e.T and all(x.is_real for x in e))
pred('G.6b', 'conditional detector = product of real symmetric local effects', nreal == 64, '%d/64' % nreal)
rawS = lambda E: sum((oc.sgn(u) * oc.sgn(v) * e for (u, v), e in E.items()), sp.zeros(4, 4))
SA = rawS(En); SBt = {t: rawS(EBt[t]) for t in (1, -1)}
probes = oc.probes81()
nzero = sum(1 for t in (1, -1) for p in probes if (oc.kron(SA, SBt[t]) * p).trace() == 0)
pred('G.6c', 'raw four-sign mean zero on the 81 real product probes for each t', nzero == 162, '%d/162' % nzero)
e1 = oc.one_coin_far()
Xop = sum((xs(u) * e1[u] for u in oc.OFFS), sp.zeros(2, 2)); Zop = sum((2 * oc.sgn(u) * e1[u] for u in oc.OFFS), sp.zeros(2, 2)); Iop = sum((e1[u] for u in oc.OFFS), sp.zeros(2, 2))
avg_copy = (src_copy[1] + src_copy[-1]) / 2
d1 = oc.ev(avg_copy, oc.D1); d2 = oc.ev(avg_copy, oc.D2); V = oc.ev(avg_copy, oc.VOP); K = oc.ev(avg_copy, oc.KOP); B = 2 * (2 - d1 - d2)
pred('G.6d', 'far score operators are X, Z, I; science V=0, d1=d2=1, B=0 (true K of the ensemble = 0)',
     Xop == oc.X and Zop == oc.Z and Iop == oc.I2 and V == 0 and d1 == 1 and d2 == 1 and B == 0 and K == 0, 'd=%s,%s V=%s B=%s K=%s' % (d1, d2, V, B, K))
one = {'I': oc.I2, 'X': oc.X, 'Z': oc.Z}
Qs = {a + b: oc.kron(one[a], one[b]) for a in 'IXZ' for b in 'IXZ'}
mNQ = {q: sum((oc.kron(SA, Qm) * src[t]).trace() for t in (1, -1)) / 2 for q, Qm in Qs.items()}
mQN = {q: sum((oc.kron(Qm, SBt[t]) * src[t]).trace() for t in (1, -1)) / 2 for q, Qm in Qs.items()}
nz18 = sum(1 for v in list(mNQ.values()) + list(mQN.values()) if v == 0)
pred('G.6e', 'all 18 mixed science means are 0', nz18 == 18, '%d/18' % nz18)
mNN = sum((oc.kron(SA, SBt[t]) * src[t]).trace() for t in (1, -1)) / 2
pred('G.6f', 'science raw near/near mean m_NN is nonzero while the passive right side is 0', mNN != 0, 'm_NN = %s ; right side = %s' % (mNN, abs(V) + B))
stored = json.load(open(storedp))['joint_detector_test']['checks']; mine = open(minep).read().splitlines()
pred('G.7', 'checker output lines equal stored check strings', mine == stored, '%d/%d equal' % (sum(a == b for a, b in zip(mine, stored)), len(stored)))
nf = sum(1 for r in res if not r['pass'])
json.dump({'argv': sys.argv, 'predicates': len(res), 'failed': nf, 'results': res}, open(outp, 'x'), indent=1, default=str)
print('predicates %d failed %d' % (len(res), nf)); sys.exit(1 if nf else 0)
