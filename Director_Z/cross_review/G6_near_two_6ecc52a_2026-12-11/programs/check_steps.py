"""Own checks of three self-contained steps of G6's near_two.md (6ecc52a). Predicates fixed before the first run.
D(u) = 2k(k-1) log u - 4k log 2 - (1-k)^2 log|1-k|, k = u^2.
 E1 D(1/u) = D(u)/u^4 for u > 0, u != 1 (sympy, separately for u in (0,1) via u = 1/(1+s) and for u > 1 via u = 1+s;
    log arguments cancelled before comparing, the lesson of the Nano check).
 E2 for k in (0,1): d/dk [D(sqrt k)/k] = log k + (k^-2 - 1) log(1-k) (symbolic, k = 1/(1+s)); this is < 0 because both
    terms are negative (log k < 0; k^-2 - 1 > 0 and log(1-k) < 0), so no computation decides the sign. Limits of
    D(sqrt k)/k: +oo as k -> 0+, -4 log 2 as k -> 1- (sympy limit).
 E3 at u = 1, B = 4 - 2^p and delta = B^(2/p); for p = 2 + eps with eps < 0, delta - B has leading term
    2 log 2 * eps^2 log|eps|: limit of (delta - B - (eps^2 terms analytic))/(eps^2 log|eps|) -> 2 log 2. Checked as
    lim_{eps->0-} (B^(2/p) - B)/(eps^2 log(-eps)) = 2 log 2 (sympy limit; if sympy fails, the failure is kept).
 E4 signs: 9 log 3 - 12 log 2 > 0 and 9 log 3 - 24 log 2 < 0, by exact comparison 3^9 = 19683 > 2^12 = 4096 and
    3^9 < 2^24 = 16777216.
"""
import sys, json
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
s = sp.Symbol('s', positive=True)
def Dexpr(u):
    k = u**2
    inside = sp.factor(sp.cancel(1 - k))
    return 2*k*(k - 1)*sp.log(u) - 4*k*sp.log(2) - (1 - k)**2*sp.log(sp.Abs(inside))
def clean(e):
    for _ in range(3):
        e = e.replace(lambda x: isinstance(x, sp.log), lambda x: sp.log(sp.factor(sp.cancel(sp.powsimp(x.args[0], force=True)))))
        e = sp.expand_log(e, force=True)
    return sp.simplify(e)
r = []
for u in (1/(1 + s), 1 + s):
    r.append(clean(Dexpr(1/u) - Dexpr(u)/u**4))
R['E1'] = [str(x) for x in r]; R['E1_pass'] = all(x == 0 for x in r)
k = sp.Symbol('k', positive=True)
Dk = (2*k*(k - 1)*sp.log(k)/2 - 4*k*sp.log(2) - (1 - k)**2*sp.log(1 - k))/k
der = sp.diff(Dk, k)
target = sp.log(k) + (k**-2 - 1)*sp.log(1 - k)
d2 = clean((der - target).subs(k, 1/(1 + s)))
R['E2_identity'] = str(d2)
l0 = sp.limit(Dk, k, 0, '+'); l1 = sp.limit(Dk, k, 1, '-')
R['E2_limits'] = [str(l0), str(l1)]
R['E2_pass'] = bool(d2 == 0 and l0 == sp.oo and sp.simplify(l1 + 4*sp.log(2)) == 0)
e = sp.Symbol('e', negative=True)
p = 2 + e; B = 4 - 2**p
try:
    L = sp.limit((B**(2/p) - B)/(e**2*sp.log(-e)), e, 0, '-')
    R['E3_limit'] = str(L); R['E3_pass'] = bool(sp.simplify(L - 2*sp.log(2)) == 0)
except Exception as ex:
    R['E3_limit'] = 'error ' + type(ex).__name__; R['E3_pass'] = False
R['E4_pass'] = bool(3**9 > 2**12 and 3**9 < 2**24)
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R, indent=1))
