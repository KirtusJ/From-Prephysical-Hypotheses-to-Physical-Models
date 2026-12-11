"""progE: follow-ups to progA..progD (new program; the earlier programs and outputs are left as they are).
Usage: progE_followup.py OUT

PREDICATES (fixed before the first run):
E1 (revised line 29, "A bit may be written more than once"; original "written and never acted on again")
   The two-bit run of Corollary twobits (after tick 2: u=[x=0] into bit 0 and v=[x=0, a=+1] into bit 1; after tick 3:
   [a=-1, x!=-1] XORed into bit 1) (i) writes bit 1 at two different ticks, and the second write changes the value
   of bit 1 on at least one history; (ii) induces at each end vertex the same partition of the 32 histories as the
   three-bit run of thm:w5; (iii) has 32*P(x,a) == number of histories to (x,a) identically in z (direct simulation).
E2 (does the revised first sentence need "in zero potential"?) Hadamard coin, start (0,+1), static potential with
   V(x) drawn uniformly from {0, pi/2, pi, 3pi/2} independently per site (seeds 1..8): Var(2t)/Var(t) > 3 for
   t in {25,50,100,200}, for every seed.  [predicted FAIL: static disorder; if it fails, the qualifier is needed]
E3 (is the revised three-sentence description of the register complete?) t=3, V=0, run: after tick 1 write [a=-1]
   into bit 0, after tick 2 write [a=-1] into bit 0 again. Variant: the same with a Hadamard applied to the
   register bit alone between the two writes (an operation that is not controlled by the walker and does not
   control the walker; S1 excludes it by "No other operation acts on the register"). Predicate: the two vertex laws
   are equal.  [predicted FAIL: the law depends on it, so the Introduction's three sentences alone do not fix the model]
"""
import random
import sys
from fractions import Fraction as Fr
from itertools import combinations

from common import end_vertex, histories, open_new, padd, pconj, pmul, simulate, tag, xs

out = open_new(sys.argv[1])
results = []


def say(*a):
    line = " ".join(str(x) for x in a)
    print(line)
    out.write(line + "\n")
    out.flush()


def verdict(name, ok, detail=""):
    results.append((name, ok))
    say("%s: %s %s" % (name, "PASS" if ok else "FAIL", detail))


say("command:", " ".join(sys.argv))

# ---------------- E1
t = 5
H = histories(t)
R = range(-6, 7)
f_rail = {(x, -1): 1 for x in R}
f3 = {(x, -1): 1 for x in R if x != -1}
W5 = [(1, 0, f_rail), (2, 1, f_rail), (3, 2, f3)]
fu = {(0, 1): 1, (0, -1): 1}
fv = {(0, 1): 1}
TWO = [(2, 0, fu), (2, 1, fv), (3, 1, f3)]
ticks_bit1 = sorted(s for (s, j, f) in TWO if j == 1)
changed = sum(1 for h in H if f3.get((xs(h)[3], h[2]), 0) == 1)


def part(reg, b):
    cl = {}
    for h in H:
        cl.setdefault((end_vertex(h), tag(h, reg, b)), []).append(h)
    return frozenset(frozenset(v) for v in cl.values())


same = part(W5, 3) == part(TWO, 2)
st = simulate(5, TWO, 2)
Pv = {}
for (x, a, c), p in st.items():
    Pv[(x, a)] = padd(Pv.get((x, a), {}), pmul(p, pconj(p)))
zero = tuple([0] * 11)
cnt = {}
for h in H:
    cnt[end_vertex(h)] = cnt.get(end_vertex(h), 0) + 1
law = all(Pv.get(v, {}) == {zero: c} for v, c in cnt.items()) and set(Pv) == set(cnt)
verdict("E1", len(ticks_bit1) == 2 and changed > 0 and same and law,
        "bit 1 written after ticks %s; second write flips it on %d of 32 histories; partition equal to thm:w5: %s (%d classes); binomial vertex law: %s" % (
            ticks_bit1, changed, same, len(part(TWO, 2)), law))

# ---------------- E2
POW_MI = [(1, 0), (0, -1), (-1, 0), (0, 1)]


def gm(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def variances(seed, want):
    rng = random.Random(seed)
    pot = {}

    def z(x):
        if x not in pot:
            pot[x] = POW_MI[rng.randint(0, 3)]
        return pot[x]
    for x in range(-401, 402):  # draw in a fixed site order so the potential does not depend on the dynamics
        z(x)
    st = {(0, 1): (1, 0)}
    res = {}
    for tt in range(1, max(want) + 1):
        new = {}
        bys = {}
        for (x, a), v in st.items():
            bys.setdefault(x, {})[a] = gm(v, z(x))
        for x, d in bys.items():
            ap, am = d.get(1, (0, 0)), d.get(-1, (0, 0))
            for key, val in (((x + 1, 1), (ap[0] + am[0], ap[1] + am[1])), ((x - 1, -1), (ap[0] - am[0], ap[1] - am[1]))):
                if val != (0, 0):
                    o = new.get(key, (0, 0))
                    new[key] = (o[0] + val[0], o[1] + val[1])
        st = new
        if tt in want:
            tot = 2 ** tt
            assert sum(v[0] ** 2 + v[1] ** 2 for v in st.values()) == tot
            m1 = Fr(sum(x * (v[0] ** 2 + v[1] ** 2) for (x, a), v in st.items()), tot)
            m2 = Fr(sum(x * x * (v[0] ** 2 + v[1] ** 2) for (x, a), v in st.items()), tot)
            res[tt] = m2 - m1 * m1
    return res


TS = (25, 50, 100, 200)
want = set(TS) | {2 * x for x in TS}
passing = 0
for seed in range(1, 9):
    res = variances(seed, want)
    ratios = [res[2 * x] / res[x] for x in TS]
    ok = all(r > 3 for r in ratios)
    passing += ok
    say("  seed %d: Var(2t)/Var(t) at t=25,50,100,200: %s ; Var(400)=%.3f (zero potential: %.1f, classical: 400)" % (
        seed, ["%.4f" % float(r) for r in ratios], float(res[400]), 0.2071 * 160000))
verdict("E2", passing == 8, "seeds passing the ballistic test: %d of 8" % passing)


# ---------------- E3
def run3(with_reg_hadamard):
    # state {(x,a,c): integer amplitude}, common positive scale ignored then normalised exactly
    st = {(0, 1, 0): 1}
    for s in (1, 2, 3):
        new = {}
        for (x, a, c), v in st.items():
            for a2 in (1, -1):
                sg = -1 if (a == -1 and a2 == -1) else 1
                c2 = c ^ (1 if (a2 == -1 and s in (1, 2)) else 0)
                key = (x + a2, a2, c2)
                new[key] = new.get(key, 0) + sg * v
        st = {k: v for k, v in new.items() if v}
        if s == 1 and with_reg_hadamard:
            new = {}
            for (x, a, c), v in st.items():
                for c2 in (0, 1):
                    sg = -1 if (c == 1 and c2 == 1) else 1
                    new[(x, a, c2)] = new.get((x, a, c2), 0) + sg * v
            st = {k: v for k, v in new.items() if v}
    tot = sum(v * v for v in st.values())
    P = {}
    for (x, a, c), v in st.items():
        P[(x, a)] = P.get((x, a), Fr(0)) + Fr(v * v, tot)
    return P


P0, P1 = run3(False), run3(True)
say("  vertex law without register Hadamard:", sorted((k, str(v)) for k, v in P0.items()))
say("  vertex law with    register Hadamard:", sorted((k, str(v)) for k, v in P1.items()))
verdict("E3", P0 == P1, "vertices where the laws differ: %s" % sorted(k for k in set(P0) | set(P1) if P0.get(k, 0) != P1.get(k, 0)))

say("SUMMARY:", ", ".join("%s=%s" % (n, "PASS" if o else "FAIL") for n, o in results))
out.close()
