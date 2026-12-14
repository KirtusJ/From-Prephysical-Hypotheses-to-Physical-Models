r"""check_eraser_followup.py OUT -- Director Z6, 11 December 2026. Follow-up to check_eraser.py run1, whose E1 FAILED
and is kept: variants a and b carried the qubit R2, which no phase touches, so their 64-vertex digraph is two
disjoint copies (R2 = 0 and R2 = 1) and not strongly connected. The fault is the construction's, not the claim's.

 E1' (exact) with the qubits of each variant restricted to those its phases use (a, b: S R A; c, d: S R R2 A),
     every carrier is finite, strongly connected, of out-degree two, without parallel arcs, with gains +-1 and
     pairwise orthogonal columns. Reported: vertices.
 E8 (exact) the end laws of E2 to E7 are unchanged by the restriction (computed again on the restricted carriers):
     b gives P(S=r | R=r) = 1, c gives P(S=0 | R, R2) = 1/2 everywhere, the count gives uniform end weights.
 E9 (exact) the period is not needed for the conclusion: running b for one period from each of the 2^3 basis
     starts at phase 0, the square end law of (S XOR s0, R XOR r0) given A is the same as from the zero start
     (the record works from every sharp start, not only one).
"""
import sys, os, json, itertools
from fractions import Fraction as F
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
def H(q): return ('H', q)
def CX(c, t): return ('CX', c, t)
V = {
 'a': (['S', 'R', 'A'], [[H('S')], [H('A'), CX('S', 'R')], [H('A')], [H('S')]]),
 'b': (['S', 'R', 'A'], [[H('S')], [H('A'), CX('S', 'R')], [H('R')], [H('S')]]),
 'c': (['S', 'R', 'R2', 'A'], [[H('S')], [H('A'), CX('S', 'R'), CX('S', 'R2')], [H('R')], [H('S')], [H('A')]]),
 'd': (['S', 'R', 'R2', 'A'], [[H('S')], [H('A'), CX('S', 'R'), CX('S', 'R2')], [H('R')], [H('R2')], [H('S')]]),
}
def succ(Qs, P, k, b):
    IX = {q: i for i, q in enumerate(Qs)}; ops = P[k]; i = IX[ops[0][1]]; res = []
    for val in (0, 1):
        g = -1 if (val == 1 and b[i] == 1) else 1
        bb = list(b); bb[i] = val
        for op in ops[1:]: bb[IX[op[2]]] ^= bb[IX[op[1]]]
        res.append(((k + 1) % len(P), tuple(bb), g))
    return res
R = {}; e1 = {}; ok = True
for name, (Qs, P) in V.items():
    verts = [(k, b) for k in range(len(P)) for b in itertools.product((0, 1), repeat=len(Qs))]
    cols = {}
    for k, b in verts:
        s = succ(Qs, P, k, b)
        if len({(x[0], x[1]) for x in s}) != 2: ok = False
        cols[(k, b)] = {(x[0], x[1]): x[2] for x in s}
    for u, v in itertools.combinations(verts, 2):
        com = set(cols[u]) & set(cols[v])
        if com and sum(cols[u][w] * cols[v][w] for w in com) != 0: ok = False
    def reach(src, A):
        seen = {src}; st = [src]
        while st:
            x = st.pop()
            for y in A[x]:
                if y not in seen: seen.add(y); st.append(y)
        return seen
    adj = {v: list(cols[v]) for v in verts}; radj = {v: [] for v in verts}
    for v in verts:
        for w in adj[v]: radj[w].append(v)
    sc = len(reach(verts[0], adj)) == len(verts) and len(reach(verts[0], radj)) == len(verts)
    ok &= sc; e1[name] = {"vertices": len(verts), "strongly connected": sc}
R["E1'"] = {"pass": ok, "value": e1}
def run(Qs, P, start):
    st = {(0, start): (1, 1)}
    for _ in range(len(P)):
        new = {}
        for (kk, b), (amp, n) in st.items():
            for k2, b2, g in succ(Qs, P, kk, b):
                a0, n0 = new.get((k2, b2), (0, 0)); new[(k2, b2)] = (a0 + g * amp, n0 + n)
        st = new
    T = len(P)
    return {v[1]: F(a * a, 2**T) for v, (a, n) in st.items()}, {v[1]: F(n, 2**T) for v, (a, n) in st.items()}
def marg(law, idx):
    m = {}
    for b, w in law.items():
        key = tuple(b[i] for i in idx); m[key] = m.get(key, F(0)) + w
    return m
def cond(law, target, given):
    j = marg(law, given + [target]); g = marg(law, given)
    return {k: j.get(k + (0,), F(0)) / w for k, w in g.items() if w}
Lb = run(*V['b'], (0, 0, 0)); Lc = run(*V['c'], (0, 0, 0, 0))
cb = cond(Lb[0], 0, [1]); cc = cond(Lc[0], 0, [1, 2])
ok8 = cb == {(0,): 1, (1,): 0} and all(v == F(1, 2) for v in cc.values()) and len(cc) == 4
for n in V:
    Qs, P = V[n]; ct = run(Qs, P, tuple([0] * len(Qs)))[1]; ok8 &= len(set(ct.values())) == 1
R["E8"] = {"pass": bool(ok8), "value": {"b P(S=0|R)": {str(k): str(v) for k, v in cb.items()}, "c P(S=0|R,R2)": {str(k): str(v) for k, v in cc.items()}}}
ref = None; ok9 = True; rows = {}
for s0, r0, a0 in itertools.product((0, 1), repeat=3):
    sq = run(*V['b'], (s0, r0, a0))[0]
    law = {}
    for (s, r, a), w in sq.items():
        key = (s ^ s0, r ^ r0); law[key] = law.get(key, F(0)) + w
    rows[str((s0, r0, a0))] = {str(k): str(v) for k, v in sorted(law.items())}
    if ref is None: ref = law
    ok9 &= law == ref
R["E9"] = {"pass": bool(ok9), "value": rows}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
