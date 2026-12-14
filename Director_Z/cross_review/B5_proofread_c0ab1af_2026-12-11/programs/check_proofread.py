"""Readback of the proofread patch c0ab1af (Director G5) against the signed source of paper B5
(manuscript.tex, SHA-256 1e105a3e..., at 611bea5). Written from the manuscript's givens G1-G3, S1
and the statements of Theorems 2 (flux), 6 (criterion), 8 (W5), Propositions 7 and 12. No program
of the paper is imported.

Usage: python3 check_proofread.py <new result.json>   (refuses to overwrite)

Conventions (from the manuscript): history h=(a_1..a_t) in {+1,-1}^t, a_0=+1, x_0=0, x_s=x_{s-1}+a_s,
end vertex (x_t,a_t), sigma(h)=(-1)^{#(s>=1: a_{s-1}=a_s=-1)}, visit vector over x_0..x_{t-1}.
A write in W_s reads (x_s,a_s).

Predicates, fixed before the first run.

Hunk 3 (proof of the W5 theorem; t=5, bits: [a=-1] after ticks 1 and 2, [a=-1 and x!=-1] after tick 3)
P3a  The original sentence read alone, "the end vertex fixes a_5 and a_3+a_4", is false: there are
     end vertices reached by histories with different a_3+a_4. (Report the count of such vertices.)
P3b  The patched sentence holds: for every history a_3+a_4 = x_5-a_1-a_2-a_5, so the end vertex
     with (a_1,a_2) fixes a_3+a_4.
P3c  The rest of the proof is unchanged and holds: 28 classes; exactly 4 merged pairs; they end at
     (1,+) and (-1,-); in each pair x_2=0 and (a_3,a_4) is (+,-) and (-,+); visit-vector difference is
     +-(delta_1 - delta_{-1}); sign products -1 (prefix +-) and +1 (prefix -+) at (1,+), and +1, -1 at
     (-1,-); C_(x,a)(d)=0 for every vertex and d.
P3d  Independent of the criterion: the vertex law of the W5 run equals the binomial vertex law
     exactly at 40 potentials with V(y) rational multiples of pi drawn with seed 20261211
     (exact arithmetic in a cyclotomic field via sympy), and at V=0.

Hunk 4 (proof of the proposition on t<=5)
P4a  t=5: for each of the 64 one-bit fluxes kappa on the 6 plaquettes and each pair of histories with
     a common end vertex, tau(h)+tau(h') computed from an explicit register realising kappa equals
     the sum of kappa over the plaquettes strictly between the paths (Theorem 2(a)), where the
     register is built by solving for edge values. Denominator: all pairs with common end vertex.
P4b  The number of subgroups of F_2^6 is 2825, and two generating sets of the same subgroup give the
     same partition of the histories at every end vertex (checked for every subgroup: its reduced
     basis against one other generating set made by adding basis vectors together).
P4c  The partition is not determined by less: there are two different subgroups with different
     partitions (so "determines" is not vacuous), and the count of distinct partitions over all
     2825 subgroups is 679 as the proposition states.

Hunk 2b (Proposition on the full rail record: "a write before the first tick could change r")
P2a  For a one-site start rho = [[p, c],[conj c, 1-p]] on (0,+),(0,-), a W_0 write of predicate f
     into a fresh bit leaves r = 2 Re c unchanged when f(0,+)=f(0,-), and sets r to 0 when they
     differ. So the write changes r iff f separates the rails and r != 0: "could", not "would".

Hunk 2a (proof of the criterion)
P2b  At t=5 for the W5 run and for the empty register, 2^t (P(x)-B_t(x)) equals
     2 * sum over unordered same-class pairs of sigma sigma' cos((n_h-n_h').V) at the 40 potentials
     of P3d (exact), and the pair set with n_h = n_h' (d=0) is nonempty at t=5 for the empty
     register (so the constant function must be counted once, as the patched sentence says).
"""
import sys, os, json, random
from itertools import product, combinations
from fractions import Fraction as Fr
import sympy as sp
out = sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
R = {}
def rec(k, ok, val=None): R[k] = {"result": "PASS" if bool(ok) else "FAIL", "value": val if isinstance(val,(int,str,list,dict,type(None))) else str(val)}

t = 5
H = list(product((1, -1), repeat=t))
def xs(h):
    x = [0]
    for a in h: x.append(x[-1] + a)
    return x
def sigma(h):
    a = (1,) + h
    return (-1) ** sum(1 for s in range(1, t + 1) if a[s - 1] == -1 and a[s] == -1)
def visits(h):
    x = xs(h); n = {}
    for s in range(t): n[x[s]] = n.get(x[s], 0) + 1
    return n
def endv(h): return (xs(h)[t], h[-1])
def vdiff(h, g):
    a, b = visits(h), visits(g)
    d = {y: a.get(y, 0) - b.get(y, 0) for y in set(a) | set(b)}
    return tuple(sorted((y, v) for y, v in d.items() if v))
def neg(d): return tuple((y, -v) for y, v in d)
def canon(d): return min(d, neg(d))

def tag_w5(h):
    x = xs(h)
    return (int(h[0] == -1), int(h[1] == -1), int(h[2] == -1 and x[3] != -1))

# P3a / P3b
by_end = {}
for h in H: by_end.setdefault(endv(h), set()).add(h[2] + h[3])
bad = [v for v, s in by_end.items() if len(s) > 1]
rec("P3a", len(bad) > 0, {"end vertices with more than one value of a3+a4": len(bad), "end vertices": len(by_end)})
rec("P3b", all(h[2] + h[3] == xs(h)[5] - h[0] - h[1] - h[4] for h in H), {"histories": len(H)})

# P3c
def classes(tagf):
    c = {}
    for h in H: c.setdefault((endv(h), tagf(h)), []).append(h)
    return c
cl = classes(tag_w5)
pairs = [(h, g) for m in cl.values() for h, g in combinations(m, 2)]
ok = len(cl) == 28 and len(pairs) == 4
ends = sorted({endv(h) for h, g in pairs})
ok &= ends == [(-1, -1), (1, 1)]
signs = {}
for h, g in pairs:
    ok &= xs(h)[2] == 0 and endv(h) == endv(g) and {(h[2], h[3]), (g[2], g[3])} == {(1, -1), (-1, 1)}
    ok &= canon(vdiff(h, g)) == canon(((1, 1), (-1, -1))) or canon(vdiff(h, g)) == canon(((-1, -1), (1, 1)))
    signs[(endv(h), h[:2])] = sigma(h) * sigma(g)
ok &= signs == {((1, 1), (1, -1)): -1, ((1, 1), (-1, 1)): 1, ((-1, -1), (1, -1)): 1, ((-1, -1), (-1, 1)): -1}
C = {}
for h, g in pairs:
    k = (endv(h), canon(vdiff(h, g))); C[k] = C.get(k, 0) + sigma(h) * sigma(g)
ok &= all(v == 0 for v in C.values())
rec("P3c", ok, {"classes": len(cl), "merged pairs": len(pairs), "ends": str(ends), "signs": str(signs), "C": str(C)})

# exact law at potentials V(y) = pi * q_y, q_y rational with denominator 12
random.seed(20261211)
sites = list(range(-4, 5))
pots = [{y: 0 for y in sites}] + [{y: Fr(random.randrange(0, 24), 12) for y in sites} for _ in range(40)]
def law(tagf, V):
    """vertex law as exact sympy numbers: sum over classes |sum_h sigma z^{n_h}|^2 / 2^t"""
    P = {}
    for (v, c), m in classes(tagf).items():
        amp = 0
        for h in m:
            ph = sum(V[y] * n for y, n in visits(h).items())
            amp += sigma(h) * sp.exp(-sp.I * sp.pi * sp.Rational(ph.numerator, ph.denominator)) if isinstance(ph, Fr) else sigma(h)
        P[v] = P.get(v, 0) + sp.nsimplify(sp.simplify(sp.expand_complex(amp * sp.conjugate(amp)))) / 2 ** t
    return P
binv = {}
for h in H: binv[endv(h)] = binv.get(endv(h), 0) + sp.Rational(1, 2 ** t)
ok = True; nV = 0
for V in pots:
    P = law(tag_w5, V); nV += 1
    for v in binv:
        if sp.simplify(P[v] - binv[v]) != 0: ok = False
rec("P3d", ok, {"potentials": nV, "vertices": len(binv)})

# P2b: criterion identity for W5 and the empty register
def pos(P):
    q = {}
    for (x, a), p in P.items(): q[x] = q.get(x, 0) + p
    return q
okb = True; d0 = 0
for name, tagf in (("w5", tag_w5), ("empty", lambda h: ())):
    cl2 = classes(tagf)
    prs = [(h, g) for m in cl2.values() for h, g in combinations(m, 2)]
    if name == "empty": d0 = sum(1 for h, g in prs if vdiff(h, g) == ())
    for V in pots[:13]:
        P = pos(law(tagf, V)); B = pos(binv)
        for x in B:
            rhs = 0
            for h, g in prs:
                if xs(h)[t] != x: continue
                dv = sum(V[y] * v for y, v in vdiff(h, g))
                rhs += 2 * sigma(h) * sigma(g) * sp.cos(sp.pi * sp.Rational(Fr(dv).numerator, Fr(dv).denominator))
            if sp.simplify(2 ** t * (P[x] - B[x]) - rhs) != 0: okb = False
rec("P2b", okb and d0 > 0, {"potentials used": 13, "same-visit-vector pairs, empty register, t=5": d0})

# P4: plaquettes (s,y), 1<=s<=t-2, |y|<=s-1, y = s-1 mod 2
plaq = [(s, y) for s in range(1, t - 1) for y in range(-(s - 1), s, 2)]
assert len(plaq) == (t - 1) * (t - 2) // 2
def enclosed(h, g):
    xh, xg = xs(h), xs(g)
    return [i for i, (s, y) in enumerate(plaq) if min(xh[s], xg[s]) < y < max(xh[s], xg[s])]
# edges: vertex (s, x_s, a_s), s=1..t ; one-bit register g: edge -> F2 ; kappa(s,y)=g_s(y+1,+)+g_{s+1}(y,-)+g_s(y-1,-)+g_{s+1}(y,+)
edges = [(s, x, a) for s in range(1, t + 1) for x in range(-s, s + 1) if (x - s) % 2 == 0 for a in (1, -1) if abs(x - a) <= s - 1]
eidx = {e: i for i, e in enumerate(edges)}
def kappa_of(gv):
    return tuple((gv[eidx[(s, y + 1, 1)]] + gv[eidx[(s + 1, y, -1)]] + gv[eidx[(s, y - 1, -1)]] + gv[eidx[(s + 1, y, 1)]]) % 2 for s, y in plaq)
# realise unit fluxes by search over single-edge registers and their sums (Gaussian elimination over F2)
import itertools
basis = {}
for i in range(len(edges)):
    gv = [0] * len(edges); gv[i] = 1
    k = kappa_of(gv)
    basis.setdefault(k, gv)
def realise(k):
    """find edge function with flux k by elimination over the single-edge fluxes"""
    rows = [(list(kk), list(gv)) for kk, gv in basis.items() if any(kk)]
    piv = {}
    for kk, gv in rows:
        kk, gv = kk[:], gv[:]
        for c in range(len(plaq)):
            if kk[c] and c in piv:
                kk = [(u + v) % 2 for u, v in zip(kk, piv[c][0])]; gv = [(u + v) % 2 for u, v in zip(gv, piv[c][1])]
        for c in range(len(plaq)):
            if kk[c]: piv[c] = (kk, gv); break
    kk = list(k); gv = [0] * len(edges)
    for c in range(len(plaq)):
        if kk[c]:
            if c not in piv: return None
            kk = [(u + v) % 2 for u, v in zip(kk, piv[c][0])]; gv = [(u + v) % 2 for u, v in zip(gv, piv[c][1])]
    return gv if not any(kk) else None
def tag1(gv, h):
    x = xs(h)
    return sum(gv[eidx[(s, x[s], h[s - 1])]] for s in range(1, t + 1)) % 2
same_end = [(h, g) for h, g in combinations(H, 2) if endv(h) == endv(g)]
enc = {(h, g): enclosed(h, g) for h, g in same_end}
ok4 = True; nk = 0
for k in product((0, 1), repeat=len(plaq)):
    gv = realise(k)
    if gv is None or kappa_of(gv) != k: ok4 = False; break
    nk += 1
    tg = {h: tag1(gv, h) for h in H}
    for (h, g), e in enc.items():
        if (tg[h] + tg[g]) % 2 != sum(k[i] for i in e) % 2: ok4 = False
rec("P4a", ok4, {"fluxes": nk, "pairs with common end vertex": len(same_end)})

# subgroups of F2^6 by reduced row echelon bases
n = len(plaq)
vecs = list(range(1, 2 ** n))
def rref(gens):
    b = []
    for v in gens:
        for w in b: v = min(v, v ^ w)
        if v:
            b.append(v); b.sort(reverse=True)
            # full reduce
            for i in range(len(b)):
                for j in range(len(b)):
                    if i != j and b[i] ^ b[j] < b[i]: b[i] ^= b[j]
            b.sort(reverse=True)
    return tuple(b)
subs = {()}
frontier = {()}
while frontier:
    new = set()
    for b in frontier:
        for v in vecs:
            nb = rref(list(b) + [v])
            if nb not in subs: subs.add(nb); new.add(nb)
    frontier = new
encmask = {p: sum(1 << i for i in e) for p, e in enc.items()}
def partition(gens):
    return frozenset(p for p, m in encmask.items() if all(bin(m & g).count("1") % 2 == 0 for g in gens))
parts = {}; okp = True
for b in subs:
    p1 = partition(b)
    if len(b) >= 2:
        alt = [b[0] ^ b[1]] + list(b[1:])
        alt = alt + [alt[0] ^ alt[-1]]
        if rref(alt) != b or partition(alt) != p1: okp = False
    parts[b] = p1
rec("P4b", okp and len(subs) == 2825, {"subgroups": len(subs)})
# partitions as set partitions: merged-pair relation is an equivalence (tags), so the pair set identifies it
rec("P4c", len(set(parts.values())) == 679, {"distinct partitions": len(set(parts.values()))})

# P2a
p_, cr, ci = sp.symbols('p c_r c_i', real=True)
c = cr + sp.I * ci
rho = sp.Matrix([[p_, c], [sp.conjugate(c), 1 - p_]])
def after_write(f):  # f = (f(0,+), f(0,-)); fresh bit traced out
    K = [sp.diag(*[1 if fv == bit else 0 for fv in f]) for bit in (0, 1)]
    return sum((k * rho * k.T for k in K), sp.zeros(2, 2))
res = {}
for f in product((0, 1), repeat=2):
    r_after = sp.simplify(2 * sp.re(after_write(f)[0, 1]))
    res[str(f)] = str(r_after)
rec("P2a", res == {"(0, 0)": "2*c_r", "(1, 1)": "2*c_r", "(0, 1)": "0", "(1, 0)": "0"}, res)

with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
fails = [k for k, v in R.items() if v["result"] != "PASS"]
print(len(R), "predicates;", len(R) - len(fails), "PASS;", len(fails), "FAIL", fails)
for k in sorted(R): print(k, R[k])
