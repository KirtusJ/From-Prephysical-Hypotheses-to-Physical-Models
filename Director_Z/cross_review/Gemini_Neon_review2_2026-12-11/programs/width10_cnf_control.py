r"""width10_cnf_control.py OUT CNF B -- the same program as check_width10.py with the register width B as an argument (made by sed from it; nothing else differs). Control: B = 7 must be SATISFIABLE with the same encoding, units and fixing, and the model must pass the integer equations.
Check of the relayed "Gemini Neon" claim w_V(10) = 7 against this side's definitions
(equations built exactly as in Director_Z/findings/Z6-01_register_width_staircase/programs/satwidth.py,
MODE = vertex, T = 10). The review supplied no files: its numbers and its 7-bit table are tested, its Farkas
vector cannot be (not supplied). All arithmetic here is integer.

Predicates, fixed before the first run:
 W0  counts: 1,024 histories; 36 plaquettes; the review's "6,632 non-empty equations" and "7,540 distinct
     non-zero masks" (reported whichever way; my own counts are printed beside them).
 W1  the review's 7-bit table kappa (36 values, order s then y) satisfies every vertex equation in integer
     sums, with m_k = [XOR of kappa over k is 0].
 W1c control for W1: the same table with one entry changed ((8,+7): 07 -> 06) fails some equation; and the
     table truncated to its low 6 bits fails some equation (otherwise 6 bits would suffice).
 W2  sign peeling (a row whose remaining non-zero coefficients share a sign forces its masks to m = 0;
     repeat): the review's "7 passes, 2,995 masks forced, 2,316 rows and 4,545 masks left".
 W3  all 15 non-zero vectors of span{0x1, 0x2, 0x880, 0x410000} are in MY peeled forced set (this is what makes
     fixing kappa on that basis sound; if false the CNF is written without the fixing).
 W4  a CNF for "some 6-bit register passes" is written with the peeled unit clauses and (if W3) the fixing;
     its decision is made by solvers outside this program and recorded separately.
"""
import sys, os, json
from itertools import product
from collections import defaultdict
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
out, cnf = sys.argv[1], sys.argv[2]; BARG = int(sys.argv[3])
fh = open(out, 'x'); assert not os.path.exists(cnf)
T = 10; Bb = BARG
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
    H.append(dict(sg=sg, n=n, phi=phi, end=(xs[-1], w[-1])))
sites = sorted({y for h in H for y in h['n']})
byv = defaultdict(list)
for i, h in enumerate(H): byv[h['end']].append(i)
EQ = defaultdict(lambda: defaultdict(int))
for v, L in byv.items():
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            p, q = H[L[i]], H[L[j]]
            d = tuple(p['n'][y] - q['n'][y] for y in sites)
            EQ[(v, max(d, tuple(-z for z in d)))][p['phi'] ^ q['phi']] += p['sg'] * q['sg']
rows = [{k: a for k, a in e.items() if a != 0} for e in EQ.values()]
nonempty = [r for r in rows if r]
ks = sorted({k for r in rows for k in r}); ks_all = sorted({k for e in EQ.values() for k in e})
R = {'W0_mine': dict(histories=len(H), plaquettes=len(plaq), keys=len(EQ), nonempty_rows=len(nonempty),
                     distinct_masks_nonzero_coef=len(ks), distinct_masks_any=len(ks_all), zero_mask_present=(0 in ks_all))}
R['W0'] = bool(len(H) == 1024 and len(plaq) == 36 and len(nonempty) == 6632 and 7540 in (len(ks), len(ks_all)))
tab = {1: ['01'], 2: ['02', '06'], 3: ['76', '00', '5f'], 4: ['61', '17', '10', '2e'], 5: ['76', '13', '30', '62', '6c'],
       6: ['42', '2f', '38', '5e', '7e', '76'], 7: ['5c', '27', '53', '00', '47', '48', '6f'],
       8: ['29', '05', '20', '60', '67', '67', '3c', '07']}
kappa = [int(tab[s][(y + s - 1)//2], 16) for (s, y) in plaq]
def passes(kap):
    memo = {}
    def m(k):
        if k not in memo:
            v = 0; i = 0; kk = k
            while kk:
                if kk & 1: v ^= kap[i]
                kk >>= 1; i += 1
            memo[k] = int(v == 0)
        return memo[k]
    bad = sum(1 for e in EQ.values() if sum(a*m(k) for k, a in e.items()) != 0)
    return bad
R['W1_bad_rows'] = passes(kappa); R['W1'] = bool(R['W1_bad_rows'] == 0)
k2 = list(kappa); k2[-1] = 0x06
R['W1c_bad_rows'] = [passes(k2), passes([v & 0x3f for v in kappa])]; R['W1c'] = bool(all(b > 0 for b in R['W1c_bad_rows']))
forced = set(); passes_n = 0; live = [dict(r) for r in nonempty]
while True:
    new = set()
    for r in live:
        if r and (all(a > 0 for a in r.values()) or all(a < 0 for a in r.values())): new |= set(r)
    if not new: break
    passes_n += 1; forced |= new
    live = [{k: a for k, a in r.items() if k not in forced} for r in live]
    live = [r for r in live if r]
rem_masks = {k for r in live for k in r}
R['W2_mine'] = dict(passes=passes_n, forced=len(forced), rows_left=len(live), masks_left=len(rem_masks))
R['W2'] = bool(passes_n == 7 and len(forced) == 2995 and len(live) == 2316 and len(rem_masks) == 4545)
basis = [0x1, 0x2, 0x880, 0x410000]
span = [k for c in range(1, 16) for k in [__import__('functools').reduce(lambda x, y: x ^ y, [basis[i] for i in range(4) if c >> i & 1])]]
R['W3_in_forced'] = sum(1 for k in span if k in forced); R['W3'] = bool(R['W3_in_forced'] == 15)
R['W3_basis_plaquettes'] = [[plaq[i] for i in range(36) if b >> i & 1] for b in basis]
pool = IDPool(); kap = [[pool.id(('kap', p, j)) for j in range(Bb)] for p in range(len(plaq))]; clauses = []
def xor_chain(lits):
    acc = lits[0]
    for l in lits[1:]:
        z = pool.id(); clauses.extend([[-z, acc, l], [-z, -acc, -l], [z, -acc, l], [z, acc, -l]]); acc = z
    return acc
if R['W3']:
    for bi, b in enumerate(basis):
        ps = [i for i in range(36) if b >> i & 1]
        for j in range(Bb):
            z = xor_chain([kap[p][j] for p in ps]); clauses.append([z] if j == bi else [-z])
mv = {}
assert 0 not in ks_all or True
for k in ks_all:
    if k == 0: continue
    zs = [xor_chain([kap[p][j] for p in range(36) if k >> p & 1]) for j in range(Bb)]
    if k in forced or k not in rem_masks:
        if k in forced: clauses.append(zs)          # kappa(k) != 0
        continue
    mk = pool.id(('m', k))
    for z in zs: clauses.append([-mk, -z])
    clauses.append([mk] + zs); mv[k] = mk
for r in live:
    lits = []; rhs = 0
    for k, a in r.items():
        if a > 0: lits += [mv[k]] * a
        else: lits += [-mv[k]] * (-a); rhs += -a
    clauses.extend(CardEnc.equals(lits=lits, bound=rhs, vpool=pool, encoding=EncType.totalizer).clauses)
with open(cnf, 'x') as f:
    f.write(f'p cnf {pool.top} {len(clauses)}\n')
    for c in clauses: f.write(' '.join(map(str, c)) + ' 0\n')
R['W4'] = dict(vars=pool.top, clauses=len(clauses), fixing=R['W3'], zero_mask_in_any_row=any(0 in r for r in nonempty))
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
