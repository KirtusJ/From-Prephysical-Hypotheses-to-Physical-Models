r"""check_extension.py OUT -- Director Z6, 11 December 2026.
Can a given b-bit register that gives the binomial POSITION law at horizon t be extended, inside the same b bits,
to one that gives the binomial VERTEX law at horizon t+1?  By Theorem B this holds iff for every end site x at time t
there is an offset c_x in F_2^b such that S_cross(x, d) = 0 for every class {d, -d}, where a cross pair (h ending
(x,+), h' ending (x,-)) is merged iff tag(h) xor tag(h') = c_x.  (The offset is kappa(t-1, x) up to the end-vertex
gauge of the prefix: two programs with the same flux at horizon t differ by a function of (x_t, a_t), which is this
offset.)  The sites decouple, so the test is |sites| x 2^b small sums and no solver is needed.

Written after Director G6 reported (rendezvous thread, 11 December 2026, as reported, his program not opened) that
for the deposited six-bit nine-step solution and the paper's constructive six-bit program "all 64 final offsets fail
at each of four sites". This is this side's own test of the same two prefixes, from Theorem B.

Registers tested:
 CONS(t): the run of the paper's Proposition 'every later horizon' (t-3 bits), tags as in satwidth.py / w8sat.py.
 DEP9   : the model filed by Director Z5, Director_Z/papers/write_only_records/checks/widths/r_t9_b6.json
          (field S2_model_kappa: one 6-bit value per plaquette; tag(h) = xor of kappa over plaquettes below the path).

Predicates, fixed before the first run:
 X0  controls on the inputs: CONS(8), CONS(9) and DEP9 give the position law (every position key sums to zero in
     integers) at their horizons; denominators reported.
 X1  known answer: CONS(8) (5 bits) has NO extension inside 5 bits (because w_V(9) = 6, decided by satwidth.py and
     by the DRAT runs on record); the program must report at least one site with no valid offset.
 X2  known answer: with one extra bit (b+1 bits, prefix tags unchanged) every site has a valid offset, namely any
     offset with the new bit set (Theorem B (B3)); tested for CONS(8), CONS(9), DEP9.
 X3  CONS(9) has no extension inside 6 bits: at least one site has no valid offset among the 64.
 X4  DEP9 has no extension inside 6 bits: at least one site has no valid offset among the 64.
 X5  Director G6's count: for each of CONS(9) and DEP9 the number of sites at which all 64 offsets fail is four.
     (Reported separately from X3, X4 so that a difference in the count is visible without touching them.)
"""
import sys, os, json
from itertools import product
from collections import defaultdict
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
HERE = os.path.dirname(os.path.abspath(__file__))
DEP = os.path.join(HERE, '..', '..', '..', 'papers', 'write_only_records', 'checks', 'widths', 'r_t9_b6.json')

def histories(T):
    plaq = [(s, y) for s in range(1, T - 1) for y in range(-(s - 1), s, 2)]
    H = []
    for w in product((1, -1), repeat=T):
        xs = [0]; a = 1; sg = 1
        for b in w:
            if a == -1 and b == -1: sg = -sg
            xs.append(xs[-1] + b); a = b
        n = defaultdict(int)
        for s in range(T): n[xs[s]] += 1
        phi = sum(1 << i for i, (s, y) in enumerate(plaq) if y < xs[s])
        H.append(dict(w=w, xs=xs, sg=sg, n=n, phi=phi, end=(xs[-1], w[-1])))
    return plaq, H
def cons_tag(w, T):
    x, a, c = 0, 1, 0
    for t, b in enumerate(w, 1):
        x += b; a = b
        if t == 2: c ^= int(x == 0) | (int(x == 0 and a == 1) << 1)
        if t == 3 and a == -1 and x != -1: c ^= 2
        if 5 <= t <= T - 1 and a == -1: c ^= 1 << (2 + t - 5)
    return c
def dkey(p, q, sites):
    d = tuple(p['n'][y] - q['n'][y] for y in sites)
    return max(d, tuple(-z for z in d))
def analyse(T, H, tag, bits):
    sites = sorted({y for h in H for y in h['n']})
    byv = defaultdict(list)
    for i, h in enumerate(H): byv[h['end']].append(i)
    # position law at horizon T: pairs with a common end vertex, keyed by end site
    pos = defaultdict(int); npairs = 0
    for v, L in byv.items():
        for a in range(len(L)):
            for b in range(a + 1, len(L)):
                i, j = L[a], L[b]; npairs += 1
                if tag[i] == tag[j]: pos[(v[0], dkey(H[i], H[j], sites))] += H[i]['sg'] * H[j]['sg']
    pos_ok = all(v == 0 for v in pos.values())
    # cross pairs per end site
    res = {}; ncross = 0
    for x in sorted({v[0] for v in byv}):
        Pl, Mi = byv.get((x, 1), []), byv.get((x, -1), [])
        if not Pl or not Mi: continue
        table = defaultdict(lambda: defaultdict(int))
        for i in Pl:
            for j in Mi:
                ncross += 1
                table[tag[i] ^ tag[j]][dkey(H[i], H[j], sites)] += H[i]['sg'] * H[j]['sg']
        valid = [c for c in range(1 << bits) if all(v == 0 for v in table.get(c, {}).values())]
        res[x] = {"cross pairs": len(Pl) * len(Mi), "offsets tried": 1 << bits, "valid offsets": len(valid),
                  "offsets with no merged cross pair": sum(1 for c in range(1 << bits) if c not in table)}
    return {"same-vertex pairs": npairs, "position law holds": pos_ok, "cross pairs": ncross, "sites": res,
            "sites with no valid offset": sorted(x for x, r in res.items() if r["valid offsets"] == 0)}
def extra_bit(T, H, tag, bits):
    """X2: with one more bit, offsets with the new bit set."""
    sites = sorted({y for h in H for y in h['n']})
    byv = defaultdict(list)
    for i, h in enumerate(H): byv[h['end']].append(i)
    ok = True; tested = 0
    for x in sorted({v[0] for v in byv}):
        Pl, Mi = byv.get((x, 1), []), byv.get((x, -1), [])
        if not Pl or not Mi: continue
        diffs = {tag[i] ^ tag[j] for i in Pl for j in Mi}
        for c in range(1 << bits, 1 << (bits + 1)):   # new bit set
            tested += 1
            if c in diffs: ok = False   # prefix tags have the new bit 0, so no cross pair can be merged
    return {"offsets tested": tested, "all valid": ok}

R = {}
plaq8, H8 = histories(8); tag8 = [cons_tag(h['w'], 8) for h in H8]
plaq9, H9 = histories(9); tag9 = [cons_tag(h['w'], 9) for h in H9]
dep = json.load(open(DEP)); kv = dep['S2_model_kappa']
assert dep['argv'][:2] == ['9', '6'] and len(kv) == len(plaq9)
tagd = []
for h in H9:
    c = 0
    for p in range(len(plaq9)):
        if h['phi'] >> p & 1: c ^= kv[p]
    tagd.append(c)
a8 = analyse(8, H8, tag8, 5); a9 = analyse(9, H9, tag9, 6); ad = analyse(9, H9, tagd, 6)
R['X0'] = {"pass": a8["position law holds"] and a9["position law holds"] and ad["position law holds"],
           "value": {"CONS(8)": [a8["same-vertex pairs"], max(tag8) < 32], "CONS(9)": [a9["same-vertex pairs"], max(tag9) < 64], "DEP9": [ad["same-vertex pairs"], max(tagd) < 64]}}
R['X1'] = {"pass": len(a8["sites with no valid offset"]) >= 1, "value": a8}
e8, e9, ed = extra_bit(8, H8, tag8, 5), extra_bit(9, H9, tag9, 6), extra_bit(9, H9, tagd, 6)
R['X2'] = {"pass": e8["all valid"] and e9["all valid"] and ed["all valid"], "value": {"CONS(8)": e8, "CONS(9)": e9, "DEP9": ed}}
R['X3'] = {"pass": len(a9["sites with no valid offset"]) >= 1, "value": a9}
R['X4'] = {"pass": len(ad["sites with no valid offset"]) >= 1, "value": ad}
R['X5'] = {"pass": len(a9["sites with no valid offset"]) == 4 and len(ad["sites with no valid offset"]) == 4,
           "value": {"CONS(9)": a9["sites with no valid offset"], "DEP9": ad["sites with no valid offset"]}}
R['summary'] = {"predicates": 6, "passed": sum(1 for k in ('X0', 'X1', 'X2', 'X3', 'X4', 'X5') if R[k]["pass"]), "failed": [k for k in ('X0', 'X1', 'X2', 'X3', 'X4', 'X5') if not R[k]["pass"]]}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R['summary']))
for nm, a in (("CONS(8)", a8), ("CONS(9)", a9), ("DEP9", ad)):
    print(nm, "no valid offset at sites", a["sites with no valid offset"], "| valid offsets per site", {x: r["valid offsets"] for x, r in a["sites"].items()})
