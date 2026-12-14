r"""check_redundant_followup.py OUT -- Director Z6, 11 December 2026. Follow-up to check_redundant.py run1, whose F1
(strong connectivity) and F4 (all 2^n end vertices reached under the count) FAILED and are kept. Diagnosis, written
after the failure: two copies that no phase acts on keep their XOR fixed under every phase (CNOT S->Ri flips both),
so with u >= 2 untouched copies the digraph splits by those u-1 parities and the count reaches fewer end vertices.

 F1' (exact) every carrier C(k, E): out-degree two, no parallel arcs, gains +-1, orthogonal columns; the number of
     strongly connected components equals 2^(max(u-1, 0)), u = k - |E|, and every component is itself closed
     (no arc leaves it), so each component is a carrier of the class.
 F4' (exact) count, every C(k, E) and sharp start: every end vertex reached has the same weight and the number
     reached is 2^(n - max(u-1, 0)), n = k + 2 qubits.
"""
import sys, os, json, itertools
from fractions import Fraction as Fr
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'check_redundant.py')).read().split("R = {}; ok1 = True")[0]
src = src.replace('out = sys.argv[1]\nassert not os.path.exists(out), "refusing to overwrite " + out\n', '')
ns = {}; exec(src, ns); build, succ, run = ns['build'], ns['succ'], ns['run']
def sccs(verts, adj):
    index = {}; low = {}; onst = set(); st = []; comps = []; c = [0]
    sys.setrecursionlimit(10000)
    def strong(v):
        index[v] = low[v] = c[0]; c[0] += 1; st.append(v); onst.add(v)
        for w in adj[v]:
            if w not in index: strong(w); low[v] = min(low[v], low[w])
            elif w in onst: low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = set()
            while True:
                w = st.pop(); onst.discard(w); comp.add(w)
                if w == v: break
            comps.append(comp)
    for v in verts:
        if v not in index: strong(v)
    return comps
ok1 = ok4 = True; rows = {}
for k in range(1, 5):
    for m in range(k + 1):
        for E in itertools.combinations(range(1, k + 1), m):
            Q, ix, P = build(k, E); n = len(Q); u = k - m
            verts = [(p, b) for p in range(len(P)) for b in itertools.product((0, 1), repeat=n)]
            cols = {v: {(x[0], x[1]): x[2] for x in succ(ix, P, *v)} for v in verts}
            good = all(len(c) == 2 for c in cols.values())
            byrow = {}
            for v, c in cols.items():
                for w in c: byrow.setdefault(w, []).append(v)
            for w, vs in byrow.items():
                for a, b in itertools.combinations(vs, 2):
                    if sum(cols[a][z] * cols[b][z] for z in set(cols[a]) & set(cols[b])) != 0: good = False
            comps = sccs(verts, {v: list(cols[v]) for v in verts})
            closed = all(all(w in comp for v in comp for w in cols[v]) for comp in comps)
            want = 2**max(u - 1, 0)
            ok1 &= good and closed and len(comps) == want
            nreach = set()
            for start in itertools.product((0, 1), repeat=n):
                sq, ct = run(ix, P, start)
                ok4 &= len(set(ct.values())) == 1 and len(ct) == 2**(n - max(u - 1, 0))
            rows[str((k, E))] = {"components": len(comps), "expected": want}
R = {"F1'": {"pass": bool(ok1), "value": rows}, "F4'": {"pass": bool(ok4), "value": {}}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps({k: v["pass"] for k, v in R.items()}), sum(1 for r in rows.values() if r["components"] != r["expected"]))
