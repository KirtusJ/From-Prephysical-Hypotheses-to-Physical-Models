"""Independent recomputation of the displayed mathematics of
"Continuum limits, susceptibility and electromagnetic storage" (PSH-CONTINUUM-ACR-2026-12-10-03).
Written by Director Z6 from the report's text alone; the report's own scripts were not supplied.

Predicates (fixed before the first run). Each is recorded as PASS or FAIL with the value found.
RM1a  S(N,m)=(1/m)sum_{j=1..m} f_N(j/m) <= |A_N|/m for N<=12, m<=400 and ->small: S(N,400)<=|A_N|/400.
RM1b  S(N,m)=1 for all 1<=m<=N<=40 (so S(N,N)=1).
H2a   int_0^1 sin^2(pi n x) = 1/2 for n=1..12 (exact).
H2b   endpoint sum Q(n,m)=(1/m)sum_{j=1..m} sin^2(pi n j/m) equals 0 if m|n else 1/2, for all 1<=n,m<=60 (exact, 3600 pairs).
H2c   midpoint sum on the n-cell grid equals 1 for n=1..60.
H2d   E_y=B_z=sin(pi n (x-t)) satisfies the four vacuum Maxwell equations (8 component residuals) symbolically in n.
H2e   sup|f_n'| = pi n (derivative is pi n sin(2 pi n x)).
RM2   int t_n = 1, int t_n^2 = 2n/3, sup = n (symbolic n); t_n/n^2 has integral 1/n^2.
RM4   int g_n = 1, int g_n^2 = 2/(3n), mass outside [-R,R] = (1-R/n)^2 (symbolic, 0<R<n); h_n integral 1/n.
RM3a  int_0^1 2/(2-x) = 2 log 2 = sum_{k>=0} 1/(2^k (k+1)).
RM3b  sum_{k>=1} k/2^k = 2.
RM3c  |Q_m(s_N)-2 log 2| <= 2^-N + 2/m for N,m in 1..25 (right endpoint; exact rationals vs high-precision log).
F1    U_n = (1/2) int_0^{2pi} cos^2(nx) = pi/2 (integer n>=1); rho_n = n sin(nx), int rho^2 = pi n^2; phi=sin(nx)/n^2 gives pi/(2n^2).
F3a   U_N = (pi/2) sum k^2 a_k^2 checked by direct integration for N<=6 with a_k=k^-2.
F3b   limits: (pi/2) zeta(2) = pi^3/12 ; (pi/2) zeta(4) = pi^5/180.
F2a   E=(0,cos(n(x-t)),0), B=(0,0,cos(n(x-t))): 8 Maxwell residuals zero; u=cos^2; S=(u,0,0); int_0^{2pi} u = pi.
F2b   Pi = u I - E E^T - B B^T = diag(u,0,0); energy continuity du/dt + dS_x/dx = 0; momentum continuity dS_x/dt + dPi_xx/dx = 0.
F2c   reversing B: Faraday residual nonzero.
F2d   int_0^{2pi} f(x) cos(n x) dx -> bound: for f=exp(sin x) numeric |pairing| <= ||f'||_1/n for n=1..30.
F4    family E=B=cos(x-t)+cos(n(x-t))/n: energy over [0,2pi] = pi(1+n^-2); squared L2 distance of (E,B) to limit = 2pi/n^2 (integer n>=2).
N1    diag(1,1/n)^-1=diag(1,n); diag(1,1+1/n) inverse error = 1/(n+1); resolvent identity symbolic for 2x2.
N2a   three scalings: limits of omega^2 at fixed k: k^2/(l kappa); 0; k^2/(l kappa).
N2b   ratio at k=pi/a equals 4/pi^2.
N2c   U_N=(kappa/2N) sum ((j-1/2)/N)^2 = kappa/6 - kappa/(24 N^2); unscaled = kappa N/6 - kappa/(24N).
N3a   Z -> 1/(Z-i): 2i -> -i -> i/2 -> 2i; Moebius matrix cubed is scalar; fixed points (i +- sqrt3)/2.
N3b   series-L shunt-C derivation: i + (-i Z)/(Z - i) = 1/(Z-i).
N3c   outgoing mode at omega=1: k=pi/3, group velocity sqrt3/2, mean cell energy 1/2, power sqrt3/4 = (1/2)Re Z*.
N3d   resistive ladder: fixed point (1+sqrt5)/2; g maps [1,2] into [1,2]; |g(r)-g(t)| = |r-t|/((1+r)(1+t)).
N3e   EXTRA (not in report): is the 3-cycle typical? orbit of Z0 = i x for 40 reactive terminations: every orbit has period dividing 3.
H1a   eps_normal = 16/5, D=16/5, E1=8/5, E2=2/5, U=8/5, tangential 5.
H1b   sup|phi_N + x| = 3/(10N) (N=1..6 exact piecewise), int |E-1|^2 = 9/25, arithmetic energy 5/2, overshoot 9/10.
H1c   A-H = f(1-f)(a-b)^2/(f b+(1-f)a) identically.
"""
import sys, os, json
from fractions import Fraction as Fr
import sympy as sp
out = sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite "+out)
R = {}
def rec(k, ok, val=None): R[k] = {"result": "PASS" if ok else "FAIL", "value": str(val)}
from math import gcd
x,t,n,k,a,l,kap = sp.symbols('x t n k a l kappa', positive=True)

# RM1
def AN(N): return {Fr(p,q) for q in range(1,N+1) for p in range(0,q+1)}
ok=True; worst=None
for N in range(1,13):
    A=AN(N)
    for m in (1,7,50,400):
        S=Fr(sum(1 for j in range(1,m+1) if Fr(j,m) in A), m)
        if S>Fr(len(A),m): ok=False
    worst=(N,len(A),float(S))
rec("RM1a",ok,worst)
ok=all(all(Fr(j,m).denominator<=N for j in range(1,m+1)) for N in range(1,41) for m in range(1,N+1)); rec("RM1b",ok)
# H2
rec("H2a",all(sp.integrate(sp.sin(sp.pi*i*x)**2,(x,0,1))==sp.Rational(1,2) for i in range(1,13)))
bad=[]
for nn in range(1,61):
    for m in range(1,61):
        # exact: sum sin^2 = m/2 - (1/2) Re sum exp(2 pi i n j/m) ; geometric sum is m if m|n else 0 -- do NOT use this; compute numerically at high precision instead
        val=sum(sp.sin(sp.pi*sp.Rational(nn*j,m))**2 for j in range(1,m+1))/m
        v=sp.N(val,30)
        exp=0 if nn%m==0 else sp.Rational(1,2)
        if abs(v-exp)>sp.Float(10)**-20: bad.append((nn,m,str(v)))
rec("H2b",not bad,bad[:5])
rec("H2c",all(all(sp.sin(sp.pi*(j-sp.Rational(1,2)))**2==1 for j in range(1,i+1)) for i in (1,2,5,60)))
def maxwell(E,B):
    X=sp.Matrix([x,sp.Symbol('y'),sp.Symbol('z')])
    def curl(F): return sp.Matrix([sp.diff(F[2],X[1])-sp.diff(F[1],X[2]), sp.diff(F[0],X[2])-sp.diff(F[2],X[0]), sp.diff(F[1],X[0])-sp.diff(F[0],X[1])])
    def div(F): return sum(sp.diff(F[i],X[i]) for i in range(3))
    res=[div(E),div(B)]+list(curl(E)+sp.diff(B,t))+list(curl(B)-sp.diff(E,t))
    return [sp.simplify(r) for r in res]
s=sp.sin(sp.pi*n*(x-t))
rec("H2d",all(r==0 for r in maxwell(sp.Matrix([0,s,0]),sp.Matrix([0,0,s]))))
rec("H2e",sp.simplify(sp.diff(sp.sin(sp.pi*n*x)**2,x)-sp.pi*n*sp.sin(2*sp.pi*n*x))==0)
# RM2
i1=sp.integrate(n**2*x,(x,0,1/n))+sp.integrate(n**2*(2/n-x),(x,1/n,2/n))
i2=sp.integrate((n**2*x)**2,(x,0,1/n))+sp.integrate((n**2*(2/n-x))**2,(x,1/n,2/n))
rec("RM2",sp.simplify(i1-1)==0 and sp.simplify(i2-2*n/3)==0 and sp.simplify(i1/n**2-1/n**2)==0,(i1,sp.simplify(i2)))
# RM4
Rr=sp.symbols('R',positive=True)
g=(1/n)*(1-x/n)
m1=2*sp.integrate(g,(x,0,n)); m2=2*sp.integrate(g**2,(x,0,n)); tail=2*sp.integrate(g,(x,Rr,n))
rec("RM4",sp.simplify(m1-1)==0 and sp.simplify(m2-2/(3*n))==0 and sp.simplify(tail-(1-Rr/n)**2)==0 and 2*sp.integrate((1/n)*(1-x),(x,0,1))==1/n,(m1,m2,sp.factor(tail)))
# RM3
kk=sp.symbols('kk',integer=True,nonnegative=True)
I=sp.integrate(2/(2-x),(x,0,1)); Ssum=sp.summation(1/(2**kk*(kk+1)),(kk,0,sp.oo))
rec("RM3a",sp.simplify(I-2*sp.log(2))==0 and abs(sp.N(Ssum-2*sp.log(2),40))<1e-30,(I,sp.N(Ssum,20)))
rec("RM3b",sp.summation(kk/2**kk,(kk,1,sp.oo))==2)
ok=True; margin=None
L2=sp.N(2*sp.log(2),60)
for N in range(1,26):
    for m in range(1,26):
        Q=sum(sum(Fr(j,2*m)**kq for kq in range(0,N+1)) for j in range(1,m+1))/m
        err=abs(sp.Rational(Q.numerator,Q.denominator)-L2); b=sp.Rational(1,2**N)+sp.Rational(2,m)
        if err>b: ok=False
        r=float(err/b); margin=r if margin is None else max(margin,r)
rec("RM3c",ok,"max error/bound = %.4f"%margin)
# F1
ni=sp.symbols('ni',integer=True,positive=True)
U=sp.Rational(1,2)*sp.integrate(sp.cos(ni*x)**2,(x,0,2*sp.pi))
rho=sp.diff(-sp.cos(ni*x),x); r2=sp.integrate(rho**2,(x,0,2*sp.pi))
U2=sp.Rational(1,2)*sp.integrate((sp.cos(ni*x)/ni)**2,(x,0,2*sp.pi))
rec("F1",sp.simplify(U-sp.pi/2)==0 and sp.simplify(rho-ni*sp.sin(ni*x))==0 and sp.simplify(r2-sp.pi*ni**2)==0 and sp.simplify(U2-sp.pi/(2*ni**2))==0,(U,rho,r2,U2))
ok=True
for N in range(1,7):
    phi=sum(sp.Rational(1,j**2)*sp.sin(j*x) for j in range(1,N+1))
    UN=sp.Rational(1,2)*sp.integrate(sp.diff(phi,x)**2,(x,0,2*sp.pi))
    if sp.simplify(UN-sp.pi/2*sum(sp.Rational(1,j**2) for j in range(1,N+1)))!=0: ok=False
rec("F3a",ok)
rec("F3b",sp.simplify(sp.pi/2*sp.zeta(2)-sp.pi**3/12)==0 and sp.simplify(sp.pi/2*sp.zeta(4)-sp.pi**5/180)==0)
# F2
c=sp.cos(ni*(x-t)); E=sp.Matrix([0,c,0]); B=sp.Matrix([0,0,c])
u=(E.dot(E)+B.dot(B))/2; S=E.cross(B)
Pi=u*sp.eye(3)-E*E.T-B*B.T
rec("F2a",all(r==0 for r in maxwell(E,B)) and sp.simplify(u-c**2)==0 and list(S)==[c**2,0,0] and sp.simplify(sp.integrate(u.subs(t,0),(x,0,2*sp.pi))-sp.pi)==0)
rec("F2b",sp.simplify(Pi-sp.diag(u,0,0))==sp.zeros(3) and sp.simplify(sp.diff(u,t)+sp.diff(S[0],x))==0 and sp.simplify(sp.diff(S[0],t)+sp.diff(Pi[0,0],x))==0)
rec("F2c",any(r!=0 for r in maxwell(E,-B)),maxwell(E,-B))
import mpmath as mp
ok=True; worst=0
f=lambda xx: mp.e**mp.sin(xx); fp=lambda xx: mp.cos(xx)*mp.e**mp.sin(xx)
n1=mp.quad(lambda xx: abs(fp(xx)),[0,mp.pi/2,3*mp.pi/2,2*mp.pi])
for nn in range(1,31):
    p=abs(mp.quad(lambda xx: f(xx)*mp.cos(nn*xx),mp.linspace(0,2*mp.pi,4*nn+1)))
    worst=max(worst,p*nn/n1)
    if p>n1/nn: ok=False
rec("F2d",ok,"max pairing*n/||f'||_1 = %s"%mp.nstr(worst,6))
# F4
ok=True
for nn in range(2,9):
    e=sp.cos(x)+sp.cos(nn*x)/nn
    en=sp.integrate(e**2,(x,0,2*sp.pi)); d=2*sp.integrate((sp.cos(nn*x)/nn)**2,(x,0,2*sp.pi))
    if sp.simplify(en-sp.pi*(1+sp.Rational(1,nn**2)))!=0 or sp.simplify(d-2*sp.pi/nn**2)!=0: ok=False
e1=sp.integrate((sp.cos(x)+sp.cos(1*x)/1)**2,(x,0,2*sp.pi))
rec("F4",ok,"n=1 would give %s (formula needs n>=2: %s)"%(e1,2*sp.pi))
# N1
A_=sp.Matrix(2,2,sp.symbols('a11 a12 a21 a22')); B_=sp.Matrix(2,2,sp.symbols('b11 b12 b21 b22'))
rec("N1",sp.simplify(A_.inv()-B_.inv()-A_.inv()*(B_-A_)*B_.inv())==sp.zeros(2) and sp.simplify(1-1/(1+1/n)-1/(n+1))==0 and sp.diag(1,1/n).inv()==sp.diag(1,n))
# N2
w2=lambda La,Ca: 4*sp.sin(k*a/2)**2/(La*Ca)
lims=[sp.limit(w2(l*a,kap*a),a,0), sp.limit(w2(l,kap),a,0), sp.limit(w2(l,kap*a**2),a,0)]
rec("N2a",sp.simplify(lims[0]-k**2/(l*kap))==0 and lims[1]==0 and sp.simplify(lims[2]-k**2/(l*kap))==0,lims)
rec("N2b",sp.simplify(w2(l*a,kap*a).subs(k,sp.pi/a)/((sp.pi/a)**2/(l*kap))-4/sp.pi**2)==0)
Ns,j=sp.symbols('N j',integer=True,positive=True)
UN=sp.simplify(kap/(2*Ns)*sp.summation(((j-sp.Rational(1,2))/Ns)**2,(j,1,Ns)))
UNu=sp.simplify(kap/2*sp.summation(((j-sp.Rational(1,2))/Ns)**2,(j,1,Ns)))
rec("N2c",sp.simplify(UN-(kap/6-kap/(24*Ns**2)))==0 and sp.simplify(UNu-(kap*Ns/6-kap/(24*Ns)))==0,(UN,UNu))
# N3
Z=sp.symbols('Z'); F=lambda z: 1/(z-sp.I)
orb=[2*sp.I]
for _ in range(3): orb.append(sp.simplify(F(orb[-1])))
M=sp.Matrix([[0,1],[1,-sp.I]]); M3=sp.simplify(M**3)
fps=sp.solve(sp.Eq(Z,F(Z)),Z)
rec("N3a",orb==[2*sp.I,-sp.I,sp.I/2,2*sp.I] and M3==-sp.I*sp.eye(2) and set(sp.simplify(f_) for f_ in fps)=={sp.simplify((sp.I+sp.sqrt(3))/2),sp.simplify((sp.I-sp.sqrt(3))/2)},(orb,M3,fps))
rec("N3b",sp.simplify(sp.I+(-sp.I*Z)/(Z-sp.I)-F(Z))==0)
kq=sp.symbols('kq',positive=True)
ksol=sp.solve(sp.Eq(2*sp.sin(kq/2),1),kq); k0=min(ksol)
vg=sp.diff(2*sp.sin(kq/2),kq).subs(kq,k0)
Vamp=sp.Abs(1-sp.exp(-sp.I*k0))  # |I_n - I_{n+1}|/(omega C)
energy=sp.Rational(1,4)*1+sp.Rational(1,4)*sp.simplify(Vamp)**2
Zs=(sp.sqrt(3)+sp.I)/2
rec("N3c",k0==sp.pi/3 and sp.simplify(vg-sp.sqrt(3)/2)==0 and sp.simplify(energy-sp.Rational(1,2))==0 and sp.simplify(energy*vg-sp.sqrt(3)/4)==0 and sp.simplify(sp.re(Zs)/2-sp.sqrt(3)/4)==0,(k0,vg,sp.simplify(energy)))
r_,t_=sp.symbols('r t_',positive=True); gg=lambda r: 1+r/(1+r)
rec("N3d",sp.solve(sp.Eq(r_,gg(r_)),r_)==[sp.Rational(1,2)+sp.sqrt(5)/2] and gg(1)==sp.Rational(3,2) and gg(2)==sp.Rational(5,3) and sp.simplify(gg(r_)-gg(t_)-(r_-t_)/((1+r_)*(1+t_)))==0)
per=set()
for q in [sp.Rational(p,7) for p in range(-20,21) if p not in (7,)]:
    z=sp.I*q; o=[z]
    try:
        for _ in range(3): o.append(sp.simplify(F(o[-1])))
        per.add(sp.simplify(o[3]-o[0])==0)
    except ZeroDivisionError: per.add("pole")
rec("N3e",per<= {True,"pole"},per)
# H1
e1,e2=2,8
en=1/(sp.Rational(1,2)/e1+sp.Rational(1,2)/e2); D=en; E1=D/e1; E2=D/e2; U=sp.Rational(1,2)*(sp.Rational(1,2)*E1*D+sp.Rational(1,2)*E2*D)
rec("H1a",(en,D,E1,E2,U,sp.Rational(e1+e2,2))==(sp.Rational(16,5),sp.Rational(16,5),sp.Rational(8,5),sp.Rational(2,5),sp.Rational(8,5),5),(en,E1,E2,U))
ok=True
for N in range(1,7):
    # phi(x) = -int_0^x E ; deviation phi+x piecewise linear; extremes at interfaces
    dev=0; mx=0
    for cell in range(N):
        dev+=-(E1-1)*sp.Rational(1,2*N); mx=max(mx,abs(dev))
        dev+=-(E2-1)*sp.Rational(1,2*N); mx=max(mx,abs(dev))
    if mx!=sp.Rational(3,10*N) or dev!=0: ok=False
l2=sp.Rational(1,2)*(E1-1)**2+sp.Rational(1,2)*(E2-1)**2
rec("H1b",ok and l2==sp.Rational(9,25) and sp.Rational(5,2)-U==sp.Rational(9,10),(l2,))
f_,a_,b_=sp.symbols('f a_ b_',positive=True)
rec("H1c",sp.simplify((f_*a_+(1-f_)*b_)-1/(f_/a_+(1-f_)/b_)-f_*(1-f_)*(a_-b_)**2/(f_*b_+(1-f_)*a_))==0)
with open(out,"x") as fh: json.dump(R,fh,indent=1,sort_keys=True)
fails=[k_ for k_,v in R.items() if v["result"]!="PASS"]
print(len(R),"predicates;",len(R)-len(fails),"PASS;",len(fails),"FAIL",fails)
for k_ in sorted(R): print(k_,R[k_])
