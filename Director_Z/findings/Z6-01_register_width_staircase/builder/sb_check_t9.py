"""sb_check_t9.py -- recheck of the reported 'SB = 5' for the t=9 pattern M0.
Predicates fixed before run: S1 list every shattered X (by definition) with |X| - dim(span(M0) & F^X) >= 6;
S2 for each, re-verify from scratch that all 2^|X|-1 nonempty subsets are enclosed sets and count the
elements of span(M0) (not just M0) inside F^X; S3 value restricted to X in {Z, mirror Z, Z+, mirror Z+}."""
import json, z601b as Z
from run_t9_pattern import M0p
T = 9
P, idx, pairs = Z.setting(T); nP = len(P); EE = {p[0] for p in pairs}
M0 = [sum(1 << idx[p] for p in m) for m in M0p]; V = Z.span(M0)
shat = Z.shattered_sets(nP, EE)
def val(X): 
    c = sum(1 for v in V if v & ~X == 0); d = c.bit_length()-1; assert 1 << d == c
    return bin(X).count('1') - d
def subsets_ok(X):
    bits = [i for i in range(nP) if X >> i & 1]
    return all(sum(1 << bits[j] for j in range(len(bits)) if k >> j & 1) in EE for k in range(1, 1 << len(bits)))
hist = {}
for X in shat: hist[val(X)] = hist.get(val(X), 0) + 1
six = [X for X in shat if val(X) >= 6]
toP = lambda v: [P[i] for i in range(nP) if v >> i & 1]
mk = lambda L: sum(1 << idx[p] for p in L)
Zs = mk([(s, 1 if s % 2 == 0 else 0) for s in range(1, 8)]); Zm = mk([(s, -1 if s % 2 == 0 else 0) for s in range(1, 8)])
Zp = mk([(s, 1 + (s % 2)) for s in range(2, 8)]); Zpm = mk([(s, -1 - (s % 2)) for s in range(2, 8)])
R = dict(n_shattered=len(shat), hist_value=dict(sorted(hist.items())), n_value_ge6=len(six),
         all_reverified=all(subsets_ok(X) for X in six),
         examples=[dict(X=toP(X), size=bin(X).count('1'), value=val(X)) for X in six[:6]],
         staircases=dict(Z=val(Zs), Zmirror=val(Zm), Zplus=val(Zp), Zplus_mirror=val(Zpm),
                         all_shattered=all(subsets_ok(X) for X in (Zs, Zm, Zp, Zpm))))
open("sb_check_t9.json", "x").write(json.dumps(R, indent=1)); print(json.dumps(R, indent=1))
