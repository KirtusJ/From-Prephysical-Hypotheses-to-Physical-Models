"""Z6-01, Computation F: is there a register of width r whose merged enclosed sets are exactly a given pattern?

Usage: python3 pattern_width.py <t> <vertex|position> <r> <pattern.json> <new result.json>   (refuses to overwrite)
  pattern.json: a JSON list of enclosed sets, each a list of plaquettes [s, y]; or a result file of z3shatter.py
  (its F2.value["merged sets"] is used).

Query: columns c_i in F_2^r for the plaquettes, with XOR of the columns of e equal to 0 for every e in the pattern and
nonzero for every other enclosed set of horizon t. SAT gives a register of width r with exactly this merged pattern;
the model is then checked outside the solver: (1) its merged enclosed sets, recomputed from the columns, are exactly the
pattern; (2) every key of the stated law sums to zero over them; (3) the rank of the column matrix (the true width).

Predicates, fixed before the first run.
H1  Control: at t = 5 the pattern {{(3,0)}} has a register of width 2 and none of width 1 (paper: least width 2).
H2  The query at (t, r) is SAT and the model passes checks (1) and (2). (UNSAT is a FAIL of H2 and is kept; it says
    that this pattern needs more than r bits, nothing about other patterns.)
"""
import sys, os, json, time, z3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walklib import build
def query(t, mode, r, pattern, timeout_ms=None):
    W = build(t, mode); plaq = W["plaq"]; nP = len(plaq); pidx = W["pidx"]; regions = sorted(W["regions"]); keys = W["keys"]
    M = {sum(1 << pidx[tuple(p)] for p in e) for e in pattern}
    assert all(e in W["regions"] for e in M)
    s = z3.Solver()
    if timeout_ms: s.set("timeout", timeout_ms)
    cols = [z3.BitVec("c%d" % i, r) for i in range(nP)]
    for e in regions:
        acc = z3.BitVecVal(0, r)
        for i in range(nP):
            if e >> i & 1: acc = acc ^ cols[i]
        s.add(acc == 0 if e in M else acc != 0)
    t0 = time.time(); res = s.check(); info = {"solver": str(res), "seconds": round(time.time() - t0, 1), "r": r, "pattern size": len(M), "enclosed sets": len(regions)}
    if res == z3.sat:
        m = s.model(); cv = [m.eval(c, model_completion=True).as_long() for c in cols]
        merged = set()
        for e in regions:
            acc = 0
            for i in range(nP):
                if e >> i & 1: acc ^= cv[i]
            if acc == 0: merged.add(e)
        basis = []
        for v in cv:
            for b in basis: v = min(v, v ^ b)
            if v: basis.append(v)
        info["merged sets equal the pattern"] = merged == M
        info["keys violated"] = sum(1 for kd in keys if sum(c for e, c in kd.items() if e in merged) != 0)
        info["keys"] = len(keys); info["rank of the column matrix"] = len(basis)
        info["columns (plaquette, value)"] = [[list(plaq[i]), cv[i]] for i in range(nP)]
    return info
if __name__ == "__main__":
    t = int(sys.argv[1]); mode = sys.argv[2]; r = int(sys.argv[3]); pf = sys.argv[4]; out = sys.argv[5]
    if os.path.exists(out): sys.exit("refuse to overwrite " + out)
    P = json.load(open(pf))
    if isinstance(P, dict): P = P["F2"]["value"]["merged sets"]
    c1 = query(5, "vertex", 2, [[[3, 0]]]); c2 = query(5, "vertex", 1, [[[3, 0]]])
    h1 = c1["solver"] == "sat" and c1["merged sets equal the pattern"] and c1["keys violated"] == 0 and c2["solver"] == "unsat"
    q = query(t, mode, r, P)
    h2 = q["solver"] == "sat" and q.get("merged sets equal the pattern") and q.get("keys violated") == 0
    R = {"H1": {"result": "PASS" if h1 else "FAIL", "value": {"width 2": {k: v for k, v in c1.items() if k != "columns (plaquette, value)"}, "width 1": c2}},
         "H2": {"result": "PASS" if h2 else "FAIL", "value": q}, "report": {"t": t, "mode": mode, "r": r, "pattern file": pf, "z3": z3.get_version_string()}}
    with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
    print(json.dumps({"H1": R["H1"]["result"], "H2": R["H2"]["result"], **{k: v for k, v in q.items() if k != "columns (plaquette, value)"}}))
