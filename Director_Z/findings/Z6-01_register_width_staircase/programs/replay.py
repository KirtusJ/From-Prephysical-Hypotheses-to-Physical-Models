"""Z6-01, Computation B, independent replay of a proof log written by refute.py. This file shares no code with
refute.py or walklib.py: histories are integers, enclosed sets are frozensets of plaquettes (s, y), keys are built
here from the definitions, and a logged step is accepted only if THIS program finds a key or an identity that
justifies it in the state reached so far. Key indices in the log are ignored.

Usage: python3 replay.py <prooflog.json> <new result.json>     (refuses to overwrite)

Definitions used (paper B5): h = (a_1..a_t) in {+1,-1}^t, a_0 = +1, x_0 = 0, x_s = x_{s-1} + a_s; sigma(h) = (-1)^N with
N the number of s in 1..t with a_{s-1} = a_s = -1; visits n_h(y) = #{s in 0..t-1 : x_s = y}; two histories with the same
(x_t, a_t) enclose the plaquette (s, y), 1 <= s <= t-2, y = s-1 mod 2, |y| <= s-1, iff y is strictly between x_s and x'_s.
Key of an unordered pair: (x_t, a_t) for the vertex law or x_t for the position law, with the unordered pair {d, -d},
d = n_h - n_h'. Coefficient of an enclosed set e in a key: sum of sigma*sigma' over the pairs with that key and that e.
A register merges exactly the pairs whose enclosed set lies in a subspace L of F_2^P, and it gives the binomial law at
every potential iff in every key the coefficients of the merged enclosed sets sum to 0.

Step rules accepted (state: sets IN (merged) and OUT (unmerged) of enclosed sets):
  SPAN e, list     every member of the list is IN, their symmetric difference is e, e is an enclosed set  -> e IN
  COSET g, e, f    e is OUT, f is IN, g is the symmetric difference of e and f, g is an enclosed set       -> g OUT
  KEY-DEAD e       some key has e undecided with coefficient c and, with sF the sum over IN, pos / neg the sums of the
                   positive / negative undecided coefficients: (c > 0 and sF + c + neg > 0) or (c < 0 and sF + c + pos < 0)
                                                                                                           -> e OUT
  KEY-TIGHT-IN e   some key has e undecided with (c > 0 and sF + pos = 0) or (c < 0 and sF + neg = 0)       -> e IN
  KEY-TIGHT-OUT e  some key has e undecided with (c < 0 and sF + pos = 0) or (c > 0 and sF + neg = 0)       -> e OUT
  KEY-FAIL         some key has sF + pos < 0 or sF + neg > 0                                              -> contradiction
  CLASH e          e is both IN and OUT                                                                   -> contradiction

Predicates, fixed before the first run.
C1  Every root step is justified (count), and the root state has no contradiction recorded as needed.
C2  Every nonempty subset of Z+ = {(s, 1 + [s odd]) : 2 <= s <= t-2} is an enclosed set of some pair (own enumeration).
C3  For every nonempty subset S of Z+: S is OUT in the replayed root state, or the log holds a proof for S in which
    every step is justified from the root state with S added to IN and whose last step is a justified contradiction.
    Counts: at the root, under assumption, missing or invalid (must be 0).
C4  Controls: (i) a KEY-DEAD step for an enclosed set that no key justifies in the empty state is rejected, when one
    exists; (ii) a SPAN step with a wrong sum is rejected; (iii) CLASH on an undecided set is rejected.
"""
import sys, os, json
logp, out = sys.argv[1], sys.argv[2]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
LOG = json.load(open(logp)); t = LOG["t"]; mode = LOG["mode"]; PL = [tuple(p) for p in LOG["plaq"]]
def dec(mask): return frozenset(PL[i] for i in range(len(PL)) if mask >> i & 1)
# own enumeration
paths = []
for n in range(1 << t):
    a = [1 if (n >> i) & 1 == 0 else -1 for i in range(t)]
    x = [0]
    for s in a: x.append(x[-1] + s)
    prev = 1; N = 0
    for s in a:
        if prev == -1 and s == -1: N += 1
        prev = s
    vis = {}
    for s in range(t): vis[x[s]] = vis.get(x[s], 0) + 1
    paths.append((a, x, -1 if N % 2 else 1, vis))
groups = {}
for p in paths: groups.setdefault((p[1][t], p[0][-1]), []).append(p)
KEYS = {}; ENC = set(); npairs = 0
for (xe, ae), g in groups.items():
    for i in range(len(g)):
        for j in range(i + 1, len(g)):
            p, q = g[i], g[j]; npairs += 1
            e = set()
            for s in range(1, t - 1):
                lo, hi = min(p[1][s], q[1][s]), max(p[1][s], q[1][s])
                y = lo + 1
                while y < hi: e.add((s, y)); y += 2
            e = frozenset(e); ENC.add(e)
            d = frozenset((y, p[3].get(y, 0) - q[3].get(y, 0)) for y in set(p[3]) | set(q[3]) if p[3].get(y, 0) != q[3].get(y, 0))
            dn = frozenset((y, -v) for y, v in d)
            k = ((xe, ae) if mode == "vertex" else xe, frozenset((d, dn)))
            kd = KEYS.setdefault(k, {}); kd[e] = kd.get(e, 0) + p[2] * q[2]
for e in ENC:
    for (s, y) in e: assert 1 <= s <= t - 2 and abs(y) <= s - 1 and (y - (s - 1)) % 2 == 0
KL = [{e: c for e, c in kd.items() if c != 0} for kd in KEYS.values()]
BYREG = {}
for i, kd in enumerate(KL):
    for e in kd: BYREG.setdefault(e, []).append(i)
def stats(kd, IN, OUT):
    sF = pos = neg = 0
    for e, c in kd.items():
        if e in IN: sF += c
        elif e in OUT: pass
        elif c > 0: pos += c
        else: neg += c
    return sF, pos, neg
def step(st, IN, OUT):
    """returns 'ok', 'contradiction' or 'bad'"""
    kind = st[0]
    if kind == "SPAN":
        e = dec(st[1]); parts = [dec(m) for m in st[2]]
        acc = frozenset()
        for p in parts:
            if p not in IN: return "bad"
            acc = acc ^ p
        if acc != e or e not in ENC: return "bad"
        IN.add(e); return "ok"
    if kind == "COSET":
        g, e, f = dec(st[1]), dec(st[2]), dec(st[3])
        if e not in OUT or f not in IN or (e ^ f) != g or g not in ENC: return "bad"
        OUT.add(g); return "ok"
    if kind in ("KEY-DEAD", "KEY-TIGHT-IN", "KEY-TIGHT-OUT"):
        e = dec(st[2])
        if e in IN or e in OUT or e not in ENC: return "bad"
        for i in BYREG.get(e, []):
            c = KL[i][e]; sF, pos, neg = stats(KL[i], IN, OUT)
            if kind == "KEY-DEAD" and ((c > 0 and sF + c + neg > 0) or (c < 0 and sF + c + pos < 0)): OUT.add(e); return "ok"
            if kind == "KEY-TIGHT-IN" and ((c > 0 and sF + pos == 0) or (c < 0 and sF + neg == 0)): IN.add(e); return "ok"
            if kind == "KEY-TIGHT-OUT" and ((c < 0 and sF + pos == 0) or (c > 0 and sF + neg == 0)): OUT.add(e); return "ok"
        return "bad"
    if kind == "KEY-FAIL":
        for kd in KL:
            sF, pos, neg = stats(kd, IN, OUT)
            if sF + pos < 0 or sF + neg > 0: return "contradiction"
        return "bad"
    if kind == "CLASH":
        e = dec(st[1]); return "contradiction" if (e in IN and e in OUT) else "bad"
    return "bad"
# C1 root
IN, OUT = set(), set(); bad_root = 0
for st in LOG["root"]:
    r = step(st, IN, OUT)
    if r != "ok": bad_root += 1
    if IN & OUT: bad_root += 1
c1 = bad_root == 0
# C2
Z = [(s, 1 + (s % 2)) for s in range(2, t - 1)]
zs = [frozenset(Z[i] for i in range(len(Z)) if m >> i & 1) for m in range(1, 1 << len(Z))]
c2 = all(S in ENC for S in zs)
# C3
enc = lambda S: sum(1 << PL.index(p) for p in S)
cnt = {"root": 0, "assumption": 0, "missing or invalid": 0}; steps_checked = 0
for S in zs:
    if S in OUT: cnt["root"] += 1; continue
    pr = LOG["assume"].get(str(enc(S)))
    if not pr or S in IN: cnt["missing or invalid"] += 1; continue
    I2, O2 = set(IN) | {S}, set(OUT); ok = True; last = None
    for st in pr:
        last = step(st, I2, O2); steps_checked += 1
        if last == "bad": ok = False; break
        if last == "contradiction": break
    if ok and last == "contradiction": cnt["assumption"] += 1
    else: cnt["missing or invalid"] += 1
c3 = cnt["missing or invalid"] == 0 and cnt["root"] + cnt["assumption"] == len(zs)
# C4 controls
E0, O0 = set(), set(); ctl = {}
cand = None
for e in sorted(ENC, key=lambda e: sorted(e)):
    if e in OUT or e in IN: continue
    cand = e; break
if cand is None:
    for e in sorted(ENC, key=lambda e: sorted(e)):
        if step(["KEY-DEAD", 0, enc(e)], set(), set()) == "bad": cand = e; break
ctl["unjustified KEY-DEAD rejected"] = (step(["KEY-DEAD", 0, enc(cand)], set(), set()) == "bad") if cand is not None else "no candidate"
two = sorted(ENC, key=lambda e: (len(e), sorted(e)))[:2]
ctl["wrong SPAN rejected"] = step(["SPAN", enc(two[0]), [enc(two[1])]], {two[1]}, set()) == "bad"
ctl["CLASH on undecided rejected"] = step(["CLASH", enc(two[0])], set(), set()) == "bad"
c4 = all(v is True or v == "no candidate" for v in ctl.values())
R = {"C1": {"result": "PASS" if c1 else "FAIL", "value": {"root steps": len(LOG["root"]), "unjustified": bad_root, "root OUT": len(OUT), "root IN": len(IN)}},
     "C2": {"result": "PASS" if c2 else "FAIL", "value": {"nonempty subsets of Z+": len(zs)}},
     "C3": {"result": "PASS" if c3 else "FAIL", "value": cnt, "assumption steps checked": steps_checked},
     "C4": {"result": "PASS" if c4 else "FAIL", "value": ctl},
     "report": {"t": t, "mode": mode, "pairs": npairs, "enclosed sets": len(ENC), "keys": len(KL),
                "conclusion": ("no nonempty subset of Z+ is merged by any register giving the binomial %s law at t=%d; width >= %d" % (mode, t, t - 3)) if (c1 and c2 and c3) else "none"}}
with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
print(json.dumps(R, sort_keys=True))
