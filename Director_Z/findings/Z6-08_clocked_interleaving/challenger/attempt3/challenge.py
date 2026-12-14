#!/usr/bin/env python3
"""Challenger program for Z6-08 Theorem 3, Corollary 5, Claims C and D.
Usage: python3 challenge.py <result_file>     (result file opened with mode 'x'; seed fixed 20261211)

All decisions are exact: numbers live in Q(sqrt2, i) as 4 Fractions (a + b*s + i*(c + d*s)).
No float decides anything.

PREDICATES (written before the first run).
 T3-fwd   For every instance (no hypothesis) and coefficient vector with exactly one non-zero a(k):
          W is zero or rank one.
 T3-conv  For every instance whose two factors satisfy (G) for all k <= n (tested per instance, as
          literally stated), and every coefficient vector with >= 2 non-zero a(k): W is NOT zero and
          NOT rank one.  A failure here is a counterexample to Theorem 3.
 T3-step  In every (G)-qualifying instance, A2^{n-k} psi2 is not the zero vector for every k <= n
          (proof step "which is not zero for some x2").
 T3-info  (not a predicate on the statement) among NON-qualifying instances, count vectors with >= 2
          counts whose W is nevertheless zero or rank one (shows whether (G) is doing work).
 C-i      T1*T2 = 0 and T1*T1 + T2*T2 = I, exactly.
 C-ii     for each of the 4 basis starts and n = 0..48: every component of (zT1+T2)^n e is zero or a
          monomial in z.
 C-per    (zT1+T2)^8 = -z^4 * I exactly (period argument for "every n").
 C-iii    from start x, n = 0..48: counts present over all clock states: two counts, total weight 1/2
          each, iff n = 1 or 5 mod 8; exactly one count otherwise.
 C-form   explicit joint evolution on V1 x V2 x clock equals sum_k a_n(c,k) A1^k psi1 (x) A2^{n-k} psi2.
 C-iv     explicit joint evolution, each factor pair in PAIRS, each of the 4 basis clock starts, each
          n = 0..NMAX(pair): every W_c is zero or rank one.
 K-ctl    checker control (must detect dependence): one-state clock T1 = T2 = 1 with two Hadamard
          line walks at n = 1 gives a W that is NOT zero and NOT rank one.
 Cor5     on the Claim C clock, each start, n = 0..48: number of distinct counts present <= number of
          occupied clock states <= 4.
 D        Hadamard walk (coin then shift, rail0 +1, rail1 -1), start site 0 rail 0: for k = 0..32 the
          iterate k is non-zero at a vertex outside all earlier supports; and the amplitude at
          (site k, rail 0) equals 2^{-k/2} with site k absent from every earlier support.
 EDGE     informational, printed not counted: T1*T1 scalar? (d1 != d2 case); superposed clock start.
"""
import sys, random
from fractions import Fraction as Fr
from itertools import combinations

class K:
    __slots__ = ("v",)
    def __init__(s, a=0, b=0, c=0, d=0): s.v = (Fr(a), Fr(b), Fr(c), Fr(d))
    def __add__(s, o): return K(*[x + y for x, y in zip(s.v, o.v)])
    def __sub__(s, o): return K(*[x - y for x, y in zip(s.v, o.v)])
    def __neg__(s): return K(*[-x for x in s.v])
    def __mul__(s, o):
        a, b, c, d = s.v; e, f, g, h = o.v
        return K(a*e + 2*b*f - c*g - 2*d*h, a*f + b*e - c*h - d*g,
                 a*g + 2*b*h + c*e + 2*d*f, a*h + b*g + c*f + d*e)
    def conj(s): a, b, c, d = s.v; return K(a, b, -c, -d)
    def abs2(s): return s * s.conj()
    def iszero(s): return not any(s.v)
    def __eq__(s, o): return s.v == o.v
    def __hash__(s): return hash(s.v)
    def __repr__(s): return "K%s" % (tuple(str(x) for x in s.v),)
Z, ONE, I_, RH = K(0), K(1), K(0, 0, 1), K(0, Fr(1, 2))   # RH = 1/sqrt2

def clean(d): return {k: v for k, v in d.items() if not v.iszero()}
def apply(step, vec):
    out = {}
    for x, a in vec.items():
        for y, c in step(x):
            out[y] = out.get(y, Z) + c * a
    return clean(out)

def walk(coin, ring=None):
    """coin[r_out][r_in]; then shift: rail0 +1, rail1 -1; ring=N wraps mod N."""
    def step(x):
        s, r = x; res = []
        for ro in (0, 1):
            c = coin[ro][r]
            if c.iszero(): continue
            t = s + 1 if ro == 0 else s - 1
            if ring: t %= ring
            res.append(((t, ro), c))
        return res
    return step
def matfac(M):
    def step(x): return [(y, M[y][x]) for y in range(len(M)) if not M[y][x].iszero()]
    return step
def shiftfac(c=ONE): return lambda x: [(x + 1, c)]

Hn = [[RH, RH], [RH, -RH]]
Hi = [[ONE, ONE], [ONE, -ONE]]
Ci = [[ONE, I_], [I_, ONE]]
C5 = [[K(2), I_], [I_, K(2)]]
C25 = [[K(3), K(4)], [K(4), K(-3)]]

def iterates(step, psi, n):
    out = [dict(psi)]
    for _ in range(n): out.append(apply(step, out[-1]))
    return out
def G_holds(its, n):
    seen = set()
    for k in range(n + 1):
        if not (set(its[k]) - seen): return False
        seen |= set(its[k])
    return True
def table(P1, P2, a, n):
    amp = {}
    for k in range(n + 1):
        if a[k].iszero(): continue
        for x1, u in P1[k].items():
            for x2, w in P2[n - k].items():
                amp[(x1, x2)] = amp.get((x1, x2), Z) + a[k] * u * w
    return clean({k: v.abs2() for k, v in clean(amp).items()})
def kind(W):
    """'zero', 'rank1' or 'higher' for a table dict (x1,x2)->K, exact cross-multiplication."""
    if not W: return "zero"
    (p, q) = next(iter(W))
    rows = {x for x, _ in W}; cols = {y for _, y in W}
    piv = W[(p, q)]
    for i in rows:
        for j in cols:
            if not (W.get((i, j), Z) * piv - W.get((i, q), Z) * W.get((p, j), Z)).iszero(): return "higher"
    return "rank1"

out = None
def log(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n"); out.flush()
RES = {}
def pred(name, ok, detail=""):
    RES[name] = RES.get(name, True) and ok
    log("PRED %-8s %s %s" % (name, "PASS" if ok else "FAIL", detail))

def part_T3(rng):
    facs = {
        "Hline": (walk(Hi), {(0, 0): ONE}), "Hline_r1": (walk(Hi), {(0, 1): ONE}),
        "Ciline": (walk(Ci), {(0, 0): ONE}), "C5line": (walk(C5), {(0, 0): ONE}),
        "C25line": (walk(C25), {(0, 1): ONE}), "shift": (shiftfac(), {0: ONE}),
        "shift_x(1+i)": (shiftfac(K(1, 0, 1)), {0: ONE}),
        "Hring3": (walk(Hi, 3), {(0, 0): ONE}), "Hring4": (walk(Hi, 4), {(0, 0): ONE}),
        "Hring5": (walk(Hi, 5), {(0, 0): ONE}), "Hring7": (walk(Ci, 7), {(0, 0): ONE}),
        "ident": (matfac([[ONE, Z], [Z, ONE]]), {0: ONE}),
        "swap": (matfac([[Z, ONE], [ONE, Z]]), {0: ONE}),
        "H2x2": (matfac(Hi), {0: ONE}),
    }
    names = sorted(facs)
    tot = qual = 0; conv_fail = []; fwd_fail = []; step_fail = []; info = 0; info_tot = 0; vecs_q = 0
    three_plus = 0
    for n in range(0, 5):
        its = {m: iterates(facs[m][0], facs[m][1], n) for m in names}
        G = {m: G_holds(its[m], n) for m in names}
        for m1 in names:
            for m2 in names:
                tot += 1; q = G[m1] and G[m2]; qual += q
                if q and any(not its[m2][n - k] for k in range(n + 1)): step_fail.append((n, m1, m2))
                for k in range(n + 1):
                    a = [Z] * (n + 1); a[k] = K(rng.randint(1, 3), 0, rng.randint(-2, 2))
                    if kind(table(its[m1], its[m2], a, n)) == "higher": fwd_fail.append((n, m1, m2, k))
                for size in range(2, n + 2):
                    for S in combinations(range(n + 1), size):
                        vs = [[ONE if k in S else Z for k in range(n + 1)],
                              [(K(1) if k % 2 == 0 else K(-1)) if k in S else Z for k in range(n + 1)],
                              [[ONE, I_, K(-1), K(0, 0, -1)][k % 4] if k in S else Z for k in range(n + 1)],
                              [K(rng.choice([-2, -1, 1, 2]), 0, rng.randint(-2, 2)) if k in S else Z
                               for k in range(n + 1)]]
                        for a in vs:
                            kd = kind(table(its[m1], its[m2], a, n))
                            if q:
                                vecs_q += 1; three_plus += size >= 3
                                if kd != "higher": conv_fail.append((n, m1, m2, S, [repr(x) for x in a], kd))
                            else:
                                info_tot += 1; info += kd != "higher"
        log("  T3 n=%d  G-qualifying factors: %s" % (n, [m for m in names if G[m]]))
    log("T3 instances (n, factor1, factor2): total %d, (G)-qualifying %d; coefficient vectors tested on"
        " qualifying %d (of which >=3 counts: %d)" % (tot, qual, vecs_q, three_plus))
    pred("T3-fwd", not fwd_fail, "failures %d %s" % (len(fwd_fail), fwd_fail[:3]))
    pred("T3-conv", not conv_fail, "failures %d %s" % (len(conv_fail), conv_fail[:3]))
    pred("T3-step", not step_fail, "failures %d" % len(step_fail))
    log("T3-info non-qualifying: %d of %d vectors with >=2 counts gave zero/rank-one W" % (info, info_tot))

CL = ["x", "y", "a", "b"]
def clockC():
    U = {"x": {"a": RH, "b": RH}, "y": {"a": RH, "b": -RH}, "a": {"y": ONE}, "b": {"x": ONE}}  # U[in][out]
    T1 = {c: {o: v for o, v in U[c].items() if o in ("a", "x")} for c in CL}
    T2 = {c: {o: v for o, v in U[c].items() if o in ("b", "y")} for c in CL}
    return U, T1, T2
def mat(T): return [[T[c].get(o, Z) for c in CL] for o in CL]          # M[out][in]
def mmul(A, B): return [[sum((A[i][k] * B[k][j] for k in range(len(B))), Z) for j in range(len(B[0]))] for i in range(len(A))]
def adj(A): return [[A[j][i].conj() for j in range(len(A))] for i in range(len(A[0]))]
def clockpoly(T1, T2, start, n):
    """list over ticks 0..n of dict (c,k)->K, start a dict c->K"""
    cur = {(c, 0): v for c, v in start.items()}; res = [cur]
    for _ in range(n):
        nx = {}
        for (c, k), v in cur.items():
            for o, w in T1[c].items(): nx[(o, k + 1)] = nx.get((o, k + 1), Z) + w * v
            for o, w in T2[c].items(): nx[(o, k)] = nx.get((o, k), Z) + w * v
        cur = clean(nx); res.append(cur)
    return res
def joint(step1, step2, T1, T2, psi1, psi2, cstart, n):
    cur = {(x1, x2, c): u * w * v for x1, u in psi1.items() for x2, w in psi2.items() for c, v in cstart.items()}
    res = [cur]
    for _ in range(n):
        nx = {}
        for (x1, x2, c), v in cur.items():
            for o, w in T1[c].items():
                for y, cf in step1(x1): nx[(y, x2, o)] = nx.get((y, x2, o), Z) + cf * w * v
            for o, w in T2[c].items():
                for y, cf in step2(x2): nx[(x1, y, o)] = nx.get((x1, y, o), Z) + cf * w * v
        cur = clean(nx); res.append(cur)
    return res
def Wc(state, c): return clean({(x1, x2): v.abs2() for (x1, x2, cc), v in state.items() if cc == c})

def part_C(rng):
    U, T1, T2 = clockC(); M1, M2 = mat(T1), mat(T2); Id = [[ONE if i == j else Z for j in range(4)] for i in range(4)]
    p = mmul(adj(M1), M2); s1 = mmul(adj(M1), M1); s2 = mmul(adj(M2), M2)
    s = [[s1[i][j] + s2[i][j] for j in range(4)] for i in range(4)]
    pred("C-i", all(e.iszero() for r in p for e in r) and s == Id)
    log("EDGE T1*T1 diagonal (order x,y,a,b):", [repr(s1[i][i]) for i in range(4)], "offdiag zero:",
        all(s1[i][j].iszero() for i in range(4) for j in range(4) if i != j),
        "-> for d1 != d2, A*A = d1 T1*T1 + d2 T2*T2 on the clock, scalar only if T1*T1 scalar")
    N = 48; ii = True; per = True; iii = True; cor = True
    for c0 in CL:
        cp = clockpoly(T1, T2, {c0: ONE}, N)
        for n, v in enumerate(cp):
            for c in CL:
                if len([1 for (cc, k) in v if cc == c]) > 1: ii = False; log("  C-ii fail", c0, n, c)
            counts = {k for (_, k) in v}; occ = {c for (c, _) in v}
            if not (len(counts) <= len(occ) <= 4): cor = False
            if c0 == "x":
                wt = {}
                for (c, k), val in v.items(): wt[k] = wt.get(k, Z) + val.abs2()
                exp2 = n % 8 in (1, 5)
                ok = (len(wt) == 2 and all(w == K(Fr(1, 2)) for w in wt.values())) if exp2 else len(wt) == 1
                if not ok: iii = False; log("  C-iii fail n=%d weights %s" % (n, wt))
        if cp[8] != {(c0, 4): K(-1)}: per = False; log("  C-per fail", c0, cp[8])
        log("  start %s ticks 0..8: %s" % (c0, [sorted((c, k) for (c, k) in v) for v in cp[:9]]))
    pred("C-ii", ii, "starts 4, n 0..%d" % N); pred("C-per", per); pred("C-iii", iii, "n 0..%d" % N)
    pred("Cor5", cor, "4 starts, n 0..%d" % N)
    R = lambda: K(rng.randint(-2, 2), 0, rng.randint(-2, 2))
    rm1 = [[R() for _ in range(3)] for _ in range(3)]; rm2 = [[R() for _ in range(4)] for _ in range(4)]
    nil = [[Z, ONE, Z], [Z, Z, ONE], [Z, Z, Z]]
    PAIRS = [("Hline x Hline (non-periodic, normalized)", walk(Hn), {(0, 0): ONE}, walk(Hn), {(0, 0): ONE}, 9),
             ("Ciline(d=2,complex) x Hring3", walk(Ci), {(0, 0): ONE}, walk(Hi, 3), {(0, 1): ONE}, 9),
             ("C5line(d=5,complex) x Hline(d=2), d1!=d2", walk(C5), {(0, 0): ONE}, walk(Hi), {(0, 0): ONE}, 8),
             ("random 3x3 x random 4x4 Gaussian-integer (no A*A=dI)", matfac(rm1), {0: ONE}, matfac(rm2), {1: ONE}, 12),
             ("nilpotent 3x3 x shift*(1+i)", matfac(nil), {2: ONE}, shiftfac(K(1, 0, 1)), {0: ONE}, 12),
             ("Hline x Ciline, NON-sharp starts", walk(Hn), {(0, 0): ONE, (0, 1): I_, (2, 0): K(2)},
              walk(Ci), {(0, 0): ONE, (1, 1): K(-1)}, 7)]
    iv = True; form = True; ntab = 0; kinds = {"zero": 0, "rank1": 0, "higher": 0}
    for name, f1, p1, f2, p2, nmax in PAIRS:
        P1 = iterates(f1, p1, nmax); P2 = iterates(f2, p2, nmax)
        for c0 in CL:
            js = joint(f1, f2, T1, T2, p1, p2, {c0: ONE}, nmax); cp = clockpoly(T1, T2, {c0: ONE}, nmax)
            for n in range(nmax + 1):
                pr = {}
                for (c, k), a in cp[n].items():
                    for x1, u in P1[k].items():
                        for x2, w in P2[n - k].items():
                            pr[(x1, x2, c)] = pr.get((x1, x2, c), Z) + a * u * w
                if clean(pr) != js[n]: form = False; log("  C-form fail", name, c0, n)
                for c in CL:
                    kd = kind(Wc(js[n], c)); kinds[kd] += 1; ntab += 1
                    if kd == "higher": iv = False; log("  C-iv fail", name, c0, n, c)
        log("  C-iv pair done:", name, "n 0..%d" % nmax)
    pred("C-form", form); pred("C-iv", iv, "tables %d kinds %s" % (ntab, kinds))
    one = {"o": {"o": ONE}}
    js = joint(walk(Hn), walk(Hn), one, one, {(0, 0): ONE}, {(0, 0): ONE}, {"o": ONE}, 1)
    kd = kind(Wc(js[1], "o")); pred("K-ctl", kd == "higher", "one-state clock n=1 kind=" + kd)
    # EDGE: superposed clock start (outside the statement, which fixes a clock state c0)
    bad = []
    for n in range(0, 7):
        js = joint(walk(Hn), walk(Hn), T1, T2, {(0, 0): ONE}, {(0, 0): ONE}, {"x": RH, "a": RH}, n)
        for c in CL:
            if kind(Wc(js[n], c)) == "higher": bad.append((n, c))
    log("EDGE superposed clock start (x+a)/sqrt2, Hline x Hline, n 0..6: tables of higher rank at", bad)

def part_D():
    for rail in (0, 1):
        its = iterates(walk(Hn), {(0, rail): ONE}, 32)
        ok = G_holds(its, 32); ext = True; seen = set(); val = ONE
        for k in range(33):
            v = (k, 0) if rail == 0 else (-k, 1)
            amp = its[k].get(v, Z)
            if rail == 0 and not (amp == val): ext = False
            if amp.iszero() or any(s == v[0] for (s, _) in seen): ext = False
            seen |= set(its[k]); val = val * RH
        if rail == 0: pred("D", ok and ext, "k 0..32, G=%s extreme=%s" % (ok, ext))
        else: log("EDGE (not claimed) start rail 1: G up to 32 = %s, extreme (-k, rail1) non-zero and new = %s" % (ok, ext))

if __name__ == "__main__":
    out = open(sys.argv[1], "x")
    rng = random.Random(20261211)
    log("argv:", sys.argv, "seed 20261211")
    part_C(rng); part_D(); part_T3(rng)
    log("SUMMARY", RES)
    out.close()
