"""Z6-01, Computation B: no nonempty subset of the staircase Z+ can be merged in a write-only XOR register that gives
the binomial law at every static potential. Solver-free: sound inference rules only, with a proof log that
programs/replay.py checks with its own code.

Usage: python3 refute.py <t> <vertex|position> <new result.json> <new prooflog.json>     (refuses to overwrite)

Setting. A register with flux subgroup K merges two histories with a common end vertex iff their enclosed set e lies in
L = K-perp, a subspace of F_2^P (paper B5, Theorem "Registers are fluxes" (a)). By the paper's criterion theorem the
law is binomial at every potential iff for every key the signed sum of keys[k][e] over merged e is 0.
A literal is (region e, merged) or (region e, unmerged). Rules, each sound for every register:
  KEY-DEAD    in key k, with sF = sum of coefficients of regions known merged and neg (pos) the sum of the negative
              (positive) coefficients of undecided regions: an undecided e with c>0 and sF+c+neg>0, or c<0 and
              sF+c+pos<0, is unmerged.
  KEY-TIGHT   if sF+pos=0 every undecided e with c>0 is merged and every undecided e with c<0 is unmerged; if sF+neg=0
              the mirror statement.
  KEY-FAIL    sF+pos<0 or sF+neg>0 is a contradiction.
  SPAN        L is a subspace: a region equal to the XOR of regions known merged is merged.
  COSET       if e is unmerged and f is merged then e XOR f, when it is a region, is unmerged.
  CLASH       a region both merged and unmerged is a contradiction.
Root facts are derived with no assumption. Then for each nonempty subset S of Z+ not already unmerged at the root,
"S merged" is assumed and rules are applied until a contradiction. No branching is used; if the rules stall the
subset is reported NOT_REFUTED (that is not a proof that it can be merged).

Predicates, fixed before the first run.
B1  Every nonempty subset of Z+ is an enclosed set (hypothesis of the staircase bound; count reported).
B2  Every nonempty subset of Z+ is refuted (unmerged at the root, or contradiction under assumption).
    Consequence when B1 and B2 hold: L meets span(Z+) only in 0, so the width is at least t-3 for this law at this t.
Reported, not predicates: counts of root-unmerged regions, of subsets refuted at the root and under assumption, and
the list of subsets NOT_REFUTED if any.
"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walklib import build, zplus, subsets
t = int(sys.argv[1]); mode = sys.argv[2]; out = sys.argv[3]; logf = sys.argv[4]
for p in (out, logf):
    if os.path.exists(p): sys.exit("refuse to overwrite " + p)
t0 = time.time()
W = build(t, mode); keys = W["keys"]; regions = W["regions"]; plaq = W["plaq"]
class Clash(Exception):
    def __init__(self, step): self.step = step
def run(forced, dead, log):
    """apply rules to a fixpoint or a contradiction; forced/dead are sets (copied by the caller)."""
    while True:
        changed = False
        # SPAN: Gaussian basis with combination tracking
        basis = []   # (reduced vector, set of forced regions whose XOR it is)
        for v in sorted(forced):
            w = v; comb = {v}
            for b, bc in basis:
                if w ^ b < w: w ^= b; comb ^= bc
            if w: basis.append((w, comb)); basis.sort(reverse=True)
        span = {0: frozenset()}
        for b, bc in basis:
            for s, sc in list(span.items()): span[s ^ b] = frozenset(sc ^ bc)
        if len(span) > 1 << 18: raise RuntimeError("span too large")
        for s, sc in span.items():
            if s and s in regions and s not in forced:
                forced.add(s); log.append(["SPAN", s, sorted(sc)]); changed = True
                if s in dead: raise Clash(["CLASH", s])
        # COSET
        nz = [f for f in forced]
        nd = []
        for e in dead:
            for f in nz:
                g = e ^ f
                if g in regions and g not in dead: nd.append((g, e, f))
        for g, e, f in nd:
            if g not in dead:
                dead.add(g); log.append(["COSET", g, e, f]); changed = True
                if g in forced: raise Clash(["CLASH", g])
        # keys
        for ki, kd in enumerate(keys):
            sF = 0; pos = 0; neg = 0; und = []
            for e, c in kd.items():
                if e in forced: sF += c
                elif e in dead: continue
                else:
                    und.append((e, c))
                    if c > 0: pos += c
                    else: neg += c
            if sF + pos < 0 or sF + neg > 0: raise Clash(["KEY-FAIL", ki])
            if not und: continue
            if sF + pos == 0 or sF + neg == 0:
                hi = (sF + pos == 0)
                for e, c in und:
                    if (c > 0) == hi:
                        forced.add(e); log.append(["KEY-TIGHT-IN", ki, e])
                        if e in dead: raise Clash(["CLASH", e])
                    else:
                        dead.add(e); log.append(["KEY-TIGHT-OUT", ki, e])
                        if e in forced: raise Clash(["CLASH", e])
                changed = True
            else:
                for e, c in und:
                    if (c > 0 and sF + c + neg > 0) or (c < 0 and sF + c + pos < 0):
                        dead.add(e); log.append(["KEY-DEAD", ki, e]); changed = True
                        # recompute bounds lazily: later entries of this key use stale pos/neg, which stay valid
                        # upper/lower bounds (removing an undecided region only tightens them)
        if not changed: return
def name(e): return [list(plaq[i]) for i in range(len(plaq)) if e >> i & 1]
rootF, rootD, rootlog = set(), set(), []
try: run(rootF, rootD, rootlog)
except Clash as c: sys.exit("contradiction with no assumption: " + repr(c.step))
Z = zplus(t, W["pidx"]); zsub = subsets(Z)
b1 = all(e in regions for e in zsub)
stat = {"root": 0, "assumption": 0, "not refuted": 0}; proofs = {}; notref = []
for S in zsub:
    if S in rootD: stat["root"] += 1; continue
    F = set(rootF) | {S}; D = set(rootD); log = []
    try:
        run(F, D, log); stat["not refuted"] += 1; notref.append(name(S))
    except Clash as c:
        log.append(c.step); proofs[str(S)] = log; stat["assumption"] += 1
R = {
 "B1": {"result": "PASS" if b1 else "FAIL", "value": {"nonempty subsets of Z+": len(zsub), "all are enclosed sets": b1}},
 "B2": {"result": "PASS" if stat["not refuted"] == 0 else "FAIL", "value": stat},
 "report": {"t": t, "mode": mode, "histories": 2 ** t, "pairs with a common end vertex": W["pairs"], "enclosed sets": len(regions),
            "keys": len(keys), "root: regions unmerged": len(rootD), "root: regions merged": len(rootF),
            "root proof steps": len(rootlog), "largest assumption proof (steps)": max([len(v) for v in proofs.values()] or [0]),
            "NOT_REFUTED": notref, "seconds": round(time.time() - t0, 1),
            "bound": ("width >= t-3 = %d" % (t - 3)) if (b1 and stat["not refuted"] == 0) else "no bound from this run"}}
with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
with open(logf, "x") as fh: json.dump({"t": t, "mode": mode, "plaq": [list(p) for p in plaq], "root": rootlog, "assume": proofs,
                                        "zplus_subsets": zsub}, fh)
print(json.dumps(R, sort_keys=True)[:1500])
