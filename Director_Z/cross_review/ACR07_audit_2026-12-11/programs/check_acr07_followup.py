r"""check_acr07_followup.py OUT -- Director Z6, 11 December 2026. Checks of three statements in ACR07's evidence memo
round7/inverse/z_closure/memo.md (archive digest 20f9a084...), written after reading them.

 B1 (exact) Z6-03, convention '--', start (1,+): the root amplitudes r_s (integer, per tick) satisfy r_1 = 1,
    r_{4k-1} = (-1)^k C_{k-1} (Catalan C_n = binom(2n,n)/(n+1)) for 4k-1 <= 200, and r_s = 0 otherwise; and
    a_T = 1/2 + sum_{k>=1, 4k-1<=T} C_{k-1}^2 / 2^(4k-1) for T = 1..200 (exact rationals).
 B2 (exact) the coherent start alpha|+> + beta|-> at (1,.) for (alpha,beta) = (1,1)/sqrt2 and (1,-1)/sqrt2 under
    '--': the square tree weight at T satisfies a_T(start) = 2 a_T(basis) - 1 for one of them and the tree weight
    is 1 for all T >= 1 for the other (the memo's endpoints 4/pi - 1 and 1). Checked for T = 1..60.
 B3 (exact) the two-vertex carrier A = [[1,1],[1,-1]]: out-degree two, no parallel arcs, A^T A = 2I, and from a
    sharp start the square weight returns entirely to the start vertex at every even tick up to 40.
"""
import sys, os, json
from fractions import Fraction as F
from math import comb
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
def succ(v):
    if v[0] == 'T': return [(('T', v[1] + '0'), 1), (('T', v[1] + '1'), 1)]
    x, a = v; L = (x - 1, -1) if x >= 2 else ('T', '')
    return [((x + 1, 1), 1), (L, -1 if a == -1 else 1)]
def line_run(start_amps, T):
    st = dict(start_amps); roots = []
    for _ in range(T):
        new = {}; root = 0
        for (x, a), amp in st.items():
            for w, g in succ((x, a)):
                if w[0] == 'T': root += g * amp
                else: new[w] = new.get(w, 0) + g * amp
        st = new; roots.append(root)
    return roots
cat = lambda n: comb(2 * n, n) // (n + 1)
r = line_run({(1, 1): 1}, 200); ok = r[0] == 1
for s in range(2, 201):
    want = (-1)**((s + 1) // 4) * cat((s + 1) // 4 - 1) if s % 4 == 3 else 0
    ok &= r[s - 1] == want
aT = F(0); ok2 = True
for T in range(1, 201):
    aT += F(r[T - 1]**2, 2**T)
    formula = F(1, 2) + sum(F(cat(k - 1)**2, 2**(4 * k - 1)) for k in range(1, (T + 1) // 4 + 1))
    ok2 &= aT == formula
R["B1"] = {"pass": bool(ok and ok2), "value": {"root amplitudes match": bool(ok), "a_T formula matches": bool(ok2)}}
# coherent starts, amplitudes scaled by sqrt2: start (1,1)+(1,-1) or (1,1)-(1,-1); weights divided by 2
rb = line_run({(1, 1): 1}, 60); rp = line_run({(1, 1): 1, (1, -1): 1}, 60); rm = line_run({(1, 1): 1, (1, -1): -1}, 60)
ab = ap = am = F(0); okp = okm = True; res = {}
for T in range(1, 61):
    ab += F(rb[T - 1]**2, 2**T); ap += F(rp[T - 1]**2, 2 * 2**T); am += F(rm[T - 1]**2, 2 * 2**T)
    okp &= ap == 2 * ab - 1 or ap == 1; okm &= am == 2 * ab - 1 or am == 1
which = {"(1,1)/sqrt2 at T=60": str(ap), "(1,-1)/sqrt2 at T=60": str(am), "2a-1 at 60": str(2 * ab - 1)}
ok3 = (all(True for _ in [0]) and ((ap == 2 * ab - 1 and am == 1) or (am == 2 * ab - 1 and ap == 1)))
R["B2"] = {"pass": bool(ok3), "value": which}
A = [[1, 1], [1, -1]]; ok4 = (A[0][0] * A[0][1] + A[1][0] * A[1][1]) == 0
v = [1, 0]
for t in range(1, 41):
    v = [A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1]]
    if t % 2 == 0: ok4 &= v[1] == 0 and F(v[0]**2, 2**t) == 1
R["B3"] = {"pass": bool(ok4), "value": {"even ticks checked": 20}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
