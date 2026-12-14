"""Independent rebuild of the eleven-tick W5 claims in Neon's consolidated packet (11 Dec 2026) and in
Director Codex's character_seed.md (branch head 0171ad55). Own path enumeration; no code of either is imported.
Map cell: none (records row, architecture result; Director Codex's lane; principal's request).
Conventions (from parity.md, read): sharp start site 0 rail +1; each tick: Hadamard coin (sign -1 only for
rail -1 -> -1), move to x + r_new; arrival write at tick s, site y (s = 1..9): cumulative XOR of the flux row,
leftmost arrival write 0; rows [1],[2,2],[1,0,1],[4]*4,[8]*5,...,[128]*9. Static field: phase z_x per departure from x.
Predicates fixed before the first run (all exact integers unless marked FLOAT):
 C1  2048 paths, 22 endpoints (x,r); within an endpoint the tick-0 and tick-10 departure sites are common.
 C2  with m_x = max-min of interior (ticks 1..9) visit counts, d_tot = sum_x m_x has maximum 34, attained exactly at
     (-1,-1) and (1,1); largest single m_x is 5; every path has exactly 9 interior visits (homogeneity).
 C3  least K with 2^N * 34^K < M^K equals Neon's table: N=315: 346,109,65,29; N=266: 292,92,55,25 for M=64,256,1024,65536.
 C4  the 8-bit table is a witness: for every endpoint, same-tag path pairs cancel at every visit-difference
     (so the endpoint law is field-independent), and P_e = (#paths)/2048.
 C5  unique-path endpoints are exactly (-11,-1),(-9,1),(9,-1),(11,1); endpoints with |x-r| = 8 number 4 and their
     same-endpoint path pairs give exactly 42 distinct non-zero XOR tag differences.
 C6  A (17 fields 'B5 panel i', sha256 first 21 bytes mod 2; 374 x 256): every column sum per field 2048; rank 256
     modulo 13 and modulo 101.
 C7  first 16 fields: rank <= 251 (= 250 on zero-sum changes + the constant).
 C8  FLOAT-proposed, integer-checked left inverse at scale 2^28: residual 550832, gain 6003221165 (Neon's figures;
     these depend on the pinv rounding and may differ), and (s-res)*D >= 2048*256*gain holds for D = 11,749,152.
 C9  all 255 seven-bit linear projections (uniform on ker u): worst max-endpoint gap over the panel is exactly 10/2048, at u = 44.
 C10 zero field, site -7, bit 7 (others traced): block*2048 in order (neg,0),(neg,1),(pos,0),(pos,1) equals Codex's
     matrix; (p,Cxx,Cyy,Czz)*2048 = (55,-16,12,35); Q = -Cxx+Cyy+Czz-p = 8/2048; Fourier-dephased control Q = -39/2048.
 C11 single-bit rail/bit partial transpose negative (some principal minor < 0) at exactly: bit 7, sites -9,-7,-5,5,7,9.
 C12 after CNOT 7->2 (b2 ^= b7): no (site,bit) pair has a negative principal minor; encoded numerators
     X X(7)X(2), Y Y(7)X(2), Z Z(7) are (-16,12,35).
 C13 field index 0, recoded, site +7, bit 7: the partial transpose has a 3x3 principal minor equal to -49 (scale 2048^3).
"""
import sys, itertools, hashlib
from collections import defaultdict
from fractions import Fraction
import numpy as np, sympy as sp
from flint import nmod_mat
out = open(sys.argv[1], 'x'); R = {}
def rec(k, ok, msg):
    R[k] = bool(ok); s = f"{k} {'PASS' if ok else 'FAIL'}: {msg}"; print(s); out.write(s + '\n'); out.flush()

rows = {1: [1], 2: [2, 2], 3: [1, 0, 1]}
for s in range(4, 10): rows[s] = [1 << (s - 2)] * s
write = {}
for s, row in rows.items():
    acc = 0; ys = list(range(-s, s + 1, 2)); write[(s, ys[0])] = 0
    for i, f in enumerate(row): acc ^= f; write[(s, ys[i + 1])] = acc
# paths: (departure sites tuple of length 11, endpoint x, rail, sign, tag)
paths = [((), 0, 1, 1, 0)]
for t in range(11):
    nx = []
    for dep, x, r, sg, tag in paths:
        for rn in (1, -1):
            nx.append((dep + (x,), x + rn, rn, -sg if (r == -1 and rn == -1) else sg, tag ^ write.get((t + 1, x + rn), 0)))
    paths = nx
ends = defaultdict(list)
for dep, x, r, sg, tag in paths: ends[(x, r)].append((dep, sg, tag))
E = sorted(ends)
rec('C1', len(paths) == 2048 and len(E) == 22 and all(len({d[0] for d, _, _ in ends[e]}) == 1 and {d[10] for d, _, _ in ends[e]} == {e[0] - e[1]} for e in E), f"{len(paths)} paths, {len(E)} endpoints")
dt = {}; mx = 0
for e in E:
    sites = sorted({v for d, _, _ in ends[e] for v in d[1:10]}); tot = 0
    for sx in sites:
        c = [d[1:10].count(sx) for d, _, _ in ends[e]]; tot += max(c) - min(c); mx = max(mx, max(c) - min(c))
    dt[e] = tot
top = max(dt.values())
rec('C2', top == 34 and sorted(e for e in E if dt[e] == top) == [(-1, -1), (1, 1)] and mx == 5, f"max d_tot {top} at {sorted(e for e in E if dt[e]==top)}; max m_x {mx}; d_tot by endpoint {dt}")
def leastK(N, M):
    K = 1
    while (1 << N) * 34 ** K >= M ** K: K += 1
    return K
tabK = {N: [leastK(N, M) for M in (64, 256, 1024, 65536)] for N in (315, 266)}
rec('C3', tabK == {315: [346, 109, 65, 29], 266: [292, 92, 55, 25]}, f"{tabK}")
bad = 0
for e in E:
    c = defaultdict(int)
    for (d1, s1, t1), (d2, s2, t2) in itertools.combinations(ends[e], 2):
        if t1 == t2:
            v = defaultdict(int)
            for a in d1: v[a] += 1
            for a in d2: v[a] -= 1
            key = tuple(sorted((k, n) for k, n in v.items() if n)); nkey = tuple(sorted((k, -n) for k, n in v.items() if n))
            c[min(key, nkey)] += s1 * s2 * (2 if key == nkey else 1)
    bad += sum(1 for val in c.values() if val)
rec('C4', bad == 0, f"non-cancelling same-tag frequency classes: {bad}")
uniq = [e for e in E if len(ends[e]) == 1]; near = [e for e in E if abs(e[0] - e[1]) == 8]
nd = {t1 ^ t2 for e in near for (_, _, t1), (_, _, t2) in itertools.combinations(ends[e], 2)} - {0}
rec('C5', uniq == [(-11, -1), (-9, 1), (9, -1), (11, 1)] and len(near) == 4 and len(nd) == 42, f"unique {uniq}; near {near}; XOR differences {len(nd)}")
H = np.array([[1 if bin(a & k).count('1') % 2 == 0 else -1 for k in range(256)] for a in range(256)], dtype=object)
def field(i): return [b % 2 for b in hashlib.sha256(f"B5 panel {i}".encode('ascii')).digest()[:21]]
def amps(e, fld, recode=None):
    a = [0] * 256
    for d, sg, tag in ends[e]:
        par = sum(fld[v + 10] for v in d) & 1 if fld else 0
        tg = recode(tag) if recode else tag
        a[tg] += -sg if par else sg
    return a
def block(fld):
    rows_ = []
    for e in E:
        a = np.array(amps(e, fld), dtype=object); rows_.append([int(v) ** 2 for v in a.dot(H)])
    return rows_
blocks = [block(field(i)) for i in range(17)]
colok = all(sum(b[r][k] for r in range(22)) == 2048 for b in blocks for k in range(256))
A = [r for b in blocks for r in b]
rk = {p: nmod_mat(A, p).rank() for p in (13, 101)}
rec('C6', colok and rk == {13: 256, 101: 256} and len(A) == 374, f"shape {len(A)}x256; column sums 2048: {colok}; ranks {rk}")
rk16 = {p: nmod_mat(A[:16 * 22], p).rank() for p in (13, 101, 1000003)}
rec('C7', max(rk16.values()) <= 251, f"rank of first 16 fields {rk16} (bound 251)")
An = np.array(A, dtype=np.float64); s = 2 ** 28
L = np.rint(s * np.linalg.pinv(An)).astype(np.int64); Ai = np.array(A, dtype=np.int64)
Err = s * np.eye(256, dtype=np.int64) - L @ Ai
res = int(np.abs(Err).sum(axis=1).max()); gain = int(np.abs(L).sum(axis=1).max())
Dmin = -(-2048 * 256 * gain // (s - res))
rec('C8', res == 550832 and gain == 6003221165 and (s - res) * 11749152 >= 2048 * 256 * gain, f"residual {res}, gain {gain}; least integer D with (s-res)*D >= 2048*256*gain is {Dmin}")
sv = np.linalg.svd(An / 2048, compute_uv=False)
out.write(f"  FLOAT informational: sigma_max {sv[0]:.6f} sigma_min {sv[-1]:.6e} cond {sv[0]/sv[-1]:.4e} ||P^+||_inf {np.linalg.norm(np.linalg.pinv(An/2048), np.inf):.2f}\n")
worst = None
for u in range(1, 256):
    ker = [k for k in range(256) if bin(k & u).count('1') % 2 == 0]
    g = max(abs(Fraction(sum(A[r][k] for k in ker), 128) - Fraction(sum(A[r]), 256)) for r in range(374)) / 2048
    if worst is None or g < worst[0]: worst = (g, u)
rec('C9', worst == (Fraction(10, 2048), 44), f"worst gap {worst[0]} at u = {worst[1]}")
# two-qubit blocks: rail x one bit, at a site, other bits traced. rail index: 0 = negative, 1 = positive (Codex's order)
def rho(site, bit, fld=None, recode=None):
    M = [[0] * 4 for _ in range(4)]
    vec = {}
    for ri, r in ((0, -1), (1, 1)):
        e = (site, r)
        vec[ri] = amps(e, fld, recode) if e in ends else [0] * 256
    for tag_rest in range(256):
        if (tag_rest >> bit) & 1: continue
        v = [vec[ri][tag_rest | (b << bit)] for ri in (0, 1) for b in (0, 1)]
        for i in range(4):
            for j in range(4): M[i][j] += v[i] * v[j]
    return M
M7 = rho(-7, 7)
codex = [[36, 5, 1, -7], [5, 9, -1, -7], [1, -1, 1, -1], [-7, -7, -1, 9]]
X = sp.Matrix([[0, 1], [1, 0]]); Y = sp.Matrix([[0, -sp.I], [sp.I, 0]]); Z = sp.Matrix([[1, 0], [0, -1]]); I2 = sp.eye(2)
def ev(M, P): return sp.simplify((sp.Matrix(M) * P).trace())
kp = sp.kronecker_product
vals = (ev(M7, sp.eye(4)), ev(M7, kp(X, X)), ev(M7, kp(Y, Y)), ev(M7, kp(Z, Z)))
Q = -vals[1] + vals[2] + vals[3] - vals[0]
Xb = kp(I2, X); Md = (sp.Matrix(M7) + Xb * sp.Matrix(M7) * Xb) / 2
vd = (ev(Md, sp.eye(4)), ev(Md, kp(X, X)), ev(Md, kp(Y, Y)), ev(Md, kp(Z, Z))); Qd = -vd[1] + vd[2] + vd[3] - vd[0]
rec('C10', M7 == codex and vals == (55, -16, 12, 35) and Q == 8 and Qd == -39, f"block {M7}; (p,XX,YY,ZZ) = {vals}; Q = {Q}/2048; dephased (p,XX,YY,ZZ) = {vd}, Q = {Qd}/2048")
def pt_neg(M):
    T = [[M[(i & 2) | (j & 1)][(j & 2) | (i & 1)] for j in range(4)] for i in range(4)]   # transpose on the bit
    mins = []
    for k in range(1, 5):
        for idx in itertools.combinations(range(4), k):
            mins.append((int(sp.Matrix([[T[a][b] for b in idx] for a in idx]).det()), idx))
    return [m for m in mins if m[0] < 0]
sites = sorted({e[0] for e in E})
neg = sorted((b, x) for b in range(8) for x in sites if pt_neg(rho(x, b)))
rec('C11', neg == [(7, x) for x in (-9, -7, -5, 5, 7, 9)], f"{len(sites)} sites x 8 bits; negative at {neg}")
rc = lambda t: t ^ (((t >> 7) & 1) << 2)
neg2 = sorted((b, x) for b in range(8) for x in sites if pt_neg(rho(x, b, None, rc)))
# encoded read: decode then use original observables == original numerators on the two-bit fragment; compute directly
def rho3(site, fld=None, recode=None):   # rail x bit7 x bit2
    vec = {ri: (amps((site, r), fld, recode) if (site, r) in ends else [0] * 256) for ri, r in ((0, -1), (1, 1))}
    M = sp.zeros(8, 8)
    for rest in range(256):
        if rest & 0b10000100: continue
        v = [vec[ri][rest | (b7 << 7) | (b2 << 2)] for ri in (0, 1) for b7 in (0, 1) for b2 in (0, 1)]
        M += sp.Matrix(v) * sp.Matrix(v).T
    return M
M3 = rho3(-7, None, rc)
enc = (sp.simplify((M3 * kp(X, X, X)).trace()), sp.simplify((M3 * kp(Y, Y, X)).trace()), sp.simplify((M3 * kp(Z, Z, I2)).trace()))
rec('C12', neg2 == [] and enc == (-16, 12, 35), f"recoded negatives {neg2}; encoded numerators {enc}")
f0 = field(0); Mf = rho(7, 7, f0, rc); ng = pt_neg(Mf)
rec('C13', any(m[0] == -49 and len(m[1]) == 3 for m in ng), f"field 0, site +7, recoded bit 7: negative principal minors {ng}")
out.write("SUMMARY " + str(R) + "\n"); out.close()
