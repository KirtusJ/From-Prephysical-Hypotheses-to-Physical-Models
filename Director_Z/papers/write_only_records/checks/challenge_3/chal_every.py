"""Challenger program for Proposition "Every later horizon" (prop:every).

Written from the paper text only. Predicates fixed BEFORE the first run.
Conventions: a_0=+1, x_0=0, x_s=x_{s-1}+a_s; history = (a_1..a_t); write in W_s
acts on (x_s,a_s) (i.e. the write "after tick s" sees the vertex after s ticks);
sigma(h)=(-1)^{#{s>=1: a_{s-1}=a_s=-1}}; n_h counts times 0..t-1.
"Binomial vertex law": vertex (x,a) gets (#histories to (x,a)) * 2^-t.
Runs:
  W5     : s=1 bit0 [a=-1]; s=2 bit1 [a=-1]; s=3 bit2 [a=-1 and x!=-1]
  COR10  : s=2 bit0 [x=0]; s=2 bit1 [x=0 and a=+1]; s=3 bit1 ^= [a=-1 and x!=-1]
  EVERY_t: COR10 + for s=5..t-1: fresh bit [a=-1]  (t-3 bits)

P0  control: #histories of length 6 from (0,+1) ending at site 0 == 20.
P1  indexing: for t=5..9, in EVERY_t the bit written after tick s (s=5..t-1) equals [a_s=-1]
    for every history; bit count == t-3.
P2  for t=5..9: in every class of EVERY_t all members share a_5..a_t and x_5.
P3  class characterization: classes of EVERY_t == {same steps 6..t, same (x5,a5),
    prefixes in the same COR10 class}. P3b: COR10 partition == W5 partition (as sets);
    both have 28 classes at t=5.
P4  for every merged pair at t=5..9: tail sign factors (s=6..t) agree and
    sigma(h)sigma(h') == product for the prefixes.
P5  for every merged pair: n_h-n_h' == difference of prefix visit vectors (times 0..4).
P6  t=5, per-VERTEX vanishing: for each end vertex and each {d,-d}, sum of sigma*sigma'
    over unordered same-class pairs == 0, for W5 AND for COR10.
P7  t=5..9: per-vertex and per-site C(d)==0 for all d (incl. d=0) for EVERY_t; at least one
    merged pair (hypothesis "puts distinct histories with the same end vertex in one class").
P8  independent route: state-vector simulation of W_0,U,W_1,...,U,W_t with U=S H M_V,
    40 random V per t (seed 20261205); vertex law equals binomial vertex law.
    Basis for tolerance: measured separation -- report max dev of EVERY_t and min-over-V of
    max dev for failing controls (no register; EVERY_t with the tick-5 write dropped).
P9  t=6 lower bound: exhaustive over all 2-bit registers (pairs of functionals on the span
    of same-end-vertex edge differences D; realizable because any edge function is a write):
    number achieving P=B_6 at V=0 == 0. Also t=5 1-bit: == 0. dim span(D)==(t-1)(t-2)/2.
P10 Prop 8 formula P(t-2)=(1+sum n_c^2)/2^t at V=0 holds on 200 random registers
    (t=5..8, b=1..4), via state-vector simulation; all t-1 histories to (t-2,+) have sigma=+1.
P11 least at t=5 is 2 and at t=6 is 3 for ANY run: follows from P9 (+P10) and P7.
X1  exploratory (not a predicate of the statement): t=7 with 3 bits. (a) COR10 bits + every
    third functional (2^15), (b) 300000 random triples of functionals. Count passing V=0 and
    passing the exact per-site criterion.
Result file: opened with mode 'x' (refuses to overwrite).
"""
import sys, itertools, cmath, math, random, json
from collections import defaultdict
import numpy as np

SEED = 20261205
OUT = sys.argv[1] if len(sys.argv) > 1 else "result.txt"
fout = open(OUT, "x")
def log(*a):
    s = " ".join(str(x) for x in a)
    print(s); fout.write(s + "\n"); fout.flush()
log("command line:", " ".join([sys.executable] + sys.argv))
RES = {}
def pred(name, ok, ev):
    RES[name] = ok
    log(f"[{'PASS' if ok else 'FAIL'}] {name}: {ev}")

def hists(t):
    return list(itertools.product((1, -1), repeat=t))
def path(h):
    xs = [0]
    for a in h: xs.append(xs[-1] + a)
    return xs
def sigma(h, lo=1, hi=None):
    a = (1,) + tuple(h); hi = len(h) if hi is None else hi
    return (-1) ** sum(1 for s in range(max(lo, 1), hi + 1) if a[s-1] == -1 and a[s] == -1)
def visits(h, T=None):
    xs = path(h); T = len(h) if T is None else T
    d = defaultdict(int)
    for s in range(T): d[xs[s]] += 1
    return d
def vdiff(h, g, T=None):
    a, b = visits(h, T), visits(g, T)
    return tuple(sorted((y, a[y]-b[y]) for y in set(a) | set(b) if a[y] != b[y]))
def canon(d):
    m = tuple((y, -v) for y, v in d)
    return max(d, m)

W5 = [(1, 0, lambda x, a: a == -1), (2, 1, lambda x, a: a == -1), (3, 2, lambda x, a: a == -1 and x != -1)]
COR10 = [(2, 0, lambda x, a: x == 0), (2, 1, lambda x, a: x == 0 and a == 1), (3, 1, lambda x, a: a == -1 and x != -1)]
def EVERY(t):
    return COR10 + [(s, 2 + s - 5, lambda x, a: a == -1) for s in range(5, t)]
def nbits(run):
    return 1 + max(j for _, j, _ in run) if run else 0
def tag(h, run):
    xs = path(h); a = (1,) + tuple(h); c = 0
    for s, j, f in run:
        if f(xs[s], a[s]): c ^= (1 << j)
    return c
def classes(t, run):
    cl = defaultdict(list)
    for h in hists(t):
        xs = path(h); cl[(xs[-1], h[-1], tag(h, run))].append(h)
    return cl

# ---- P0 control
cnt = sum(1 for h in hists(6) if path(h)[-1] == 0)
pred("P0 control histories len6 to site 0", cnt == 20, f"count={cnt}")

def merged_pairs(cl):
    for k, v in cl.items():
        for i in range(len(v)):
            for j in range(i+1, len(v)): yield k, v[i], v[j]

def csums(t, cl):
    pv, ps = defaultdict(int), defaultdict(int)
    for (x, a, c), h, g in merged_pairs(cl):
        d = canon(vdiff(h, g)); w = sigma(h) * sigma(g)
        pv[(x, a, d)] += w; ps[(x, d)] += w
    return pv, ps

for t in range(5, 10):
    run = EVERY(t); b = nbits(run); H = hists(t)
    ok1 = b == t - 3
    for h in H:
        tg = tag(h, run)
        for s in range(5, t):
            if ((tg >> (2 + s - 5)) & 1) != (1 if h[s-1] == -1 else 0): ok1 = False
    pred(f"P1 t={t} indexing+bits", ok1, f"bits={b}")
    cl = classes(t, run)
    ok2 = all(len({(tuple(h[4:]), path(h)[5]) for h in v}) == 1 for v in cl.values())
    pred(f"P2 t={t} register+end fix a5..at,x5", ok2, f"classes={len(cl)} of {2**t}")
    # P3
    c10 = classes(5, COR10); cid = {}
    for k, v in c10.items():
        for p in v: cid[p] = k
    pred_cl = defaultdict(list)
    for h in H:
        pred_cl[(tuple(h[5:]), cid[h[:5]])].append(h)
    A = {frozenset(v) for v in cl.values()}; Bp = {frozenset(v) for v in pred_cl.values()}
    pred(f"P3 t={t} class characterization", A == Bp, f"|actual|={len(A)} |predicted|={len(Bp)}")
    ok4 = ok5 = True; npairs = 0
    for _, h, g in merged_pairs(cl):
        npairs += 1
        if sigma(h, 6) != sigma(g, 6): ok4 = False
        if sigma(h) * sigma(g) != sigma(h[:5]) * sigma(g[:5]): ok4 = False
        if vdiff(h, g) != vdiff(h[:5], g[:5], 5): ok5 = False
    pred(f"P4 t={t} sign factors", ok4, f"merged pairs={npairs}")
    pred(f"P5 t={t} visit differences", ok5, f"merged pairs={npairs}")
    pv, ps = csums(t, cl)
    nzv = {k: v for k, v in pv.items() if v}; nzs = {k: v for k, v in ps.items() if v}
    pred(f"P7 t={t} per-vertex/per-site C(d)=0, merges>0", not nzv and not nzs and npairs > 0,
         f"nonzero vertex terms={len(nzv)} site terms={len(nzs)} merged pairs={npairs} "
         f"(expected 4*2^(t-5)={4*2**(t-5)}) terms listed={sorted(pv.items())[:4]}")

# P3b / P6
cw, cc = classes(5, W5), classes(5, COR10)
A = {frozenset(v) for v in cw.values()}; Bc = {frozenset(v) for v in cc.values()}
pred("P3b COR10 partition == W5 partition, 28 classes", A == Bc and len(A) == 28 == len(Bc),
     f"W5 classes={len(A)} COR10 classes={len(Bc)}")
for nm, cl in (("W5", cw), ("COR10", cc)):
    pv, _ = csums(5, cl)
    terms = sorted(((k[0], k[1], k[2]), v) for k, v in pv.items())
    det = []
    for (x, a, c), h, g in merged_pairs(cl):
        det.append(("".join('R' if s == 1 else 'L' for s in h), "".join('R' if s == 1 else 'L' for s in g),
                    (x, a), sigma(h) * sigma(g), canon(vdiff(h, g))))
    pred(f"P6 {nm} per-vertex vanishing t=5", all(v == 0 for v in pv.values()) and len(det) == 4,
         f"vertex sums={terms}; pairs={det}")

# ---- P8 state vector
def simulate(t, run, V):
    by_s = defaultdict(list)
    for s, j, f in run: by_s[s].append((j, f))
    st = {(0, 1, 0): 1+0j}
    def apply_w(st, s):
        for j, f in by_s.get(s, []):
            st = {(x, a, (c ^ (1 << j)) if f(x, a) else c): v for (x, a, c), v in st.items()}
        return st
    st = apply_w(st, 0)
    r = 1 / math.sqrt(2)
    for s in range(1, t+1):
        ns = defaultdict(complex)
        for (x, a, c), v in st.items():
            v = v * cmath.exp(-1j * V.get(x, 0.0))
            for a2 in (1, -1):
                coef = -r if (a == -1 and a2 == -1) else r
                ns[(x + a2, a2, c)] += coef * v
        st = apply_w(dict(ns), s)
    P = defaultdict(float)
    for (x, a, c), v in st.items(): P[(x, a)] += abs(v) ** 2
    return P
rng = random.Random(SEED)
for t in range(5, 10):
    target = defaultdict(float)
    for h in hists(t): target[(path(h)[-1], h[-1])] += 2.0 ** -t
    runs = {"EVERY": EVERY(t), "none": [], "drop5": [w for w in EVERY(t) if w[0] != 5]}
    mx = {k: [] for k in runs}
    for _ in range(40):
        V = {y: rng.uniform(0, 2 * math.pi) for y in range(-t, t+1)}
        for k, run in runs.items():
            P = simulate(t, run, V)
            mx[k].append(max(abs(P.get(v, 0) - target.get(v, 0)) for v in set(P) | set(target)))
    ok = max(mx["EVERY"]) < 1e-12
    pred(f"P8 t={t} state-vector vertex law", ok,
         f"EVERY max dev={max(mx['EVERY']):.2e}; control none min-over-V maxdev={min(mx['none']):.2e}; "
         f"control drop5 min-over-V maxdev={min(mx['drop5']):.2e}" + (" (drop5==EVERY at t=5)" if t == 5 else ""))

# ---- span(D) machinery
def edge_index(t):
    idx = {}
    for s in range(1, t+1):
        for x in range(-s, s+1):
            for a in (1, -1): idx[(s, x, a)] = len(idx)
    return idx
def flux_coords(t):
    idx = edge_index(t); H = hists(t)
    e = []
    for h in H:
        xs = path(h); m = 0
        for s in range(1, t+1): m |= 1 << idx[(s, xs[s], h[s-1])]
        e.append(m)
    ref = {}
    for i, h in enumerate(H): ref.setdefault((path(h)[-1], h[-1]), i)
    D = [e[i] ^ e[ref[(path(h)[-1], h[-1])]] for i, h in enumerate(H)]
    basis = []  # (pivot, vec) reduced
    for v in D:
        for p, bv in basis:
            if (v >> p) & 1: v ^= bv
        if v:
            p = v.bit_length() - 1
            basis = [(q, bq ^ v) if (bq >> p) & 1 else (q, bq) for q, bq in basis]
            basis.append((p, v))
    coords = []
    for v in D:
        c = 0
        for k, (p, bv) in enumerate(basis):
            if (v >> p) & 1: c |= 1 << k
        # verify reconstruction
        r = 0
        for k, (p, bv) in enumerate(basis):
            if (c >> k) & 1: r ^= bv
        assert r == v
        coords.append(c)
    return H, coords, len(basis)

def popparity(arr):
    arr = arr.copy(); p = np.zeros_like(arr)
    while arr.any():
        p ^= arr & 1; arr >>= 1
    return p

def setup(t):
    H, coords, dim = flux_coords(t)
    verts = sorted({(path(h)[-1], h[-1]) for h in H})
    vi = {v: i for i, v in enumerate(verts)}
    sites = sorted({v[0] for v in verts})
    sig = np.array([sigma(h) for h in H], dtype=np.int64)
    hv = np.array([vi[(path(h)[-1], h[-1])] for h in H])
    VS = np.zeros((len(verts), len(sites)), dtype=np.int64)
    for v, i in vi.items(): VS[i, sites.index(v[0])] = 1
    binom = np.array([math.comb(t, (x + t) // 2) for x in sites], dtype=np.int64)
    phi = np.arange(1 << dim, dtype=np.int64)[:, None]
    par = popparity(phi & np.array(coords, dtype=np.int64)[None, :])  # (2^dim, nh)
    return H, coords, dim, verts, sites, sig, hv, VS, binom, par

def v0_pass(tags, nt, sig, hv, nv, VS, binom):
    # tags: (m, nh) ints in [0,nt); returns bool (m,) whether 2^t P(x) == binom at V=0
    m, nh = tags.shape
    key = hv[None, :] * nt + tags
    S = np.zeros((m, nv * nt), dtype=np.int64)
    rows = np.repeat(np.arange(m), nh)
    np.add.at(S, (rows, key.ravel()), np.tile(sig, m))
    W = (S.reshape(m, nv, nt) ** 2).sum(axis=2)
    return ((W @ VS) == binom[None, :]).all(axis=1)

for t, b in ((5, 1), (6, 2)):
    H, coords, dim, verts, sites, sig, hv, VS, binom, par = setup(t)
    npass = 0; ntot = 0
    if b == 1:
        npass = int(v0_pass(par, 2, sig, hv, len(verts), VS, binom).sum()); ntot = par.shape[0]
    else:
        for f1 in range(par.shape[0]):
            tags = par[f1][None, :] + 2 * par
            npass += int(v0_pass(tags, 4, sig, hv, len(verts), VS, binom).sum()); ntot += par.shape[0]
    pred(f"P9 t={t} b={b} exhaustive: none gives B_t at V=0", npass == 0 and dim == (t-1)*(t-2)//2,
         f"dim span(D)={dim}, registers={ntot}, passing V=0={npass}")

# control for v0_pass: full separation and EVERY_6 must pass, no register must fail
H, coords, dim, verts, sites, sig, hv, VS, binom, par = setup(6)
tg_every = np.array([[tag(h, EVERY(6)) for h in H]]); tg_none = np.zeros((1, len(H)), dtype=np.int64)
log("control v0_pass t=6: EVERY", bool(v0_pass(tg_every, 8, sig, hv, len(verts), VS, binom)[0]),
    "none", bool(v0_pass(tg_none, 1, sig, hv, len(verts), VS, binom)[0]))

# ---- P10 Prop 8 formula
rng2 = random.Random(SEED + 1); ok10 = True; ntest = 0
for _ in range(200):
    t = rng2.randint(5, 8); b = rng2.randint(1, 4)
    run = []
    for s in range(0, t+1):
        for j in range(b):
            tbl = {(x, a): rng2.random() < 0.5 for x in range(-t, t+1) for a in (1, -1)}
            run.append((s, j, (lambda tb: (lambda x, a: tb[(x, a)]))(tbl)))
    P = simulate(t, run, {})
    nc = defaultdict(int)
    hp = [h for h in hists(t) if path(h)[-1] == t-2 and h[-1] == 1]
    if len(hp) != t-1 or any(sigma(h) != 1 for h in hp): ok10 = False
    for h in hp: nc[tag(h, run)] += 1
    lhs = P[(t-2, 1)] + P[(t-2, -1)]; rhs = (1 + sum(v*v for v in nc.values())) / 2**t
    if abs(lhs - rhs) > 1e-12: ok10 = False
    ntest += 1
pred("P10 Prop 8 formula on random registers", ok10, f"tested={ntest}")
pred("P11 least bits: 2 at t=5, 3 at t=6 (any run)",
     RES["P9 t=5 b=1 exhaustive: none gives B_t at V=0"] and RES["P9 t=6 b=2 exhaustive: none gives B_t at V=0"]
     and RES["P7 t=5 per-vertex/per-site C(d)=0, merges>0"] and RES["P7 t=6 per-vertex/per-site C(d)=0, merges>0"],
     "lower bounds exhaustive at V=0; upper bounds by COR10 (2 bits) and EVERY_6 (3 bits)")

# ---- X1 exploratory t=7, 3 bits
t = 7
H, coords, dim, verts, sites, sig, hv, VS, binom, par = setup(t)
def exact_ok(tagvec):
    cl = defaultdict(list)
    for i, h in enumerate(H): cl[(path(h)[-1], h[-1], int(tagvec[i]))].append(h)
    _, ps = csums(t, cl)
    return all(v == 0 for v in ps.values())
base = np.array([tag(h, COR10) for h in H], dtype=np.int64)
cand = []
for lo in range(0, par.shape[0], 4096):
    tags = base[None, :] + 4 * par[lo:lo+4096]
    m = v0_pass(tags, 8, sig, hv, len(verts), VS, binom)
    cand += [lo + i for i in np.nonzero(m)[0]]
exa = sum(1 for f in cand if exact_ok(base + 4 * par[f]))
log(f"X1a t=7 COR10+one functional: tried={par.shape[0]} pass V=0={len(cand)} pass exact={exa}")
rs = np.random.default_rng(SEED); nv0 = 0; nex = 0; N = 300000
for lo in range(0, N, 5000):
    f = rs.integers(0, 1 << dim, size=(5000, 3))
    tags = par[f[:, 0]] + 2 * par[f[:, 1]] + 4 * par[f[:, 2]]
    m = v0_pass(tags, 8, sig, hv, len(verts), VS, binom)
    for i in np.nonzero(m)[0]:
        nv0 += 1; nex += exact_ok(tags[i])
log(f"X1b t=7 random 3-bit: tried={N} pass V=0={nv0} pass exact={nex}")
log("summary:", json.dumps({k: v for k, v in RES.items()}))
fout.close()
