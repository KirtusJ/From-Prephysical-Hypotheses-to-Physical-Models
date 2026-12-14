"""Z6-01, Computation C: solver cross-check of Computation B, and the search for a counterexample.

Usage: python3 z3check.py <t> <vertex|position> <new result.json>     (refuses to overwrite)

Encoding. A register is a linear map kappa: F_2^P -> F_2^r with r = |P| columns (any subspace L of F_2^P is the kernel
of such a map, so nothing is lost by r = |P|). Column i is a bit vector c_i of width r. An enclosed set e is merged iff
XOR of c_i over i in e is 0. For every key the coefficients of the merged enclosed sets sum to 0 (binomial law at every
potential, paper B5 criterion). Query: some nonempty subset of Z+ is merged.

Predicates, fixed before the first run.
D1  Control: the constraint system without the query is satisfiable (the injective register merges nothing).
D2  Control at t = 5: the query "the enclosed set {(3,0)} is merged" is satisfiable (the paper's W5 register), and the
    model returned satisfies every key when checked outside the solver. At other t this predicate is reported N/A.
D3  The query "some nonempty subset of Z+ is merged" is UNSAT.
    When D3 fails with SAT, the model's merged sets are written to the result, checked outside the solver against every
    key (reported), and the failure is kept: it is a counterexample to the staircase hypothesis at that t and law.
"""
import sys, os, json, time, z3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walklib import build, zplus, subsets
t = int(sys.argv[1]); mode = sys.argv[2]; out = sys.argv[3]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
W = build(t, mode); plaq = W["plaq"]; nP = len(plaq); regions = sorted(W["regions"]); keys = W["keys"]
def name(e): return [list(plaq[i]) for i in range(nP) if e >> i & 1]
def solver():
    s = z3.Solver(); cols = [z3.BitVec("c%d" % i, nP) for i in range(nP)]; flag = {}
    for e in regions:
        acc = z3.BitVecVal(0, nP)
        for i in range(nP):
            if e >> i & 1: acc = acc ^ cols[i]
        flag[e] = z3.Bool("m%d" % e); s.add(flag[e] == (acc == 0))
    for kd in keys:
        if kd: s.add(z3.Sum([z3.If(flag[e], c, 0) for e, c in kd.items()]) == 0)
    return s, cols, flag
def check_model(m, cols):
    cv = [m.eval(c, model_completion=True).as_long() for c in cols]
    merged = []
    for e in regions:
        acc = 0
        for i in range(nP):
            if e >> i & 1: acc ^= cv[i]
        if acc == 0: merged.append(e)
    ms = set(merged)
    bad = sum(1 for kd in keys if sum(c for e, c in kd.items() if e in ms) != 0)
    return merged, bad
R = {}; t0 = time.time()
s, cols, flag = solver(); r1 = s.check()
R["D1"] = {"result": "PASS" if r1 == z3.sat else "FAIL", "value": str(r1)}
if t == 5:
    s, cols, flag = solver(); e30 = 1 << W["pidx"][(3, 0)]; s.add(flag[e30]); r2 = s.check()
    if r2 == z3.sat:
        merged, bad = check_model(s.model(), cols)
        R["D2"] = {"result": "PASS" if bad == 0 and e30 in merged else "FAIL", "value": {"solver": "sat", "merged sets": [name(e) for e in merged], "keys violated": bad}}
    else: R["D2"] = {"result": "FAIL", "value": str(r2)}
else: R["D2"] = {"result": "N/A", "value": "control defined at t = 5 only"}
s, cols, flag = solver(); zs = subsets(zplus(t, W["pidx"])); assert all(e in W["regions"] for e in zs)
s.add(z3.Or([flag[e] for e in zs])); t1 = time.time(); r3 = s.check()
v = {"solver": str(r3), "subsets of Z+": len(zs), "seconds": round(time.time() - t1, 1)}
if r3 == z3.sat:
    merged, bad = check_model(s.model(), cols)
    v["counterexample: merged sets"] = [name(e) for e in merged]; v["keys violated (checked outside the solver)"] = bad
    v["merged subsets of Z+"] = [name(e) for e in merged if e in set(zs)]
R["D3"] = {"result": "PASS" if r3 == z3.unsat else "FAIL", "value": v}
R["report"] = {"t": t, "mode": mode, "plaquettes": nP, "enclosed sets": len(regions), "keys": len(keys), "pairs": W["pairs"], "z3": z3.get_version_string(), "seconds": round(time.time() - t0, 1)}
with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
print(json.dumps(R, sort_keys=True)[:1200])
