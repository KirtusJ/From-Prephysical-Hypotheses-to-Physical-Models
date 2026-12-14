"""Sensitivity of the endings to ONE flipped key coefficient in cegar's own key table (find and pattern_width keep the true table).
Usage: python3 sweep.py <new out.json>.  Also re-checks the FOUND register of ctl_t6_b3.json (columns < 2^b, kernel, keys)."""
import sys, os, json, collections
out = sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite")
import cegar, walklib
orig = walklib.build
def with_flip(t, mode, ki, e):
    def patched(tt, mm):
        W = orig(tt, mm)
        if (tt, mm) == (t, mode):
            W = dict(W); ks = [dict(k) for k in W["keys"]]; ks[ki][e] = -ks[ki][e]; W["keys"] = ks
        return W
    return patched
def ending(*a):
    try: return cegar.run(*a)["ending"].split(" (")[0]
    except Exception as ex: return "EXCEPTION " + type(ex).__name__
R = {}
for (t, b_lo, b_hi) in [(5, 1, 2), (6, 2, 3)]:
    W = orig(t, "vertex"); ent = [(ki, e) for ki, kd in enumerate(W["keys"]) for e in sorted(kd)]
    dist = collections.Counter(); changed = 0; noop = 0; changed_real = 0; real = 0
    for ki, e in ent:
        single = len(W["keys"][ki]) == 1; noop += single; real += (not single)
        cegar.build = with_flip(t, "vertex", ki, e)
        pair = (ending(t, "vertex", b_lo, 50), ending(t, "vertex", b_hi, 50))
        dist[" / ".join(pair)] += 1
        if pair != ("UNSAT", "FOUND"): changed += 1; changed_real += (not single)
    cegar.build = orig
    R["t=%d vertex" % t] = {"coefficients flipped one at a time": len(ent), "of which in one-entry keys (flip is a no-op by construction)": noop,
                            "flips that changed the pair of endings (b=%d, b=%d) from UNSAT / FOUND" % (b_lo, b_hi): changed,
                            "same, among flips in keys with >= 2 entries": [changed_real, real], "endings (b_lo / b_hi): count": dict(dist)}
d = json.load(open("ctl_t6_b3.json"))["C1"]["value"]["register"]; W = orig(6, "vertex"); cols = [c for _, c in d["columns (plaquette, value)"]]
def kap(e):
    a = 0; i = 0
    while e:
        if e & 1: a ^= cols[i]
        e >>= 1; i += 1
    return a
ms = {e for e in W["regions"] if kap(e) == 0}
R["FOUND register of ctl_t6_b3.json re-read"] = {"columns": len(cols), "all column values < 2^3": all(0 <= c < 8 for c in cols), "merged enclosed sets": len(ms),
    "keys violated / keys (walklib table, equal to my brute force at t=6 by B1)": [sum(1 for kd in W["keys"] if sum(c for e, c in kd.items() if e in ms) != 0), len(W["keys"])]}
with open(out, "x") as fh: json.dump(R, fh, indent=1)
print(json.dumps(R, indent=1))
