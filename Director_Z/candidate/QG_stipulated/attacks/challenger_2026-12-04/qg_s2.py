"""QG-S2 challenger. Predicates fixed before first run.
Q2.3 on ring Z_n: (Lap g)(x)=g(x+1)-2g(x)+g(x-1) = kappa * m * rho(x), rho = squared-rule weight
at site x (rho>=0, sum rho = total weight W>0; on a norm-preserving carrier W = 2^t ||v0||^2 > 0).
Exact rationals (fractions).
R1: for real-valued g (gain field lifted to R), solution exists for some rho with W>0, kappa*m != 0. Expect FALSE
    (sum_x Lap g = 0 identically).
R2: for g valued in Z_K (gain group finite, G10 Thm 5.26 setting) with kappa*m*rho required integer mod K:
    solvable iff kappa*m*rho(x) in Z for all x and kappa*m*W == 0 mod K. Check by brute force n=5,K=4.
R3: when solvable in Z_K, solution unique up to? count solutions; uniqueness predicate: exactly K solutions
    (constant shift only). Expect FALSE (extra windings).
"""
from fractions import Fraction as F
import itertools
n=5
def lap(g,K=None):
    r=[g[(x+1)%n]-2*g[x]+g[(x-1)%n] for x in range(n)]
    return [v%K for v in r] if K else r
# R1: rank argument + explicit check: sum of Lap is 0 for random rational g
import random; random.seed(1)
s=[sum(lap([F(random.randint(-9,9),random.randint(1,9)) for _ in range(n)])) for _ in range(1000)]
print("R1 sum Lap g over 1000 rational g all zero:",all(v==0 for v in s),"-> R1 FAILS (no solution when kappa*m*W!=0)")
K=4
sols={}
for g in itertools.product(range(K),repeat=n):
    sols.setdefault(tuple(lap(g,K)),[]).append(g)
rhs_ok=[r for r in itertools.product(range(K),repeat=n) if sum(r)%K==0]
print("R2 solvable integer rhs count",len(sols),"; rhs with sum==0 mod K",len(rhs_ok),
      "; equal sets:",set(sols)==set(rhs_ok))
cnt=sorted(set(len(v) for v in sols.values()))
print("R3 solutions per solvable rhs:",cnt,"-> R3 uniqueness-up-to-constant",'HOLDS' if cnt==[K] else 'FAILS')
# example: point mass rho=delta_0, W=1: kappa*m must be in K*Z
print("R2 example rho=delta_0: solvable for kappa*m in", [k for k in range(1,9) if (tuple([k%K]+[0]*(n-1)) in sols)])
g=sols[(0,)*n]; print("R3 kernel (rhs 0):",g)
