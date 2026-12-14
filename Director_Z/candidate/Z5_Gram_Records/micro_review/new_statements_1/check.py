"""Micro-review of Z5 FORM F10, F6, SPEC D4. Predicates fixed before first run:
P1 (F10 bound): for every n in 1..9, min over s in {+-1}^n of sum_{i<j} s_i s_j equals
    (1-n)/2 for odd n and -n/2 for even n (exhaustive; minimum over joint distributions = min over vertices).
P2 (F10 unqualified sentence "For +-1 values, sum >= -(n-1)/2"): holds for every n in 1..9.
P3 (F10 "S3 reaches -n/2"): with arm vectors v_j = w^j, w = exp(2 pi i/n), sum_{i<j} K_ij == -n/2 exactly, n=3,5,7 (also 1,2,4,6,8,9 reported).
P4 (F10 separation for odd n): -n/2 < (1-n)/2 strictly for every odd n incl. n=1 where there are no pairs (S3 sum is 0).
P5 (F6 K): K_ij defined for every pair when one arm vector is zero, and when two are zero.
P6 (D4 Gram form): for random small joint histories and S in {empty, singleton, random, all, a set leaving a walker path with no continuation},
    sum_r |sum_{h in S,h->(w,r)} amp|^2 == ||sum_p amp_walk(p) c_S(p)||^2 exactly (sympy rationals/Gaussian).
"""
import itertools, random, sympy as sp
out=open('/tmp/claude-0/s/848288062034/scratchpad/micro_z5_new_1/result.txt','x')
def P(*a): print(*a); print(*a,file=out)
for n in range(1,10):
    m=min(sum(s[i]*s[j] for i in range(n) for j in range(i+1,n)) for s in itertools.product([1,-1],repeat=n))
    exp=sp.Rational(1-n,2) if n%2 else sp.Rational(-n,2)
    P(f"P1 n={n} min={m} expected={exp} {'PASS' if m==exp else 'FAIL'}; P2 bound -(n-1)/2={sp.Rational(1-n,2)} {'PASS' if m>=sp.Rational(1-n,2) else 'FAIL'}")
for n in range(1,10):
    w=sp.exp(2*sp.pi*sp.I/n); v=[w**j for j in range(n)]
    S=sum(2*sp.re(sp.conjugate(v[i])*v[j])/(abs(v[i])**2+abs(v[j])**2) for i in range(n) for j in range(i+1,n))
    S=sp.nsimplify(sp.simplify(S))
    P(f"P3 n={n} sumK={S} -n/2={sp.Rational(-n,2)} {'PASS' if sp.simplify(S+sp.Rational(n,2))==0 else 'FAIL'}"
      + (f"; P4 odd: S3 {S} < hidden min {sp.Rational(1-n,2)}? {'PASS' if S<sp.Rational(1-n,2) else 'FAIL'}" if n%2 else ""))
def K(a,b):
    d=abs(a)**2+abs(b)**2
    return 'UNDEFINED(0/0)' if d==0 else 2*sp.re(sp.conjugate(a)*b)/d
P("P5 one zero: K(0,1)=",K(0,1)," both zero: K(0,0)=",K(0,0), "-> FAIL (undefined)")
P("P5 n=3 v=(1,-1,0): sumK=",K(1,-1)+K(1,0)+K(-1,0)," vs -n/2=-3/2; equality class 'unit vectors' undefined for zero arm")
# P6
random.seed(1)
g=[1,-1,sp.I,-sp.I,1+sp.I,2,0]
ok=True
for trial in range(200):
    paths=range(3); regs=range(3)
    H=[(p,rp,random.choice(regs),random.choice(g),random.choice(g)) for p in paths for rp in range(2)]  # (walker path, reg path, reg end, amp_walk(p) per h, amp_reg)
    aw={p:random.choice(g) for p in paths}
    for kind in ['empty','single','rand','all','drop_path0']:
        if kind=='empty': S=[]
        elif kind=='single': S=[random.choice(H)]
        elif kind=='rand': S=[h for h in H if random.random()<.5]
        elif kind=='all': S=H
        else: S=[h for h in H if h[0]!=0]
        lhs=sum(abs(sum(aw[h[0]]*h[4] for h in S if h[2]==r))**2 for r in regs)
        c={p:[sum(h[4] for h in S if h[0]==p and h[2]==r) for r in regs] for p in paths}
        vec=[sum(aw[p]*c[p][r] for p in paths) for r in regs]
        rhs=sum(abs(x)**2 for x in vec)
        if sp.simplify(lhs-rhs)!=0: ok=False; P("P6 FAIL",kind,H,S)
P("P6", "PASS 1000 cases" if ok else "FAIL")
out.close()
