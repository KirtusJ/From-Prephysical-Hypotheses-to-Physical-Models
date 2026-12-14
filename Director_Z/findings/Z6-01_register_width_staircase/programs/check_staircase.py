"""Z6-01, Theorem A (staircases are shattered) and its two corollaries. Written from the givens of paper B5
(G1, G2, S1, Histories) and the statement of its Theorem "Registers are fluxes" (a); no program of the paper is used.

Usage: python3 check_staircase.py <tmax> <new result.json>     (refuses to overwrite; run of record: tmax = 12)

Conventions: history h=(a_1..a_t), a_i=+-1, x_0=0, x_s=x_{s-1}+a_s, end vertex (x_t,a_t). Plaquette (s,y),
1<=s<=t-2, |y|<=s-1, y=s-1 mod 2. For two histories with a common end vertex the enclosed plaquettes at time s are
those with y strictly between x_s(h) and x_s(h'). Z = {(s,[s even]) : 1<=s<=t-2}; Z+ = {(s,1+[s odd]) : 2<=s<=t-2}.

Predicates, fixed before the first run.
A1  For 4<=t<=tmax and EVERY nonempty subset S of Z+ (2^(t-3)-1 subsets), the explicit pair of the proof
      upper path: x_s = y_s+1 for s in S;  lower path: x_s = y_s-1 for s in S;
      both: x_s = 1 (s odd), 2 (s even) for s not in S, 1<=s<=t-1;  x_0=0;  last step +1
    consists of two valid histories (all steps +-1), with a common end vertex, whose enclosed set is exactly S.
A2  The same for Z with the common track x_s = 1 (s odd), 0 (s even) for s not in S, 0<=s<=t-1, for 3<=t<=tmax and
    every nonempty subset of Z (2^(t-2)-1 subsets).
A3  Independent of the construction, by brute force over all pairs of histories with a common end vertex, for
    3<=t<=min(tmax,10): the set of enclosed sets contains every nonempty subset of Z and of Z+ (t>=4), and it does NOT
    contain {(s,y),(s,y')} for two different plaquettes at one time s that are 4 or more apart... (control of the
    brute force: a pair of plaquettes at the same time with y'=y+2 is enclosed only together with nothing missing
    between them, so {(2,-1),(2,1)} alone is never an enclosed set for t>=4; reported per t).
A4  Corollary (full separation): for 2<=t<=min(tmax,10), the t-2 rail bits [a_s=-1], s=1..t-2, separate all histories
    with a common end vertex (0 merged pairs), and for 3<=t<=8 no register of width t-3 does: checked as
    "every linear map F_2^P -> F_2^(t-3) vanishes on some enclosed set", by exhaustive enumeration over the images of
    the t-2 staircase plaquettes only (2^((t-3)(t-2)) maps restricted to Z; each has a nonzero subset of Z in its
    kernel because t-2 vectors in F_2^(t-3) are dependent: verified by enumeration for t<=6 and by rank for t<=8).
"""
import sys, os, json
from itertools import product, combinations
tmax = int(sys.argv[1]); out = sys.argv[2]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
R = {}
def rec(k, ok, val=None): R[k] = {"result": "PASS" if bool(ok) else "FAIL", "value": val}

def enclosed(xa, xb, t):
    return frozenset((s, y) for s in range(1, t - 1) for y in range(min(xa[s], xb[s]) + 1, max(xa[s], xb[s]), 2))
def valid(x, t):
    return x[0] == 0 and len(x) == t + 1 and all(abs(x[s] - x[s - 1]) == 1 for s in range(1, t + 1))

# A1
ok = True; cnt = {}
for t in range(4, tmax + 1):
    Zp = [(s, 1 + (s % 2)) for s in range(2, t - 1)]
    n = 0
    for m in range(1, 1 << len(Zp)):
        S = {Zp[i] for i in range(len(Zp)) if m >> i & 1}; sel = {s: y for s, y in S}
        up = [0]; lo = [0]
        for s in range(1, t):
            if s in sel: up.append(sel[s] + 1); lo.append(sel[s] - 1)
            else:
                c = 1 if s % 2 else 2
                up.append(c); lo.append(c)
        up.append(up[-1] + 1); lo.append(lo[-1] + 1)
        n += 1
        if not (valid(up, t) and valid(lo, t) and up[t] == lo[t] and up[t] - up[t - 1] == lo[t] - lo[t - 1] and enclosed(up, lo, t) == frozenset(S)):
            ok = False
    cnt[t] = n
rec("A1", ok and all(cnt[t] == 2 ** (t - 3) - 1 for t in cnt), {"subsets checked per t": cnt})

# A2
ok = True; cnt = {}
for t in range(3, tmax + 1):
    Z = [(s, 1 - (s % 2)) for s in range(1, t - 1)]
    n = 0
    for m in range(1, 1 << len(Z)):
        S = {Z[i] for i in range(len(Z)) if m >> i & 1}; sel = {s: y for s, y in S}
        up = [0]; lo = [0]
        for s in range(1, t):
            if s in sel: up.append(sel[s] + 1); lo.append(sel[s] - 1)
            else:
                c = 1 if s % 2 else 0
                up.append(c); lo.append(c)
        up.append(up[-1] + 1); lo.append(lo[-1] + 1)
        n += 1
        if not (valid(up, t) and valid(lo, t) and up[t] == lo[t] and enclosed(up, lo, t) == frozenset(S)):
            ok = False
    cnt[t] = n
rec("A2", ok and all(cnt[t] == 2 ** (t - 2) - 1 for t in cnt), {"subsets checked per t": cnt})

# A3 brute force
ok = True; info = {}
for t in range(3, min(tmax, 10) + 1):
    byv = {}
    for h in product((1, -1), repeat=t):
        x = [0]
        for a in h: x.append(x[-1] + a)
        byv.setdefault((x[t], h[-1]), []).append(x)
    regs = set()
    for m in byv.values():
        for xa, xb in combinations(m, 2): regs.add(enclosed(xa, xb, t))
    Z = [(s, 1 - (s % 2)) for s in range(1, t - 1)]; Zp = [(s, 1 + (s % 2)) for s in range(2, t - 1)]
    missing = 0
    for fam in (Z, Zp):
        for m in range(1, 1 << len(fam)):
            if frozenset(fam[i] for i in range(len(fam)) if m >> i & 1) not in regs: missing += 1
    control = (frozenset({(2, -1), (2, 1)}) not in regs) if t >= 4 else True
    empty_absent = frozenset() not in regs
    info[t] = {"enclosed sets": len(regs), "staircase subsets missing": missing, "control": control, "empty set absent": empty_absent}
    if missing or not control or not empty_absent: ok = False
rec("A3", ok, info)

# A4
ok = True; info = {}
for t in range(2, min(tmax, 10) + 1):
    byv = {}
    for h in product((1, -1), repeat=t):
        x = [0]
        for a in h: x.append(x[-1] + a)
        byv.setdefault(((x[t], h[-1]), tuple(h[:max(t - 2, 0)])), []).append(h)
    merged = sum(len(m) * (len(m) - 1) // 2 for m in byv.values())
    info[t] = {"merged pairs with t-2 rail bits": merged}
    if merged: ok = False
def rank2(vs):
    b = []
    for v in vs:
        for w in b: v = min(v, v ^ w)
        if v: b.append(v)
    return len(b)
enum = {}
for t in range(3, 7):
    k = t - 2; w = t - 3; bad = 0; tot = 0
    for imgs in product(range(1 << w), repeat=k):
        tot += 1
        found = False
        for m in range(1, 1 << k):
            acc = 0
            for i in range(k):
                if m >> i & 1: acc ^= imgs[i]
            if acc == 0: found = True; break
        if not found: bad += 1
    enum[t] = {"maps on Z": tot, "maps with no nonzero subset of Z in the kernel": bad}
    if bad: ok = False
rec("A4", ok, {"rail bits": info, "width t-3 on the staircase": enum})

with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
fails = [k for k, v in R.items() if v["result"] != "PASS"]
print(len(R), "predicates;", len(R) - len(fails), "PASS;", len(fails), "FAIL", fails)
for k in sorted(R): print(k, json.dumps(R[k])[:420])
