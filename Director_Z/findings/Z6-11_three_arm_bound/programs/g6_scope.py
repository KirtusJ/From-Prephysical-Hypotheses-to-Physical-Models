"""Replay of G6's scope correction (PR 321, 7627935568) and calibration result (7628011025, z6_comparison.md at 400d156,
not read; only the comment text). Predicates fixed before the first run. Exact unless marked.
G6's single-mark rule: arms with definite real signed strengths x_i in one record class; balanced pair read
K_ij = 2 x_i x_j / (x_i^2 + x_j^2) (= the square on real amplitudes); geometric contrast C_ij = s_i s_j.
 S1  x = (1,-2,4): K = (-4/5, -4/5, 8/17), sum -96/85 < -1; geometric C sum = -1.
 S2  source drawing (-2,1,1), (1,-2,1), (1,1,-2) uniformly: each arm's mean power is 2 (equal); pooled
     K_ij = (sum W+ - sum W-)/(sum W+ + sum W-) = -1/2 for every pair (sum -3/2).
 S3  fixed ratios (1, r, r^2), signs (+,-,+), r the root > 1 of r^3 = r^2 + r + 1: -sum K = 4r/(1+r^2) - 2r^2/(1+r^4)
     equals 1.1348844977362459 to the printed 16 decimals (exact half-unit window, 60-digit evaluation), and r is a
     stationary point of f(r) = 4r/(1+r^2) - 2r^2/(1+r^4) (f'(r) reduced modulo r^3 - r^2 - r - 1 is 0).
 S4  (float exploration, not exact) a grid over log-ratios in [-4,4]^2 step 0.01 for all 8 sign patterns finds no
     value of -sum K above the S3 value + 1e-9. Basis of 1e-9: grid points are evaluated in double precision.
 S5  four-sign Fourier read: |(F3/sqrt3) diag(s) (F3/sqrt3) e_0|^2 at port 1 for s in (+++),(+--),(-+-),(--+) is
     (0, 4/9, 4/9, 4/9) (square), and the count weight at every port is 1/3. Printed before judging.
 S6  G6's random source of S2 (normalized by 1/sqrt6), sent into diag(s) then F3/sqrt3 and read at port 1, pooled
     over the three sources: (0, 4/9, 4/9, 4/9) as G6 states.
"""
import sys, json, itertools, math
import sympy as sp
import mpmath as mp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
def K(a, b): return sp.Rational(2*a*b, a*a + b*b)
x = (1, -2, 4); Ks = [K(x[0], x[1]), K(x[1], x[2]), K(x[0], x[2])]
R['S1_K'] = [str(k) for k in Ks]
R['S1'] = bool(sum(Ks) == sp.Rational(-96, 85) and sum(sp.sign(x[i]*x[j]) for i, j in [(0, 1), (1, 2), (0, 2)]) == -1)
src = [(-2, 1, 1), (1, -2, 1), (1, 1, -2)]
mp_ = [sp.Rational(sum(s[i]**2 for s in src), 3) for i in range(3)]
pooled = []
for i, j in [(0, 1), (1, 2), (0, 2)]:
    Wp = sum((s[i] + s[j])**2 for s in src); Wm = sum((s[i] - s[j])**2 for s in src)
    pooled.append(sp.Rational(Wp - Wm, Wp + Wm))
R['S2_meanpowers'] = [str(m) for m in mp_]; R['S2_pooled'] = [str(k) for k in pooled]
R['S2'] = bool(len(set(mp_)) == 1 and all(k == sp.Rational(-1, 2) for k in pooled))
r = sp.Symbol('r', positive=True)
f = 4*r/(1 + r**2) - 2*r**2/(1 + r**4)
num = sp.numer(sp.together(sp.diff(f, r)))
rem = sp.rem(sp.Poly(num, r), sp.Poly(r**3 - r**2 - r - 1, r))
mp.mp.dps = 60
rr = mp.findroot(lambda t: t**3 - t**2 - t - 1, 1.8)
val = 4*rr/(1 + rr**2) - 2*rr**2/(1 + rr**4)
q = mp.mpf('1.1348844977362459'); h = mp.mpf(10)**-16/2
R['S3_value'] = mp.nstr(val, 25); R['S3_rem'] = str(rem.as_expr())
R['S3'] = bool(abs(val - q) <= h and rem.is_zero)
best = -9.0; arg = None
grid = [i/100 for i in range(-400, 401)]
for s in itertools.product([1, -1], repeat=3):
    for lb in grid:
        for lc in grid:
            a, b, c = s[0], s[1]*math.exp(lb), s[2]*math.exp(lc)
            v = -(2*a*b/(a*a + b*b) + 2*b*c/(b*b + c*c) + 2*a*c/(a*a + c*c))
            if v > best: best, arg = v, (s, lb, lc)
R['S4_best'] = [best, str(arg)]; R['S4'] = bool(best <= float(val) + 1e-9)
w = sp.exp(2*sp.pi*sp.I/3); F = sp.Matrix(3, 3, lambda j, k: w**(j*k))/sp.sqrt(3)
sets = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
def rate(vec, s, port=1):
    out_ = F*sp.diag(*s)*vec
    return sp.nsimplify(sp.simplify(sp.expand_complex(out_[port]*sp.conjugate(out_[port]))))
e0 = sp.Matrix([1, 0, 0])
sq = [rate(F*e0, s) for s in sets]
R['S5_rates'] = [str(v) for v in sq]
R['S5'] = bool(sq == [0, sp.Rational(4, 9), sp.Rational(4, 9), sp.Rational(4, 9)])
pooledF = [sp.nsimplify(sum(rate(sp.Matrix(sv)/sp.sqrt(6), s) for sv in src)/3) for s in sets]
R['S6_rates'] = [str(v) for v in pooledF]
R['S6'] = bool(pooledF == [0, sp.Rational(4, 9), sp.Rational(4, 9), sp.Rational(4, 9)])
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R, indent=1))
