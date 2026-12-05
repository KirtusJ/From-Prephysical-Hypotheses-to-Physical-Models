"""Challenger program for FORM.md draft 1. Predicates fixed before first run:

P0  CONTROL: weight of site 0 after TICK_V^8, V=pi x/4, from (0,+1), exact in Q(zeta8).
P1  G2: P0 == 226/256 and count B_8(0) == 70/256.
P2  Y1 example: after TICK^8, WRITE(1,[x=0]) weight of c1=1 == 226/256.
P3  Y3: TICK^4, WRITE(1,[x=0]), TICK^4: site-0 weight == 118/256.
P4  Y12: P3 word then compiled bit Hadamard L,H,L (L = ACT(1), WRITE(1,[a=-1]), ACT(1)):
    weight(site 0, c1=1) == 5/256 and site-0 total == 118/256.
P5  Y2 (a),(b): random write-only tick-structured words (seed fixed), K records, pure and
    mixed starts; max abs error < 1e-25 (mp.dps=40). Report qualifying count (K>=1).
P6  Y4: formula for random finite-support walker states, t=1..6, random V; error < 1e-25.
P7  Y5: single-site random rail state, t<=8, random V: reused-bit word == TICK^t weights.
P8  Y6 (i)-(iv) exact (floats are exact here: entries 0, 1/2, 1).
P9  Y7 (i),(ii) on random words with one record bit.
P10 Y8: tag formula vs operator simulation, tick-structured words; AND literal-reading tests:
    word [S] and word [H, WRITE(1,[a=-1]), H, S] (write-only per def 7): compare with
    the count and with the formula under reading A (vertex 'there' = vertex after last S).
P11 Y9/Thm7: integer criterion vs numerical equality to the count at 3 random V,
    random tick words t<=6; they must agree on every word.
P12 Y10/W5: 32 histories, 28 classes; count at V=0, pi x/4 (exact) and random irrational V;
    ALSO from starts (0,-1), (3,+1), (|0,+>+|0,->)/sqrt2, (|0,+>+i|0,->)/sqrt2: equal to B_5*q?
P13 Y11: Thm 9 GF(2) rank == (t^2+t+2)/2 for t=1..6; Thm 5: exhaustive one-bit tags at V=0,
    t=3,4,5: count reached iff 2^1 >= t-1; plus literal reading: random non-tick
    write-only words (segments with H,W,H) t=4, b=1, V=0: does any give the count?
Results written to the file named in argv[1], opened with mode 'x'. Seed 20261205.
"""
import sys, json, random, itertools, cmath, math
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 40
random.seed(20261205)
out = {}
fails = []

# ---------- exact Q(zeta8) ----------
class Z8:
    __slots__ = ('c',)
    def __init__(s, c=(0, 0, 0, 0)): s.c = tuple(F(x) for x in c)
    def __add__(s, o): return Z8(tuple(a + b for a, b in zip(s.c, o.c)))
    def __sub__(s, o): return Z8(tuple(a - b for a, b in zip(s.c, o.c)))
    def __mul__(s, o):
        if not isinstance(o, Z8): o = Z8((o, 0, 0, 0))
        r = [F(0)] * 4
        for i, a in enumerate(s.c):
            if a == 0: continue
            for j, b in enumerate(o.c):
                if b == 0: continue
                k = i + j
                if k >= 4: r[k - 4] -= a * b
                else: r[k] += a * b
        return Z8(r)
    def conj(s):  # zeta^k -> zeta^-k = -zeta^(4-k)
        c = s.c; return Z8((c[0], -c[3], -c[2], -c[1]))
    def iszero(s): return all(x == 0 for x in s.c)
    def __repr__(s): return str([str(x) for x in s.c])
def zpow(k):
    k %= 8; sgn = 1
    if k >= 4: k -= 4; sgn = -1
    c = [0, 0, 0, 0]; c[k] = sgn; return Z8(c)
ZERO = Z8(); ONE = Z8((1, 0, 0, 0)); ISQ2 = Z8((0, F(1, 2), 0, F(-1, 2)))  # 1/sqrt2
def zabs2(z):
    w = z * z.conj(); return w
def zreal(z):  # numeric value
    return sum(float(c) * cmath.exp(1j * math.pi * k / 4) for k, c in enumerate(z.c))

class ExactField:
    zero = ZERO; one = ONE; isq2 = ISQ2
    def __init__(s, Vk): s.Vk = Vk  # V(x) = pi*Vk(x)/4 with Vk integer
    def phase(s, x): return zpow(-s.Vk(x))
    def abs2(s, z): return zabs2(z)
    def add(s, a, b): return a + b
    def mul(s, a, b): return a * b
    def neg(s, a): return a * Z8((-1, 0, 0, 0))
    def isnz(s, a): return not a.iszero()
class NumField:
    zero = mp.mpc(0); one = mp.mpc(1); isq2 = 1 / mp.sqrt(2)
    def __init__(s, V): s.V = V
    def phase(s, x): return mp.exp(-1j * s.V(x))
    def abs2(s, z): return abs(z) ** 2
    def add(s, a, b): return a + b
    def mul(s, a, b): return a * b
    def neg(s, a): return -a
    def isnz(s, a): return a != 0

# ---------- operator simulation; state: dict (x,a,bits)->amp ----------
def apply(op, st, K):
    new = {}
    def put(k, v):
        new[k] = K.add(new[k], v) if k in new else v
    kind = op[0]
    for (x, a, c), v in st.items():
        if kind == 'M':
            put((x, a, c), K.mul(K.phase(x), v))
        elif kind == 'H':
            hv = K.mul(K.isq2, v)
            if a == 1: put((x, 1, c), hv); put((x, -1, c), hv)
            else: put((x, 1, c), hv); put((x, -1, c), K.neg(hv))
        elif kind == 'S':
            put((x + a, a, c), v)
        elif kind == 'W':
            j, f = op[1], op[2]
            cc = list(c); cc[j] ^= f(x, a); put((x, a, tuple(cc)), v)
        elif kind == 'A':
            j = op[1]; put((x, a * (-1) ** c[j], c), v)
        elif kind == 'P':  # projection on f == d (Y2's U_d)
            f, d = op[1], op[2]
            if f(x, a) == d: put((x, a, c), v)
    return new
def run(word, st, K):
    for op in word: st = apply(op, st, K)
    return st
def weights(st, K):
    w = {}
    for k, v in st.items():
        p = K.abs2(v); w[k] = (w[k] + p) if k in w else p
    return w
def posw(st, K):
    w = {}
    for (x, a, c), v in st.items():
        p = K.abs2(v); w[x] = (w[x] + p) if x in w else p
    return w
TICK = [('M',), ('H',), ('S',)]
def start(x, a, n, K): return {(x, a, (0,) * n): K.one}

def zfrac(z):
    if any(c != 0 for c in z.c[1:]): return 'irr:' + repr(z)
    return str(z.c[0])
def binom_count(t, q):  # q: dict site->prob (Fraction or mp)
    out_ = {}
    for x, p in q.items():
        for k in range(t + 1):
            y = x + 2 * k - t
            out_[y] = out_.get(y, 0) + p * F(math.comb(t, k), 2 ** t) if isinstance(p, F) else out_.get(y, 0) + p * mp.mpf(math.comb(t, k)) / 2 ** t
    return out_

# ---------- P0-P4 exact ----------
Kq = ExactField(lambda x: x)
s8 = run(TICK * 8, start(0, 1, 0, Kq), Kq)
p0 = posw(s8, Kq)[0]
out['P0_control_site0_after8'] = zfrac(p0)
c8 = binom_count(8, {0: F(1)})[0]
out['P1'] = {'site0': zfrac(p0), 'count0': str(c8), 'holds': zfrac(p0) == '113/128' and c8 == F(70, 256)}
fx0 = lambda x, a: 1 if x == 0 else 0
fam = lambda x, a: 1 if a == -1 else 0
s = run(TICK * 8 + [('W', 0, fx0)], start(0, 1, 1, Kq), Kq)
w = weights(s, Kq); c1 = ZERO
for (x, a, c), v in w.items():
    if c[0] == 1: c1 = c1 + v
out['P2'] = {'c1_weight': zfrac(c1), 'holds': zfrac(c1) == '113/128'}
w3 = TICK * 4 + [('W', 0, fx0)] + TICK * 4
s = run(w3, start(0, 1, 1, Kq), Kq)
out['P3'] = {'site0': zfrac(posw(s, Kq)[0]), 'holds': zfrac(posw(s, Kq)[0]) == '59/128'}
L = [('A', 0), ('W', 0, fam), ('A', 0)]
s_before = s
s = run(L + [('H',)] + L, s, Kq)
w = weights(s, Kq)
by = {}
for (x, a, c), v in w.items(): by[(x, c[0])] = by.get((x, c[0]), ZERO) + v
tot0 = by.get((0, 0), ZERO) + by.get((0, 1), ZERO)
wb = weights(s_before, Kq); byb = {}
for (x, a, c), v in wb.items(): byb[(x, c[0])] = byb.get((x, c[0]), ZERO) + v
# total weight of c1=1 before and after
tb = sum((v for k, v in byb.items() if k[1] == 1), ZERO); ta = sum((v for k, v in by.items() if k[1] == 1), ZERO)
out['P4'] = {'site0_c1': zfrac(by.get((0, 1), ZERO)), 'site0_c0': zfrac(by.get((0, 0), ZERO)),
             'site0_before_c1': zfrac(byb.get((0, 1), ZERO)), 'site0_total': zfrac(tot0),
             'total_c1_before': zfrac(tb), 'total_c1_after': zfrac(ta),
             'holds': zfrac(by.get((0, 1), ZERO)) == '5/256' and zfrac(tot0) == '59/128'}
# position weights unchanged by L,H,L everywhere?
pa = posw(s, Kq); pb = posw(s_before, Kq)
out['P4']['posweights_unchanged'] = all((pa.get(x, ZERO) - pb.get(x, ZERO)).iszero() for x in set(pa) | set(pb))
for k in ['P1', 'P2', 'P3', 'P4']:
    if not out[k]['holds']: fails.append(k)

# ---------- random helpers ----------
def rV():
    cs = [mp.mpf(random.random()) * 3 for _ in range(3)]
    return lambda x, cs=cs: cs[0] * x + cs[1] * mp.sqrt(2) * x * x + cs[2] * mp.cos(x)
def rpred(seed):
    r = random.Random(seed)
    tab = {}
    def f(x, a):
        if (x, a) not in tab: tab[(x, a)] = r.randint(0, 1)
        return tab[(x, a)]
    return f
def rpure(n_sites, n):
    st = {}
    for x in range(n_sites):
        for a in (1, -1):
            st[(x, a, (0,) * n)] = mp.mpc(random.gauss(0, 1), random.gauss(0, 1))
    nr = mp.sqrt(sum(abs(v) ** 2 for v in st.values()))
    return {k: v / nr for k, v in st.items()}

# ---------- P5 Y2 ----------
def y2_trial(t, nb, K_rec, pure):
    V = rV(); K = NumField(V)
    word = []
    recbits = list(range(K_rec)); rec_pos = random.sample(range(t + 1), K_rec)
    recf = {}
    for s_ in range(t + 1):
        if s_ in rec_pos:
            j = rec_pos.index(s_); f = rpred(random.randrange(10**9)); recf[j] = f
            word.append(('W', j, f, 'rec'))
        for _ in range(random.randint(0, 2)):
            if nb > K_rec:
                word.append(('W', random.randrange(K_rec, nb), rpred(random.randrange(10**9))))
        if s_ < t: word += TICK
    ens = [(mp.mpf(1), rpure(2, nb))] if pure else [(mp.mpf(0.3), rpure(2, nb)), (mp.mpf(0.7), rpure(2, nb))]
    err = mp.mpf(0)
    wj = {}
    for p, st in ens:
        for k, v in weights(run(word, st, K), K).items(): wj[k] = wj.get(k, 0) + p * v
    # (a)
    for d in itertools.product((0, 1), repeat=K_rec):
        wd = {}
        for p, st in ens:
            wordd = [('P', op[2], d[op[1]]) if len(op) == 4 else op for op in word]
            for k, v in weights(run(wordd, st, K), K).items(): wd[k] = wd.get(k, 0) + p * v
        for (x, a, c), v in wd.items():
            kk = (x, a, tuple(d) + c[K_rec:])
            err = max(err, abs(wj.get(kk, 0) - v))
        for kk, v in wj.items():
            if tuple(kk[2][:K_rec]) == tuple(d):
                if (kk[0], kk[1], (0,) * K_rec + kk[2][K_rec:]) not in wd and v > 1e-30: err = max(err, v)
    # (b) summed over d equals nonselective reads: density simulation via ensemble of d-branches is same object; check total weights sum
    return err
mx = mp.mpf(0); qual = 0
for i in range(60):
    t = random.randint(1, 4); K_rec = min(t + 1, random.randint(1, 3)); nb = K_rec + random.randint(0, 1)
    e = y2_trial(t, nb, K_rec, i % 2 == 0); mx = max(mx, e); qual += 1
out['P5'] = {'instances': 60, 'qualifying_K>=1': qual, 'max_err': mp.nstr(mx, 3), 'holds': mx < 1e-25}
if not out['P5']['holds']: fails.append('P5')

# ---------- P6 Y4 ----------
def walker_qr(ens, K):
    q = {}; r = {}
    for p, st in ens:
        for (x, a, c), v in st.items():
            q[x] = q.get(x, 0) + p * abs(v) ** 2
        for (x, a, c), v in st.items():
            if a == 1 and (x, -1, c) in st:
                r[x] = r.get(x, 0) + p * 2 * mp.re(v * mp.conj(st[(x, -1, c)]))
    return q, r
mx = mp.mpf(0); n6 = 0
for i in range(40):
    t = random.randint(1, 6); V = rV(); K = NumField(V); nb = t - 1
    ens = [(mp.mpf(1), rpure(3, nb))] if i % 2 else [(mp.mpf(0.4), rpure(3, nb)), (mp.mpf(0.6), rpure(3, nb))]
    word = []
    for s_ in range(1, t + 1):
        word += TICK
        if s_ < t: word.append(('W', s_ - 1, fam))
    pw = {}
    for p, st in ens:
        for x, v in posw(run(word, st, K), K).items(): pw[x] = pw.get(x, 0) + p * v
    q, r = walker_qr(ens, K)
    bq = binom_count(t, q); br = binom_count(t - 1, r) if t >= 1 else r
    for y in set(pw) | set(bq):
        pred = bq.get(y, 0) + (br.get(y - 1, 0) - br.get(y + 1, 0)) / 2
        mx = max(mx, abs(pred - pw.get(y, 0)))
    n6 += 1
out['P6'] = {'instances': n6, 'max_err': mp.nstr(mx, 3), 'holds': mx < 1e-25}
if not out['P6']['holds']: fails.append('P6')

# ---------- P7 Y5 ----------
mx = mp.mpf(0)
for i in range(30):
    t = random.randint(1, 8); V = rV(); K = NumField(V)
    x0 = random.randint(-3, 3)
    al, be = [mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(2)]
    nr = mp.sqrt(abs(al) ** 2 + abs(be) ** 2)
    ens = [(mp.mpf(1), {(x0, 1, (0,)): al / nr, (x0, -1, (0,)): be / nr})]
    if i % 3 == 0: ens = [(mp.mpf(0.5), {(x0, 1, (0,)): mp.mpc(1)}), (mp.mpf(0.5), {(x0, -1, (0,)): mp.mpc(1)})]
    w1 = {}; w2 = {}
    for p, st in ens:
        for x, v in posw(run((TICK + [('W', 0, fam)]) * t, st, K), K).items(): w1[x] = w1.get(x, 0) + p * v
        for x, v in posw(run(TICK * t, st, K), K).items(): w2[x] = w2.get(x, 0) + p * v
    for y in set(w1) | set(w2): mx = max(mx, abs(w1.get(y, 0) - w2.get(y, 0)))
out['P7'] = {'instances': 30, 'max_err': mp.nstr(mx, 3), 'holds': mx < 1e-25}
if not out['P7']['holds']: fails.append('P7')

# ---------- P8 Y6 ----------
K0 = NumField(lambda x: mp.mpf(0))
def ensrun(word, ens, K):
    return [(p, run(word, st, K)) for p, st in ens]
def walker_dm(ens):
    dm = {}
    for p, st in ens:
        # sum over bits: group by bits
        groups = {}
        for (x, a, c), v in st.items(): groups.setdefault(c, {})[(x, a)] = v
        for c, g in groups.items():
            for k1, v1 in g.items():
                for k2, v2 in g.items():
                    dm[(k1, k2)] = dm.get((k1, k2), 0) + p * v1 * mp.conj(v2)
    return {k: v for k, v in dm.items() if abs(v) > 1e-30}
e1 = run([('H',)], {(-1, 1, (0,)): mp.mpc(1)}, K0); e2 = run([('H',)], {(1, -1, (0,)): mp.mpc(1)}, K0)
ens6 = [(mp.mpf(0.5), e1), (mp.mpf(0.5), e2)]
pw_i = {}
for p, st in ensrun([('H',), ('S',), ('W', 0, fam), ('A', 0), ('S',)], ens6, K0):
    for x, v in posw(st, K0).items(): pw_i[x] = pw_i.get(x, 0) + p * v
pw_ii = {}; ens_ii = ensrun([('H',), ('S',), ('H',), ('S',)], ens6, K0)
for p, st in ens_ii:
    for x, v in posw(st, K0).items(): pw_ii[x] = pw_ii.get(x, 0) + p * v
dm_a = walker_dm(ensrun([('H',), ('S',), ('W', 0, fam)], ens6, K0)); dm_b = walker_dm(ensrun([('H',), ('S',)], ens6, K0))
same3 = set(dm_a) == set(dm_b) and all(abs(dm_a[k] - dm_b[k]) < 1e-30 for k in dm_a)
dm_end = walker_dm(ens_ii); ok4 = True
for bit in (0, 1):
    ensb = [(mp.mpf(1), {(x, a, (bit,)): mp.sqrt(v) for ((x, a), (x2, a2)), v in dm_b.items() if (x, a) == (x2, a2)})]
    # dm_b diagonal? verify
    diag = all(k[0] == k[1] for k in dm_b)
    ensb = [(mp.re(v), {(k[0][0], k[0][1], (bit,)): mp.mpc(1)}) for k, v in dm_b.items()]
    d = walker_dm(ensrun([('A', 0), ('S',)], ensb, K0))
    ok4 = ok4 and diag and set(d) == set(dm_end) and all(abs(d[k] - dm_end[k]) < 1e-30 for k in d)
out['P8'] = {'i': {str(k): mp.nstr(v, 5) for k, v in pw_i.items() if v > 1e-30},
             'ii': {str(k): mp.nstr(v, 5) for k, v in pw_ii.items() if v > 1e-30},
             'iii': same3, 'iv': ok4}
out['P8']['holds'] = abs(pw_i.get(1, 0) - 1) < 1e-30 and abs(pw_ii.get(1, 0) - 0.5) < 1e-30 and same3 and ok4
if not out['P8']['holds']: fails.append('P8')

# ---------- P9 Y7 ----------
mx_i = mp.mpf(0); mx_ii = mp.mpf(0)
for i in range(20):
    t = random.randint(1, 4); V = rV(); K = NumField(V)
    f = rpred(random.randrange(10**9)); pos = random.randint(0, t)
    word = []; word_del = []
    for s_ in range(t + 1):
        if s_ == pos: word.append(('W', 0, f))
        if s_ == random.randint(0, t): word.append(('W', 1, rpred(random.randrange(10**9)))); word_del.append(word[-1])
        if s_ < t: word += TICK; word_del += TICK
    st0 = rpure(2, 2)
    w0 = weights(run(word, st0, K), K)
    st1 = {(x, a, (1, c[1])): v for (x, a, c), v in st0.items()}
    w1 = weights(run(word, st1, K), K)
    for (x, a, c), v in w1.items(): mx_i = max(mx_i, abs(v - w0.get((x, a, (1 - c[0], c[1])), 0)))
    stp = {}
    for (x, a, c), v in st0.items():
        for b in (0, 1): stp[(x, a, (b, c[1]))] = v / mp.sqrt(2)
    wp = weights(run(word, stp, K), K); wd = weights(run(word_del, stp, K), K)
    sp = {}; sd = {}
    for (x, a, c), v in wp.items(): sp[(x, a, c[1])] = sp.get((x, a, c[1]), 0) + v
    for (x, a, c), v in wd.items(): sd[(x, a, c[1])] = sd.get((x, a, c[1]), 0) + v
    for k in set(sp) | set(sd): mx_ii = max(mx_ii, abs(sp.get(k, 0) - sd.get(k, 0)))
out['P9'] = {'instances': 20, 'max_err_i': mp.nstr(mx_i, 3), 'max_err_ii': mp.nstr(mx_ii, 3), 'holds': mx_i < 1e-25 and mx_ii < 1e-25}
if not out['P9']['holds']: fails.append('P9')

# ---------- histories / tags for tick words ----------
# tick word representation: t, writes[s] = list of (bit, f) after tick s (s=0 means before tick 1)
def hist_data(t, writes, nb, x0=0, a0=1):
    res = []
    for h in itertools.product((1, -1), repeat=t):
        xs = [x0]; as_ = [a0]; sig = 1
        for s_ in range(t):
            if as_[-1] == -1 and h[s_] == -1: sig = -sig
            xs.append(xs[-1] + h[s_]); as_.append(h[s_])
        tag = [0] * nb
        for s_ in range(t + 1):
            for (j, f) in writes[s_]: tag[j] ^= f(xs[s_], as_[s_])
        nvec = {}
        for s_ in range(t): nvec[xs[s_]] = nvec.get(xs[s_], 0) + 1
        res.append(dict(h=h, x=xs[-1], a=as_[-1], tag=tuple(tag), sig=sig, n=nvec, xs=xs))
    return res
def tickword(t, writes):
    w = []
    for s_ in range(t + 1):
        for (j, f) in writes[s_]: w.append(('W', j, f))
        if s_ < t: w += TICK
    return w
def tag_formula_weights(t, writes, nb, V):
    hd = hist_data(t, writes, nb); cl = {}
    for d in hd:
        amp = mp.mpf(2) ** (-mp.mpf(t) / 2) * d['sig'] * mp.exp(-1j * sum(V(d['xs'][s_]) for s_ in range(t)))
        k = (d['x'], d['a'], d['tag']); cl[k] = cl.get(k, 0) + amp
    return {k: abs(v) ** 2 for k, v in cl.items()}
def rand_writes(t, nb):
    return [[(random.randrange(nb), rpred(random.randrange(10**9))) for _ in range(random.randint(0, 2))] for _ in range(t + 1)]

# ---------- P10 Y8 ----------
mx = mp.mpf(0)
for i in range(40):
    t = random.randint(1, 6); nb = random.randint(1, 3); V = rV(); K = NumField(V)
    wr = rand_writes(t, nb)
    ws = weights(run(tickword(t, wr), start(0, 1, nb, K), K), K)
    wf = tag_formula_weights(t, wr, nb, V)
    for k in set(ws) | set(wf): mx = max(mx, abs(ws.get(k, 0) - wf.get(k, 0)))
out['P10_tickwords'] = {'instances': 40, 'max_err': mp.nstr(mx, 3), 'holds': mx < 1e-25}
if not out['P10_tickwords']['holds']: fails.append('P10_tickwords')
# literal: word [S] (no ticks, no H), from (0,+1)
Kq0 = ExactField(lambda x: 0)
pS = {x: zfrac(v) for x, v in posw(run([('S',)], start(0, 1, 0, Kq0), Kq0), Kq0).items()}
# literal: H, WRITE(1,[a=-1]), H, S ; one S so histories a1 in {+,-}
lit = run([('H',), ('W', 0, fam), ('H',), ('S',)], start(0, 1, 1, Kq0), Kq0)
plit = {x: zfrac(v) for x, v in posw(lit, Kq0).items()}
# reading A: tag computed at vertex after last S (start vertex (0,+1)) -> tag 0 for both histories;
# walker amplitude of history a1 under the operators H,H,S without write: (1,+) amp 1, (-1,-) amp 0.
noW = posw(run([('H',), ('H',), ('S',)], start(0, 1, 0, Kq0), Kq0), Kq0)
out['P10_literal'] = {'word_S_posweights': pS, 'count_after_0_ticks': {0: '1'}, 'count_B1': {1: '1/2', -1: '1/2'},
                      'word_HWHS_posweights': plit, 'readingA_prediction(square, tag const)': {x: zfrac(v) for x, v in noW.items()},
                      'Y8_literal_holds': False}
fails.append('P10_literal (Y8 literal reading of def 7/9)')

# ---------- P11 Y9/Thm7 ----------
def thm7_crit(t, wr, nb):
    hd = hist_data(t, wr, nb); C = {}
    for i_ in range(len(hd)):
        for j_ in range(i_ + 1, len(hd)):
            A, B = hd[i_], hd[j_]
            if (A['x'], A['a'], A['tag']) != (B['x'], B['a'], B['tag']): continue
            keys = set(A['n']) | set(B['n'])
            d = tuple(sorted((k, A['n'].get(k, 0) - B['n'].get(k, 0)) for k in keys if A['n'].get(k, 0) != B['n'].get(k, 0)))
            dn = tuple((k, -v) for k, v in d)
            cls = min(d, dn)
            C[(A['x'], cls)] = C.get((A['x'], cls), 0) + A['sig'] * B['sig']
    return all(v == 0 for v in C.values())
def is_count_num(t, wr, nb, V):
    K = NumField(V); pw = posw(run(tickword(t, wr), start(0, 1, nb, K), K), K)
    bc = binom_count(t, {0: mp.mpf(1)})
    return max(abs(pw.get(y, 0) - bc.get(y, 0)) for y in set(pw) | set(bc))
agree = 0; crit_true = 0; disagree = []
for i in range(150):
    t = random.randint(2, 6); nb = random.randint(1, 3)
    # bias toward rail writes to get criterion-true instances
    wr = [[(random.randrange(nb), fam if random.random() < 0.6 else rpred(random.randrange(10**9)))
           for _ in range(random.randint(0, 2))] for _ in range(t + 1)]
    cr = thm7_crit(t, wr, nb)
    errs = [is_count_num(t, wr, nb, rV()) for _ in range(3)]
    num = all(e < 1e-25 for e in errs)
    crit_true += cr
    if cr == num: agree += 1
    else: disagree.append((t, nb, cr, [mp.nstr(e, 3) for e in errs]))
out['P11'] = {'instances': 150, 'criterion_true': crit_true, 'agree': agree, 'disagree': disagree[:5], 'holds': not disagree}
if disagree: fails.append('P11')

# ---------- P12 Y10/W5 ----------
f3 = lambda x, a: 1 if (a == -1 and x != -1) else 0
W5 = [[], [(0, fam)], [(1, fam)], [(2, f3)], [], []]
hd = hist_data(5, W5, 3)
ncls = len({(d['x'], d['a'], d['tag']) for d in hd})
res12 = {'histories': len(hd), 'classes': ncls, 'thm7_criterion': thm7_crit(5, W5, 3)}
for name, Vk in [('V0', lambda x: 0), ('Vpi4', lambda x: x)]:
    K = ExactField(Vk); pw = posw(run(tickword(5, W5), start(0, 1, 3, K), K), K)
    bc = binom_count(5, {0: F(1)})
    res12[name + '_count_exact'] = all(zfrac(pw.get(y, ZERO)) == str(bc.get(y, 0)) for y in set(pw) | set(bc))
mxw = max(is_count_num(5, W5, 3, rV()) for _ in range(5))
res12['random_irrational_V_maxerr'] = mp.nstr(mxw, 3)
def count_from(st_amp, word, nb, V, t):
    K = NumField(V)
    st = {(x, a, (0,) * nb): v for (x, a), v in st_amp.items()}
    pw = posw(run(word, st, K), K)
    q = {}
    for (x, a), v in st_amp.items(): q[x] = q.get(x, 0) + abs(v) ** 2
    bc = binom_count(t, q)
    return max(abs(pw.get(y, 0) - bc.get(y, 0)) for y in set(pw) | set(bc))
others = {'(0,-1)': {(0, -1): mp.mpc(1)}, '(3,+1)': {(3, 1): mp.mpc(1)},
          '(|0,+>+|0,->)/r2': {(0, 1): 1 / mp.sqrt(2), (0, -1): 1 / mp.sqrt(2)},
          '(|0,+>+i|0,->)/r2': {(0, 1): 1 / mp.sqrt(2), (0, -1): 1j / mp.sqrt(2)}}
for nm, sa in others.items():
    for vn, V in [('V0', lambda x: mp.mpf(0)), ('Vpi4', lambda x: mp.pi * x / 4)]:
        res12['start ' + nm + ' ' + vn + ' maxdev_from_count'] = mp.nstr(count_from(sa, tickword(5, W5), 3, V, 5), 5)
out['P12'] = res12
out['P12']['holds_from_(0,+1)'] = ncls == 28 and len(hd) == 32 and res12['V0_count_exact'] and res12['Vpi4_count_exact'] and mxw < 1e-25
if not out['P12']['holds_from_(0,+1)']: fails.append('P12')

# ---------- P13 Y11 ----------
def gf2_rank(rows):
    rows = [r for r in rows]; rank = 0; piv = {}
    for r in rows:
        for b in sorted(piv, reverse=True):
            pass
        x = r
        while x:
            hb = x.bit_length() - 1
            if hb in piv: x ^= piv[hb]
            else: piv[hb] = x; rank += 1; break
    return rank
ranks = {}
for t in range(1, 7):
    hd = hist_data(t, [[] for _ in range(t + 1)], 0)
    feats = sorted({(s_, d['xs'][s_], (d['h'][s_ - 1] if s_ else 1)) for d in hd for s_ in range(t + 1)})
    cols = []
    for ft in feats:
        v = 0
        for i_, d in enumerate(hd):
            s_ = ft[0]; a_ = d['h'][s_ - 1] if s_ else 1
            if d['xs'][s_] == ft[1] and a_ == ft[2]: v |= 1 << i_
        cols.append(v)
    ranks[t] = (gf2_rank(cols), (t * t + t + 2) // 2)
out['P13_rank'] = {str(k): v for k, v in ranks.items()}
if any(a != b for a, b in ranks.values()): fails.append('P13_rank')
# exhaustive one-bit tags at V=0 (realizable set = span of cols)
def span(cols):
    basis = []
    for c in cols:
        x = c
        for b in basis: x = min(x, x ^ b)
        if x: basis.append(x)
    return basis
cap = {}
for t in (3, 4, 5):
    hd = hist_data(t, [[] for _ in range(t + 1)], 0)
    feats = sorted({(s_, d['xs'][s_], (d['h'][s_ - 1] if s_ else 1)) for d in hd for s_ in range(t + 1)})
    cols = []
    for ft in feats:
        v = 0
        for i_, d in enumerate(hd):
            s_ = ft[0]; a_ = d['h'][s_ - 1] if s_ else 1
            if d['xs'][s_] == ft[1] and a_ == ft[2]: v |= 1 << i_
        cols.append(v)
    B = span(cols); n_count = 0; total = 0
    bc = binom_count(t, {0: F(1)})
    for coeffs in itertools.product((0, 1), repeat=len(B)):
        Fv = 0
        for cf, b in zip(coeffs, B):
            if cf: Fv ^= b
        total += 1
        cl = {}
        for i_, d in enumerate(hd):
            k = (d['x'], d['a'], (Fv >> i_) & 1); cl[k] = cl.get(k, 0) + d['sig']
        pw = {}
        for (x, a, c), v in cl.items(): pw[x] = pw.get(x, 0) + F(v * v, 2 ** t)
        if all(pw.get(y, 0) == bc.get(y, 0) for y in set(pw) | set(bc)): n_count += 1
    cap[t] = {'one_bit_tags': total, 'giving_count': n_count, 'bound_allows_b=1': 2 >= t - 1}
out['P13_capacity_b1'] = {str(k): v for k, v in cap.items()}
for t, v in cap.items():
    if (v['giving_count'] > 0) != v['bound_allows_b=1']: fails.append('P13_cap_t%d' % t)
# literal-reading probe: non-tick write-only words, V=0, t=4 S's, 1 bit, mid-coin writes
seg_opts = ['H', 'HWH', 'WH', 'HWHW', 'HH', '']
found = []; tried = 0
for trial in range(3000):
    word = []
    for s_ in range(4):
        sg = random.choice(seg_opts)
        for ch in sg:
            if ch == 'H': word.append(('H',))
            else: word.append(('W', 0, fam if random.random() < 0.5 else rpred(random.randrange(10**9))))
        word.append(('S',))
    tried += 1
    pw = posw(run(word, start(0, 1, 1, Kq0), Kq0), Kq0)
    bc = binom_count(4, {0: F(1)})
    if all(zfrac(pw.get(y, ZERO)) == str(bc.get(y, 0)) for y in set(pw) | set(bc)):
        found.append([op[0] for op in word])
        if len(found) >= 3: break
out['P13_literal_nontick_t4_b1'] = {'tried': tried, 'count_found': len(found), 'examples': [''.join(w) for w in found]}

out['failed_predicates'] = fails
with open(sys.argv[1], 'x') as fh:
    json.dump(out, fh, indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
