"""Challenger program for Theorem A (shattered sets) and Corollaries 1-2.
Usage: python3 check_A.py TMIN TMAX TFULL SEED OUTFILE
  TMIN..TMAX horizons; TFULL = largest t for which every subset of P is tested directly;
  SEED for random registers; OUTFILE must not exist (never overwritten).

PREDICATES (fixed before the first run). Everything is built from the Setting only.
 R_t := set of enclosed sets E(h,h') over all unordered pairs of distinct histories with
        equal (x_t,a_t), by brute force over all 2^t histories.
 Q0  preamble: for every such pair, every y strictly between x_s,x'_s with y=s-1 mod 2 is a
     plaquette of P for 1<=s<=t-2; g_0=0; g_{t-1}=0; g_t=0; |g_{s+1}-g_s|<=1; E nonempty.
 P1a (i) direct, t<=TFULL: for EVERY X subset of P, [all nonempty subsets of X in R_t]
     == [X pairwise compatible]. Report number of X and number shattered.
 P1b (i) for all t: family of shattered sets (grown one plaquette at a time, test = definition)
     == family of pairwise-compatible sets (grown likewise). Both families are closed under
     subsets by definition, so growth reaches every member.
 P1c construction of the "if" proof: for every nonempty pairwise-compatible S, the two paths
     built as in the proof are histories (steps +-1 from 0), have equal x_t AND equal a_t,
     and enclose exactly S.  Counted separately: S with last plaquette at time t-2,
     S containing a plaquette with |y|=s-1, S containing time 1.
 P1d only-if side on its own: every 2-element member of R_t is a compatible pair, and no
     2-element member of R_t has both plaquettes at the same time.
 P2a (ii) max size of a shattered set == t-2 (t>=2).
 P2b (ii) shattered sets of size t-2 are exactly {Z, mirror Z}; number is 2 for t>=4
     (report t=2,3 too).
 P2c (ii) Z+ is shattered with t-3 plaquettes for t>=5 (report t=3,4 too); all members are plaquettes.
 P3a (a)-consistency for a register kappa: tags tau(h)=kappa(E(h,ref_v)) satisfy
     tau(h)+tau(h')=kappa(E(h,h')) for all pairs with common end vertex.
 P3b (iii) for each tested register and each tested shattered X:
     b >= |X| - dim(L cap F^X), dim computed as |X|-rank(kappa|X) and cross-checked by counting
     {S subset X: kappa(S)=0} == 2^dim.
 P3c (iii) every nonempty S subset X with kappa(S)=0 is E(h,h') of a pair with EQUAL TAGS
     (tags computed from histories), for each tested shattered X.
 P4  Cor 2: #{nonempty S subset Z : S = E of a merged pair} >= 2^(t-2-b)-1 when b<t-2;
     same for Z+ with t-3. Also report min of (count - bound) over registers (tightness) and
     the count of merged PAIRS with E subset Z.
 P5a Cor 1 upper: tags (a_1..a_{t-2}) : number of merged pairs (equal end vertex, equal tag) == 0, t>=2.
 P5b rail tags are a flux: [a_s != a'_s] == (g_s+g_{s-1}) mod 2 for every pair, 1<=s<=t-2.
 P5c controls: tags (a_1..a_{t-3}) merge >0 pairs for t>=3 ; tags (a_1..a_{t-1}) merge 0.
 P5d Cor 1 lower, exhaustive over ALL linear kappa of width b (t<=5): least b with no merged
     pair == t-2.
Hypothesis test per instance: X is counted as "qualifying" only if brute-force shattered.
"""
import sys, os, itertools, random
TMIN, TMAX, TFULL, SEED, OUT = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
if os.path.exists(OUT): sys.exit("refuse to overwrite " + OUT)
out = open(OUT, "x")
def P(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n"); out.flush()
P("argv:", " ".join(sys.argv))
FAILS = []
def pred(name, ok, detail=""):
    P(f"  [{'PASS' if ok else 'FAIL'}] {name} {detail}")
    if not ok: FAILS.append((name, detail))

def plaquettes(t): return [(s, y) for s in range(1, t - 1) for y in range(-(s - 1), s, 2)]
def compatible(p, q):
    (s, y), (s2, y2) = sorted([p, q])
    if s == s2: return False
    if s2 == s + 1: return abs(y2 - y) == 1
    return abs(y2 - y) <= s2 - s - 2
def rank2(vs):
    basis = []
    for v in vs:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)

for t in range(TMIN, TMAX + 1):
    PL = plaquettes(t); idx = {p: i for i, p in enumerate(PL)}; n = len(PL)
    P(f"=== t={t} |P|={n} formula={(t-1)*(t-2)//2}")
    pred("|P| formula", n == (t - 1) * (t - 2) // 2)
    H = list(itertools.product((1, -1), repeat=t))
    X_ = []
    for a in H:
        x = [0]
        for s in a: x.append(x[-1] + s)
        X_.append(x)
    byv = {}
    for i, a in enumerate(H): byv.setdefault((X_[i][t], a[-1]), []).append(i)
    def enc(i, j):
        m = 0; ok = True; g = [0] * (t + 1)
        for s in range(0, t + 1):
            lo, hi = sorted((X_[i][s], X_[j][s])); g[s] = (hi - lo) // 2
            if 1 <= s <= t - 2:
                for y in range(lo + 1, hi, 2):
                    if (s, y) not in idx: ok = False
                    else: m |= 1 << idx[(s, y)]
        return m, g, ok
    R = {}; npairs = 0; q0 = True; pairsE = []
    for v, L in byv.items():
        for ii in range(len(L)):
            for jj in range(ii + 1, len(L)):
                i, j = L[ii], L[jj]; m, g, ok = enc(i, j); npairs += 1
                if not ok or g[0] or g[t - 1] or g[t] or m == 0 or bin(m).count("1") != sum(g): q0 = False
                if any(abs(g[s + 1] - g[s]) > 1 for s in range(t)): q0 = False
                R.setdefault(m, (i, j)); pairsE.append((i, j, m, g))
    P(f"  histories={len(H)} end vertices={len(byv)} pairs with common end vertex={npairs} distinct enclosed sets |R|={len(R)}")
    pred("Q0 preamble", q0, f"over {npairs} pairs")
    # P1d
    two = [m for m in R if bin(m).count("1") == 2]
    def members(m): return [PL[i] for i in range(n) if m >> i & 1]
    bad_same = [members(m) for m in two if members(m)[0][0] == members(m)[1][0]]
    bad_inc = [members(m) for m in two if not compatible(*members(m))]
    ncomp_pairs = sum(1 for p, q in itertools.combinations(PL, 2) if compatible(p, q))
    pred("P1d 2-sets in R are compatible, none at same time", not bad_same and not bad_inc,
         f"2-sets in R={len(two)} compatible pairs in P={ncomp_pairs} of {n*(n-1)//2}")
    pred("P1d' every compatible pair is in R", len(two) == ncomp_pairs)
    # P1a direct over all subsets
    if t <= TFULL:
        cm = [0] * n
        for i in range(n):
            for j in range(n):
                if i != j and compatible(PL[i], PL[j]): cm[i] |= 1 << j
        sh = bytearray(1 << n); sh[0] = 1; nsh = 0; mism = 0
        for X in range(1, 1 << n):
            ok = X in R
            if ok:
                y = X
                while y:
                    lb = y & -y
                    if not sh[X ^ lb]: ok = False; break
                    y ^= lb
            sh[X] = ok
            pc = True; y = X
            while y:
                lb = y & -y; i = lb.bit_length() - 1
                if (X ^ lb) & ~cm[i]: pc = False; break
                y ^= lb
            nsh += ok
            if ok != pc: mism += 1
        pred("P1a all subsets: shattered == pairwise compatible", mism == 0,
             f"subsets tested={1<<n} shattered(incl. empty)={nsh+1} mismatches={mism}")
        # cross-check of the recursion against the literal definition on a sample (all if small)
        rng0 = random.Random(SEED); lit_bad = 0; lit_n = 0
        sample = range(1 << n) if n <= 10 else [rng0.getrandbits(n) & rng0.getrandbits(n) & rng0.getrandbits(n) for _ in range(20000)]
        for X in sample:
            sub = X; lit = True
            while sub:
                if sub not in R: lit = False; break
                sub = (sub - 1) & X
            lit_n += 1
            if lit != bool(sh[X]): lit_bad += 1
        pred("P1a' literal definition agrees with recursion", lit_bad == 0, f"sets={lit_n}")
    # P1b growth
    def grow(test):
        fam = set(); stack = [(0, -1)]
        while stack:
            X, last = stack.pop(); fam.add(X)
            for p in range(last + 1, n):
                if test(X, p): stack.append((X | 1 << p, p))
        return fam
    def test_sh(X, p):
        sub = X
        while True:
            if (sub | 1 << p) not in R: return False
            if sub == 0: return True
            sub = (sub - 1) & X
    def test_pc(X, p): return all(compatible(PL[i], PL[p]) for i in range(n) if X >> i & 1)
    FS = grow(test_sh); FC = grow(test_pc)
    pred("P1b shattered family == compatible family", FS == FC, f"shattered={len(FS)} compatible={len(FC)} (incl. empty)")
    # P1c proof construction
    def walk(frm, to, steps):
        up = (steps + (to - frm)) // 2
        assert 0 <= up <= steps and (steps + to - frm) % 2 == 0, (frm, to, steps)
        return [1] * up + [-1] * (steps - up)
    nc = dict(total=0, bad=0, last_t2=0, edge=0, time1=0); c_bad = []
    for X in FC:
        if X == 0: continue
        S = sorted(members(X)); nc["total"] += 1
        try:
            s1, y1 = S[0]
            au = walk(0, y1, s1 - 1); al = list(au)
            for k, (s, y) in enumerate(S):
                au.append(y + 1 - (sum(au))); al.append(y - 1 - (sum(al)))
                if k + 1 < len(S):
                    s2, y2 = S[k + 1]
                    if s2 > s + 1:
                        au.append(-1); al.append(1)
                        w = walk(y, y2, s2 - s - 2); au += w; al += w
                else:
                    au.append(-1); al.append(1)
                    w = [1] * (t - s - 1); au += w; al += w
            good = len(au) == t == len(al) and all(abs(z) == 1 for z in au + al)
            good = good and sum(au) == sum(al) and au[-1] == al[-1]
            if good:
                i, j = H.index(tuple(au)), H.index(tuple(al)); m, g, ok = enc(i, j); good = (m == X)
        except AssertionError:
            good = False
        if not good: nc["bad"] += 1; c_bad.append(S)
        nc["last_t2"] += S[-1][0] == t - 2; nc["edge"] += any(abs(y) == s - 1 for s, y in S); nc["time1"] += S[0][0] == 1
    pred("P1c proof construction valid, common end vertex, E==S", nc["bad"] == 0, str(nc) + (" first bad: " + str(c_bad[:3]) if c_bad else ""))
    # P2
    mx = max(bin(X).count("1") for X in FS)
    pred("P2a max shattered size == t-2", mx == t - 2, f"max={mx} t-2={t-2}")
    Z = sorted((s, 1 if s % 2 == 0 else 0) for s in range(1, t - 1)); Zm = sorted((s, -y) for s, y in Z)
    top = sorted(sorted(members(X)) for X in FS if bin(X).count("1") == t - 2)
    pred("P2b size-(t-2) shattered sets == {Z, mirror}", top == sorted({tuple(Z): Z, tuple(Zm): Zm}.values()),
         f"number of size t-2={len(top)} (statement says 2 for t>=4)")
    Zp = sorted((s, 1 + (s % 2)) for s in range(2, t - 1))
    inP = all(p in idx for p in Zp); zpm = sum(1 << idx[p] for p in Zp) if inP else None
    pred("P2c Z+ subset P, shattered, size t-3", inP and zpm in FS and len(Zp) == max(t - 3, 0), f"Z+={Zp} size={len(Zp)} t-3={t-3}")
    P(f"  info: shattered sets by size: { {k: sum(1 for X in FS if bin(X).count('1')==k) for k in range(mx+1)} }")
    # P5 rail bits
    def merged_count(k):
        c = 0
        for i, j, m, g in pairsE:
            if H[i][:k] == H[j][:k]: c += 1
        return c
    if t >= 2:
        pred("P5a rail tags a_1..a_{t-2}: merged pairs == 0", merged_count(t - 2) == 0, f"merged={merged_count(t-2)} of {npairs}")
        pred("P5c control a_1..a_{t-1}: merged == 0", merged_count(t - 1) == 0)
    if t >= 3:
        mc = merged_count(t - 3); pred("P5c control a_1..a_{t-3}: merged > 0", mc > 0, f"merged={mc} of {npairs}")
    fl = all((H[i][s - 1] != H[j][s - 1]) == ((g[s] + g[s - 1]) % 2 == 1) for i, j, m, g in pairsE for s in range(1, t - 1))
    pred("P5b rail tags are a flux (bit s = g_s+g_{s-1} mod 2)", fl)
    # registers
    Zmask = sum(1 << idx[p] for p in Z); Zmmask = sum(1 << idx[p] for p in Zm)
    shat_list = [Zmask, Zmmask] + ([zpm] if zpm is not None else [])
    rng = random.Random(SEED + t); others = [X for X in FS if X]
    shat_list += rng.sample(others, min(40, len(others)))
    ref = {v: L[0] for v, L in byv.items()}
    def kap(kappa, m):
        r = 0
        while m:
            lb = m & -m; r ^= kappa[lb.bit_length() - 1]; m ^= lb
        return r
    stats = dict(registers=0, a_bad=0, iiib_bad=0, iiic_bad=0, c2_bad=0, c2p_bad=0, X_tested=0, X_qualifying=0)
    slackZ = {}; slackZp = {}
    def test_register(kappa, b, label=""):
        stats["registers"] += 1
        tag = {}
        for v, L in byv.items():
            for i in L: tag[i] = 0 if i == ref[v] else kap(kappa, enc(min(i, ref[v]), max(i, ref[v]))[0])
        M = set(); pairs_in_Z = 0
        for i, j, m, g in pairsE:
            if tag[i] ^ tag[j] != kap(kappa, m): stats["a_bad"] += 1
            if tag[i] == tag[j]:
                M.add(m)
                if m & ~Zmask == 0: pairs_in_Z += 1
        for X in shat_list:
            stats["X_tested"] += 1
            if X not in FS: continue
            stats["X_qualifying"] += 1
            el = [1 << i for i in range(n) if X >> i & 1]
            dim = len(el) - rank2([kappa[i] for i in range(n) if X >> i & 1])
            ker = []; sub = X
            while sub:
                if kap(kappa, sub) == 0: ker.append(sub)
                sub = (sub - 1) & X
            if len(ker) + 1 != 2 ** dim or b < len(el) - dim: stats["iiib_bad"] += 1
            if any(S not in M for S in ker): stats["iiic_bad"] += 1
        def cnt(X):
            c = 0; sub = X
            while sub:
                c += sub in M; sub = (sub - 1) & X
            return c
        cz = cnt(Zmask)
        if b < t - 2:
            if cz < 2 ** (t - 2 - b) - 1: stats["c2_bad"] += 1
            slackZ[b] = min(slackZ.get(b, 10 ** 9), cz - (2 ** (t - 2 - b) - 1))
        if zpm is not None and b < t - 3:
            cp = cnt(zpm)
            if cp < 2 ** (t - 3 - b) - 1: stats["c2p_bad"] += 1
            slackZp[b] = min(slackZp.get(b, 10 ** 9), cp - (2 ** (t - 3 - b) - 1))
        return len(M) == 0, cz, pairs_in_Z
    if n >= 1 and t <= 10:
        NR = 60 if t <= 8 else 12
        for b in range(0, t):
            for _ in range(NR): test_register([rng.getrandbits(b) if b else 0 for _ in range(n)], b)
            # adversarial: first b plaquettes of Z get independent bits, all others 0
            kz = [0] * n
            for k, p in enumerate(Z[:b]): kz[idx[p]] = 1 << k
            sep, cz, pz = test_register(kz, b)
            if b < t - 2: P(f"    adversarial Z-projection b={b}: merged subsets of Z={cz} bound={2**(t-2-b)-1} merged PAIRS with E in Z={pz}")
            # adversarial: kappa generic on Z, random elsewhere; and rail register truncated to b bits
            kr = [0] * n
            for (s, y), i in idx.items():
                for bit in range(1, b + 1):
                    if s == bit or s == bit - 1: kr[i] ^= 1 << (bit - 1)
            sep, cz, pz = test_register(kr, b)
            P(f"    rail register first {b} bits as kappa: fully separating={sep} merged subsets of Z={cz}")
        for k in ("a_bad", "iiib_bad", "iiic_bad", "c2_bad", "c2p_bad"):
            pred({"a_bad": "P3a", "iiib_bad": "P3b", "iiic_bad": "P3c", "c2_bad": "P4 (Z)", "c2p_bad": "P4 (Z+)"}[k], stats[k] == 0, "")
        P(f"  register stats: {stats}; min slack over registers Cor2 Z by b: {slackZ}; Z+: {slackZp}")
    # P5d exhaustive lower bound
    if t <= 5 and n >= 1:
        least = None
        for b in range(0, t):
            found = False; tot = 0
            for kappa in itertools.product(range(2 ** b), repeat=n):
                tot += 1
                if all(kap(kappa, m) != 0 for m in R): found = True; break
            P(f"    exhaustive kappa width b={b}: fully separating exists={found} (maps examined={tot} of {(2**b)**n})")
            if found: least = b; break
        pred("P5d least full-separation width == t-2 (all linear kappa)", least == t - 2, f"least={least}")
    elif n == 0:
        pred("P5d t with empty P: width 0 separates", npairs == 0, f"pairs={npairs}")
P("FAILED PREDICATES:", FAILS if FAILS else "none")
out.close()
