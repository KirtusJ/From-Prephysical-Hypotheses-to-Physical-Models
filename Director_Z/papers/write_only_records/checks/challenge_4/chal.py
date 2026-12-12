"""Challenger program for rem:edges, rem:continue, the cyclic-coin sentence, and
the vertex form of thm:criterion (manuscript write_only_records, working copy).

Conventions (G1): H|+> = (|+>+|->)/sqrt2, H|-> = (|+>-|->)/sqrt2, tick = S H M_V,
start (0,+), register starts at 0, writes XOR f(x,a) into bit j after tick s.
'Right' = a=+1 = move to x+1.  TV = half l1.  Exact arithmetic (Fraction/int)
at V=0; float complex for random phases (seed 20261205).

PREDICATES (fixed before first run):
P0 control (known answers, answered first; abort if wrong): no register, t=3, V=0:
   Q = {3:1/8, 1:5/8, -1:1/8, -3:1/8}; full rail record at t=3 gives B_3.
P1 lemma: 2000 random balanced unitaries, generated as e^{i phi}[[a,b],[-b*,a*]]
   with |a|=|b|=1/sqrt2 (independent of the D'HD form), are decomposed by the
   remark's recipe; reconstruction error < 1e-12.  Plus sympy: column
   orthogonality forces u11 = -u10 u01 / u00 (times 1/sqrt2 scaling).
P2 edge-phase amplitude formula: per-history amplitudes from state-vector
   simulation with a random balanced coin field equal 2^{-t/2} sigma(h) prod omega(e)
   (omega from the decomposition) up to one global phase; t=6, 20 fields.
P3 structure, for W5 (t=5), TWOBITS (t=5), EVERY (t=5..8), each:
   (a) classes have size <=2; (b) each merged pair coincides except steps 3,4
   with x_2=0, x_4=0, (a3,a4) in {(+,-),(-,+)}; (c) at each end vertex the
   merged pairs split into twos with a common tail and opposite sigma products,
   so sum of sigma products per end vertex = 0.  Report class counts.
P4 simulation at 30 random balanced coin fields (random D', D phases per (s,x))
   for each run in P3: max |P(x,a) - N(x,a)/2^t| over vertices.  PASS if
   < 1e-12 and the controls (P5, and a broken register) give >= 1e-3
   (separation reported, not a threshold claim).
P5 unbalanced control: W5 run, V=0, Hadamard elsewhere, at tick 2 site 1 a real
   coin with entries cos0.6, sin0.6 in conventions R1=[[c,s],[s,-c]],
   R2=[[c,-s],[s,c]], R3=[[c,s],[-s,c]]; report TV and max-abs of vertex law vs
   binomial vertex law.  Claim reads 0.034.
P6 continuation, exact, V=0: TV(position law, B_t) for W5 and TWOBITS continued
   with no writes: t=6 -> 1/16, 3/32 ; t=7 -> 3/16, 3/16; no register 3/8 (t=6),
   15/32 (t=7).  Also EVERY at t=6,7 -> 0 (its further writes).
P7 cyclic coins, exact: M=1..10, coins 0..M-1 used cyclically, all start right
   (+): position law = B_t for every t<=M+1; at t=M+2, P(t-2) = (t+2)/2^t and
   law != B_t.  Same predicates rerun for variants: coin XHX (sign on ++),
   initial all left, reversed cyclic order, shift-before-coin.  Report which
   variants keep the sentence true.
P8 vertex form of thm:criterion, both directions: 300 random write programs
   (t=5: 200, t=6: 100; b in {1,2,3,4}), each: criterion(vertex) holds iff
   simulation at 8 random V has max vertex deviation < 1e-9; position form
   likewise.  Report number of instances on each side (hypothesis per instance).
P9 prior work: in W5 at random V: vertex law binomial (from P4) but some
   single class violates its own sum rule P(class) = sum |A_h|^2; and the
   decoherence functional Re D(h,h') != 0 for a merged pair at V=0 (so path
   family not consistent).  Expect both true -> "weaker" correct, and the
   sum rule is NOT required within a class.

Run: python3 chal.py result.json   (refuses to overwrite result.json)
"""
import sys, os, json, itertools, math, cmath, random
from fractions import Fraction
import numpy as np

OUT = sys.argv[1]
if os.path.exists(OUT):
    sys.exit("refusing to overwrite " + OUT)
RES = {}
NOTES = os.path.join(os.path.dirname(os.path.abspath(OUT)), "notes.txt")
def note(k, v):
    RES[k] = v
    with open(NOTES, "a") as f:
        f.write(f"{k}: {json.dumps(v, default=str)}\n")

rng = np.random.default_rng(20261205)
prng = random.Random(20261205)
s2 = 1 / math.sqrt(2)
HM = {(+1, +1): 1, (-1, +1): 1, (+1, -1): 1, (-1, -1): -1}   # HM[(a_new, a_old)] * 1/sqrt2

def binom_law(t):
    return {2 * k - t: Fraction(math.comb(t, k), 2 ** t) for k in range(t + 1)}

def tv(P, Q):
    keys = set(P) | set(Q)
    return sum(abs(P.get(k, 0) - Q.get(k, 0)) for k in keys) / 2

# ---------------- runs: write(s, x, a) -> mask (int) applied after tick s
def run_none(s, x, a): return 0
def run_full(t):
    return lambda s, x, a: (1 << (s - 1)) if (1 <= s <= t - 1 and a == -1) else 0
def run_w5(s, x, a):
    if s == 1 and a == -1: return 1
    if s == 2 and a == -1: return 2
    if s == 3 and a == -1 and x != -1: return 4
    return 0
def run_twobits(s, x, a):     # bit0 = u, bit1 = v
    m = 0
    if s == 2:
        if x == 0: m |= 1
        if x == 0 and a == 1: m |= 2
    if s == 3 and a == -1 and x != -1: m |= 2
    return m
def run_every(t):
    def w(s, x, a):
        m = run_twobits(s, x, a)
        if 5 <= s <= t - 1 and a == -1: m |= 1 << (2 + s - 5)
        return m
    return w

# ---------------- state-vector simulation
def simulate(t, write, coin=None, V=None, exact=False, tmax=None):
    """coin(s, x) -> 2x2 matrix M[new][old] indexed 0:+,1:- ; default H M_V.
    write applied after ticks 1..t (W_0 empty) ; ticks beyond t (continuation up to tmax) have no writes."""
    T = t if tmax is None else tmax
    st = {(0, 1, 0): (1 if exact else 1.0 + 0j)}
    for s in range(1, T + 1):
        new = {}
        for (x, a, c), amp in st.items():
            for an in (1, -1):
                if coin is None:
                    f = HM[(an, a)]
                    if not exact:
                        f = f * s2 * (cmath.exp(-1j * V.get(x, 0.0)) if V else 1)
                else:
                    f = coin(s, x)[0 if an == 1 else 1][0 if a == 1 else 1]
                k = (x + an, an, c)
                new[k] = new.get(k, 0) + amp * f
        if s <= t:
            st = {}
            for (x, a, c), amp in new.items():
                k = (x, a, c ^ write(s, x, a))
                st[k] = st.get(k, 0) + amp
        else:
            st = new
    return st, T

def vertex_law(st, T, exact):
    P = {}
    for (x, a, c), amp in st.items():
        p = Fraction(amp * amp, 2 ** T) if exact else abs(amp) ** 2
        P[(x, a)] = P.get((x, a), 0) + p
    return P

def pos_law(Pv):
    P = {}
    for (x, a), p in Pv.items():
        P[x] = P.get(x, 0) + p
    return P

# ---------------- histories
def histories(t):
    for h in itertools.product((1, -1), repeat=t):
        xs = [0]
        for a in h: xs.append(xs[-1] + a)
        yield h, xs

def sigma(h):
    prev = 1; n = 0
    for a in h:
        if prev == -1 and a == -1: n += 1
        prev = a
    return -1 if n % 2 else 1

def tag(h, xs, write, t):
    c = 0
    for s in range(1, t + 1):
        c ^= write(s, xs[s], h[s - 1])
    return c

def visits(xs, t):
    n = {}
    for s in range(t):
        n[xs[s]] = n.get(xs[s], 0) + 1
    return n

def classes(t, write):
    C = {}
    for h, xs in histories(t):
        C.setdefault((xs[t], h[-1], tag(h, xs, write, t)), []).append((h, xs))
    return C

def nvert(t):
    N = {}
    for h, xs in histories(t):
        N[(xs[t], h[-1])] = N.get((xs[t], h[-1]), 0) + 1
    return N

# ================= P0 control
st, T = simulate(3, run_none, exact=True)
Q3 = pos_law(vertex_law(st, T, True))
ok0a = Q3 == {3: Fraction(1, 8), 1: Fraction(5, 8), -1: Fraction(1, 8), -3: Fraction(1, 8)}
st, T = simulate(3, run_full(3), exact=True)
ok0b = pos_law(vertex_law(st, T, True)) == binom_law(3)
note("P0_control", {"noreg_t3": {str(k): str(v) for k, v in sorted(Q3.items())}, "pass": ok0a and ok0b})
if not (ok0a and ok0b):
    json.dump(RES, open(OUT, "w"), indent=1); sys.exit("control failed")

# ================= P1 lemma
def rand_balanced():
    phi, pa, pb = rng.uniform(0, 2 * np.pi, 3)
    a = s2 * np.exp(1j * pa); b = s2 * np.exp(1j * pb)
    return np.exp(1j * phi) * np.array([[a, b], [-np.conj(b), np.conj(a)]])
Hn = np.array([[1, 1], [1, -1]]) * s2
def decompose(U):
    # D' = diag(u00, u10)*sqrt2 ; D = diag(1, u01/u00)
    Dp = np.diag([U[0, 0] / s2, U[1, 0] / s2]); D = np.diag([1, U[0, 1] / U[0, 0]])
    return Dp, D
err = 0; bal = 0
for _ in range(2000):
    U = rand_balanced()
    assert np.allclose(U.conj().T @ U, np.eye(2), atol=1e-13)
    if np.allclose(np.abs(U), s2, atol=1e-13): bal += 1
    Dp, D = decompose(U)
    err = max(err, np.abs(Dp @ Hn @ D - U).max())
import sympy as sp
al, be, ga, de = sp.symbols('alpha beta gamma delta', real=True)
Us = sp.Matrix([[sp.exp(sp.I*al), sp.exp(sp.I*be)], [sp.exp(sp.I*ga), sp.exp(sp.I*de)]])
orth = sp.simplify(sp.conjugate(Us[0,0])*Us[0,1] + sp.conjugate(Us[1,0])*Us[1,1])
sol_ok = sp.simplify(orth.subs(de, ga + be - al + sp.pi)) == 0
note("P1_lemma", {"qualifying_balanced": bal, "of": 2000, "max_recon_err": float(err), "sympy_delta_solution": bool(sol_ok),
                  "pass": bool(err < 1e-12 and bal == 2000 and sol_ok)})

# ================= coin fields
def rand_field(t):
    F = {}
    for s in range(1, t + 1):
        for x in range(-s, s + 1):
            F[(s, x)] = rand_balanced()
    return F

# ================= P2 amplitude formula
def omega_from_field(F, t):
    """omega on directed edge (s-1,y)->(s,y+a): D'_{s,y}(a) * D_{s+1,y+a}(a); D_{1,0}(+) global."""
    dec = {k: decompose(U) for k, U in F.items()}
    def amp(h, xs):
        w = dec[(1, 0)][1][0, 0]
        for s in range(1, t + 1):
            a = h[s - 1]; i = 0 if a == 1 else 1
            w *= dec[(s, xs[s - 1])][0][i, i]
            if s < t: w *= dec[(s + 1, xs[s])][1][i, i]
        return 2 ** (-t / 2) * sigma(h) * w
    return amp
maxe = 0
t = 6
for _ in range(20):
    F = rand_field(t)
    st, T = simulate(t, run_full(t + 1), coin=lambda s, x: F[(s, x)])  # tags all steps a_1..a_{t-1}; end fixes a_t
    amp = omega_from_field(F, t)
    for h, xs in histories(t):
        c = tag(h, xs, run_full(t + 1), t)
        maxe = max(maxe, abs(st[(xs[t], h[-1], c)] - amp(h, xs)))
note("P2_edge_formula", {"t": 6, "fields": 20, "max_abs_err": maxe, "pass": maxe < 1e-12})

# ================= P3 structure
def structure(t, write):
    C = classes(t, write)
    sizes = sorted(len(v) for v in C.values())
    okA = max(sizes) <= 2
    okB = True; pervertex = {}
    pairs = []
    for (x, a, c), L in C.items():
        if len(L) == 2:
            (h, xs), (g, ys) = L
            diff = [s for s in range(t) if h[s] != g[s]]
            if not (diff == [2, 3] and xs[2] == 0 and xs[4] == 0 and ys[2] == 0 and ys[4] == 0
                    and {(h[2], h[3]), (g[2], g[3])} == {(1, -1), (-1, 1)}):
                okB = False
            sp_ = sigma(h) * sigma(g)
            pervertex.setdefault((x, a), []).append((h[4:], h[:2], sp_))
            pairs.append((h, g))
    okC = True
    for v, L in pervertex.items():
        bytail = {}
        for tail, pre, spv in L: bytail.setdefault(tail, []).append(spv)
        for tail, sps in bytail.items():
            if not (len(sps) == 2 and sum(sps) == 0): okC = False
        if sum(spv for _, _, spv in L) != 0: okC = False
    return {"classes": len(C), "histories": 2 ** t, "merged_pairs": len(pairs),
            "vertices_with_pairs": len(pervertex), "a_size<=2": okA, "b_diamond": okB, "c_opposite_pairs": okC}
runs = [("W5", 5, run_w5), ("TWOBITS", 5, run_twobits)] + [(f"EVERY_t{t}", t, run_every(t)) for t in (5, 6, 7, 8)]
for name, t, w in runs:
    r = structure(t, w)
    r["pass"] = r["a_size<=2"] and r["b_diamond"] and r["c_opposite_pairs"] and r["merged_pairs"] > 0
    note(f"P3_structure_{name}", r)
# same partition W5 vs TWOBITS
def partition(t, w):
    return sorted(sorted(h for h, _ in L) for L in classes(t, w).values())
note("P3_same_partition_W5_TWOBITS", partition(5, run_w5) == partition(5, run_twobits))
# bits used
note("P3_bits_EVERY", {t: (max(run_every(t)(s, x, a) for s in range(1, t + 1) for x in range(-t, t + 1) for a in (1, -1))).bit_length() for t in (5, 6, 7, 8)})

# ================= P4 random balanced fields, full simulation
def vdev(t, w, coin=None, V=None):
    st, T = simulate(t, w, coin=coin, V=V)
    Pv = vertex_law(st, T, False); N = nvert(t)
    return max(abs(Pv.get(k, 0) - N.get(k, 0) / 2 ** t) for k in set(Pv) | set(N)), Pv
def broken_every(t):
    # control: drop the tick-3 write (v no longer records a3 for u=0)
    base = run_every(t)
    return lambda s, x, a: (base(s, x, a) & ~2) if s == 3 else base(s, x, a)
for name, t, w in runs + [("BROKEN_t6", 6, broken_every(6))]:
    devs = []
    for _ in range(30):
        F = rand_field(t)
        d, _ = vdev(t, w, coin=lambda s, x: F[(s, x)])
        devs.append(d)
    note(f"P4_random_fields_{name}", {"max_dev": max(devs), "min_dev": min(devs), "fields": 30})
# time-dependent potential (an edge-phase field that is not static)
devs = []
for _ in range(30):
    Vt = {(s, x): rng.uniform(0, 2*np.pi) for s in range(1, 9) for x in range(-8, 9)}
    d, _ = vdev(8, run_every(8), coin=lambda s, x: Hn * np.exp(-1j * Vt[(s, x)]))
    devs.append(d)
note("P4_timedep_potential_EVERY_t8", {"max_dev": max(devs)})

# ================= P5 unbalanced control
c, s_ = math.cos(0.6), math.sin(0.6)
convs = {"R1[[c,s],[s,-c]]": np.array([[c, s_], [s_, -c]]), "R2[[c,-s],[s,c]]": np.array([[c, -s_], [s_, c]]),
         "R3[[c,s],[-s,c]]": np.array([[c, s_], [-s_, c]]), "R4[[s,c],[c,-s]]": np.array([[s_, c], [c, -s_]])}
out = {}
for nm, R in convs.items():
    def coin(si, x, R=R): return R if (si == 2 and x == 1) else Hn
    for runname, w in (("W5", run_w5), ("TWOBITS", run_twobits), ("noreg", run_none)):
        st, T = simulate(5, w, coin=coin)
        Pv = vertex_law(st, T, False); N = nvert(5)
        keys = set(Pv) | set(N)
        out[f"{nm}|{runname}"] = {"TV": round(sum(abs(Pv.get(k, 0) - N.get(k, 0) / 32) for k in keys) / 2, 5),
                                  "maxabs": round(max(abs(Pv.get(k, 0) - N.get(k, 0) / 32) for k in keys), 5)}
note("P5_unbalanced", out)

# ================= P6 continuation (exact)
def cont_tv(w, t, T):
    st, TT = simulate(t, w, exact=True, tmax=T)
    return tv(pos_law(vertex_law(st, TT, True)), binom_law(T))
P6 = {"W5_t6": cont_tv(run_w5, 5, 6), "TWOBITS_t6": cont_tv(run_twobits, 5, 6),
      "W5_t7": cont_tv(run_w5, 5, 7), "TWOBITS_t7": cont_tv(run_twobits, 5, 7),
      "noreg_t6": cont_tv(run_none, 6, 6), "noreg_t7": cont_tv(run_none, 7, 7),
      "EVERY6_at6": cont_tv(run_every(6), 6, 6), "EVERY7_at7": cont_tv(run_every(7), 7, 7),
      "W5_t5": cont_tv(run_w5, 5, 5), "TWOBITS_t5": cont_tv(run_twobits, 5, 5)}
exp6 = {"W5_t6": Fraction(1, 16), "TWOBITS_t6": Fraction(3, 32), "W5_t7": Fraction(3, 16), "TWOBITS_t7": Fraction(3, 16),
        "noreg_t6": Fraction(3, 8), "noreg_t7": Fraction(15, 32), "EVERY6_at6": 0, "EVERY7_at7": 0, "W5_t5": 0, "TWOBITS_t5": 0}
note("P6_continuation", {k: str(v) for k, v in P6.items()})
note("P6_pass", {k: P6[k] == exp6[k] for k in exp6})

# ================= P7 cyclic coins (exact)
def manycoin(M, T, variant):
    init = -1 if variant == "init_left" else 1
    st = {(0, (init,) * M): 1}
    laws = {}
    for s in range(1, T + 1):
        k = (s - 1) % M
        if variant == "reversed_order": k = (-(s - 1)) % M
        new = {}
        for (x, cs), amp in st.items():
            if variant == "shift_first":
                x2 = x + cs[k]
                for cn in (1, -1):
                    f = -1 if (cs[k] == -1 and cn == -1) else 1
                    key = (x2, cs[:k] + (cn,) + cs[k+1:])
                    new[key] = new.get(key, 0) + amp * f
            else:
                for cn in (1, -1):
                    if variant == "XHX": f = -1 if (cs[k] == 1 and cn == 1) else 1
                    else: f = -1 if (cs[k] == -1 and cn == -1) else 1
                    key = (x + cn, cs[:k] + (cn,) + cs[k+1:])
                    new[key] = new.get(key, 0) + amp * f
        st = {k_: v for k_, v in new.items() if v != 0}
        P = {}
        for (x, cs), amp in st.items():
            P[x] = P.get(x, 0) + Fraction(amp * amp, 2 ** s)
        laws[s] = P
    return laws
P7 = {}
for variant in ("G1", "XHX", "init_left", "reversed_order", "shift_first"):
    rows = {}
    for M in range(1, 11):
        L = manycoin(M, M + 2, variant)
        binom_through = all(L[s] == binom_law(s) for s in range(1, M + 2))
        first_diff = next((s for s in range(1, M + 3) if L[s] != binom_law(s)), None)
        t = M + 2
        rows[M] = {"binomial_t<=M+1": binom_through, "first_diff": first_diff,
                   "P(t-2)": str(L[t].get(t - 2, 0)), "(t+2)/2^t": str(Fraction(t + 2, 2 ** t)),
                   "P(-(t-2))": str(L[t].get(-(t - 2), 0)),
                   "formula_ok": L[t].get(t - 2, 0) == Fraction(t + 2, 2 ** t)}
    P7[variant] = rows
note("P7_cyclic", P7)

# ================= P8 vertex criterion, both directions
def criterion(t, w, vertex=True):
    C = classes(t, w)
    sums = {}
    for (x, a, c), L in C.items():
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                (h, xs), (g, ys) = L[i], L[j]
                nh, ng = visits(xs, t), visits(ys, t)
                d = tuple(sorted((y, nh.get(y, 0) - ng.get(y, 0)) for y in set(nh) | set(ng) if nh.get(y, 0) != ng.get(y, 0)))
                dm = tuple((y, -v) for y, v in d)
                key = min(d, dm)
                k2 = ((x, a) if vertex else x, key)
                sums[k2] = sums.get(k2, 0) + sigma(h) * sigma(g)
    return all(v == 0 for v in sums.values())
def rand_program(t, b, density):
    tab = {}
    for s in range(1, t):
        for x in range(-s, s + 1):
            for a in (1, -1):
                tab[(s, x, a)] = prng.randrange(1, 2 ** b) if prng.random() < density else 0
    return lambda s, x, a: tab.get((s, x, a), 0)
stats = {"vertex": {"crit_T_sim_T": 0, "crit_T_sim_F": 0, "crit_F_sim_T": 0, "crit_F_sim_F": 0},
         "position": {"crit_T_sim_T": 0, "crit_T_sim_F": 0, "crit_F_sim_T": 0, "crit_F_sim_F": 0}}
minfail = {"vertex": 9, "position": 9}; maxpass = {"vertex": 0, "position": 0}
progs = [(5, run_w5), (5, run_twobits), (6, run_every(6)), (5, run_full(5)), (6, run_none)]
for i in range(300):
    t = 5 if i < 200 else 6
    progs.append((t, rand_program(t, prng.choice([1, 2, 3, 4]), prng.choice([0.05, 0.15, 0.4, 0.8]))))
for t, w in progs:
    cv, cp = criterion(t, w, True), criterion(t, w, False)
    dv = dp = 0
    for _ in range(8):
        V = {y: rng.uniform(0, 2 * np.pi) for y in range(-t, t + 1)}
        st, T = simulate(t, w, V=V)
        Pv = vertex_law(st, T, False); N = nvert(t)
        dv = max(dv, max(abs(Pv.get(k, 0) - N.get(k, 0) / 2 ** t) for k in N))
        Pp = pos_law(Pv); B = binom_law(t)
        dp = max(dp, max(abs(Pp.get(k, 0) - float(B[k])) for k in B))
    for form, cr, d in (("vertex", cv, dv), ("position", cp, dp)):
        sim = d < 1e-9
        stats[form][f"crit_{'T' if cr else 'F'}_sim_{'T' if sim else 'F'}"] += 1
        if sim: maxpass[form] = max(maxpass[form], d)
        else: minfail[form] = min(minfail[form], d)
note("P8_criterion", {"stats": stats, "max_dev_passing": maxpass, "min_dev_failing": minfail, "instances": len(progs)})

# ================= P9 prior work: per-class sum rule and consistency in W5
t = 5; C = classes(t, run_w5)
V = {y: rng.uniform(0, 2 * np.pi) for y in range(-t, t + 1)}
def A(h, xs, V):
    return 2 ** (-t / 2) * sigma(h) * np.prod([cmath.exp(-1j * V.get(xs[s], 0)) for s in range(t)])
viol = []
for key, L in C.items():
    if len(L) == 2:
        amps = [A(h, xs, V) for h, xs in L]
        viol.append(abs(abs(sum(amps)) ** 2 - sum(abs(a) ** 2 for a in amps)))
V0 = {}
reD = [ (A(L[0][0], L[0][1], V0) * np.conj(A(L[1][0], L[1][1], V0))).real for L in C.values() if len(L) == 2]
note("P9_prior_work", {"per_class_sumrule_violation_randomV": viol, "ReD_merged_pairs_V0": reD})

json.dump(RES, open(OUT, "w"), indent=1, default=str)
print(json.dumps(RES, indent=1, default=str))
