r"""w8sat.py T B OUT -- Director Z5, 5 December 2026. Exact decision: does some B-bit write-only run from (0,+1) give the
binomial POSITION law at every static V at horizon T? Flux encoding written from Theorem 3 of the manuscript, not
from the other director's encoder.

Encoding. Plaquettes p = (s,y), 1<=s<=T-2. A register is a linear map kappa: F_2^plaquettes -> F_2^B, i.e. a vector
kappa_p in F_2^B per plaquette (Theorem 3(b): every such map arises). Two histories with one end vertex are merged iff
the sum of kappa over the enclosed set k = phi(h) xor phi(h') vanishes (Theorem 3(a)); phi(h) = {(s,y): y < x_s(h)}.
Criterion (Theorem 6, per end site, every d up to sign including 0): sum over merged unordered pairs at site x with
n_h - n_h' = +-d of sigma sigma' = 0. Grouped by k: sum_k a_{x,d,k} m_k = 0, m_k = [kappa(k) = 0]. Encoded with
Tseitin XORs and totalizer cardinality on literals repeated |a| times (sum_{a>0} a m + sum_{a<0} |a| (1-m) = sum |a<0|).
No symmetry breaking.

Predicates, fixed before the first run:
 S0 control: 2^T histories, (T-1)(T-2)/2 plaquettes.
 S1 control: the run of Proposition 'every later horizon' (T-3 bits, T>=5) satisfies every equation when m_k is taken
    from its actual tags (integer sums).
 S2 decision by CaDiCaL 1.5.3 (optional 4th argument, comma-separated: 'proof' writes OUT.cnf and the DRAT proof OUT.drat on UNSAT; 'lex' adds
    sound lexicographic symmetry breaking on the rows of kappa). If SAT, the model is checked: integer sums of every equation, and the position law
    computed by the tag formula with classes from kappa equals B_T at 20 random V (tolerance 1e-12).
Known answers to run first: (5,1) UNSAT, (5,2) SAT, (6,2) UNSAT, (6,3) SAT, (7,3) UNSAT, (7,4) SAT; then (8,4), (8,5).
"""
import sys, os, json, math, cmath, random, time
from itertools import product
from collections import defaultdict
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153

T = int(sys.argv[1]); Bb = int(sys.argv[2]); out = sys.argv[3]
OPTS = set(sys.argv[4].split(',')) if len(sys.argv) > 4 else set()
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
            key = (v[0], max(d, tuple(-z for z in d)))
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
    Bin = {2 * j - T: math.comb(T, j) / 2 ** T for j in range(T + 1)}
    for _ in range(20):
        V = {y: rng.uniform(0, 2 * math.pi) for y in sites}
        amp = defaultdict(complex)
        for i, h in enumerate(H):
            amp[(h['end'], tag[i])] += h['sg'] * cmath.exp(-1j * sum(V[y] * c for y, c in h['n'].items()))
        P = defaultdict(float)
        for (v, _), A in amp.items(): P[v[0]] += abs(A) ** 2 / 2 ** T
        worst = max(worst, max(abs(P[x] - Bin.get(x, 0)) for x in set(P) | set(Bin)))
    rec['S2_model_sums_zero'] = all(v == 0 for v in sums.values())
    rec['S2_model_worst_dev'] = worst
    rec['S2_model_kappa'] = kv
rec['seconds'] = round(time.time() - t0, 1)
with open(out, 'x') as f: f.write(json.dumps(rec, indent=1) + '\n')
print(json.dumps({k: v for k, v in rec.items() if k != 'S2_model_kappa'}))
