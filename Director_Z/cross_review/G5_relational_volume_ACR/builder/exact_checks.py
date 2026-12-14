"""exact_checks.py  (builder, acrG5).  Exact symbolic checks; sympy only.
Command:  python3 exact_checks.py          (no arguments; seed 20261113 used only for random rational test points)
Result file: exact_results.json opened with mode 'x' (refuses to overwrite).

PREDICATES (fixed before first run)
C0  Under psi=e^{-mu x}phi, e^{mu x}*Theta_mu(psi) - hbar^2(-phi''+mu^2 phi) == 0 identically.
A1  n-dim radial map r'=sqrt(r^2+c): with amplitude factor (r/r')^((n-2)/2),
    |factor|^2 * r'^(n-1) * dr'/dr == r^(n-1) identically, for n=1..6.  (isometry of J in shear dimension n)
A2  f_c(k,r') == f_0(k,r) where f_c=k^2+c-r'^2.
A3  lattice shear momenta s in Z^2, A=|s|^2, c=1: hypothesis tested first: 2 is in spec(A) (2=1+1).
    predicate: 2+1=3 is NOT a sum of two squares => spec(A)+c not subset of spec(A) => no isometry V with AV=V(A+c).
    Also scan c=1..12: report the least N in spec(A) with N+c not in spec(A) (N<=400), number of c for which one exists.
B1  3-dim weighted divergence operator D_w = -e^{-2w.z} d_a( eta^{ab} e^{2w.z} d_b ), eta=diag(-1,+1,+1) on (x,y1,y2),
    w=(mu,nu1,nu2):  e^{w.z} D_w (e^{-w.z} phi) == -eta^{ab}d_a d_b phi + (eta^{ab}w_a w_b) phi   identically
    (so squared scalar frequency f = k^2 - |s|^2 + mu^2 - |nu|^2 after the sign convention of the paper, checked on a plane wave).
C1  In V=Vref*e^x (Vref=1): Theta_mu = -hbar^2 V^(1-2mu) d_V( V^(2mu+1) d_V ) and measure e^{2mu x}dx = V^(2mu-1)dV.
C2  On L^2(dV), p=-i hbar d_V: (V^a p V^(2-2a) p V^a) F == V^(-1/2) * hbar^2(-d_x^2 + (a-1/2)^2) (V^(1/2) F) with x=log V,
    identically in a (so ordering a <-> mu=|a-1/2|; a=1/2 <-> mu=0, a in {0,1} <-> mu=1/2).
C3  Friedmann form: with p_x=-V xdot/(12 pi G) (N=1), xdot=3H, constraint p_x^2 = P2 - hbar^2 mu^2 gives
    H^2 - (8 pi G/3)*( 6 pi G (P2 - hbar^2 mu^2)/V^2 ) == 0.
"""
import json, random, sympy as sp
random.seed(20261113)
res = {}
x, mu, hb = sp.symbols('x mu hbar', real=True)
phi = sp.Function('phi')
psi = sp.exp(-mu*x)*phi(x)
Th = -hb**2*sp.exp(-2*mu*x)*sp.diff(sp.exp(2*mu*x)*sp.diff(psi, x), x)
res['C0'] = sp.simplify(sp.exp(mu*x)*Th - hb**2*(-sp.diff(phi(x), x, 2)+mu**2*phi(x))) == 0

r, c, k = sp.symbols('r c k', positive=True)
rp = sp.sqrt(r**2+c)
a1 = []
for n in range(1, 7):
    fac2 = (r/rp)**(n-2)
    a1.append(sp.simplify(fac2*rp**(n-1)*sp.diff(rp, r) - r**(n-1)) == 0)
res['A1'] = all(a1); res['A1_detail'] = a1
res['A2'] = sp.simplify((k**2 + c - rp**2) - (k**2 - r**2)) == 0

def spec2(limit):
    S = set()
    m = int(limit**0.5)+1
    for i in range(m+1):
        for j in range(i, m+1):
            if i*i+j*j <= limit: S.add(i*i+j*j)
    return S
S = spec2(500)
res['A3_hypothesis_2_in_spec'] = 2 in S
res['A3'] = (2 in S) and (3 not in S)
scan = {}
for cc in range(1, 13):
    w = [N for N in sorted(S) if N <= 400 and (N+cc) not in S]
    scan[cc] = w[0] if w else None
res['A3_scan_least_witness_N_by_c'] = scan
res['A3_scan_number_of_c_with_witness'] = sum(v is not None for v in scan.values())

y1, y2, n1, n2 = sp.symbols('y1 y2 nu1 nu2', real=True)
z = [x, y1, y2]; w = [mu, n1, n2]; eta = [-1, 1, 1]
P = sp.Function('P')(x, y1, y2)
wz = sum(wi*zi for wi, zi in zip(w, z))
u = sp.exp(-wz)*P
Dw = -sp.exp(-2*wz)*sum(eta[i]*sp.diff(sp.exp(2*wz)*sp.diff(u, z[i]), z[i]) for i in range(3))
target = -sum(eta[i]*sp.diff(P, z[i], 2) for i in range(3)) + sum(eta[i]*w[i]**2 for i in range(3))*P
res['B1'] = sp.simplify(sp.exp(wz)*Dw - target) == 0
# plane wave: -(reduced generator)^2 sign: paper has Theta = +hbar^2(k^2+mu^2) for x; constraint -p_x^2+p_y^2+p_tau^2
kk, s1, s2 = sp.symbols('k s1 s2', real=True)
pw = sp.exp(sp.I*(kk*x+s1*y1+s2*y2))
val = sp.simplify((-(-sum(eta[i]*sp.diff(pw, z[i], 2) for i in range(3)) + sum(eta[i]*w[i]**2 for i in range(3))*pw))/pw)
res['B1_planewave_f'] = str(sp.expand(val))
res['B1_f_matches'] = sp.simplify(val - (kk**2 - s1**2 - s2**2 + mu**2 - n1**2 - n2**2)) == 0

V = sp.symbols('V', positive=True)
F = sp.Function('F')
# C1: psi(x)=F(V), d_x = V d_V
G = F(V)
ThV = -hb**2*V**(1-2*mu)*sp.diff(V**(2*mu+1)*sp.diff(G, V), V)
Thx = -hb**2*V**(-2*mu)*(V*sp.diff(V**(2*mu)*V*sp.diff(G, V), V))
res['C1'] = sp.simplify(ThV - Thx) == 0
a = sp.symbols('a', real=True)
p = lambda h: -sp.I*hb*sp.diff(h, V)
lhs = V**a*p(V**(2-2*a)*p(V**a*G))
h = sp.sqrt(V)*G
dx = lambda q: V*sp.diff(q, V)
rhs = V**sp.Rational(-1, 2)*hb**2*(-dx(dx(h)) + (a-sp.Rational(1, 2))**2*h)
res['C2'] = sp.simplify(sp.expand(lhs-rhs)) == 0
Gn, H, P2 = sp.symbols('G H P2', positive=True)
px = -V*3*H/(12*sp.pi*Gn)
sol = sp.solve(sp.Eq(px**2, P2-hb**2*mu**2), H**2)
res['C3'] = sp.simplify(sol[0] - sp.Rational(8, 3)*sp.pi*Gn*(6*sp.pi*Gn*(P2-hb**2*mu**2)/V**2)) == 0
res['all_predicates'] = all(res[q] for q in ['C0', 'A1', 'A2', 'A3', 'B1', 'B1_f_matches', 'C1', 'C2', 'C3'])
with open('exact_results.json', 'x') as fh:
    json.dump(res, fh, indent=1, sort_keys=True, default=str)
print(json.dumps(res, indent=1, sort_keys=True, default=str))
