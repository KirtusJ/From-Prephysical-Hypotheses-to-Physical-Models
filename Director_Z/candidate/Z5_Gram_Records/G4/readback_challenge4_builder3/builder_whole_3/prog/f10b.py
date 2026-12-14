"""F10 builder program 2 (written after run1; predicates fixed before its first run).
Model: per-lambda port-normalised hidden sign with arbitrary real strengths, n = 3,
K_ij = 2 x_i x_j / (x_i^2 + x_j^2), i.e. sech(log|x_i| - log|x_j|) times sign product.
Q1 (exact, sympy): h(p) = 1 + p - p/(2-p) on [0,1] has maximum 4 - 2*sqrt(2) at p = 2 - sqrt(2).
Q2 (float sample, seed 20261113, 200000 cases, logs uniform in [-6,6]^2, decides by float with
    a margin of 1e-12 stated as float rounding only): sech(u-v) - sech u - sech v >= -(4-2sqrt2) - 1e-12.
Q3 (float sample, same cases): the same quantity >= -1.1348845 - 1e-9 (the numeric infimum of run1).
Q4 (exact rationals): x = (1, -2, 4) gives -96/85, which lies in [-(4-2sqrt2), -1): shows the
    uncalibrated model goes below -1 but (Q1, proof) never below -(4-2sqrt2) > -3/2.
"""
import sys, random, math
import sympy as sp
from fractions import Fraction as Fr
f = open(sys.argv[1], 'x')
def out(*a):
    s=' '.join(map(str,a)); print(s); f.write(s+'\n'); f.flush()
p=sp.symbols('p'); h=1+p-p/(2-p)
crit=[c for c in sp.solve(sp.diff(h,p),p) if c.is_real and 0<=c<=1]
vals=[sp.simplify(h.subs(p,c)) for c in crit]+[h.subs(p,0),h.subs(p,1)]
mx=max(vals,key=lambda e: float(e))
out('Q1','PASS' if sp.simplify(mx-(4-2*sp.sqrt(2)))==0 and crit==[2-sp.sqrt(2)] else 'FAIL', crit, vals)
B=4-2*math.sqrt(2); rng=random.Random(20261113); mn=0; bad2=bad3=0
sech=lambda z: 1/math.cosh(z)
for _ in range(200000):
    u=rng.uniform(-6,6); v=rng.uniform(-6,6)
    val=sech(u-v)-sech(u)-sech(v); mn=min(mn,val)
    bad2+= val < -B-1e-12; bad3 += val < -1.1348845-1e-9
out('Q2','PASS' if bad2==0 else 'FAIL', 'violations',bad2,'of 200000; sample min',repr(mn))
out('Q3','PASS' if bad3==0 else 'FAIL', 'violations',bad3)
v=Fr(-96,85)
out('Q4','PASS' if v< -1 and sp.Rational(-96,85) > -(4-2*sp.sqrt(2)) else 'FAIL', v, float(v), -B)
f.close()
