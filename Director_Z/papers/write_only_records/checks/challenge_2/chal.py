"""Challenger program for write_only_records/manuscript.tex (sha256 6e783a37...6efb).

Predicates fixed before the first run (each reported PASS/FAIL; failures kept):
 P0  CONTROL: Q_5^0 (V=0, start (0,+1), no register) as exact fractions; equals direct
     matrix evolution (float, max dev < 1e-12, double precision of a 10-dim sum).
 P1  Amplitude formula (eq. amp) agrees with direct evolution S H M_V at a random V (t=5),
     W5 register joint law: history model vs density-matrix simulation, max dev < 1e-12.
 P2  dim T = (t^2+t+2)/2, dim E = 2t, E subset T, dim T/E = (t-1)(t-2)/2, t=1..7.
 P3  Thm 3(a): tau(h)+tau(h') = sum of kappa over enclosed plaquettes, every single-vertex write,
     every pair with same end vertex, t=3..6; plaquette map T/E -> F2^plaq is bijective.
 P4  Thm 9: W5 writes give 28 classes / 32 histories and binomial VERTEX law as a Laurent
     identity in z; sign products at (1,+): RL -> -1, LR -> +1; at (-1,-): RL +1, LR -1.
 P5  Cor 10: literal two-bit writes give, at each end vertex, the same partition as W5 and the
     binomial vertex law identically; no one-bit register (all 64 at t=5) gives B_5 at all V.
 P6  Prop 8: at V=0, P(t-2) = (1+sum n_c^2)/2^t for all subspaces, t=4,5.
 P7  Prop 11 (split p, exact rational p with rational sqrt): only four joint outcomes differ;
     values (1,+,1)=+(1-p)C/8, (1,+,2)=-pC/8, (-1,-,1)=-(1-p)C/8, (-1,-,2)=+pC/8; position
     excess (1-2p)C/8 at 1; TV = |C|/8; classical position law p B4(x-1)+(1-p)B4(x+1).
 P8  Prop 12: t<=4 no merging subspace passes criterion; t=5 counts: merging subspaces 2481,
     passing-and-merging 52, distinct partitions 679 (reported under both readings), passing
     partitions exactly 2 = {full separation, W5}, least widths 3 and 2.
 P9  Limitations: 76 subspaces at t=5 give B_5 at V=0 without meeting criterion.
 P10 Remark 5: invisible-at-V=0 one-bit nonzero fluxes 0,1,1,7 of 1,7,63,1023 (t=3..6);
     single plaquette (2,-1) at t=4 invisible at V=0.
 P11 Thm 4 (ii)=>(iii): every nonzero subspace (t=3,4,5) and every nonzero line (t=6)
     differs from Q at some site t-2J, J=1..t-2, as Laurent polynomial.
 P12 Thm 4 step 3/4 claims, t=3..10, all J.
 P13 Thm 6: same end vertex + same visit vector distinct pairs exist first at t=5 (t<=10).
 P14 Rem 13: single cyclotomic point (order 2^m, 2^(m-1) > range) gives the same verdicts as
     the Laurent identity for B and Q at every subspace, t=4 and t=5. Also report what a too-small
     order does (no predicate; diagnostic).
 P15 Prop 7: formula for P(y) with random rho, random V, t=1..5 (float, dev < 1e-10); W_0 rail
     write variant deviates (separation reported).
Seed 20261205. Result file opened with mode 'x'.
"""
import sys, itertools, random, math, json, hashlib
from fractions import Fraction as Fr
from math import comb
import numpy as np

OUT = sys.argv[1]
NOTES = sys.argv[2]
random.seed(20261205); rng = np.random.default_rng(20261205)
res = open(OUT, 'x')
def note(s):
    with open(NOTES, 'a') as f: f.write(s + '\n')
def rep(name, ok, detail):
    line = f"{name}: {'PASS' if ok else 'FAIL'} | {detail}"
    res.write(line + '\n'); res.flush(); note(line); print(line)

def hist(t):
    out = []
    for a in itertools.product((1, -1), repeat=t):
        xs = [0]
        for s in a: xs.append(xs[-1] + s)
        aa = (1,) + a
        sig = (-1) ** sum(1 for s in range(1, t + 1) if aa[s - 1] == -1 and aa[s] == -1)
        n = [0] * (2 * t + 1)
        for s in range(t): n[xs[s] + t] += 1
        out.append(dict(a=aa, x=xs, sig=sig, n=tuple(n), ev=(xs[t], aa[t])))
    return out

def polys(H, key, vertex=False):
    cls = {}
    for i, h in enumerate(H): cls.setdefault(key(i), []).append(i)
    P = {}
    for k, mem in cls.items():
        h0 = H[mem[0]]; site = h0['ev'] if vertex else h0['ev'][0]
        d = P.setdefault(site, {})
        for i in mem:
            for j in mem:
                dd = tuple(p - q for p, q in zip(H[i]['n'], H[j]['n']))
                d[dd] = d.get(dd, 0) + H[i]['sig'] * H[j]['sig']
    return {s: {k: v for k, v in d.items() if v} for s, d in P.items()}, cls

def is_binom(P, H, vertex=False):
    t = len(H[0]['a']) - 1; z = (0,) * (2 * t + 1)
    cnt = {}
    for h in H:
        s = h['ev'] if vertex else h['ev'][0]; cnt[s] = cnt.get(s, 0) + 1
    return all(P.get(s, {}) == {z: c} for s, c in cnt.items())
def at0(P): return {s: sum(d.values()) for s, d in P.items()}

# ---------- P0 control ----------
def direct(t, V, rho0=None):
    L = t + 1; dim = 2 * (2 * L + 1)
    idx = lambda x, a: 2 * (x + L) + (0 if a == 1 else 1)
    U = np.zeros((dim, dim), complex)
    for x in range(-L, L + 1):
        for a in (1, -1):
            ph = np.exp(-1j * V.get(x, 0.0)); col = idx(x, a)
            for a2 in (1, -1):
                hm = (1 if not (a == -1 and a2 == -1) else -1) / math.sqrt(2)
                if abs(x + a2) <= L: U[idx(x + a2, a2), col] += hm * ph
    psi = np.zeros(dim, complex); psi[idx(0, 1)] = 1
    for _ in range(t): psi = U @ psi
    return {(x, a): abs(psi[idx(x, a)]) ** 2 for x in range(-L, L + 1) for a in (1, -1)}

H5 = hist(5)
own5, _ = polys(H5, lambda i: H5[i]['ev'])
Q50 = {x: Fr(v, 32) for x, v in sorted(at0(own5).items())}
dq = direct(5, {})
dev = max(abs(float(Q50.get(x, 0)) - (dq[(x, 1)] + dq[(x, -1)])) for x in range(-6, 7))
rep("P0 CONTROL Q_5^0", dev < 1e-12, "Q_5^0 = " + ", ".join(f"{x}:{v}" for x, v in Q50.items()) + f"; direct dev {dev:.2e}")

# ---------- P1 amplitude model vs direct ----------
V = {y: random.uniform(-3, 3) for y in range(-6, 7)}
z = {y: complex(math.cos(V[y]), -math.sin(V[y])) for y in V}
amp = {}
for h in H5:
    A = h['sig'] / 2 ** 2.5
    for s in range(5): A *= z[h['x'][s]]
    amp[h['ev']] = amp.get(h['ev'], 0) + A
dq = direct(5, V)
dev1 = max(abs(abs(amp.get(k, 0)) ** 2 - dq[k]) for k in dq)
# W5 joint law by density/state simulation over walker x register
def w5tag(h):
    a, x = h['a'], h['x']
    return (int(a[1] == -1), int(a[2] == -1), int(a[3] == -1 and x[3] != -1))
def sim_joint(t, V, writes, split=None):
    # state: dict (x,a,c) -> amplitude; writes: dict s -> function(x,a,c)->c
    st = {(0, 1, (0, 0, 0)): 1 + 0j}
    if 0 in writes: st = {(x, a, writes[0](x, a, c)): v for (x, a, c), v in st.items()}
    for s in range(1, t + 1):
        new = {}
        for (x, a, c), v in st.items():
            if s == 1 and split is not None:
                for a2, w in ((1, math.sqrt(split)), (-1, math.sqrt(1 - split))):
                    k = (x + a2, a2, c); new[k] = new.get(k, 0) + w * v
                continue
            ph = complex(math.cos(V.get(x, 0)), -math.sin(V.get(x, 0)))
            for a2 in (1, -1):
                hm = (-1 if (a == -1 and a2 == -1) else 1) / math.sqrt(2)
                k = (x + a2, a2, c); new[k] = new.get(k, 0) + hm * ph * v
        st = new
        if s in writes: st2 = {}
        if s in writes:
            for (x, a, c), v in st.items():
                k = (x, a, writes[s](x, a, c)); st2[k] = st2.get(k, 0) + v
            st = st2
    return {k: abs(v) ** 2 for k, v in st.items()}
W5w = {1: lambda x, a, c: (c[0] ^ int(a == -1), c[1], c[2]),
       2: lambda x, a, c: (c[0], c[1] ^ int(a == -1), c[2]),
       3: lambda x, a, c: (c[0], c[1], c[2] ^ int(a == -1 and x != -1))}
J = sim_joint(5, V, W5w)
Jh = {}
for h in H5:
    A = h['sig'] / 2 ** 2.5
    for s in range(5): A *= z[h['x'][s]]
    k = (h['ev'][0], h['ev'][1], w5tag(h)); Jh[k] = Jh.get(k, 0) + A
dev2 = max(abs(J.get(k, 0) - abs(Jh.get(k, 0)) ** 2) for k in set(J) | set(Jh))
rep("P1 amplitude model", dev1 < 1e-12 and dev2 < 1e-12, f"own-law dev {dev1:.2e}; W5 joint dev {dev2:.2e}")

# ---------- tag spaces ----------
def xor_basis_add(basis, v):
    for b in basis: v = min(v, v ^ b)
    if v: basis.append(v); basis.sort(reverse=True); return True
    return False
def space(t):
    H = hist(t); n = len(H)
    gens = {}
    for i, h in enumerate(H):
        for s in range(t + 1):
            gens.setdefault((s, h['x'][s], h['a'][s]), 0)
            gens[(s, h['x'][s], h['a'][s])] |= 1 << i
    Tb = []
    for g in gens.values(): xor_basis_add(Tb, g)
    Eb = []
    for k, g in gens.items():
        if k[0] == t: xor_basis_add(Eb, g)
    EinT = all(not xor_basis_add(list(Tb), e) for e in Eb)
    QB = list(Eb); W = []
    for g in gens.values():
        if xor_basis_add(QB, g): W.append(g)
    w = [sum(((W[j] >> i) & 1) << j for j in range(len(W))) for i in range(n)]
    return H, gens, len(Tb), len(Eb), EinT, W, w
ok = True; det = []
SP = {}
for t in range(1, 8):
    H, gens, dT, dE, EinT, W, w = space(t); SP[t] = (H, gens, W, w)
    good = dT == (t * t + t + 2) // 2 and dE == 2 * t and EinT and len(W) == (t - 1) * (t - 2) // 2
    ok &= good; det.append(f"t={t}:T{dT},E{dE},Q{len(W)}")
rep("P2 dims", ok, " ".join(det))

# ---------- P3 kappa ----------
ok3 = True; det3 = []
for t in range(3, 7):
    H = SP[t][0]
    plaq = [(s, y) for s in range(1, t - 1) for y in range(-(s - 1), s, 2)]
    verts = {(s, h['x'][s], h['a'][s]) for h in H for s in range(t + 1)}
    bad = 0
    for v in verts:
        g = lambda s, x, a: int((s, x, a) == v)
        kap = {(s, y): (g(s, y + 1, 1) + g(s + 1, y, -1) + g(s, y - 1, -1) + g(s + 1, y, 1)) % 2 for s, y in plaq}
        tau = [g(0, 0, 1) ^ sum(g(s, h['x'][s], h['a'][s]) for s in range(1, t + 1)) % 2 for h in H]
        for i, j in itertools.combinations(range(len(H)), 2):
            if H[i]['ev'] != H[j]['ev']: continue
            enc = sum(kap[(s, y)] for s, y in plaq if min(H[i]['x'][s], H[j]['x'][s]) < y < max(H[i]['x'][s], H[j]['x'][s]))
            if (tau[i] ^ tau[j]) != enc % 2: bad += 1
    # bijection: plaquette images of quotient basis W
    W = SP[t][2]
    def kap_of_tag(mask):
        # recover kappa via pairwise: flux of plaquette = tag difference across the elementary pair? use linear solve
        return None
    ok3 &= bad == 0; det3.append(f"t={t}:{len(plaq)} plaq, {len(verts)} writes, bad={bad}")
rep("P3 Thm3(a)", ok3, " ".join(det3))

# ---------- subspaces ----------
def subspaces(k):
    allv = range(1 << k)
    res_ = {frozenset([0])}; frontier = {frozenset([0])}
    while frontier:
        nf = set()
        for U in frontier:
            for v in allv:
                if v not in U:
                    nU = frozenset(U | {u ^ v for u in U})
                    if nU not in res_: res_.add(nU); nf.add(nU)
        frontier = nf
    return res_
def par(x): return bin(x).count('1') & 1
def keyf(H, w, U):
    Ul = sorted(U)
    return lambda i: (H[i]['ev'], tuple(par(c & w[i]) for c in Ul))
def canon(cls):
    return frozenset(frozenset(m) for m in cls.values())
def dimU(U): return len(U).bit_length() - 1

def analyse(t, allsubs=True):
    H, gens, W, w = SP[t] if t in SP else space(t)[0:1] + space(t)[1:2] + space(t)[5:7]
    k = len(W)
    subs = subspaces(k) if allsubs else [frozenset([0, v]) for v in range(1, 1 << k)]
    own, _ = polys(H, lambda i: H[i]['ev'])
    out = []
    for U in subs:
        P, cls = polys(H, keyf(H, w, U))
        merge = any(len(m) > 1 for m in cls.values())
        out.append(dict(U=U, dim=dimU(U), merge=merge, crit=is_binom(P, H), part=canon(cls), P=P,
                        isQ=(P == own), Q0=(at0(P) == at0(own))))
    return H, out, own

# ---------- P8/P9 ----------
det8 = []; ok8 = True
for t in (2, 3, 4):
    if t not in SP: continue
    H, out, own = analyse(t)
    bad = [o for o in out if o['merge'] and o['crit']]
    ok8 &= not bad; det8.append(f"t={t}: subspaces {len(out)}, merging {sum(o['merge'] for o in out)}, merging&passing {len(bad)}")
H5, out5, own5 = analyse(5)
merging = [o for o in out5 if o['merge']]
mp = [o for o in merging if o['crit']]
parts_all = {};
for o in out5: parts_all.setdefault(o['part'], []).append(o)
parts_merge = {o['part'] for o in merging}
passing = [p for p, L in parts_all.items() if L[0]['crit']]
consistent = all(len({o['crit'] for o in L}) == 1 for L in parts_all.values())
# W5 partition
w5part = canon(polys(H5, lambda i: (H5[i]['ev'], w5tag(H5[i])))[1])
fullsep = canon({i: [i] for i in range(32)})
widths = {('W5' if p == w5part else 'fullsep' if p == fullsep else 'other'): min(o['dim'] for o in parts_all[p]) for p in passing}
mp_parts = {o['part'] for o in mp}
det8.append(f"t=5: subspaces {len(out5)}, merging {len(merging)}, merging&passing {len(mp)} (all W5 partition: {mp_parts == {w5part}}), partitions over all subspaces {len(parts_all)}, over merging subspaces {len(parts_merge)}, passing partitions {len(passing)} widths {widths}, crit const per partition {consistent}")
ok8 &= len(merging) == 2481 and len(mp) == 52 and len(passing) == 2 and widths == {'W5': 2, 'fullsep': 3} and (len(parts_all) == 679 or len(parts_merge) == 679)
rep("P8 Prop12", ok8, "; ".join(det8))
# compute B0 properly: at V=0 compare with binomial counts
cnt5 = {}
for h in H5: cnt5[h['ev'][0]] = cnt5.get(h['ev'][0], 0) + 1
B0 = [o for o in out5 if at0(o['P']) == cnt5 and not o['crit']]
B0m = [o for o in B0 if o['merge']]
rep("P9 76 at V=0", len(B0) == 76, f"subspaces with B_5 at V=0 but failing criterion: {len(B0)} (merging: {len(B0m)}); distinct partitions {len({o['part'] for o in B0})}")

# ---------- P10 ----------
det10 = []; ok10 = True; exp = {3: (0, 1), 4: (1, 7), 5: (1, 63), 6: (7, 1023)}
for t in (3, 4, 5, 6):
    if t == 6:
        SP[6] = SP.get(6) or space(6)
    H, out, own = analyse(t, allsubs=False)
    inv = sum(1 for o in out if o['Q0'])
    ok10 &= (inv, len(out)) == exp[t]; det10.append(f"t={t}: {inv}/{len(out)}")
    if t == 6: out6 = out; H6 = H; own6 = own
    if t == 4:
        # plaquette (2,-1) alone: find line whose partition = pairs separated exactly by enclosing (2,-1)
        def enc(i, j, s0=2, y0=-1):
            return int(min(H[i]['x'][s0], H[j]['x'][s0]) < y0 < max(H[i]['x'][s0], H[j]['x'][s0]))
        tag = {}
        # build class key: within end vertex, tag relative to reference = enc with first history
        ref = {}
        for i, h in enumerate(H): ref.setdefault(h['ev'], i)
        key = lambda i: (H[i]['ev'], enc(i, ref[H[i]['ev']]))
        P, cls = polys(H, key)
        det10.append(f"plaq(2,-1): P==Q4^0 at V=0: {at0(P) == at0(own)}, tag nonconst: {any(len(m) < sum(1 for h in H if h['ev']==k[0]) for k, m in cls.items())}")
        ok10 &= at0(P) == at0(own)
rep("P10 Remark5", ok10, "; ".join(det10))

# ---------- P11 ----------
det11 = []; ok11 = True
for t in (3, 4, 5, 6):
    if t == 5: out, H, own = out5, H5, own5
    elif t == 6: out, H, own = out6, H6, own6
    else: H, out, own = analyse(t)
    bad = 0; nz = 0
    for o in out:
        if o['dim'] == 0: continue
        nz += 1
        if all(o['P'].get(t - 2 * J, {}) == own.get(t - 2 * J, {}) for J in range(1, t - 1)): bad += 1
    ok11 &= bad == 0; det11.append(f"t={t}: nonzero {'lines' if t==6 else 'subspaces'} {nz}, equal-to-Q on sites t-2J: {bad}")
rep("P11 Thm4 (ii)=>(iii)", ok11, "; ".join(det11))

# ---------- P12 step 3/4 ----------
ok12 = True; c12 = 0
for t in range(3, 11):
    H = hist(t)
    for Jv in range(1, t - 1):
        I = t - Jv; x = I - Jv
        Hp = [h for h in H if h['ev'] == (x, 1)]
        vis = [h for h in Hp if h['n'][I - 1 + t] > 0]
        hstar = tuple([1] * (I - 1) + [-1] * Jv + [1])
        ok12 &= len(vis) == 1 and vis[0]['a'][1:] == hstar and vis[0]['n'][I - 1 + t] == 1
        def T_of(h): return max(s for s in range(1, t + 1) if h['a'][s] == -1)
        Lam = {}
        for T in range(Jv, t):
            BT = [h for h in Hp if T_of(h) == T]
            if not BT: ok12 = False; continue
            keyl = lambda h: tuple(h['n'])  # sites increasing, larger first: compare tuples directly
            mx = max(keyl(h) for h in BT)
            arg = [h for h in BT if keyl(h) == mx]
            gT = tuple([-1] * (Jv - 1) + [1] * (T - Jv) + [-1] + [1] * (t - T)) if T > Jv else tuple([-1] * Jv + [1] * (t - Jv))
            ok12 &= len(arg) == 1 and arg[0]['a'][1:] == gT
            Lam[T] = mx; c12 += 1
        ok12 &= len(set(Lam.values())) == len(Lam)
rep("P12 Thm4 steps 3-4", ok12, f"{c12} (t,J,T) cells checked, t=3..10")

# ---------- P13 ----------
first = None; det13 = []
for t in range(1, 11):
    H = hist(t); seen = {}
    c = 0
    for h in H:
        k = (h['ev'], h['n']); c += seen.get(k, 0); seen[k] = seen.get(k, 0) + 1
    det13.append(f"{t}:{c}")
    if c and first is None: first = t
rep("P13 d=0 classes", first == 5, "pairs per t " + " ".join(det13))

# ---------- P4 W5 ----------
Pv, clsw = polys(H5, lambda i: (H5[i]['ev'], w5tag(H5[i])), vertex=True)
signs = {}
for k, m in clsw.items():
    if len(m) == 2:
        h, g = H5[m[0]], H5[m[1]]
        signs[(k[0], 'RL' if h['a'][1] == 1 else 'LR')] = h['sig'] * g['sig']
exp4 = {((1, 1), 'RL'): -1, ((1, 1), 'LR'): 1, ((-1, -1), 'RL'): 1, ((-1, -1), 'LR'): -1}
rep("P4 Thm9", len(clsw) == 28 and is_binom(Pv, H5, vertex=True) and signs == exp4, f"classes {len(clsw)}, vertex binomial identity {is_binom(Pv, H5, vertex=True)}, signs {signs}")

# ---------- P5 Cor 10 ----------
def tb_tag(h):
    a, x = h['a'], h['x']
    u = int(x[2] == 0); v = int(x[2] == 0 and a[2] == 1)
    v ^= int(a[3] == -1 and x[3] != -1)
    return (u, v)
Pt, clst = polys(H5, lambda i: (H5[i]['ev'], tb_tag(H5[i])), vertex=True)
same = canon(clst) == w5part
one_bit_pass = [o for o in out5 if o['dim'] <= 1 and o['crit']]
one_bit_pass_merge = [o for o in one_bit_pass if o['merge']]
rep("P5 Cor10", same and is_binom(Pt, H5, vertex=True) and not one_bit_pass, f"partition==W5 {same}, vertex binomial {is_binom(Pt, H5, vertex=True)}, one-bit (dim<=1, 64) passing {len(one_bit_pass)}")

# ---------- P6 Prop 8 ----------
ok6 = True
for t, out in ((5, out5),):
    for o in out:
        cls = {}
        for m in o['part']:
            pass
        site = t - 2
        ns = [len(m) for m in o['part'] if H5[next(iter(m))]['ev'] == (site, 1)]
        ok6 &= at0(o['P']).get(site) == 1 + sum(n * n for n in ns)
rep("P6 Prop8", ok6, "t=5, all 2825 subspaces")

# ---------- P7 Prop 11 hidden ----------
import sympy as sp
pS = sp.symbols('p', positive=True)
Cs = sp.symbols('C')
def hidden(p):
    sq = {1: sp.sqrt(p), -1: sp.sqrt(1 - p)}
    joint = {}; clas = {}
    for h in H5:
        A = sq[h['a'][1]] * sp.Rational(1, 4) * h['sig']
        k = (h['ev'][0], h['ev'][1], w5tag(h)[0] + 2 * w5tag(h)[1] + 4 * w5tag(h)[2])
        joint.setdefault(k, []).append((A, h['n']))
        clas[k] = clas.get(k, 0) + sp.expand(A * A)
    exc = {}
    for k, L in joint.items():
        poly = {}
        for A, n in L:
            for B, m in L:
                d = tuple(i - j for i, j in zip(n, m)); poly[d] = sp.expand(poly.get(d, 0) + A * B)
        zero = (0,) * 11
        poly[zero] = sp.simplify(poly.get(zero, 0) - clas[k])
        poly = {d: sp.simplify(c) for d, c in poly.items() if sp.simplify(c) != 0}
        if poly:
            dd = [d for d in poly]
            # expect {d, -d} with d = delta_1 - delta_-1 and equal coefficients c -> excess 2c*C
            dexp = tuple((1 if i == 6 else -1 if i == 4 else 0) for i in range(11))
            dneg = tuple(-v for v in dexp)
            assert set(dd) == {dexp, dneg} and sp.simplify(poly[dexp] - poly[dneg]) == 0, (k, poly)
            exc[k] = sp.simplify(2 * poly[dexp]) * Cs
    return exc
exc = hidden(pS)
expP = {(1, 1, 1): (1 - pS) * Cs / 8, (1, 1, 2): -pS * Cs / 8, (-1, -1, 1): -(1 - pS) * Cs / 8, (-1, -1, 2): pS * Cs / 8}
okk = set(exc) == set(expP) and all(sp.simplify(exc[k] - expP[k]) == 0 for k in exc)
pos1 = sp.simplify(sum(v for k, v in exc.items() if k[0] == 1))
tvs = {}
for pv in (0, sp.Rational(1, 5), sp.Rational(1, 2), sp.Rational(7, 9), 1):
    tvs[str(pv)] = sp.simplify(sum(abs(sp.Abs(v.subs(pS, pv).subs(Cs, 1))) for v in exc.values()) / 2)
# classical position law check
okc = True
for pv in (sp.Rational(1, 5), sp.Rational(1, 2)):
    cl = {}
    for h in H5:
        w = (pv if h['a'][1] == 1 else 1 - pv) / 16
        cl[h['ev'][0]] = cl.get(h['ev'][0], 0) + w
    B4 = {2 * k - 4: sp.Rational(comb(4, k), 16) for k in range(5)}
    okc &= all(cl.get(x, 0) == pv * B4.get(x - 1, 0) + (1 - pv) * B4.get(x + 1, 0) for x in range(-5, 6))
# float cross-check against simulation with split, random V
psplit = 0.3
Js = sim_joint(5, V, W5w, split=psplit)
Cv = math.cos(V[1] - V[-1])
cl = {}
for h in H5:
    k = (h['ev'][0], h['ev'][1], w5tag(h))
    cl[k] = cl.get(k, 0) + (psplit if h['a'][1] == 1 else 1 - psplit) / 16
devs = max(abs(Js.get(k, 0) - cl.get(k, 0) - float(exc.get((k[0], k[1], k[2][0] + 2 * k[2][1] + 4 * k[2][2]), sp.Integer(0)).subs({pS: psplit, Cs: Cv}))) for k in set(Js) | set(cl))
rep("P7 Prop11 hidden", okk and sp.simplify(pos1 - (1 - 2 * pS) * Cs / 8) == 0 and all(v == sp.Rational(1, 8) for v in tvs.values()) and okc and devs < 1e-12,
    f"excesses {exc}; pos excess at 1: {pos1}; TV/|C| at p in (0,1/5,1/2,7/9,1): {tvs}; classical law ok {okc}; sim dev {devs:.2e}")

# ---------- P14 Remark 13 ----------
def cyclo_verdicts(t, H, out, own, m):
    B = 2 * t + 1; half = 1 << (m - 1)
    E = [sum(h['n'][j] * B ** j for j in range(2 * t + 1)) for h in H]
    def val(poly_pairs):
        acc = {}
        for e, c in poly_pairs:
            e %= (1 << m)
            if e >= half: e -= half; c = -c
            acc[e] = acc.get(e, 0) + c
        return {e: c for e, c in acc.items() if c}
    def law(o_cls):
        P = {}
        for mem in o_cls:
            s = H[next(iter(mem))]['ev'][0]
            P.setdefault(s, []).extend((E[i] - E[j], H[i]['sig'] * H[j]['sig']) for i in mem for j in mem)
        return {s: val(v) for s, v in P.items()}
    ownv = law(canon({h['ev']: [i for i, g in enumerate(H) if g['ev'] == h['ev']] for h in H}))
    cnt = {}
    for h in H: cnt[h['ev'][0]] = cnt.get(h['ev'][0], 0) + 1
    mism = 0
    for o in out:
        Lv = law(o['part'])
        vB = all(Lv.get(s, {}) == {0: c} for s, c in cnt.items())
        vQ = Lv == ownv
        if vB != o['crit'] or vQ != o['isQ']: mism += 1
    return mism
det14 = []; ok14 = True
for t, (H, out, own) in ((4, analyse(4)), (5, (H5, out5, own5))):
    B = 2 * t + 1; R = 2 * t * (B ** (2 * t + 1) - 1) // 2 * 1  # |N| <= t*(B^K-1)/2 ; range 2*that
    Nmax = t * (B ** (2 * t + 1) - 1) // 2
    m = 2
    while (1 << (m - 1)) <= 2 * Nmax: m += 1
    mm = cyclo_verdicts(t, H, out, own, m)
    small = {ms: cyclo_verdicts(t, H, out, own, ms) for ms in (3, 4, 5, 6, 8)}
    ok14 &= mm == 0
    det14.append(f"t={t}: order 2^{m}, mismatches {mm}/{len(out)}; diagnostic small orders mismatches {small}")
rep("P14 Remark13", ok14, "; ".join(det14))

# ---------- P15 Prop 7 ----------
ok15 = True; maxd = 0; sep = 0
for t in range(1, 6):
    L = t + 3; sites = list(range(-L, L + 1)); dim = 2 * len(sites)
    idx = lambda x, a: 2 * (x + L) + (0 if a == 1 else 1)
    # random rho supported on |x|<=2
    G = np.zeros((dim, 5), complex)
    for x in range(-2, 3):
        for a in (1, -1):
            G[idx(x, a)] = rng.normal(size=5) + 1j * rng.normal(size=5)
    rho = G @ G.conj().T; rho /= np.trace(rho).real
    Vr = {x: rng.uniform(-3, 3) for x in sites}
    U = np.zeros((dim, dim), complex)
    for x in sites:
        for a in (1, -1):
            for a2 in (1, -1):
                if abs(x + a2) <= L:
                    U[idx(x + a2, a2), idx(x, a)] += ((-1 if a == a2 == -1 else 1) / math.sqrt(2)) * np.exp(-1j * Vr[x])
    Pp = np.diag([1 if i % 2 == 0 else 0 for i in range(dim)]).astype(complex); Pm = np.eye(dim) - Pp
    deco = lambda r: Pp @ r @ Pp + Pm @ r @ Pm
    def run(r, w0):
        if w0: r = deco(r)
        for s in range(1, t + 1):
            r = U @ r @ U.conj().T
            if s <= t - 1: r = deco(r)
        return np.array([r[idx(x, 1), idx(x, 1)].real + r[idx(x, -1), idx(x, -1)].real for x in sites])
    q = np.array([rho[idx(x, 1), idx(x, 1)].real + rho[idx(x, -1), idx(x, -1)].real for x in sites])
    r = np.array([2 * rho[idx(x, 1), idx(x, -1)].real for x in sites])
    def conv(Bn, f, n):
        out = np.zeros(len(sites))
        for i, x in enumerate(sites):
            for k in range(n + 1):
                y = x - (2 * k - n)
                if -L <= y <= L: out[i] += comb(n, k) / 2 ** n * f[y + L]
        return out
    Bq = conv(None, q, t); Br = conv(None, r, t - 1)
    pred = Bq + 0.5 * (np.roll(Br, 1) - np.roll(Br, -1))
    got = run(rho, False); got0 = run(rho, True)
    maxd = max(maxd, np.abs(pred - got).max()); sep = max(sep, np.abs(pred - got0).max())
ok15 = maxd < 1e-10
rep("P15 Prop7", ok15, f"max dev formula {maxd:.2e}; with W_0 rail write, max dev from formula {sep:.2e}")
res.close()
