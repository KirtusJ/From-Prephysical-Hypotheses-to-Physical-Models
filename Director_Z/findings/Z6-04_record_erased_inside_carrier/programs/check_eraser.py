r"""check_eraser.py OUT -- Director Z6, 11 December 2026. A record written and acted on inside a finite carrier.
Map cell this could change: "Records and measurement" (no finite apparatus inside the carrier; Director G6's
identification limit: a record the walk alone writes and reads is a classical variable for every walker statistic).

Carrier E(P), P a list of phases. Vertices (k, bits): k = phase mod len(P), bits = a tuple over the qubits
S, R, R2, A (R2 present only where used). Phase op = (H on one qubit q) then a permutation of bit-strings (CNOTs).
Arcs from (k, b): to (k+1, perm(b with q=0)) gain +1 and to (k+1, perm(b with q=1)) gain (-1)^{b_q}.
A carrier is a finite digraph (a ring of layers). Start (0, all zeros); read the end vertex after one period.
Square weight w(y) = v(y)^2 / 2^t; count weight c(y) = (number of histories to y) / 2^t.

Variants (phases, qubit order S R R2 A):
  a "kept":    H_S | H_A, S->R | H_A | H_S
  b "erased":  H_S | H_A, S->R | H_R | H_S
  c "copied":  H_S | H_A, S->R, S->R2 | H_R | H_S | H_A          (R erased, its copy R2 not)
  d "both":    H_S | H_A, S->R, S->R2 | H_R | H_R2 | H_S

Predicates, fixed before the first run:
 E1 (exact) every carrier: out-degree two, no parallel arcs, gains +-1, any two distinct columns orthogonal
    (norm-preserving of degree two), finite and strongly connected. Reported: vertices, arcs.
 E2 (exact) square, a: P(S=0) = 1/2 and P(S=0 | R=r) = 1/2 for r = 0, 1.
 E3 (exact) square, b: P(S=0) = 1/2 (the marginal of S does not change) and P(S = r | R = r) = 1 for r = 0, 1.
 E4 (exact) square, c: P(S=0 | R=r) = 1/2 for each r, and P(S=0 | R=r, R2=r2) = 1/2 for each (r, r2).
 E5 (exact) square, d: P(S = r XOR r2 | R=r, R2=r2) = 1 for each (r, r2), and P(S=0 | R=r) = 1/2.
 E6 (exact) count, all four variants: every end vertex reached has the same count weight, so S, R, R2 are
    independent and uniform at the end. Hence b and c (and a) give the same end statistics under the count.
 E7 (exact) the square separates b from c using the end read only: total variation between the end laws of
    (S, R) is 1/2 (b: S = R; c: independent uniform).
"""
import sys, os, json, itertools
from fractions import Fraction as F
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
Q = ['S', 'R', 'R2', 'A']; IX = {q: i for i, q in enumerate(Q)}
def H(q): return ('H', q)
def CX(c, t): return ('CX', c, t)
V = {
 'a': [[H('S')], [H('A'), CX('S', 'R')], [H('A')], [H('S')]],
 'b': [[H('S')], [H('A'), CX('S', 'R')], [H('R')], [H('S')]],
 'c': [[H('S')], [H('A'), CX('S', 'R'), CX('S', 'R2')], [H('R')], [H('S')], [H('A')]],
 'd': [[H('S')], [H('A'), CX('S', 'R'), CX('S', 'R2')], [H('R')], [H('R2')], [H('S')]],
}
def succ(P, k, b):
    ops = P[k]; hq = ops[0][1]; i = IX[hq]; res = []
    for val in (0, 1):
        g = -1 if (val == 1 and b[i] == 1) else 1
        bb = list(b); bb[i] = val
        for op in ops[1:]:
            bb[IX[op[2]]] ^= bb[IX[op[1]]]
        res.append(((k + 1) % len(P), tuple(bb), g))
    return res
R = {}
e1 = {}; ok1 = True
for name, P in V.items():
    verts = [(k, b) for k in range(len(P)) for b in itertools.product((0, 1), repeat=4)]
    cols = {}
    for k, b in verts:
        s = succ(P, k, b); tg = [(x[0], x[1]) for x in s]
        if len(set(tg)) != 2: ok1 = False
        cols[(k, b)] = {(x[0], x[1]): x[2] for x in s}
    for u, v in itertools.combinations(verts, 2):
        com = set(cols[u]) & set(cols[v])
        if com and sum(cols[u][w] * cols[v][w] for w in com) != 0: ok1 = False
    # strong connectivity
    adj = {v: list(cols[v]) for v in verts}
    def reach(src, A):
        seen = {src}; st = [src]
        while st:
            x = st.pop()
            for y in A[x]:
                if y not in seen: seen.add(y); st.append(y)
        return seen
    radj = {v: [] for v in verts}
    for v in verts:
        for w in adj[v]: radj[w].append(v)
    sc = len(reach(verts[0], adj)) == len(verts) and len(reach(verts[0], radj)) == len(verts)
    ok1 &= sc
    e1[name] = {"vertices": len(verts), "arcs": 2 * len(verts), "strongly connected": sc}
R["E1"] = {"pass": ok1, "value": e1}
def run(P):
    st = {(0, (0, 0, 0, 0)): (1, 1)}   # vertex -> (amplitude, number of histories)
    for k in range(len(P)):
        new = {}
        for (kk, b), (amp, n) in st.items():
            for k2, b2, g in succ(P, kk, b):
                a0, n0 = new.get((k2, b2), (0, 0)); new[(k2, b2)] = (a0 + g * amp, n0 + n)
        st = new
    T = len(P)
    sq = {v[1]: F(a * a, 2**T) for v, (a, n) in st.items()}
    ct = {v[1]: F(n, 2**T) for v, (a, n) in st.items()}
    return sq, ct
def marg(law, idx):
    m = {}
    for b, w in law.items():
        key = tuple(b[i] for i in idx); m[key] = m.get(key, F(0)) + w
    return m
def cond(law, target, given):
    j = marg(law, given + [target]); g = marg(law, given); out = {}
    for key, w in g.items():
        if w: out[key] = j.get(key + (0,), F(0)) / w
    return out
L = {n: run(P) for n, P in V.items()}
S, Rr, R2 = 0, 1, 2
a_sq = L['a'][0]
R["E2"] = {"pass": marg(a_sq, [S])[(0,)] == F(1, 2) and all(v == F(1, 2) for v in cond(a_sq, S, [Rr]).values()), "value": {"P(S=0|R)": {str(k): str(v) for k, v in cond(a_sq, S, [Rr]).items()}}}
b_sq = L['b'][0]; cb = cond(b_sq, S, [Rr])
R["E3"] = {"pass": marg(b_sq, [S])[(0,)] == F(1, 2) and cb.get((0,)) == 1 and cb.get((1,)) == 0, "value": {"P(S=0|R)": {str(k): str(v) for k, v in cb.items()}}}
c_sq = L['c'][0]; c1 = cond(c_sq, S, [Rr]); c2 = cond(c_sq, S, [Rr, R2])
R["E4"] = {"pass": all(v == F(1, 2) for v in c1.values()) and all(v == F(1, 2) for v in c2.values()) and len(c2) == 4, "value": {"P(S=0|R)": {str(k): str(v) for k, v in c1.items()}, "P(S=0|R,R2)": {str(k): str(v) for k, v in c2.items()}}}
d_sq = L['d'][0]; d2 = cond(d_sq, S, [Rr, R2]); d1 = cond(d_sq, S, [Rr])
okd = len(d2) == 4 and all(v == (1 if (k[0] ^ k[1]) == 0 else 0) for k, v in d2.items()) and all(v == F(1, 2) for v in d1.values())
R["E5"] = {"pass": okd, "value": {"P(S=0|R,R2)": {str(k): str(v) for k, v in d2.items()}, "P(S=0|R)": {str(k): str(v) for k, v in d1.items()}}}
e6 = {}; ok6 = True
for n in V:
    ct = L[n][1]; vals = set(ct.values()); e6[n] = {"end vertices": len(ct), "weights": sorted(str(v) for v in vals)}
    ok6 &= len(vals) == 1
mb = marg(L['b'][1], [S, Rr]); mc = marg(L['c'][1], [S, Rr])
ok6 &= mb == mc
R["E6"] = {"pass": ok6, "value": e6}
pb = marg(b_sq, [S, Rr]); pc = marg(c_sq, [S, Rr])
keys = set(pb) | set(pc)
tv = sum(abs(pb.get(k, F(0)) - pc.get(k, F(0))) for k in keys) / 2
R["E7"] = {"pass": tv == F(1, 2), "value": {"TV(b, c) on (S,R)": str(tv)}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
