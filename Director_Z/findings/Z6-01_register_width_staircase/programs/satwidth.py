r"""satwidth.py T B MODE OUT [opts] -- Director Z6, 11 December 2026. MODE is 'vertex' or 'position'.
Exact decision by CaDiCaL 1.5.3 (PySAT): does some B-bit write-only XOR register from (0,+1) give the binomial
law of MODE at every static potential at horizon T?  This is Director Z5's `w8sat.py`
(Director_Z/papers/write_only_records/checks/widths/, 5 December 2026) with ONE change: the key of an equation is
(end vertex, {d,-d}) for MODE = vertex and (end site, {d,-d}) for MODE = position (w8sat.py has the position key
only). The encoding is otherwise byte-for-byte Z5's: kappa_p in F_2^B per plaquette, merge flag m_k = [kappa(k)=0]
per distinct enclosed set k, each equation sum_k a_k m_k = 0 by Tseitin XORs and a totalizer; option 'lex' adds the
sound row-order symmetry breaking; option 'proof' writes OUT.cnf and OUT.drat on UNSAT.
It shares nothing with cegar.py except the definitions (different encoding: map kappa, not kernel; different solver).

Predicates, fixed before the first run:
 S0 control: 2^T histories, (T-1)(T-2)/2 plaquettes.
 S1 control (T >= 5): the run of the paper's Proposition 'every later horizon' (T-3 bits) satisfies every equation
    of MODE in integer sums.
 S2 decision. If SAT the model is checked: every equation in integer sums, and the law of MODE from the tag formula
    equals the count law at 20 random V (tolerance 1e-12; floats; the integer sums are the exact check).
 Known answers to run first with MODE = vertex (values t-3 at t = 5..8, from the paper and Z6-01 Computation B):
    (5,1) UNSAT, (5,2) SAT, (6,2) UNSAT, (6,3) SAT, (7,3) UNSAT, (7,4) SAT, (8,4) UNSAT, (8,5) SAT;
    and with MODE = position the same answers (w8sat.py's table).
 Target: (10, 6, vertex). UNSAT gives w_V(10) = 7 (with Theorem B's upper bound); SAT gives w_V(10) = 6 and an
    explicit register.
"""
import sys, os, json, math, cmath, random, time
from itertools import product
from collections import defaultdict
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153

T = int(sys.argv[1]); Bb = int(sys.argv[2]); MODE = sys.argv[3]; out = sys.argv[4]
assert MODE in ('vertex', 'position')
OPTS = set(sys.argv[5].split(',')) if len(sys.argv) > 5 else set()
PROOF = 'proof' in OPTS; LEX = 'lex' in OPTS
assert not os.path.exists(out), "refusing to overwrite " + out
t0 = time.time()
plaq = [(s, y) for s in range(1, T - 1) for y in range(-(s - 1), s, 2)]
H = []
for w in product((1, -1), repeat=T):
    xs = [0]; a = 1; sg = 1
    for b in w:
        if a == -1 and b == -1: sg = -sg
        xs.append(xs[-1] + b); a = b
    n = defaultdict(int)
    for s in range(T): n[xs[s]] += 1
    phi = sum(1 << i for i, (s, y) in enumerate(plaq) if y < xs[s])
    H.append(dict(w=w, xs=xs, sg=sg, n=n, phi=phi, end=(xs[-1], w[-1])))
rec = {'argv': sys.argv[1:], 'S0': len(H) == 2 ** T and len(plaq) == (T - 1) * (T - 2) // 2}
sites = sorted({y for h in H for y in h['n']})
byv = defaultdict(list)
for i, h in enumerate(H): byv[h['end']].append(i)
EQ = defaultdict(lambda: defaultdict(int))
pairs = []
for v, L in byv.items():
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            p, q = H[L[i]], H[L[j]]
            d = tuple(p['n'][y] - q['n'][y] for y in sites)
            key = ((v if MODE == 'vertex' else v[0]), max(d, tuple(-z for z in d)))
            k = p['phi'] ^ q['phi']
            EQ[key][k] += p['sg'] * q['sg']
            pairs.append((L[i], L[j], k, key))
ks = sorted({k for e in EQ.values() for k in e})
rec['equations'] = len(EQ); rec['distinct_k'] = len(ks)


def every_tag(w):
    x, a, c = 0, 1, 0
    for t, b in enumerate(w, 1):
        x += b; a = b
        if t == 2: c ^= int(x == 0) | (int(x == 0 and a == 1) << 1)
        if t == 3 and a == -1 and x != -1: c ^= 2
        if 5 <= t <= T - 1 and a == -1: c ^= 1 << (2 + t - 5)
    return c


if T >= 5:
    et = [every_tag(h['w']) for h in H]
    sums = defaultdict(int)
    for (i, j, k, key) in pairs:
        if et[i] == et[j]: sums[key] += H[i]['sg'] * H[j]['sg']
    rec['S1'] = all(v == 0 for v in sums.values())

pool = IDPool()
kap = [[pool.id(('kap', p, j)) for j in range(Bb)] for p in range(len(plaq))]
clauses = []


def xor_chain(lits):
    """Return a literal equal to the XOR of lits (Tseitin)."""
    if not lits:
        return None
    acc = lits[0]
    for l in lits[1:]:
        z = pool.id()
        clauses.extend([[-z, acc, l], [-z, -acc, -l], [z, -acc, l], [z, acc, -l]])
        acc = z
    return acc


if LEX:
    # symmetry breaking (sound): rows of kappa (one per bit, as vectors over plaquettes, first plaquette most
    # significant) in non-increasing lexicographic order; every kappa has such a row permutation.
    for j in range(Bb - 1):
        e_prev = None
        for p in range(len(plaq)):
            a, b = kap[p][j], kap[p][j + 1]
            if e_prev is None:
                clauses.append([a, -b])
            else:
                clauses.append([-e_prev, a, -b])
            e = pool.id()
            if e_prev is None:
                clauses.extend([[-a, -b, e], [a, b, e]])
            else:
                clauses.extend([[-e_prev, -a, -b, e], [-e_prev, a, b, e]])
            e_prev = e
m = {}
for k in ks:
    bits = [p for p in range(len(plaq)) if k >> p & 1]
    zs = [xor_chain([kap[p][j] for p in bits]) for j in range(Bb)]
    mk = pool.id(('m', k))
    # mk <-> all zs false
    for z in zs: clauses.append([-mk, -z])
    clauses.append([mk] + zs)
    m[k] = mk
for key, coef in EQ.items():
    lits = []; rhs = 0
    for k, a in coef.items():
        if a > 0: lits += [m[k]] * a
        elif a < 0: lits += [-m[k]] * (-a); rhs += -a
    if not lits:
        continue
    if rhs == 0:
        clauses.extend([[-l] for l in set(lits)])  # all must be false; only positive literals present
        continue
    enc = CardEnc.equals(lits=lits, bound=rhs, vpool=pool, encoding=EncType.totalizer)
    clauses.extend(enc.clauses)
rec['vars'] = pool.top; rec['clauses'] = len(clauses)
with Cadical153(bootstrap_with=clauses, with_proof=PROOF) as S:
    sat = S.solve()
    model = S.get_model() if sat else None
    if PROOF and not sat:
        with open(out + '.cnf', 'x') as f:
            f.write(f'p cnf {pool.top} {len(clauses)}\n')
            for c in clauses: f.write(' '.join(map(str, c)) + ' 0\n')
        with open(out + '.drat', 'x') as f:
            for line in S.get_proof(): f.write(line + '\n')
        rec['proof_files'] = [out + '.cnf', out + '.drat']
rec['S2_result'] = 'SAT' if sat else 'UNSAT'
if sat:
    ms = set(l for l in model if l > 0)
    kv = [sum((1 << j) for j in range(Bb) if kap[p][j] in ms) for p in range(len(plaq))]
    tag = []
    for h in H:
        c = 0
        for p in range(len(plaq)):
            if h['phi'] >> p & 1: c ^= kv[p]
        tag.append(c)
    sums = defaultdict(int)
    for (i, j, k, key) in pairs:
        if tag[i] == tag[j]: sums[key] += H[i]['sg'] * H[j]['sg']
    rng = random.Random(20261205); worst = 0
    Bin = defaultdict(float)
    for h in H: Bin[h['end'] if MODE == 'vertex' else h['end'][0]] += 1 / 2 ** T
    for _ in range(20):
        V = {y: rng.uniform(0, 2 * math.pi) for y in sites}
        amp = defaultdict(complex)
        for i, h in enumerate(H):
            amp[(h['end'], tag[i])] += h['sg'] * cmath.exp(-1j * sum(V[y] * c for y, c in h['n'].items()))
        P = defaultdict(float)
        for (v, _), A in amp.items(): P[v if MODE == 'vertex' else v[0]] += abs(A) ** 2 / 2 ** T
        worst = max(worst, max(abs(P[x] - Bin.get(x, 0)) for x in set(P) | set(Bin)))
    rec['S2_model_sums_zero'] = all(v == 0 for v in sums.values())
    rec['S2_model_worst_dev'] = worst
    rec['S2_model_kappa'] = kv
rec['seconds'] = round(time.time() - t0, 1)
with open(out, 'x') as f: f.write(json.dumps(rec, indent=1) + '\n')
print(json.dumps({k: v for k, v in rec.items() if k != 'S2_model_kappa'}))
