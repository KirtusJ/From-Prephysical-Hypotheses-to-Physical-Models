"""CONTROL (answered before anything else).
Question: horizon t=4, a_0=+1. (a) number of unordered pairs of distinct histories with a
common end vertex (x_4,a_4); (b) how many of those enclose exactly one plaquette.
Definitions used (from STATEMENT.md Setting only): history h=(a_1..a_t), x_s=x_{s-1}+a_s, x_0=0;
plaquettes (s,y), 1<=s<=t-2, |y|<=s-1, y=s-1 mod 2; enclose iff y strictly between x_s and x'_s.
Hand prediction written BEFORE the first run: (a) 12, (b) 8.
Predicate C1: program (a) == 12.  Predicate C2: program (b) == 8.
Usage: python3 control.py OUTFILE   (refuses to overwrite OUTFILE)
"""
import sys, itertools
out = open(sys.argv[1], 'x')
T = 4
P = [(s, y) for s in range(1, T-1) for y in range(-(s-1), s) if (y-(s-1)) % 2 == 0]
def path(h):
    xs = [0]
    for a in h: xs.append(xs[-1]+a)
    return xs
groups = {}
for h in itertools.product((1, -1), repeat=T):
    groups.setdefault((path(h)[-1], h[-1]), []).append(h)
npairs = 0; hist = {}
for v, hs in sorted(groups.items()):
    for h, g in itertools.combinations(hs, 2):
        xh, xg = path(h), path(g)
        E = [(s, y) for (s, y) in P if min(xh[s], xg[s]) < y < max(xh[s], xg[s])]
        npairs += 1; hist[len(E)] = hist.get(len(E), 0)+1
lines = ["command: " + " ".join(sys.argv), f"plaquettes at t=4: {P}",
         f"end vertices: { {str(v): len(hs) for v, hs in sorted(groups.items())} }",
         f"(a) pairs with common end vertex: {npairs}", f"histogram of |E|: {sorted(hist.items())}",
         f"(b) pairs enclosing exactly one plaquette: {hist.get(1,0)}",
         f"C1 {'PASS' if npairs==12 else 'FAIL'}", f"C2 {'PASS' if hist.get(1,0)==8 else 'FAIL'}"]
out.write("\n".join(lines)+"\n"); print("\n".join(lines))
