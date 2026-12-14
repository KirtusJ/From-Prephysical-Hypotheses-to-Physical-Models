r"""w8cert.py T B OUT -- Director Z5, 5 December 2026.
Integer certificate that no B-bit write-only run from (0,+1) gives the binomial POSITION law at every static V
at horizon T (hence none gives the binomial vertex law). Method: the other director's subspace argument
(PR 293, d09cc0b), re-derived here in plaquette coordinates and with an integer linear program.

Setting. phi(h) = set of plaquettes (s,y), 1<=s<=T-2, with y < x_s(h). For two histories with the same end
vertex the enclosed set is k = phi(h) xor phi(h') (Theorem 3(a)); a register is a linear map kappa on plaquette
sets (Theorem 3(b)), and the pair is merged iff kappa(k) = 0. By the tag formula,
  2^(T-1) (P(x)-B_T(x)) = sum over merged unordered pairs at site x of sigma(h)sigma(h') cos(d.V),  d = n_h-n_h'.
For integer weights f[x,{d,-d}] put c(k) = sum over pairs with enclosed set k of sigma sigma' f[x,d]. The functional
L = sum f[x,d] * (coefficient of cos(d.V) in 2^(T-1)(P(x)-B(x))) equals sum_{k: kappa(k)=0} c(k), and L != 0
implies P != B at some V (the cosines are linearly independent). If c >= 0 on every occurring k and c >= 1 on
S\{0} for a subspace S of dimension B+1, every kappa into F_2^B kills some nonzero element of S, so L >= 1.

Predicates, fixed before the first run:
 Q0 control: number of histories 2^T; number of plaquettes (T-1)(T-2)/2.
 Q1 control (Born): for 20 random linear kappa into F_2^B and random V, the position law from the tag formula
    (amplitudes summed per class) equals B_T + 2^(1-T) sum over merged pairs (tolerance 1e-12).
 Q2 control (flux map): for the run of Proposition "every later horizon" (T-3 bits), the actual tag difference
    of each same-vertex pair is a function of k alone (same k => same tag difference).
 Q3 search: LP maximising sum min(c(k),1) subject to c >= 0 gives K+ = {k : c(k) > 1e-7}; a (B+1)-dimensional
    subspace with all nonzero elements in K+ is searched by depth-first search with filtered candidates (node limit 2e6);
    each subspace found is tried in Q4 until one admits a certificate; if none, the same over all occurring k.
 Q4 certificate: an integer program (HiGHS, |f| <= 64) with c >= 0 on all occurring k and c >= 1 on S\{0}.
    Reported: found or not. If found, it is verified in pure integer arithmetic.
 Q5 control: for the run of Proposition "every later horizon" (which gives B_T at every V), L computed from its
    actual tags is exactly 0 under the certificate. A nonzero value means a bug.
Known answers: T=5,B=2 must give NO certificate (2 bits suffice); T=6,B=2 and T=7,B=3 should give one.
"""
import sys, os, json, math, cmath, random, time
from itertools import product
from collections import defaultdict
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix

T = int(sys.argv[1]); Bb = int(sys.argv[2]); out = sys.argv[3]
assert not os.path.exists(out), "refusing to overwrite " + out
rec = {'argv': sys.argv[1:]}
t0 = time.time()
plaq = [(s, y) for s in range(1, T - 1) for y in range(-(s - 1), s, 2)]
pidx = {p: i for i, p in enumerate(plaq)}


def hist(w):
    xs = [0]; a = 1; sg = 1
    for b in w:
        if a == -1 and b == -1: sg = -sg
        xs.append(xs[-1] + b); a = b
    n = defaultdict(int)
    for s in range(T): n[xs[s]] += 1
    phi = 0
    for (s, y), i in pidx.items():
        if y < xs[s]: phi |= 1 << i
    return dict(w=w, xs=xs, end=(xs[-1], w[-1]), sg=sg, n=n, phi=phi)


H = [hist(w) for w in product((1, -1), repeat=T)]
rec['Q0'] = (len(H) == 2 ** T and len(plaq) == (T - 1) * (T - 2) // 2)
byv = defaultdict(list)
for i, h in enumerate(H): byv[h['end']].append(i)
sites = sorted({h['xs'][s] for h in H for s in range(T)})
pairs = []  # (i, j, k, x, dkey, sign)
for v, L in byv.items():
    for a in range(len(L)):
        for b in range(a + 1, len(L)):
            hi, hj = H[L[a]], H[L[b]]
            d = tuple(hi['n'][y] - hj['n'][y] for y in sites)
            dm = tuple(-z for z in d)
            dkey = max(d, dm)
            pairs.append((L[a], L[b], hi['phi'] ^ hj['phi'], v[0], dkey, hi['sg'] * hj['sg']))
rec['pairs'] = len(pairs)
fkeys = sorted({(p[3], p[4]) for p in pairs}); fidx = {k: i for i, k in enumerate(fkeys)}
ks = sorted({p[2] for p in pairs}); kidx = {k: i for i, k in enumerate(ks)}
rec['distinct_k'] = len(ks); rec['f_vars'] = len(fkeys); rec['k0_occurs'] = 0 in kidx
Binom = {2 * j - T: math.comb(T, j) for j in range(T + 1)}

# Q1 Born control
rng = random.Random(20261205)
worst = 0.0
for _ in range(20):
    kap = [rng.getrandbits(len(plaq)) for _ in range(Bb)]
    tagf = lambda m: tuple(bin(m & q).count('1') & 1 for q in kap)
    V = {y: rng.uniform(0, 2 * math.pi) for y in sites}
    amp = defaultdict(complex)
    for h in H:
        ph = cmath.exp(-1j * sum(V[y] * c for y, c in h['n'].items()))
        amp[(h['end'], tagf(h['phi']))] += h['sg'] * ph
    P = defaultdict(float)
    for (v, _), A in amp.items(): P[v[0]] += abs(A) ** 2 / 2 ** T
    Q = {x: Binom[x] / 2 ** T for x in Binom}
    for (i, j, k, x, dkey, sgn) in pairs:
        if all(c == 0 for c in tagf(k)):
            d = [H[i]['n'][y] - H[j]['n'][y] for y in sites]
            Q[x] += 2 * sgn * math.cos(sum(V[y] * dd for y, dd in zip(sites, d))) / 2 ** T
    worst = max(worst, max(abs(P[x] - Q.get(x, 0)) for x in set(P) | set(Q)))
rec['Q1_worst'] = worst; rec['Q1'] = worst < 1e-12


# Q2 flux-map control with the every-horizon run (T>=5): 2-bit word, then [a=-1] after ticks 5..T-1
def every_tag(w):
    x, a, c = 0, 1, 0
    for t, b in enumerate(w, 1):
        x += b; a = b
        if t == 2: c ^= int(x == 0) | (int(x == 0 and a == 1) << 1)
        if t == 3 and a == -1 and x != -1: c ^= 2
        if 5 <= t <= T - 1 and a == -1: c ^= 1 << (2 + t - 5)
    return c


if T >= 5:
    etag = [every_tag(h['w']) for h in H]
    seen = {}; ok = True
    for (i, j, k, x, dkey, sgn) in pairs:
        td = etag[i] ^ etag[j]
        if seen.setdefault(k, td) != td: ok = False
    rec['Q2'] = ok

# Q3 LP: maximise sum min(c,1)
nf, nk = len(fkeys), len(ks)
C = lil_matrix((nk, nf))
for (i, j, k, x, dkey, sgn) in pairs:
    C[kidx[k], fidx[(x, dkey)]] += sgn
C = csr_matrix(C)
# variables [f (nf), u (nk)]; constraints: -C f <= 0 ; u - C f <= 0 ; maximise sum u
from scipy.sparse import hstack, vstack, identity
Z = csr_matrix((nk, nk))
A_ub = vstack([hstack([-C, Z]), hstack([-C, identity(nk, format='csr')])]).tocsr()
b_ub = np.zeros(2 * nk)
cost = np.concatenate([np.zeros(nf), -np.ones(nk)])
bounds = [(-1e3, 1e3)] * nf + [(0, 1)] * nk
r = linprog(cost, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
rec['Q3_lp_status'] = int(r.status)
cval = C @ r.x[:nf]
Kp = [ks[i] for i in range(nk) if cval[i] > 1e-7]
rec['Q3_Kplus'] = len(Kp)
Kset = set(Kp)


def search(dim, pool, limit=2_000_000):
    """All-elements-in-pool subspaces of dimension dim, by DFS with filtered candidates; returns the first
    basis whose subspace admits an integer certificate (Q4), trying each subspace found in turn."""
    pool = set(pool); nodes = [0]; tried = [0]

    def rec_(basis, span, cand):
        if len(basis) == dim:
            tried[0] += 1
            return basis if try_cert(span) else None
        for ii, v in enumerate(cand):
            nodes[0] += 1
            if nodes[0] > limit: return None
            newel = [v ^ s for s in span]
            nspan = span | set(newel)
            nc = [w for w in cand[ii + 1:] if w not in nspan and all((w ^ e) in pool for e in newel)]
            if len(basis) + 1 < dim and len(nc) < dim - len(basis) - 1: continue
            res = rec_(basis + [v], nspan, nc)
            if res: return res
        return None
    res = rec_([], {0}, sorted(pool))
    return res, nodes[0], tried[0]


CERT = {}


def try_cert(span):
    Snz = sorted(span - {0})
    lb = np.zeros(nk)
    for v in Snz: lb[kidx[v]] = 1
    res = milp(c=np.zeros(nf), constraints=LinearConstraint(C, lb, np.inf),
               integrality=np.ones(nf), bounds=Bounds(-64, 64))
    if res.status == 0:
        CERT['f'] = [int(round(z)) for z in res.x]; CERT['Snz'] = Snz
        return True
    return False


S, nodes, tried = search(Bb + 1, Kset)
if not S:
    S, nodes2, tried2 = search(Bb + 1, set(ks)); nodes += nodes2; tried += tried2; rec['Q3_searched_all_k'] = True
rec['Q3_nodes'] = nodes; rec['Q3_subspaces_tried'] = tried
rec['Q3_subspace_basis'] = S
cert = None
if S:
    Snz = CERT['Snz']; rec['S_elements'] = len(Snz)
    if True:
        f = CERT['f']
        cint = defaultdict(int)
        for (i, j, k, x, dkey, sgn) in pairs: cint[k] += sgn * f[fidx[(x, dkey)]]
        okc = all(cint[k] >= 0 for k in ks) and all(cint[v] >= 1 for v in Snz)
        rec['Q4_verified_integer'] = okc
        rec['Q4_min_c_on_S'] = min(cint[v] for v in Snz)
        rec['Q4_max_abs_f'] = max(abs(z) for z in f)
        cert = f
        if T >= 5:
            Lrun = sum(sgn * f[fidx[(x, dkey)]] for (i, j, k, x, dkey, sgn) in pairs if etag[i] == etag[j])
            rec['Q5_L_every_run'] = Lrun
            rec['Q5'] = (Lrun == 0)
rec['certificate_found'] = bool(cert) and rec.get('Q4_verified_integer', False)
rec['seconds'] = round(time.time() - t0, 1)
with open(out, 'x') as fo: fo.write(json.dumps(rec, indent=1) + '\n')
if cert:
    with open(out + '.f.json', 'x') as fo:
        fo.write(json.dumps({'sites': sites, 'plaquettes': plaq, 'S_basis': S,
                             'f': [[k[0], list(k[1]), v] for k, v in zip(fkeys, cert) if v]}) + '\n')
print(json.dumps(rec, indent=1))
