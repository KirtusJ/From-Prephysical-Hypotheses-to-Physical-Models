"""Readback of four results in Director G6's check-in on pull request 321
(comment of 11 December 2026, packet at commit 62500480). Written from the
check-in text; G6's programs were run separately and are not imported.

Usage: python3 check_g6_readback.py <new result.json>   (refuses to overwrite)

Predicates, fixed before the first run. Exact arithmetic throughout.

G1a  Finite Gibbs weights w_s = p_s exp(beta h M_s): d<M>/dh = beta Var(M), symbolically, 4 states.
G1b  M in {-1,0,1}, uniform, beta=1: <M^2> has zero slope at h=0, equals 2/3 at 0 and 5/7 at h=log 2.
G1c  Uniform microstates with M=(-1,1) and M=(-2,0,0,0,0,0,0,2): chi(0)=1 for both; <M> at h=log 2 is 3/5 and 30/41.
G3a  Laminate of ACR03 H1 (eps 2 and 8, equal thickness, phi(0)=0, phi(1)=-1, N periods), with the
     period started a fraction s of a period into the low layer, s in {0,1/8,1/4,3/8,1/2} and the same
     for the high layer: sup|phi+x| computed exactly for N=1..5. Expected: 3/(10N) at s=0 (cut at an
     interface), 3/(20N) at s=1/4 (cut mid-layer), and for every cut between 3/(20N) and 3/(10N).
G3b  For every cut: eps_normal=16/5, energy 8/5, int|E-1|^2 = 9/25.
G3c  Control: the report's own form (cut at an interface, low layer first) is the s=0 case of this
     program and reproduces predicate H1b of check_acr03.py.
G4a  Three spins, P proportional to (1+kappa s1 s2 s3) exp(sum h_i s_i): at h1=h2=0,
     d<s1>/dh2 = kappa tanh(h3), symbolically by the eight-state sum.
G4b  At tanh h3 = 1/2: slopes 0 (kappa=0) and 1/4 (kappa=1/2). At h=0 the covariance matrix is the identity for both.
"""
import sys, os, json
import sympy as sp
from itertools import product
out = sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
R = {}
def rec(k, ok, val=None): R[k] = {"result": "PASS" if bool(ok) else "FAIL", "value": str(val)}
Q = sp.Rational
h, b = sp.symbols('h beta', positive=True)

# G1a
p = sp.symbols('p0:4', positive=True); M = sp.symbols('M0:4', real=True)
Z = sum(p[i]*sp.exp(b*h*M[i]) for i in range(4))
m1 = sum(M[i]*p[i]*sp.exp(b*h*M[i]) for i in range(4))/Z
m2 = sum(M[i]**2*p[i]*sp.exp(b*h*M[i]) for i in range(4))/Z
rec("G1a", sp.simplify(sp.diff(m1, h) - b*(m2 - m1**2)) == 0)
# G1b
def mean(vals, f, hv):
    w = [sp.exp(hv*v) for v in vals]
    return sp.simplify(sum(f(v)*wi for v, wi in zip(vals, w))/sum(w))
hh = sp.symbols('hh', real=True)
sq = mean([-1, 0, 1], lambda v: v*v, hh)
rec("G1b", sp.simplify(sp.diff(sq, hh).subs(hh, 0)) == 0 and sp.simplify(sq.subs(hh, 0) - Q(2, 3)) == 0
    and sp.simplify(sq.subs(hh, sp.log(2)) - Q(5, 7)) == 0, (sq.subs(hh, 0), sp.simplify(sq.subs(hh, sp.log(2)))))
# G1c
res = []
for vals in ([-1, 1], [-2, 0, 0, 0, 0, 0, 0, 2]):
    mm = mean(vals, lambda v: v, hh)
    res.append((sp.simplify(sp.diff(mm, hh).subs(hh, 0)), sp.simplify(mm.subs(hh, sp.log(2)))))
rec("G1c", res == [(1, Q(3, 5)), (1, Q(30, 41))], res)

# G3
def lam(first, s, N):
    """first: 'lo' or 'hi' layer in which the period starts, a fraction s of a period into it."""
    eps = {'lo': 2, 'hi': 8}; other = {'lo': 'hi', 'hi': 'lo'}
    half = Q(1, 2)
    period = [(first, half - s), (other[first], half)] + ([(first, s)] if s != 0 else [])
    layers = [(e, t/N) for _ in range(N) for e, t in period]
    D = 1/sum(t/eps[e] for e, t in layers)
    dev = 0; mx = 0; U = 0; l2 = 0
    for e, t in layers:
        E = D/eps[e]
        dev += -(E - 1)*t; mx = max(mx, abs(dev))
        U += Q(1, 2)*t*eps[e]*E**2; l2 += t*(E - 1)**2
    return D, U, l2, mx, dev
sup = {}; okb = True
for first in ('lo', 'hi'):
    for s in (0, Q(1, 8), Q(1, 4), Q(3, 8), Q(1, 2)):
        for N in range(1, 6):
            D, U, l2, mx, dev = lam(first, s, N)
            sup[(first, str(s), N)] = mx
            if (D, U, l2, dev) != (Q(16, 5), Q(8, 5), Q(9, 25), 0): okb = False
oka = all(sup[('lo', '0', N)] == Q(3, 10*N) and sup[('lo', '1/4', N)] == Q(3, 20*N) and sup[('hi', '1/4', N)] == Q(3, 20*N)
          for N in range(1, 6)) and all(Q(3, 20*k[2]) <= v <= Q(3, 10*k[2]) for k, v in sup.items())
rec("G3a", oka, {f"{k[0]},{k[1]}": str(v) for k, v in sup.items() if k[2] == 1})
rec("G3b", okb)
rec("G3c", all(sup[('lo', '0', N)] == Q(3, 10*N) for N in range(1, 6)))

# G4
kap = sp.symbols('kappa', real=True); h1, h2, h3 = sp.symbols('h1 h2 h3', real=True)
states = list(product((-1, 1), repeat=3))
w = {s: (1 + kap*s[0]*s[1]*s[2])*sp.exp(h1*s[0] + h2*s[1] + h3*s[2]) for s in states}
Zs = sum(w.values())
ex = lambda f: sum(f(s)*w[s] for s in states)/Zs
slope = sp.simplify(sp.diff(ex(lambda s: s[0]), h2).subs({h1: 0, h2: 0}))
rec("G4a", sp.simplify(slope.rewrite(sp.exp) - (kap*sp.tanh(h3)).rewrite(sp.exp)) == 0, slope)
h3v = sp.atanh(Q(1, 2))
vals = [sp.simplify(slope.subs({kap: kv, h3: h3v})) for kv in (0, Q(1, 2))]
covs = []
for kv in (0, Q(1, 2)):
    sub = {kap: kv, h1: 0, h2: 0, h3: 0}
    C = sp.Matrix(3, 3, lambda i, j: sp.simplify((ex(lambda s: s[i]*s[j]) - ex(lambda s: s[i])*ex(lambda s: s[j])).subs(sub)))
    covs.append(C == sp.eye(3))
rec("G4b", vals == [0, Q(1, 4)] and all(covs), (vals, covs))

with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
fails = [k for k, v in R.items() if v["result"] != "PASS"]
print(len(R), "predicates;", len(R) - len(fails), "PASS;", len(fails), "FAIL", fails)
for k in sorted(R): print(k, R[k])
