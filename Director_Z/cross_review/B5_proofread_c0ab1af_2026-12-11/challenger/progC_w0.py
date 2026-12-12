"""progC: prop:full parenthetical (line 137): "a write before the first tick would/could change r".
Usage: progC_w0.py OUT SEED

Model: start rho = sum_k w_k |psi_k><psi_k| (x) |0><0|, w_k positive rationals, psi_k vectors with Gaussian-rational
amplitudes on the sites {0,1} (4 vertices), normalised so that trace = 1. Tick U_V = S H M_V with
z_y = e^{-iV(y)} a rational point of the unit circle. Probabilities carry the factor 2^{-t} exactly.
q_y = rho_{(y,+),(y,+)}+rho_{(y,-),(y,-)},  r_y = 2 Re rho_{(y,+),(y,-)}  (walker's reduced state).
"r after a W_0 write" (r_eff) = the same expression for the walker's reduced state after the write.
B_0 = delta_0.  All comparisons are between Fractions.

Starts (fixed list + NS seeded random ones): basis |0,+>; (|0,+>+|0,->)/sqrt2 [r_0=1]; (|0,+>+i|0,->)/sqrt2 [r=0,
coherent]; (|0,+>+|1,->)/sqrt2 [r=0, entangled site-rail]; mixture 1/2|0,+><0,+| + 1/2|0,-><0,-| [r=0]; random.
W_0 writes tested: each of the 15 nonzero predicates f on the 4 start vertices, written into one extra bit
(the rail writes after ticks 1..t-1 go into fresh bits as the proposition requires).

PREDICATES (fixed before the first run):
C1 (prop:full formula, W_0 empty) for every start, t=1..5 and NV random V:
     P(y) == (B_t*q)(y) + 1/2[(B_{t-1}*r)(y-1) - (B_{t-1}*r)(y+1)] for every y.
C2 (original, "would" read as a universal) for every start and every nonzero W_0 predicate f: r_eff != r.  [predicted FAIL]
C2b (original, "would" restricted to starts with r != 0) same, over starts with r != 0 only.              [predicted FAIL]
C3 (revised, "could" read as an existential) there is at least one (start, f) with r_eff != r.
C4 (characterisation) r_eff != r  <=>  there is y with f(y,+) != f(y,-) and r_y != 0; in every case q is unchanged
     and r_eff(y) = r_y where f(y,+)=f(y,-), 0 elsewhere.
C5 (consequence) for every (start, f), t=1..4, NV random V: the run with that W_0 write has
     P(y) == formula evaluated with (q, r_eff); and P differs from the formula evaluated with (q, r) at some (t,y,V)
     if and only if r_eff != r.
"""
import random
import sys
from fractions import Fraction as Fr
from itertools import product
from math import comb

from common import open_new

out = open_new(sys.argv[1])
seed = int(sys.argv[2])
rng = random.Random(seed)
results = []


def say(*a):
    line = " ".join(str(x) for x in a)
    print(line)
    out.write(line + "\n")
    out.flush()


def verdict(name, ok, detail=""):
    results.append((name, ok))
    say("%s: %s %s" % (name, "PASS" if ok else "FAIL", detail))


say("command:", " ".join(sys.argv), "seed", seed)


def gm(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def ga(u, v, k=1):
    return (u[0] + k * v[0], u[1] + k * v[1])


Z0 = (Fr(0), Fr(0))
START_V = [(0, 1), (0, -1), (1, 1), (1, -1)]


def run(psi, t, z, w0=None, rails=True):
    """psi: {(x,a): gaussian}.  Returns position weights {y: Fraction} times 2^t.
    w0: predicate dict on vertices or None.  Rail writes after ticks 1..t-1 into fresh bits."""
    st = {}
    for (x, a), v in psi.items():
        c = (w0.get((x, a), 0),) if w0 else (0,)
        st[(x, a, c)] = v
    for s in range(1, t + 1):
        new = {}
        for (x, a, c), v in st.items():
            v = gm(v, z(x))
            for a2 in (1, -1):
                sg = -1 if (a == -1 and a2 == -1) else 1
                c2 = c + ((1 if a2 == -1 else 0),) if (rails and s <= t - 1) else c
                key = (x + a2, a2, c2)
                new[key] = ga(new.get(key, Z0), v, sg)
        st = new
    P = {}
    for (x, a, c), v in st.items():
        P[x] = P.get(x, Fr(0)) + v[0] * v[0] + v[1] * v[1]
    return P


def reduced_qr(ens, w0=None):
    """q,r of the walker's reduced state (after the W_0 write if given)."""
    q, r = {}, {}
    for w, psi in ens:
        for (x, a), v in psi.items():
            q[x] = q.get(x, Fr(0)) + w * (v[0] ** 2 + v[1] ** 2)
        for x in (0, 1):
            u, v = psi.get((x, 1), Z0), psi.get((x, -1), Z0)
            if w0 and w0.get((x, 1), 0) != w0.get((x, -1), 0):
                continue  # register separates the two rails: coherence leaves the reduced state
            # Re(u conj v)
            r[x] = r.get(x, Fr(0)) + w * 2 * (u[0] * v[0] + u[1] * v[1])
    for x in (0, 1):
        q.setdefault(x, Fr(0))
        r.setdefault(x, Fr(0))
    return q, r


def B(n, x):
    if (x + n) % 2 or abs(x) > n:
        return Fr(0)
    return Fr(comb(n, (x + n) // 2), 2 ** n)


def formula(q, r, t, y):
    val = Fr(0)
    for x in (0, 1):
        val += B(t, y - x) * q[x]
        val += Fr(1, 2) * (B(t - 1, y - 1 - x) - B(t - 1, y + 1 - x)) * r[x]
    return val


def P_ens(ens, t, z, w0=None):
    P = {}
    for w, psi in ens:
        for y, v in run(psi, t, z, w0).items():
            P[y] = P.get(y, Fr(0)) + w * v / 2 ** t
    return P


def normalise(ens):
    tr = sum(w * sum(v[0] ** 2 + v[1] ** 2 for v in psi.values()) for w, psi in ens)
    return [(w / tr, psi) for w, psi in ens]


one, i_ = (Fr(1), Fr(0)), (Fr(0), Fr(1))
starts = [
    ("basis |0,+>", [(Fr(1), {(0, 1): one})]),
    ("(|0,+>+|0,->)/sqrt2", [(Fr(1, 2), {(0, 1): one, (0, -1): one})]),
    ("(|0,+>+i|0,->)/sqrt2", [(Fr(1, 2), {(0, 1): one, (0, -1): i_})]),
    ("(|0,+>+|1,->)/sqrt2", [(Fr(1, 2), {(0, 1): one, (1, -1): one})]),
    ("mixture of |0,+>,|0,->", [(Fr(1, 2), {(0, 1): one}), (Fr(1, 2), {(0, -1): one})]),
]
NS = 12
for k in range(NS):
    ens = []
    for _ in range(rng.randint(1, 3)):
        psi = {v: (Fr(rng.randint(-3, 3)), Fr(rng.randint(-3, 3))) for v in START_V}
        if all(v == Z0 for v in psi.values()):
            psi[(0, 1)] = one
        ens.append((Fr(rng.randint(1, 4)), psi))
    starts.append(("random%d" % k, normalise(ens)))


def random_z():
    tab = {}

    def z(x):
        if x not in tab:
            m = Fr(rng.randint(-7, 7), rng.randint(1, 7))
            tab[x] = ((1 - m * m) / (1 + m * m), -2 * m / (1 + m * m))
        return tab[x]
    return z


NV = 3
zs = [random_z() for _ in range(NV)]
zs.append(lambda x: one)  # V = 0 as well

# C1
tot = bad = 0
for name, ens in starts:
    q, r = reduced_qr(ens)
    for t in range(1, 6):
        for z in zs:
            P = P_ens(ens, t, z)
            for y in range(-t - 1, t + 3):
                tot += 1
                bad += P.get(y, Fr(0)) != formula(q, r, t, y)
verdict("C1", bad == 0, "violations %d of %d (start,t,V,y) instances; starts %d (of which r != 0: %d)" % (
    bad, tot, len(starts), sum(1 for _, e in starts if any(reduced_qr(e)[1].values()))))

# C2..C5
preds = []
for bits in product((0, 1), repeat=4):
    if any(bits):
        preds.append(dict(zip(START_V, bits)))
tot = changed = 0
tot_rnz = changed_rnz = 0
c4_bad = 0
c5_bad_eff = 0
c5_iff_bad = 0
examples = []
for name, ens in starts:
    q, r = reduced_qr(ens)
    rnz = any(r.values())
    for f in preds:
        q2, r2 = reduced_qr(ens, f)
        ch = (r2 != r)
        tot += 1
        changed += ch
        if rnz:
            tot_rnz += 1
            changed_rnz += ch
        cond = any(f[(y, 1)] != f[(y, -1)] and r[y] != 0 for y in (0, 1))
        expect_r = {y: (r[y] if f[(y, 1)] == f[(y, -1)] else Fr(0)) for y in (0, 1)}
        c4_bad += (ch != cond) or (q2 != q) or (r2 != expect_r)
        differs = False
        for t in range(1, 5):
            for z in zs:
                P = P_ens(ens, t, z, f)
                for y in range(-t - 1, t + 3):
                    p = P.get(y, Fr(0))
                    if p != formula(q, r2, t, y):
                        c5_bad_eff += 1
                    if p != formula(q, r, t, y):
                        differs = True
        c5_iff_bad += differs != ch
        if len(examples) < 4 and name.startswith("(|0,+>+|0,->)"):
            examples.append((name, f, "r=%s" % r, "r_eff=%s" % r2, "changed=%s" % ch))
for e in examples:
    say("  example:", e)
verdict("C2", changed == tot, "r changed in %d of %d (start, nonzero W_0 predicate) instances" % (changed, tot))
verdict("C2b", changed_rnz == tot_rnz, "restricted to starts with r != 0: r changed in %d of %d" % (changed_rnz, tot_rnz))
verdict("C3", changed > 0, "instances with r changed: %d of %d" % (changed, tot))
verdict("C4", c4_bad == 0, "violations %d of %d" % (c4_bad, tot))
verdict("C5", c5_bad_eff == 0 and c5_iff_bad == 0, "P != formula(q,r_eff): %d; [P departs from formula(q,r)] <=> [r changed] violated in %d of %d instances" % (
    c5_bad_eff, c5_iff_bad, tot))

say("SUMMARY:", ", ".join("%s=%s" % (n, "PASS" if o else "FAIL") for n, o in results))
out.close()
