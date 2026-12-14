"""F10 builder program. Predicates fixed before the first run.

Arithmetic: elements of Z[zeta6] stored as integer pairs (a,b) = a + b*zeta,
zeta = exp(i pi/3), zeta^2 = zeta - 1. |a+b zeta|^2 = a^2+ab+b^2, Re = a + b/2.
All decisions exact (ints / Fractions), except item N (scipy, reported only, decides nothing).

Hypothesis tested per case before the predicate: each step A is checked to be in the
class (entries 0 or in mu_6, degree d per row and column, A*A = dI) and the qualifying
count is printed.

P0  control: diag(1,i)[[1,1],[1,-1]] has entries in mu_4, degree 2, A*A = 2I (Gaussian ints).
P1  for every n in 2..16, A_m = F3 (x) H^{(x)m} with m = 1 + ceil(log2(k+1)), n = 3+2k (odd)
    or m = 1 + ceil(log2(n/2)) (even), is a class step with gains in mu_6, degree 3*2^m.
P2  for every n in 2..16 the start column s = (1, 1...1) of A_m contains n distinct
    vertices whose entries are {1, zeta^2, zeta^4} plus k copies of (+1,-1) (odd n) or
    n/2 copies of (+1,-1) (even n), and those n entries sum to 0.
P3  for every pair i<j of these arms, the analyzer P_ij (H on (a_i,a_j), H on a perfect
    matching of the rest) is a degree-2 class step with gains +-1, and the read of
    P_ij A_m e_s gives K_ij = (W+ - W-)/(W+ + W-); Sum_{i<j} K_ij == -n/2 exactly.
P4  hidden +-1, equal strengths: min over sigma in {+-1}^n of Sum_{i<j} s_i s_j equals
    -(n-1)/2 (odd n) and -n/2 (even n), exhaustive n = 2..15.
P5  hidden sign with fixed UNEQUAL strengths (per-lambda port-normalised read,
    K_ij = 2 x_i x_j/(x_i^2+x_j^2)): x = (1,-2,4) gives Sum K = -96/85 < -1 = -(3-1)/2.
P6  hidden real amplitudes, absolute port weights averaged over lambda
    (K_ij = 2E[x_i x_j]/(E x_i^2 + E x_j^2)): x_i = cos(phi + 2 pi i/3), phi in {0, pi/2}
    equiprobable, gives Sum K = -3/2 exactly for n = 3 (sympy exact).
P7  proved bound (Prop B): if all ratios x_i/x_j of moduli lie in [1/rho, rho], c = 2rho/(1+rho^2),
    then Sum K >= -c(n-1)/2 - (1-c) floor(n^2/4) for odd n. Checked on seeded random rationals
    (seed 20261113, 2000 cases per odd n in 3..9) -- a SAMPLE, not a proof.
N   numeric infimum for n = 3 of the per-lambda hidden-sign model without calibration (scipy).
"""
import itertools, math, random, sys
from fractions import Fraction as Fr

OUT = sys.argv[1]
f = open(OUT, 'x')
def out(*a):
    s = ' '.join(str(x) for x in a); print(s); f.write(s + '\n'); f.flush()

Z = {0:(1,0),1:(0,1),2:(-1,1),3:(-1,0),4:(0,-1),5:(1,-1)}
def add(u,v): return (u[0]+v[0],u[1]+v[1])
def mul(u,v):
    a,b=u; c,d=v
    # (a+b z)(c+d z) = ac + (ad+bc) z + bd z^2, z^2 = z-1
    return (a*c - b*d, a*d + b*c + b*d)
def conj(u):  # conj(z) = z^5 = 1 - z
    a,b=u; return (a+b, -b)
def norm2(u): a,b=u; return a*a+a*b+b*b

# P0 control with Gaussian integers
def gm(u,v): return (u[0]*v[0]-u[1]*v[1], u[0]*v[1]+u[1]*v[0])
C = [[(1,0),(1,0)],[(0,1),(0,-1)]]
ok = all(e in [(1,0),(0,1),(-1,0),(0,-1)] for r in C for e in r)
CC = [[None]*2 for _ in range(2)]
for i in range(2):
    for j in range(2):
        s=(0,0)
        for k in range(2):
            a=C[k][i]; b=C[k][j]; s=(s[0]+gm((a[0],-a[1]),b)[0], s[1]+gm((a[0],-a[1]),b)[1])
        CC[i][j]=s
ok = ok and CC == [[(2,0),(0,0)],[(0,0),(2,0)]]
out('P0', 'PASS' if ok else 'FAIL', 'A*A =', CC)

def build(m):
    # exponents mod 6; F3 entry zeta^(2*j*k), H entry zeta^(3*<x,y>)
    N = 3 * 2**m
    E = {}
    for r in range(N):
        for c in range(N):
            j, x = divmod(r, 2**m); k, y = divmod(c, 2**m)
            E[(r,c)] = (2*j*k + 3*bin(x & y).count('1')) % 6
    return N, E

def in_class(N, E, d):
    ok = all(len([c for c in range(N) if (r,c) in E]) == d for r in range(N))
    ok = ok and all(len([r for r in range(N) if (r,c) in E]) == d for c in range(N))
    for c1 in range(N):
        for c2 in range(N):
            s=(0,0)
            for r in range(N):
                if (r,c1) in E and (r,c2) in E:
                    s = add(s, Z[(E[(r,c2)] - E[(r,c1)]) % 6])
            if s != ((d,0) if c1==c2 else (0,0)): return False
    return True

allP1=allP2=allP3=True; q=0
cache={}
for n in range(2,17):
    if n % 2: k=(n-3)//2; m = 1 + math.ceil(math.log2(k+1)) if k>0 else 1
    else: k=n//2; m = 1 + math.ceil(math.log2(k)) if k>1 else 1
    if m not in cache:
        N,E = build(m); cache[m]=(N,E,in_class(N,E,N))
    N,E,cls = cache[m]
    if not cls: allP1=False; out('P1 FAIL m',m); continue
    q+=1
    s = 1*2**m + (2**m-1)   # j=1, x = all ones
    col = {r: E[(r,s)] for r in range(N)}
    want = ([0,2,4] if n%2 else []) + [0,3]*k
    used=set(); arms=[]
    for e in want:
        r = next((r for r in range(N) if r not in used and col[r]==e), None)
        if r is None: break
        used.add(r); arms.append(r)
    tot=(0,0)
    for r in arms: tot=add(tot,Z[col[r]])
    p2 = len(arms)==n and tot==(0,0)
    allP2 &= p2
    # P3
    SK=Fr(0); p3=True
    for i,j in itertools.combinations(range(n),2):
        a,b = arms[i],arms[j]
        rest=[r for r in range(N) if r not in (a,b)]
        pairs=[(a,b)]+[(rest[2*t],rest[2*t+1]) for t in range(len(rest)//2)]
        P={}
        for (u,w) in pairs: P[(u,u)]=0;P[(u,w)]=0;P[(w,u)]=0;P[(w,w)]=3
        p3 &= in_class(N,P,2) and set(P.values())<= {0,3}
        # read of P A e_s
        vec=[None]*N
        for r in range(N):
            acc=(0,0)
            for t in range(N):
                if (r,t) in P: acc=add(acc, Z[(P[(r,t)]+col[t])%6])
            vec[r]=acc
        Wp, Wm = norm2(vec[a]), norm2(vec[b])
        SK += Fr(Wp-Wm, Wp+Wm)
    p3 &= (SK == Fr(-n,2))
    allP3 &= p3
    out(f'n={n} m={m} N={N} degree={N} class={cls} arms_exps={[col[r] for r in arms]} sum0={p2} SumK={SK}')
out('P1', 'PASS' if allP1 else 'FAIL', f'qualifying {q} of 15')
out('P2', 'PASS' if allP2 else 'FAIL')
out('P3', 'PASS' if allP3 else 'FAIL')

ok=True
for n in range(2,16):
    mn=min(sum(s[i]*s[j] for i,j in itertools.combinations(range(n),2)) for s in itertools.product((1,-1),repeat=n))
    exp = -(n-1)//2 if n%2 else -n//2
    if n%2: exp=Fr(-(n-1),2)
    else: exp=Fr(-n,2)
    ok &= (mn==exp); out(f'  P4 n={n} min={mn}')
out('P4', 'PASS' if ok else 'FAIL')

def SKx(x):
    return sum(Fr(2*x[i]*x[j], x[i]**2+x[j]**2) for i,j in itertools.combinations(range(len(x)),2))
v=SKx((1,-2,4)); out('P5', 'PASS' if v==Fr(-96,85) and v< -1 else 'FAIL', v)

import sympy as sp
phis=[0, sp.pi/2]
xs=[[sp.cos(ph+2*sp.pi*i/3) for i in range(3)] for ph in phis]
Q=[[sp.nsimplify(sum(x[i]*x[j] for x in xs)/2) for j in range(3)] for i in range(3)]
S6=sp.simplify(sum(2*Q[i][j]/(Q[i][i]+Q[j][j]) for i,j in itertools.combinations(range(3),2)))
out('P6', 'PASS' if sp.simplify(S6+sp.Rational(3,2))==0 else 'FAIL', S6, 'Q diag', [Q[i][i] for i in range(3)])

rng=random.Random(20261113); ok=True; cnt=0
for n in (3,5,7,9):
    for _ in range(2000):
        rho=Fr(rng.randint(100,400),100)
        mags=[Fr(rng.randint(100,int(rho*100)),100) for _ in range(n)]
        if max(mags)/min(mags) > rho: continue
        cnt+=1
        x=[mg*rng.choice((1,-1)) for mg in mags]
        c=2*rho/(1+rho*rho)
        if not SKx(x) >= -c*Fr(n-1,2)-(1-c)*(n*n//4): ok=False; out('  P7 counterexample',n,rho,x)
out('P7', 'PASS' if ok else 'FAIL', f'qualifying {cnt} sampled cases')

from scipy.optimize import minimize
import numpy as np
best=0
for a in np.linspace(-3,3,13):
    for b in np.linspace(-3,3,13):
        fn=lambda z: (1/np.cosh(z[0]-z[1]) - 1/np.cosh(z[0]) - 1/np.cosh(z[1]))
        r=minimize(fn,[a,b]); best=min(best,r.fun)
out('N numeric inf n=3 per-lambda sign model (+,+,-), logs (x,y,0):', repr(best))
f.close()
