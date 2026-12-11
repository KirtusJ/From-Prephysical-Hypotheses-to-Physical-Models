"""Review 04. Exact representative checks, including biased linear spin response."""
from functools import cache
from itertools import product
import sympy as sp

x, c, E, q, d, g, b = sp.symbols("x c E q d g b", real=True)
k = sp.symbols("k", positive=True)
R = sp.Rational
I = sp.I

# D1. The endpoint table, slope and intervention are distinct objects.
f = x + c*x*(1-x)
assert [f.subs(x,v) for v in (0,1)] == [0,1]
assert [f.diff(x).subs(x,v) for v in (0,1)] == [1+c,1-c]
for p in (R(1,4), R(3,4)):
    influence = sum((p if z else 1-p)/2 for a,z in product((0,1),repeat=2)
                    if a*z != (1-a)*z)
    assert influence == p
print("D1  Same bit endpoints; slope 1+c. AND coordinate flip: 1/4 and 3/4.")

# D2. t = tanh(beta*h), |t| < 1 for finite fields. tau > 0.
t, tau, omega = sp.symbols("t tau omega",real=True,positive=True)
up, down = (1+t)/(2*tau), (1-t)/(2*tau)
Q = sp.Matrix([[-up, down], [up, -down]])
assert (Q*sp.Matrix([(1-t)/2,(1+t)/2])).applyfunc(sp.simplify) == sp.zeros(2,1)
assert set(Q.eigenvals()) == {0,-1/tau}
drive = sp.simplify((1/tau)/(-I*omega + 1/tau))
assert [sp.simplify(drive.subs({omega:1,tau:v}).expand(complex=True)) for v in (1,2)] == [(1+I)/2,(1+2*I)/5]
print("D2  Stationary law shared. Unit-frequency response at beta=1: (1+i)/2 and (1+2i)/5.")

# R1. |kappa| < 1 gives full support. tanh-source coordinates keep exact weights.
cube = list(product((-1,1), repeat=3))
kap = sp.symbols("kappa",real=True)
def tilted_moment(indices, tanh_fields):
    weights = [(1+kap*sp.prod(s))*sp.prod(1+y*v for y,v in zip(tanh_fields,s))/8 for s in cube]
    return sp.factor(sum(w*sp.prod(s[i] for i in indices) for w,s in zip(weights,cube))/sum(weights))

for i,j in product(range(3), repeat=2):
    assert tilted_moment([i,j], [0,0,0]) == (1 if i==j else 0)
assert tilted_moment([0,1,2], [0,0,0]) == kap
assert tilted_moment([0], [0,R(1,2),R(1,2)]) == kap/4
y = sp.symbols("y",real=True)
cov12 = tilted_moment([0,1],[0,0,y])-tilted_moment([0],[0,0,y])*tilted_moment([1],[0,0,y])
assert sp.expand(cov12) == kap*y
print("R1  Zero-field covariance I, triple moment kappa. Biased cross susceptibility = kappa*tanh(h3).")

# T1. Minimize harmonic energy before differentiating the mechanical potential.
r = sp.symbols("r",real=True)
U = k*(r-d)**2/2-q*r*E
Umin = sp.expand(U.subs(r,sp.solve(U.diff(r),r)[0]))
force = sp.expand(-g*Umin.diff(E))
assert force == g*q*d + g*q**2*E/k
reversed_force = force.subs({E:-E,g:-g}, simultaneous=True)
assert sp.expand((force-reversed_force)/2) == g*q*d
assert sp.expand((force+reversed_force)/2) == g*q**2*E/k
print("T1  Force g*(q*d+q^2*E/k). Drive reversal isolates permanent vs induced contributions.")

# T2, T3. Conjugate slots and integrability.
S = sp.diag(2,1)
h = sp.Matrix([1,2])
hnew = S.inv().T*h
assert S*S.T*hnew == S*h and hnew != S*h
u,v = sp.symbols("u v",real=True)
C = sp.Matrix([[1,c],[-c,1]])
w = sp.Matrix([u,v])
potential = (w.T*C*w)[0]/2
assert sp.Matrix([potential.diff(i) for i in (u,v)]) == w
field = C*w
assert field[1].diff(u)-field[0].diff(v) == -2*c
print("T2/T3  Congruence gives diag(4,1); unit-square positive circulation orientation gives -2*c.")

# T4. Positive-root pure electric Born-Infeld inversion at fixed displacement.
D, scale = sp.symbols("D scale",positive=True)
electric = D/sp.sqrt(1+D**2/scale**2)
assert sp.simplify(electric/sp.sqrt(1-electric**2/scale**2) - D) == 0
assert sp.limit(electric.diff(D),D,0) == 1
assert [electric.subs({D:1,scale:v}) for v in (1,2)] == [1/sp.sqrt(2),2/sp.sqrt(5)]
print("T4  Maxwell and two BI scales at D=1: 1, 1/sqrt(2), 2/sqrt(5).")

# G1, G2. Evaluate curvature using actual su(2) matrices.
X = sp.Matrix([[0,1],[1,0]])
Y = sp.Matrix([[0,-I],[I,0]])
Z = sp.diag(1,-1)
a,s = sp.symbols("a s",real=True)
A1, A2 = s*a*X/2, s*(b*Y+c*x*Z)/2
F = A2.diff(x)-I*g*(A1*A2-A2*A1)
energy = sp.expand(sp.trace(F*F))
expected_energy = s**2*c**2/2+g*a*b*c*s**3+g**2*a**2*(b**2+c**2*x**2)*s**4/2
assert sp.expand(energy-expected_energy) == 0
center = (I*sp.pi*Z).exp()
assert center == -sp.eye(2) and all(center*M*center.inv()==M for M in (X,Y,Z))
print("G1/G2  Matrix curvature has cubic coefficient g*a*b*c. A 2*pi rotation acts as -I on the doublet.")

# G3, D3. Free current comparison and Bell controls.
spectra = [(1,-1),(1,1),(-9,-5,-1,7,8),(10,-10,3,-3,1,-1)]
assert [[sum(v**j for v in spectrum) for j in (1,2,3)] for spectrum in spectra] == [[0,2,0],[2,2,2],[0,220,0],[0,220,0]]
assert {a0*(b0+b1)+a1*(b0-b1) for a0,a1,b0,b1 in product((-1,1),repeat=4)} == {-2,2}
singlet = sp.Matrix([0,1,-1,0])/sp.sqrt(2)
B0,B1 = (Z+X)/sp.sqrt(2),(Z-X)/sp.sqrt(2)
chsh = sp.kronecker_product(Z,B0+B1) + sp.kronecker_product(X,B0-B1)
assert (singlet.T*chsh*singlet)[0] == -2*sp.sqrt(2)
print("G3/D3  Charge moments reproduced. Local deterministic CHSH = +/-2; singlet gives -2*sqrt(2).")

# R2. Derive Ricci curvature from the metric's Levi-Civita connection.
eta = sp.diag(-1,1,1,1)
coord = sp.symbols("eta x1 x2 x3",real=True)
H = sp.symbols("H",positive=True)
for factor, expected in [(1,0), (-1/(H*coord[0]),12*H**2)]:
    metric = factor**2*eta
    inv = metric.inv()
    # With a positive scale, sqrt(-det(g)) = factor^4 in four dimensions.
    for i,j in product(range(4),repeat=2):
        assert sp.simplify(factor**4*inv[i,i]*inv[j,j]-eta[i,i]*eta[j,j]) == 0
    def gamma(l,i,j):
        return sp.simplify(sum(inv[l,k]*(metric[j,k].diff(coord[i])+metric[i,k].diff(coord[j])-metric[i,j].diff(coord[k]))/2 for k in range(4)))
    G = cache(gamma)
    ricci_scalar = 0
    for i in range(4):
        ricci = sum(G(l,i,i).diff(coord[l])-G(l,i,l).diff(coord[i]) for l in range(4))
        ricci += sum(G(l,l,m)*G(m,i,i)-G(l,i,m)*G(m,i,l) for l,m in product(range(4),repeat=2))
        ricci_scalar += inv[i,i]*ricci
    assert sp.simplify(ricci_scalar-expected) == 0
print("R2  Equal Maxwell constitutive densities. Curvatures from metric: 0 and 12 H^2.")
