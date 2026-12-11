"""Z6-01, Computation G: is there a passing register of width <= b?  Certificates first, solver second.

Usage: python3 cegar.py <t> <vertex|position> <b> <max rounds> <new result.json>     (refuses to overwrite)

Method. A flux map kappa is encoded with |P| output bits (any subspace L is a kernel), with the key equations of the
law (binomial at every potential). A CUT is a subspace A of F_2^P of dimension b+1, with the constraint "kappa is not
injective on A" (some nonzero a in A has kappa(a) = 0). Every register of width <= b satisfies every cut, because its
rank is at most b. So if the key equations together with a set of cuts are UNSAT, every passing register has width
>= b+1. Starting cuts: A = F_2^X for every shattered X with b+1 plaquettes (Theorem A). Loop: solve; on a model, take
its merged pattern M and look for a subspace certificate of dimension b+1 for M (Theorem C(ii), subspace_bound.find);
add it as a cut (it excludes every register whose merged pattern is M, and possibly others); repeat. If no certificate
of that dimension exists for M, the exact query "a register of width b with merged pattern exactly M" is asked
(pattern_width.query): SAT ends the run with an explicit register of width <= b; UNSAT or a cut-off search ends the
run as STALLED (nothing proved).

Predicates, fixed before the first run.
C0  Controls, run at every call: (t=5, vertex, b=1) ends UNSAT (the paper: least width 2); (t=5, vertex, b=2) ends
    with an explicit register of width <= 2 whose keys all vanish outside the solver.
C1  The run for (t, law, b) ends UNSAT within the round limit: every passing register has width >= b+1.
    Other endings are a FAIL of C1 and are kept: FOUND (an explicit register of width <= b; then the least width is
    <= b), STALLED, or ROUND LIMIT.
Every cut is verified by the definition inside subspace_bound.find before it is used (for the starting cuts,
shatteredness is by the pairwise rule, S1 of check_shattered.py). The final UNSAT is the solver's (z3), with no proof
log: this is a computer-assisted result at the solver's word.
"""
import sys, os, json, time, z3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walklib import build
from subspace_bound import find
from pattern_width import query as exact_query
from z3shatter import shattered
CUTLOG = []
def _rank(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return len(piv)
def run(t, mode, b, max_rounds, cap=2000000, log=None):
    W = build(t, mode); plaq = W["plaq"]; nP = len(plaq); pidx = W["pidx"]; regions = sorted(W["regions"]); keys = W["keys"]
    s = z3.Solver(); cols = [z3.BitVec("c%d" % i, nP) for i in range(nP)]; flag = {}
    def kap(v):
        acc = z3.BitVecVal(0, nP)
        for i in range(nP):
            if v >> i & 1: acc = acc ^ cols[i]
        return acc
    for e in regions:
        flag[e] = z3.Bool("m%d" % e); s.add(flag[e] == (kap(e) == 0))
    for kd in keys:
        if kd: s.add(z3.Sum([z3.If(flag[e], c, 0) for e, c in kd.items()]) == 0)
    def add_cut(basis):
        els = []
        for m in range(1, 1 << len(basis)):
            a = 0
            for j in range(len(basis)):
                if m >> j & 1: a ^= basis[j]
            els.append(a)
        CUTLOG.append({"t": t, "mode": mode, "b": b, "basis_len": len(basis), "rank": _rank(basis), "els": len(els), "distinct_els": len(set(els)), "zero_in_els": 0 in els, "els_not_enclosed": sum(1 for a in els if a not in flag)})
        s.add(z3.Or([flag[a] if a in flag else kap(a) == 0 for a in els]))
    start = [X for X in shattered(plaq, b + 1) if len(X) == b + 1]
    start = []   # VARIANT: no starting cuts, so every cut comes from subspace_bound.find
    rounds = []; t0 = time.time()
    for rnd in range(max_rounds):
        r = s.check()
        if r == z3.unsat:
            return {"ending": "UNSAT", "rounds": len(rounds), "starting cuts": len(start), "cuts added": rounds, "seconds": round(time.time() - t0, 1)}
        if r != z3.sat: return {"ending": "SOLVER " + str(r), "rounds": len(rounds), "starting cuts": len(start), "cuts added": rounds}
        m = s.model(); cv = [m.eval(c, model_completion=True).as_long() for c in cols]
        def kv(e):
            acc = 0; i = 0
            while e:
                if e & 1: acc ^= cv[i]
                e >>= 1; i += 1
            return acc
        M = [e for e in regions if kv(e) == 0]; ms = set(M)
        viol = sum(1 for kd in keys if sum(c for e, c in kd.items() if e in ms) != 0)
        pat = [[list(plaq[i]) for i in range(nP) if e >> i & 1] for e in M]
        q = find(t, mode, pat, b + 1, cap)
        entry = {"round": rnd, "merged sets": len(M), "keys violated": viol, "certificate search": q["search"], "nodes": q["nodes"]}
        if log: print(json.dumps(entry), flush=True)
        if viol: return {"ending": "MODEL ERROR", "rounds": len(rounds), "cuts added": rounds + [entry]}
        if q["search"] == "found" and q["verified by the definition"]:
            basis = [sum(1 << pidx[tuple(p)] for p in e) for e in q["basis (as plaquette sets)"]]
            entry["cut basis"] = q["basis (as plaquette sets)"]; entry["pattern"] = pat; rounds.append(entry); add_cut(basis); continue
        entry["pattern"] = pat; rounds.append(entry)
        if q["search"].startswith("complete"):
            ex = exact_query(t, mode, b, pat)
            if ex["solver"] == "sat" and ex.get("merged sets equal the pattern") and ex.get("keys violated") == 0:
                return {"ending": "FOUND", "rounds": len(rounds), "starting cuts": len(start), "cuts added": rounds, "register": ex, "seconds": round(time.time() - t0, 1)}
            return {"ending": "STALLED (no certificate of dimension b+1 and exact query " + ex["solver"] + ")", "rounds": len(rounds), "starting cuts": len(start), "cuts added": rounds}
        return {"ending": "STALLED (certificate search cut off)", "rounds": len(rounds), "starting cuts": len(start), "cuts added": rounds}
    return {"ending": "ROUND LIMIT", "rounds": len(rounds), "starting cuts": len(start), "cuts added": rounds, "seconds": round(time.time() - t0, 1)}
if __name__ == "__main__":
    t = int(sys.argv[1]); mode = sys.argv[2]; b = int(sys.argv[3]); mr = int(sys.argv[4]); out = sys.argv[5]
    if os.path.exists(out): sys.exit("refuse to overwrite " + out)
    c1 = run(5, "vertex", 1, 50); c2 = run(5, "vertex", 2, 50)
    c0 = c1["ending"] == "UNSAT" and c2["ending"] == "FOUND"
    q = run(t, mode, b, mr, log=True)
    R = {"C0": {"result": "PASS" if c0 else "FAIL", "value": {"(5,vertex,1)": c1["ending"], "(5,vertex,2)": c2["ending"]}},
         "C1": {"result": "PASS" if q["ending"] == "UNSAT" else "FAIL", "value": q},
         "report": {"t": t, "mode": mode, "b": b, "z3": z3.get_version_string(),
                    "conclusion": ("every register giving the binomial %s law at every potential at t = %d has width >= %d" % (mode, t, b + 1)) if q["ending"] == "UNSAT" else q["ending"]}}
    with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
    print(json.dumps({"C0": R["C0"], "C1": R["C1"]["result"], "ending": q["ending"], "rounds": q.get("rounds"), "starting cuts": q.get("starting cuts"), "seconds": q.get("seconds"), "conclusion": R["report"]["conclusion"]}))
    with open(out + ".cutlog.json", "x") as fh: json.dump(CUTLOG, fh)
