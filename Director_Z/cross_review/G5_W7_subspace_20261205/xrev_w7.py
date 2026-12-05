"""Cross-review of the W7 four-dimensional subspace score (Director G, commit d09cc0b).

Usage: python3 -I xrev_w7.py <weights_file> <binary_mixture_file> <result_file>
The result file is opened in exclusive mode; the program refuses to overwrite it.

Conventions (from manuscript G1-G3, S1): start (0,+1); tick U = S H M_V with
M_V|x,a> = exp(-iV(x))|x,a>, H|+> = (|+>+|->)/sqrt2, H|-> = (|+>-|->)/sqrt2,
S|x,a> = |x+a,a>. W_0 acts on (0,+1); W_s (s>=1) XORs g_s(x_s,a_s), i.e. a function
of the lattice edge (s-1,x_s-a_s)->(s,x_s). Readout: Born over (x,a,c), summed to x.
Field j (0..45): V(y) = 2*pi*j*w_y/46, w = (13,3,14,42) on y = (-2,-1,0,1), else 0.
Score s(j,x) = sum_f b_f y(x,f) cos(2 pi j f/46), b_f = 1 for f in {0,23}, else 2.
E (expected score excess) = (1/46) sum_{j=0}^{45} sum_x s(j,x) (P_j(x) - B_7(x)).
Formal vector phi(h): bit i set iff h uses the i-th free edge, free edges ordered by (t,x).
Collision: two histories with the same end vertex (x,a) and equal tag.

Predicates (fixed before the first run; every one is reported, failures kept):
P0  control: number of 7-step histories from (0,+1) is 128 (known answer).
P1  right edges plus the leftmost left edge of each tick form a spanning arborescence
    of the 28 nodes at times 0..6 (27 edges); the 15 remaining edges of ticks 1..6 are
    exactly the left arrivals (t,x), t=2..6, -t+2<=x<=t-2.
P2  exhaustive linearity over the basis of writes: for the start write and for every
    one of the 56 edges of ticks 1..7, there is lambda_e in F_2^15 with
    [e in h] xor [e in h'] = lambda_e . (phi(h) xor phi(h')) for EVERY pair with the same
    end vertex. Reported as count passing out of 57.
P3  hypothesis test per run: 300 random 3-bit runs (seed 20261205), arbitrary g_s(x,a)
    at s=0..7 (rail-dependent, ticks 0 and 7 included): for every same-end-vertex pair,
    tag equality iff H k = 0 with H = sum_e g(e) lambda_e^T, k = phi(h) xor phi(h').
P4  weights file: 16 lines, no duplicate (x,f) key, x odd in [-7,7], f in [0,23].
P5  number of distinct k over same-(x,a) pairs (0 included) is reported; note says 199.
P6  c(k) = sum over same-(x,a) pairs with difference k of sigma sigma' y(x,f) >= 0 for all k.
P7  S = span{1,4,272,8208} has 16 elements; each nonzero element occurs and c(k) >= 1.
P8  exhaustive: each of the 8^4 linear maps S -> F_2^3 kills a nonzero element of S.
P9  Born route vs coefficient route for every tested schedule:
    |E_born - E_coef| <= 1e-9, where E_coef = (1/64) sum over colliding pairs of
    sigma sigma' y(x,f), computed from tags directly (no H). Tolerance basis: double
    sums of <= 46*8*16 terms of size <= 10 give errors ~1e-12; 1e-9 is still 1.5e7
    times smaller than 1/64. Also P_j(x) = P_{46-j}(x) to 1e-12 (conjugation).
P10 named schedule (left masks (0,1,2,3,4,5,0) at ticks 1..7, XOR 6 on right arrival
    at 0 at tick 2, XOR 3 on left arrival at 0 at tick 4): P_0 equals B_7 exactly
    (integer path count, known answer) and E_coef >= 1/64 (exact Fraction).
P11 four-bit run of Prop. every at t=7: P_j = B_7 for all 46 j (1e-12) and E_coef = 0.
P12 parameters the note does not report: every 1-bit run (all 2^15 H, exhaustive)
    has E_coef >= 7/64; 20000 random 2-bit H have E_coef >= 3/64 (rank-nullity on S
    gives kernel dimension >= 4-b).
P13 the 26-schedule binary mixture file: weighted E_coef >= 1/64; Born route agrees (P9).
P14 200000 random 3-bit H (seed 20261205): every E_coef >= 1/64; minimum reported.
P15 centered column energy sum_f b_f sum_x (y - mean_x y)^2 equals 1097/16 (note).
"""
import cmath, math, random, sys
from collections import defaultdict
from fractions import Fraction
from itertools import product, combinations

T = 7
W = {-2: 13, -1: 3, 0: 14, 1: 42}
MOD = 46
SITES = list(range(-T, T + 1, 2))
B7 = {2 * k - T: math.comb(T, k) for k in range(T + 1)}
results = []


def rec(name, ok, detail):
    results.append((name, 'PASS' if ok else 'FAIL', detail))


# --- histories -------------------------------------------------------------
def histories():
    out = []
    for steps in product((1, -1), repeat=T):
        xs = [0]
        for a in steps:
            xs.append(xs[-1] + a)
        sigma = 1
        prev = 1
        for a in steps:
            if prev == -1 and a == -1:
                sigma = -sigma
            prev = a
        edges = [(s, xs[s], steps[s - 1]) for s in range(1, T + 1)]  # (tick, arrival site, rail)
        visits = defaultdict(int)
        for s in range(T):
            visits[xs[s]] += 1
        r = sum(W.get(y, 0) * n for y, n in visits.items()) % MOD
        out.append(dict(steps=steps, xs=xs, sigma=sigma, edges=edges, end=(xs[T], steps[-1]), r=r))
    return out


HS = histories()
rec('P0 control: 128 histories', len(HS) == 128, f'count={len(HS)}')

# --- P1 spanning tree ------------------------------------------------------
nodes = [(s, x) for s in range(T) for x in range(-s, s + 1, 2)]
all_edges = [(s, x, a) for s in range(1, T) for x in range(-s, s + 1, 2) for a in (1, -1)
             if abs(x - a) <= s - 1]
tree = [(s, x, a) for (s, x, a) in all_edges if a == 1 or x == -s]
free = sorted([(s, x, a) for (s, x, a) in all_edges if (s, x, a) not in tree])
indeg = defaultdict(int)
for (s, x, a) in tree:
    indeg[(s, x)] += 1
arbo = len(tree) == len(nodes) - 1 and all(indeg[n] == 1 for n in nodes if n != (0, 0)) and indeg[(0, 0)] == 0
expected_free = [(t, x, -1) for t in range(2, 7) for x in range(2 - t, t - 1, 2)]
rec('P1 tree and 15 free edges', arbo and free == expected_free and len(free) == 15,
    f'nodes={len(nodes)} tree={len(tree)} free={len(free)} free_eq_note={free == expected_free}')
FIDX = {(s, x): i for i, (s, x, a) in enumerate(free)}
for h in HS:
    k = 0
    for (s, x, a) in h['edges']:
        if a == -1 and (s, x) in FIDX:
            k ^= 1 << FIDX[(s, x)]
    h['phi'] = k

cells = defaultdict(list)
for h in HS:
    cells[h['end']].append(h)
PAIRS = [(h, g) for hs in cells.values() for h, g in combinations(hs, 2)]


# --- P2 linearity over the basis of writes ----------------------------------
def solve_f2(rows):
    """rows: list of (mask15, rhs). Return a solution or None."""
    piv = {}
    for m, b in rows:
        for bit in sorted(piv, reverse=True):
            if m >> bit & 1:
                m ^= piv[bit][0]; b ^= piv[bit][1]
        if m == 0:
            if b:
                return None
            continue
        top = m.bit_length() - 1
        for bit in list(piv):
            pm, pb = piv[bit]
            if pm >> top & 1:
                piv[bit] = (pm ^ m, pb ^ b)
        piv[top] = (m, b)
    sol = 0
    for bit, (m, b) in piv.items():
        if b:
            sol |= 1 << bit
    return sol


basis_writes = [('start',)] + [(s, x, a) for s in range(1, T + 1) for x in range(-s, s + 1, 2)
                               for a in (1, -1) if abs(x - a) <= s - 1]
LAMBDA = {}
for e in basis_writes:
    def ind(h, e=e):
        return 1 if e == ('start',) else int(e in h['edges'])
    sol = solve_f2([(h['phi'] ^ g['phi'], ind(h) ^ ind(g)) for h, g in PAIRS])
    LAMBDA[e] = sol
npass = sum(v is not None for v in LAMBDA.values())
rec('P2 tag difference linear in k for each elementary write', npass == len(basis_writes),
    f'{npass}/{len(basis_writes)} elementary writes (start + ticks 1..7)')


def parity(v):
    return bin(v).count('1') & 1


def tag_of(h, g):
    """g: dict keyed by ('start',) or (s,x,a) -> mask."""
    c = g.get(('start',), 0)
    for e in h['edges']:
        c ^= g.get(e, 0)
    return c


def H_from_writes(g, b):
    cols = [0] * 15
    for e, m in g.items():
        lam = LAMBDA[e]
        for i in range(15):
            if lam >> i & 1:
                cols[i] ^= m
    return cols


def apply_H(cols, k):
    v = 0
    for i in range(15):
        if k >> i & 1:
            v ^= cols[i]
    return v


rng = random.Random(20261205)
bad = 0
for _ in range(300):
    g = {e: rng.randrange(8) for e in basis_writes}
    cols = H_from_writes(g, 3)
    for h, h2 in PAIRS:
        if (tag_of(h, g) == tag_of(h2, g)) != (apply_H(cols, h['phi'] ^ h2['phi']) == 0):
            bad += 1
rec('P3 random arbitrary 3-bit runs: collision iff Hk=0', bad == 0, f'300 runs, {len(PAIRS)} pairs each, mismatches={bad}')

# --- P4 weights --------------------------------------------------------------
wpath, mixpath, outpath = sys.argv[1], sys.argv[2], sys.argv[3]
lines = [ln.split() for ln in open(wpath, encoding='ascii').read().splitlines() if ln.strip()]
Y = {}
dup = False
for x, f, v in lines:
    key = (int(x), int(f))
    dup |= key in Y
    Y[key] = Fraction(v)
okkeys = all(x % 2 and -7 <= x <= 7 and 0 <= f <= 23 for x, f in Y)
rec('P4 weights file well formed', len(lines) == 16 and not dup and okkeys,
    f'lines={len(lines)} duplicates={dup} keys_ok={okkeys}')


def fold(r):
    return min(r % MOD, (-r) % MOD)


def pair_weight(h, g):
    return h['sigma'] * g['sigma'] * Y.get((h['end'][0], fold(h['r'] - g['r'])), 0)


# --- P5, P6, P7 ----------------------------------------------------------------
C = defaultdict(Fraction)
for h, g in PAIRS:
    C[h['phi'] ^ g['phi']] += pair_weight(h, g)
rec('P5 distinct differences (info; note 199)', len(C) == 199, f'distinct k={len(C)}, includes 0: {0 in C}, pairs={len(PAIRS)}')
neg = [k for k, v in C.items() if v < 0]
rec('P6 all coefficients nonnegative', not neg, f'negative={neg}, min={min(C.values())}')
S = {0}
for v in (1, 4, 272, 8208):
    S |= {k ^ v for k in S}
names = {v: [free[i][:2] for i in range(15) if v >> i & 1] for v in (1, 4, 272, 8208)}
low = {k: C.get(k) for k in S if k and (k not in C or C[k] < 1)}
rec('P7 S has 16 elements; c(k)>=1 on S\\0', len(S) == 16 and not low,
    f'|S|={len(S)} min_on_S={min(C.get(k, 0) for k in S if k)} failing={low} basis_edges={names}')
basis = (1, 4, 272, 8208)
nokernel = 0
for imgs in product(range(8), repeat=4):
    if not any(apply_H(list(imgs) + [0] * 11, sum(1 << i for i in range(4) if m >> i & 1)) == 0
               for m in range(1, 16)):
        nokernel += 1
# apply_H above acts on coordinates of S in its basis (4 coordinates).
rec('P8 every map S->F_2^3 has nonzero kernel', nokernel == 0, f'maps without kernel={nokernel} of 4096')


# --- Born route ----------------------------------------------------------------
def born_law(g, j):
    ph = {y: cmath.exp(-1j * 2 * math.pi * j * w / MOD) for y, w in W.items()}
    st = {(0, 1, g.get(('start',), 0)): 1 + 0j}
    for s in range(1, T + 1):
        nxt = defaultdict(complex)
        for (x, a, c), amp in st.items():
            amp *= ph.get(x, 1)
            r2 = 1 / math.sqrt(2)
            # H then S
            plus = amp * r2
            minus = amp * r2 * (1 if a == 1 else -1)
            nxt[(x + 1, 1, c ^ g.get((s, x + 1, 1), 0))] += plus
            nxt[(x - 1, -1, c ^ g.get((s, x - 1, -1), 0))] += minus
        st = nxt
    P = defaultdict(float)
    for (x, a, c), amp in st.items():
        P[x] += abs(amp) ** 2
    return P


def score(j, x):
    return sum((1 if f in (0, 23) else 2) * float(v) * math.cos(2 * math.pi * j * f / MOD)
               for (xx, f), v in Y.items() if xx == x)


SC = {(j, x): score(j, x) for j in range(MOD) for x in SITES}


def E_born(g):
    laws = [born_law(g, j) for j in range(MOD)]
    sym = max(abs(laws[j][x] - laws[(MOD - j) % MOD][x]) for j in range(MOD) for x in SITES)
    E = sum(SC[j, x] * (laws[j][x] - B7[x] / 128) for j in range(MOD) for x in SITES) / MOD
    maxdev = max(abs(laws[j][x] - B7[x] / 128) for j in range(MOD) for x in SITES)
    return E, sym, maxdev, laws


def E_coef(g):
    tot = Fraction(0)
    for h, h2 in PAIRS:
        if tag_of(h, g) == tag_of(h2, g):
            tot += pair_weight(h, h2)
    return tot / 64


def zero_field_counts(g):
    amp = defaultdict(int)
    for h in HS:
        amp[(h['end'], tag_of(h, g))] += h['sigma']
    cnt = defaultdict(int)
    for ((x, a), c), v in amp.items():
        cnt[x] += v * v
    return [cnt[x] for x in SITES]


def check_schedule(label, g, bound):
    ec = E_coef(g)
    eb, sym, maxdev, _ = E_born(g)
    rec(f'P9 Born vs coefficient route [{label}]', abs(eb - float(ec)) <= 1e-9 and sym <= 1e-12,
        f'E_coef={ec} ({float(ec):.9f}) E_born={eb:.12f} diff={abs(eb - float(ec)):.2e} j<->46-j sym={sym:.1e} max|P-B|={maxdev:.6f}')
    return ec, eb, maxdev


# P10 named schedule
base = (0, 1, 2, 3, 4, 5, 0)
g10 = {}
for s in range(1, T + 1):
    for x in range(-s, s + 1, 2):
        for a in (1, -1):
            if abs(x - a) <= s - 1:
                m = base[s - 1] if a == -1 else 0
                if (s, x, a) == (2, 0, 1):
                    m ^= 6
                if (s, x, a) == (4, 0, -1):
                    m ^= 3
                if m:
                    g10[(s, x, a)] = m
zc = zero_field_counts(g10)
ec, eb, md = check_schedule('named V=0 schedule', g10, Fraction(1, 64))
rec('P10 named schedule: B_7 at V=0 exactly and E>=1/64', zc == [B7[x] for x in SITES] and ec >= Fraction(1, 64),
    f'V=0 counts={zc} E_coef={ec} (={float(ec):.6f}; 1/64={1/64:.6f})')

# P11 four-bit construction
g4 = {}
for x in range(-2, 3, 2):
    for a in (1, -1):
        if abs(x - a) <= 1:
            m = 0
            if x == 0:
                m |= 1
                if a == 1:
                    m |= 2
            if m:
                g4[(2, x, a)] = m
for x in range(-3, 4, 2):
    if x != -1 and abs(x + 1) <= 2:
        g4[(3, x, -1)] = g4.get((3, x, -1), 0) ^ 2
for s, bit in ((5, 4), (6, 8)):
    for x in range(-s, s + 1, 2):
        if abs(x + 1) <= s - 1:
            g4[(s, x, -1)] = g4.get((s, x, -1), 0) ^ bit
ec4, eb4, md4 = check_schedule('four-bit Prop every', g4, 0)
rec('P11 four-bit run: P_j=B_7 all j and E=0', ec4 == 0 and md4 <= 1e-12, f'E_coef={ec4} max|P-B|={md4:.1e}')

# positive-control mask rows from README (passes 8 settings, fails some binary field)
rows = [(5,), (4, 1), (6, 2, 7), (5, 6, 2, 2), (1, 3, 6, 4, 4)]
gpc = {}
for t, row in zip(range(2, 7), rows):
    for x, m in zip(range(2 - t, t - 1, 2), row):
        gpc[(t, x, -1)] = m
ecp, _, _ = check_schedule('README three-bit mask rows', gpc, Fraction(1, 64))
rec('P14a README mask rows E>=1/64', ecp >= Fraction(1, 64), f'E_coef={ecp}')

# P13 26-schedule mixture
mix = []
for ln in open(mixpath, encoding='ascii').read().splitlines():
    wgt, *row = map(int, ln.split())
    mix.append((wgt, {(t, x, -1): m for (t, x, _), m in zip(free, row) if m}))
tw = sum(w for w, _ in mix)
emix = sum(w * E_coef(g) for w, g in mix) / tw
ebmix = 0.0
maxd = 0.0
for w, g in mix:
    ecx = E_coef(g)
    ebx, sym, _, _ = E_born(g)
    maxd = max(maxd, abs(ebx - float(ecx)))
    ebmix += w * ebx
ebmix /= tw
rec('P13 26-schedule mixture: E>=1/64, Born agrees', emix >= Fraction(1, 64) and maxd <= 1e-9,
    f'schedules={len(mix)} E_coef={float(emix):.9f} E_born={ebmix:.9f} max per-schedule diff={maxd:.1e} min per-schedule E={min(float(E_coef(g)) for _, g in mix):.6f}')

# P12, P14 via H on formal differences
KS = list(C.items())


def E_H(cols):
    return sum(v for k, v in KS if apply_H(cols, k) == 0) / 64


m1 = min(E_H([(H >> i) & 1 for i in range(15)]) for H in range(1 << 15))
rec('P12a every 1-bit run (exhaustive 32768 H): E>=7/64', m1 >= Fraction(7, 64), f'min E={m1} ({float(m1):.6f}) bound 7/64={7/64:.6f}')
rng = random.Random(20261205)
m2 = min(E_H([rng.randrange(4) for _ in range(15)]) for _ in range(20000))
rec('P12b random 2-bit H (20000): E>=3/64', m2 >= Fraction(3, 64), f'min E={m2} ({float(m2):.6f}) bound 3/64={3/64:.6f}')
m3, arg = None, None
for _ in range(200000):
    cols = [rng.randrange(8) for _ in range(15)]
    e = E_H(cols)
    if m3 is None or e < m3:
        m3, arg = e, cols
rec('P14 random 3-bit H (200000): E>=1/64', m3 >= Fraction(1, 64), f'min E={m3} ({float(m3):.6f}) at H cols={arg}')
# sanity: Born route at the minimizing H (as free-edge writes)
gmin = {(t, x, -1): m for (t, x, _), m in zip(free, arg) if m}
check_schedule('random-H minimizer', gmin, Fraction(1, 64))

# P15 energy
en = Fraction(0)
for f in range(24):
    col = [Y.get((x, f), Fraction(0)) for x in SITES]
    en += (1 if f in (0, 23) else 2) * (sum(v * v for v in col) - sum(col) ** 2 / 8)
R = math.sqrt(2 * en)
rec('P15 centered energy 1097/16', en == Fraction(1097, 16), f'energy={en} R={R:.6f} 1/(64R)={1/(64*R):.6f}')
direct = sum((max(SC[j, x] for x in SITES) - min(SC[j, x] for x in SITES)) ** 2 for j in range(MOD)) / MOD
rec('P15b direct mean squared range <= 2*energy', direct <= 2 * float(en), f'direct={direct:.4f} bound={2*float(en):.4f}')

with open(outpath, 'x', encoding='ascii') as out:
    out.write('command: python3 -I ' + ' '.join(sys.argv) + '\n')
    for n, s, d in results:
        out.write(f'{s}  {n}: {d}\n')
for n, s, d in results:
    print(f'{s}  {n}: {d}')
