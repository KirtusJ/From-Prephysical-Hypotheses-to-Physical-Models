"""Exact instances for stipulated candidate Z3 Record Fork (Director Z5, 4 December 2026).

Kirtus Justus, Theoretical Physicist, Port Coquitlam, British Columbia, Canada.
Prepared with assistance from Claude (Anthropic). Not a claim about the world; a candidate is never an ontology.

Carrier C(n): the Hadamard-type signed walk on a ring of n sites. Vertices (x, d), x in Z_n, d in {+1,-1}.
From (x, d) there is one arc to (x+e, e) for each e in {+1,-1}; its gain is -1 exactly when d = -1 and e = -1,
else +1. A[(y,e),(x,d)] is that gain. Events: sets S of walks of length j from one start vertex;
v_S(y) = sum over walks of S ending at y of the product of gains. Rules: mu_p(S) = sum_y |v_S(y)|^p.

Predicates, fixed before the first run (each reports how many carriers/events qualify first):
  H0  (hypothesis, per carrier) A^T A = 2 I exactly (norm-preserving of degree two) and every vertex has
      in- and out-degree 2. Carriers failing H0 are reported and excluded from P1-P3.
  P1  Consistency under continuation with factor 2 holds for mu_2 on every event of length j <= J from (0,+1).
  P2  For p in {1, 3, 4} some event of length j <= J breaks consistency with every factor (exhibited as two
      events whose ratios mu_p(Ext S)/mu_p(S) differ, or mu_p(S)=0 < mu_p(Ext S)).
  P3  Sorkin third-order term I3 = 0 for mu_2 on every triple of pairwise disjoint non-empty events of length
      J3 from (0,+1); and some pair has a non-zero second-order term I2 (interference is present).
  P4  Record fork: on the record-extended carrier (each walk's full arc sequence kept as a record in the end
      vertex), mu_2(S) = |S| for every event of length j <= J (the square reduces to the count).
  P5  Trivial gains (all +1): the count mu(S) = |S| is consistent with factor 2 and mu_2 is NOT consistent
      (some event breaks it), on the same carrier graph.
Result file: z3_instances_result.json in the working directory; the program refuses to overwrite it.
Arguments: n_list (default 3,4,5,6), J (default 3), J3 (default 3). Record the full command line with the result.
"""
import itertools, json, os, sys
from fractions import Fraction

def carrier(n, signed=True):
    verts = [(x, d) for x in range(n) for d in (1, -1)]
    arcs = {}
    for (x, d) in verts:
        for e in (1, -1):
            g = -1 if (signed and d == -1 and e == -1) else 1
            arcs[((x, d), ((x + e) % n, e))] = g
    return verts, arcs

def hypothesis(n, verts, arcs):
    idx = {v: i for i, v in enumerate(verts)}
    m = len(verts)
    A = [[0] * m for _ in range(m)]
    for (u, w), g in arcs.items():
        A[idx[w]][idx[u]] = g
    ata = [[sum(A[k][i] * A[k][j] for k in range(m)) for j in range(m)] for i in range(m)]
    norm = all(ata[i][j] == (2 if i == j else 0) for i in range(m) for j in range(m))
    outd = all(sum(1 for (u, w) in arcs if u == v) == 2 for v in verts)
    ind = all(sum(1 for (u, w) in arcs if w == v) == 2 for v in verts)
    return norm and outd and ind

def walks(arcs, start, j):
    out = {}
    res = [((start,), 1)]
    for _ in range(j):
        nxt = []
        for path, g in res:
            for (u, w), a in arcs.items():
                if u == path[-1]:
                    nxt.append((path + (w,), g * a))
        res = nxt
    return res

def vec(S):
    v = {}
    for path, g in S:
        v[path[-1]] = v.get(path[-1], 0) + g
    return v

def mu(S, p):
    return sum(abs(c) ** p for c in vec(S).values())

def ext(arcs, S):
    out = []
    for path, g in S:
        for (u, w), a in arcs.items():
            if u == path[-1]:
                out.append((path + (w,), g * a))
    return out

def events(W):
    for r in range(1, len(W) + 1):
        for S in itertools.combinations(W, r):
            yield list(S)

def main():
    n_list = [int(a) for a in (sys.argv[1].split(",") if len(sys.argv) > 1 else "3,4,5,6".split(","))]
    J = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    J3 = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    out = "z3_instances_result.json"
    if os.path.exists(out):
        sys.exit("refusing to overwrite " + out)
    res = {"argv": sys.argv, "n_list": n_list, "J": J, "J3": J3, "carriers": {}}
    for n in n_list:
        verts, arcs = carrier(n)
        r = {"H0": hypothesis(n, verts, arcs)}
        if not r["H0"]:
            res["carriers"][n] = r; continue
        start = (0, 1)
        p1_ok, p1_n = True, 0
        ratios = {1: set(), 3: set(), 4: set()}; zero_break = {1: False, 3: False, 4: False}
        p4_ok, p4_n = True, 0
        for j in range(0, J + 1):
            for S in events(walks(arcs, start, j)):
                E = ext(arcs, S); p1_n += 1
                if mu(E, 2) != 2 * mu(S, 2): p1_ok = False
                for p in (1, 3, 4):
                    a, b = mu(S, p), mu(E, p)
                    if a == 0 and b > 0: zero_break[p] = True
                    elif a > 0: ratios[p].add(Fraction(b, a))
                # P4 record fork: end vertex replaced by the full path (distinct record per walk)
                rec = {}
                for path, g in S: rec[path] = rec.get(path, 0) + g
                p4_n += 1
                if sum(abs(c) ** 2 for c in rec.values()) != len(S): p4_ok = False
        r["P1"] = {"holds": p1_ok, "events": p1_n}
        r["P2"] = {str(p): {"breaks": len(ratios[p]) > 1 or zero_break[p], "distinct_ratios": sorted(str(x) for x in ratios[p])[:6]} for p in (1, 3, 4)}
        W = walks(arcs, start, J3)
        evs = list(events(W)); i3_max, i3_n, i2_nonzero = 0, 0, False
        evs_small = [e for e in evs if len(e) <= 2]
        for S1, S2 in itertools.combinations(evs_small, 2):
            if set(map(id, S1)) & set(map(id, S2)): continue
            if mu(S1 + S2, 2) - mu(S1, 2) - mu(S2, 2) != 0: i2_nonzero = True
        for S1, S2, S3 in itertools.combinations(evs_small, 3):
            ids = [set(map(id, s)) for s in (S1, S2, S3)]
            if ids[0] & ids[1] or ids[0] & ids[2] or ids[1] & ids[2]: continue
            i3 = (mu(S1 + S2 + S3, 2) - mu(S1 + S2, 2) - mu(S1 + S3, 2) - mu(S2 + S3, 2)
                  + mu(S1, 2) + mu(S2, 2) + mu(S3, 2))
            i3_n += 1; i3_max = max(i3_max, abs(i3))
        r["P3"] = {"I3_zero": i3_max == 0, "triples": i3_n, "I2_nonzero_somewhere": i2_nonzero}
        r["P4"] = {"holds": p4_ok, "events": p4_n}
        v0, a0 = carrier(n, signed=False)
        cnt_ok, sq_break = True, False
        for j in range(0, J + 1):
            for S in events(walks(a0, start, j)):
                E = ext(a0, S)
                if len(E) != 2 * len(S): cnt_ok = False
                if mu(E, 2) != 2 * mu(S, 2): sq_break = True
        r["P5"] = {"count_consistent": cnt_ok, "square_breaks": sq_break}
        res["carriers"][n] = r
    q = [c for c in res["carriers"].values() if c["H0"]]
    res["qualifying_carriers"] = len(q)
    res["all_predicates"] = bool(q) and all(c["P1"]["holds"] and all(v["breaks"] for v in c["P2"].values())
        and c["P3"]["I3_zero"] and c["P3"]["I2_nonzero_somewhere"] and c["P4"]["holds"]
        and c["P5"]["count_consistent"] and c["P5"]["square_breaks"] for c in q)
    with open(out, "x") as f: json.dump(res, f, indent=1, sort_keys=True); f.write("\n")
    print(json.dumps({k: res[k] for k in ("qualifying_carriers", "all_predicates")}))
    sys.exit(0 if res["all_predicates"] else 1)

if __name__ == "__main__":
    main()
