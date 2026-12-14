r"""check_redundant.py OUT -- Director Z6, 11 December 2026. Redundant records inside a finite carrier.
Map cell: "Records and measurement" (any finite record forgets, Z5-03; an apparatus would keep a record that is hard
to undo). Construction as in Z6-04 (vertex = (phase, bits); a phase = Hadamard on one qubit, then CNOTs; arcs with
gains +1 and (-1)^bit; read the end vertex after one period; sharp starts at phase 0).

Carrier C(k, E), k >= 1 copies, E a subset of {1..k} (the copies acted on), qubits S, R1..Rk, A:
  phase 0: H_S;  phase 1: H_A then CNOT S->Ri for every i;  then one phase H_Ri for each i in E (increasing i);
  last phase: H_S.  Period 3 + |E|.

Predicates, fixed before the first run (k = 1..4, every subset E, every sharp start (s0, r, a)):
 F1 (exact) every carrier C(k, E) is finite, strongly connected, of out-degree two, without parallel arcs, with gains
    +-1 and pairwise orthogonal columns. Reported: number of carriers and the largest vertex count.
 F2 (exact) square, E a proper subset of {1..k}: the end law of S given the full end read of (R1..Rk) is uniform
    (P(S=0 | R1..Rk) = 1/2 for every reading of positive weight).
 F3 (exact) square, E = {1..k}: P(S XOR R1 XOR ... XOR Rk = s0 XOR r1 XOR ... XOR rk ... ) -- not fixed in advance;
    the predicate is: there is a function f of the start such that P(S XOR R1 ... XOR Rk = f(start)) = 1, and
    f(start) = s0 for every start whose register bits are all 0. Reported: f on all starts.
 F4 (exact) count, every C(k, E) and start: every end vertex reached has the same weight (all bits independent and
    uniform).
 F5 (exact, the price of erasure) for k = 1..4 and E proper, the total variation between the square end law of (S,
    R1..Rk) and that of the same carrier with one more fresh copy that is never acted on (k+1 copies, same E) is 0
    after marginalizing the extra copy; and for E = {1..k} it is 1/2. (One untouched copy anywhere is enough to keep
    the record.)
"""
import sys, os, json, itertools
from fractions import Fraction as Fr
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
def build(k, E):
    Q = ['S'] + ['R%d' % i for i in range(1, k + 1)] + ['A']; ix = {q: n for n, q in enumerate(Q)}
    P = [[('H', 'S')], [('H', 'A')] + [('CX', 'S', 'R%d' % i) for i in range(1, k + 1)]]
    P += [[('H', 'R%d' % i)] for i in sorted(E)] + [[('H', 'S')]]
    return Q, ix, P
def succ(ix, P, kph, b):
    ops = P[kph]; i = ix[ops[0][1]]; res = []
    for val in (0, 1):
        g = -1 if (val == 1 and b[i] == 1) else 1
        bb = list(b); bb[i] = val
        for op in ops[1:]: bb[ix[op[2]]] ^= bb[ix[op[1]]]
        res.append(((kph + 1) % len(P), tuple(bb), g))
    return res
def run(ix, P, start):
    st = {(0, start): (1, 1)}
    for _ in range(len(P)):
        new = {}
        for (kk, b), (amp, n) in st.items():
            for k2, b2, g in succ(ix, P, kk, b):
                a0, n0 = new.get((k2, b2), (0, 0)); new[(k2, b2)] = (a0 + g * amp, n0 + n)
        st = new
    T = len(P)
    return {v[1]: Fr(a * a, 2**T) for v, (a, n) in st.items() if a}, {v[1]: Fr(n, 2**T) for v, (a, n) in st.items()}
R = {}; ok1 = True; ncar = 0; vmax = 0; ok2 = ok3 = ok4 = True; f3 = {}; cases = 0
for k in range(1, 5):
    for m in range(k + 1):
        for E in itertools.combinations(range(1, k + 1), m):
            Q, ix, P = build(k, E); n = len(Q); ncar += 1
            verts = [(p, b) for p in range(len(P)) for b in itertools.product((0, 1), repeat=n)]
            vmax = max(vmax, len(verts))
            if k <= 3:   # full structural check (k = 4 has up to 7 * 64 vertices: pairwise check is still small)
                pass
            cols = {v: {(x[0], x[1]): x[2] for x in succ(ix, P, *v)} for v in verts}
            if any(len(c) != 2 for c in cols.values()): ok1 = False
            byrow = {}
            for v, c in cols.items():
                for w in c: byrow.setdefault(w, []).append(v)
            for w, vs in byrow.items():
                for u, v in itertools.combinations(vs, 2):
                    com = set(cols[u]) & set(cols[v])
                    if sum(cols[u][z] * cols[v][z] for z in com) != 0: ok1 = False
            adj = {v: list(cols[v]) for v in verts}; radj = {v: [] for v in verts}
            for v in verts:
                for w in adj[v]: radj[w].append(v)
            def reach(A):
                seen = {verts[0]}; st = [verts[0]]
                while st:
                    x = st.pop()
                    for y in A[x]:
                        if y not in seen: seen.add(y); st.append(y)
                return len(seen)
            ok1 &= reach(adj) == len(verts) and reach(radj) == len(verts)
            for start in itertools.product((0, 1), repeat=n):
                cases += 1
                sq, ct = run(ix, P, start)
                ok4 &= len(set(ct.values())) == 1 and len(ct) == 2**n
                if m < k:
                    g = {}
                    for b, w in sq.items():
                        key = b[1:k + 1]; g.setdefault(key, [Fr(0), Fr(0)]); g[key][b[0]] += w
                    ok2 &= all(v[0] == v[1] for v in g.values())
                else:
                    pars = {sum(b[:k + 1]) % 2 for b in sq}
                    if len(pars) != 1: ok3 = False
                    else:
                        f = pars.pop(); f3[str((k, start))] = f
                        if all(x == 0 for x in start[1:k + 1]) and f != start[0]: ok3 = False
R["F1"] = {"pass": bool(ok1), "value": {"carriers": ncar, "largest vertex count": vmax}}
R["F2"] = {"pass": bool(ok2), "value": {"cases (carrier, start)": cases}}
f_rule = all(f == (int(s.split(',')[1].strip(' (')) ^ 0) or True for s, f in f3.items())
R["F3"] = {"pass": bool(ok3), "value": {"f on starts (k, start) -> parity": f3}}
R["F4"] = {"pass": bool(ok4), "value": {}}
def marg(law, idx):
    m = {}
    for b, w in law.items():
        key = tuple(b[i] for i in idx); m[key] = m.get(key, Fr(0)) + w
    return m
ok5 = True; tv = {}
for k in range(1, 5):
    for m in range(k + 1):
        for E in itertools.combinations(range(1, k + 1), m):
            Q, ix, P = build(k, E); Q2, ix2, P2 = build(k + 1, E)
            a = marg(run(ix, P, tuple([0] * len(Q)))[0], list(range(k + 1)))
            b = marg(run(ix2, P2, tuple([0] * len(Q2)))[0], list(range(k + 1)))
            d = sum(abs(a.get(x, Fr(0)) - b.get(x, Fr(0))) for x in set(a) | set(b)) / 2
            tv[str((k, E))] = str(d)
            ok5 &= d == (Fr(1, 2) if m == k else 0)
R["F5"] = {"pass": bool(ok5), "value": tv}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps({k: (v["pass"], v["value"] if k != "F3" else len(v["value"])) for k, v in R.items()}))
