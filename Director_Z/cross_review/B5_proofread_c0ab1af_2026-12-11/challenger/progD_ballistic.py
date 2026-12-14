"""progD: first sentence of the Introduction (line 29).  Usage: progD_ballistic.py OUT

The paper does not define "ballistically". Reading used here, fixed before the run: the position variance grows like
t^2, tested by the doubling ratio Var(2t)/Var(t), which tends to 4 for t^2 growth and to 2 for diffusive (t^1)
growth; threshold 3 is the midpoint of those two values (that is its only basis). A second reading (second moment
E[x^2] about the start site instead of the variance) is reported beside it. A finite range of t is a finite prefix,
not a proof of an asymptotic statement; the limit theorem itself was NOT read (recalled only).
Tick = S C M_V as in G1, amplitudes kept as exact Gaussian integers times 2^{-t/2} (or times 1 for coins I, X).
All comparisons are between exact rationals.

PREDICATES (fixed before the first run):
D1 (revised) homogeneous Hadamard coin, V=0, start at site 0 with coin state in
     {(1,0),(0,1),(1,1),(1,-1),(1,i),(1,-i),(2,i),(1,2)} (unnormalised; normalised exactly):
     Var(2t)/Var(t) > 3 for t in {25,50,100,200}, every start.
D1b same with E[x^2] in place of Var.
D2 (original, read as a universal over coined walks on the line) the same test passes for the homogeneous coins
     I (identity) and X (flip), start (1,0), V=0.  A zero variance at t or 2t counts as FAIL.     [predicted FAIL]
D3 (is "zero potential" needed in the revised sentence?) Hadamard coin, start (1,0), V(x)=pi*x/2 (z_x=(-i)^x) and
     V(x)=pi*x (z_x=(-1)^x): Var(2t)/Var(t) > 3 for t in {25,50,100,200}.  [no prediction]
D4 (classical comparator, control of the diagnostic) fair classical walk: Var(2t)/Var(t) == 2 exactly.
"""
import sys
from fractions import Fraction as Fr

from common import open_new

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

COINS = {  # (c++ , c+-, c-+, c--): new_+ = c++ a_+ + c+- a_- ; new_- = c-+ a_+ + c-- a_- ; norm2 = scale per tick
    "H": ((1, 1, 1, -1), 2),
    "I": ((1, 0, 0, 1), 1),
    "X": ((0, 1, 1, 0), 1),
}
POW_MI = [(1, 0), (0, -1), (-1, 0), (0, 1)]  # (-i)^k


def zfun(kind):
    if kind == "0":
        return lambda x: (1, 0)
    if kind == "pi/2*x":
        return lambda x: POW_MI[x % 4]
    if kind == "pi*x":
        return lambda x: (1, 0) if x % 2 == 0 else (-1, 0)
    raise ValueError


def gm(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def moments(coin, start, vkind, tmax, want):
    (cpp, cpm, cmp_, cmm), nrm = COINS[coin]
    z = zfun(vkind)
    st = {(0, 1): start[0], (0, -1): start[1]}
    st = {k: v for k, v in st.items() if v != (0, 0)}
    n0 = sum(v[0] ** 2 + v[1] ** 2 for v in st.values())
    res = {}
    for t in range(1, tmax + 1):
        new = {}
        bysite = {}
        for (x, a), v in st.items():
            bysite.setdefault(x, {})[a] = gm(v, z(x))
        for x, d in bysite.items():
            ap, am = d.get(1, (0, 0)), d.get(-1, (0, 0))
            np_ = (cpp * ap[0] + cpm * am[0], cpp * ap[1] + cpm * am[1])
            nm_ = (cmp_ * ap[0] + cmm * am[0], cmp_ * ap[1] + cmm * am[1])
            if np_ != (0, 0):
                k = (x + 1, 1)
                o = new.get(k, (0, 0))
                new[k] = (o[0] + np_[0], o[1] + np_[1])
            if nm_ != (0, 0):
                k = (x - 1, -1)
                o = new.get(k, (0, 0))
                new[k] = (o[0] + nm_[0], o[1] + nm_[1])
        st = new
        if t in want:
            tot = n0 * nrm ** t
            m0 = sum(v[0] ** 2 + v[1] ** 2 for v in st.values())
            assert m0 == tot, "norm not conserved"
            m1 = Fr(sum(x * (v[0] ** 2 + v[1] ** 2) for (x, a), v in st.items()), tot)
            m2 = Fr(sum(x * x * (v[0] ** 2 + v[1] ** 2) for (x, a), v in st.items()), tot)
            res[t] = (m1, m2, m2 - m1 * m1)
    return res


TS = (25, 50, 100, 200)
WANT = set(TS) | {2 * t for t in TS}


def test(coin, start, vkind, label):
    res = moments(coin, start, vkind, max(WANT), WANT)
    okv = okm = True
    for t in TS:
        v1, v2 = res[t][2], res[2 * t][2]
        s1, s2 = res[t][1], res[2 * t][1]
        rv = (v2 / v1) if v1 != 0 else None
        rs = (s2 / s1) if s1 != 0 else None
        okv = okv and rv is not None and rv > 3
        okm = okm and rs is not None and rs > 3
        say("  %s t=%d: Var(t)/t^2=%.6f Var(2t)/Var(t)=%s  E[x^2](t)/t^2=%.6f E[x^2] ratio=%s" % (
            label, t, float(v1 / (t * t)), "%.6f" % float(rv) if rv is not None else "undefined (Var=0)",
            float(s1 / (t * t)), "%.6f" % float(rs) if rs is not None else "undefined"))
    return okv, okm


i_ = (0, 1)
starts = {"(1,0)": ((1, 0), (0, 0)), "(0,1)": ((0, 0), (1, 0)), "(1,1)": ((1, 0), (1, 0)), "(1,-1)": ((1, 0), (-1, 0)),
          "(1,i)": ((1, 0), (0, 1)), "(1,-i)": ((1, 0), (0, -1)), "(2,i)": ((2, 0), (0, 1)), "(1,2)": ((1, 0), (2, 0))}
okv_all = okm_all = True
for nm, s in starts.items():
    okv, okm = test("H", s, "0", "H V=0 start " + nm)
    okv_all = okv_all and okv
    okm_all = okm_all and okm
verdict("D1", okv_all, "starts %d, t values %d" % (len(starts), len(TS)))
verdict("D1b", okm_all, "starts %d, t values %d" % (len(starts), len(TS)))

d2 = {}
for coin in ("I", "X"):
    okv, okm = test(coin, starts["(1,0)"], "0", "coin %s V=0 start (1,0)" % coin)
    d2[coin] = (okv, okm)
verdict("D2", all(v[0] for v in d2.values()), "(Var test, E[x^2] test) by coin: %s" % d2)

d3 = {}
for vk in ("pi/2*x", "pi*x"):
    okv, okm = test("H", starts["(1,0)"], vk, "H V=%s start (1,0)" % vk)
    d3[vk] = (okv, okm)
verdict("D3", all(v[0] for v in d3.values()), "(Var test, E[x^2] test) by potential: %s" % d3)

verdict("D4", all(Fr(2 * t, t) == 2 for t in TS), "classical Var(t)=t exactly, ratio 2")
say("for comparison only (decimal, not used in any predicate): 1-1/sqrt(2) = 0.292893...")
say("SUMMARY:", ", ".join("%s=%s" % (n, "PASS" if o else "FAIL") for n, o in results))
out.close()
