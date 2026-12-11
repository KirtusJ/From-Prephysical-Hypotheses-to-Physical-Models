"""Fresh algebra and exact controls for the supplied Review 03. Run with SymPy."""
from fractions import Fraction as F
import json
import sympy as s


def check(name, assertion):
    if not assertion:
        raise ValueError(name)


x, t, n, a, k = s.symbols("x t n a k", positive=True, real=True)
z = s.symbols("z")

# Endpoint quadrature of sin²(pi*n*x) on m equal cells. Evaluate the cosine
# sum independently as a polynomial at a primitive m-th root of unity.
for m in range(1, 13):
    for frequency in range(1, 17):
        p = sum(z ** ((frequency*j) % m) for j in range(m))
        q = s.rem(p, s.cyclotomic_poly(m, z), z)
        check("sampled real Fourier coefficient", q == (m if frequency % m == 0 else 0))
check("exact continuum sine-square integral", s.integrate(s.sin(s.pi*x)**2, (x, 0, 1)) == F(1,2))
for m in range(1, 21):
    sampled = sum(F(j,m).denominator <= m for j in range(1,m+1))
    check("rational denominator diagonal", sampled == m)

u = s.symbols("u", positive=True)
for power, expect in [(1, 1), (2, 2*n/3)]:
    tri = 2 * s.integrate((n**2*x)**power,(x,0,1/n))
    check("concentrating triangular profile", s.simplify(tri-expect) == 0)
for power, expect in [(1,1), (2, 2/(3*n))]:
    spread = 2 * s.integrate(((1-x/n)/n)**power,(x,0,n))
    check("spreading triangular profile", s.simplify(spread-expect) == 0)
check("geometric series integral", s.integrate(1/(1-x/2), (x,0,1)) == 2*s.log(2))

# The cosine Gram matrix on [0, 2*pi] gives the energy of each partial
# Fourier sum. Characterize the infinite series analytically by p-series.
gram = s.Matrix(6,6,lambda r,j:s.integrate(s.cos((r+1)*x)*s.cos((j+1)*x),(x,0,2*s.pi)))
check("gradient Fourier weights",gram == s.pi*s.eye(6))
for exponent,expect in [(2,s.pi**3/12),(3,s.pi**5/180)]:
    check("summable energy",s.pi*s.zeta(2*exponent-2)/2 == expect)
check("divergent gradient energy",s.zeta(1) == s.zoo)

# Check the two polarizations/directions using differential equations. Only
# Ey and Bz are nonzero and depend solely on x and t. The other components of
# curl/divergence vanish algebraically. The reverse wave is an original test.
for direction in (1,-1):
    field = s.cos(n*(x-direction*t))
    magnetic = direction*field
    check("Faraday", s.diff(field,x)+s.diff(magnetic,t) == 0)
    check("Ampere", s.diff(magnetic,x)+s.diff(field,t) == 0)
    density = (field**2+magnetic**2)/2
    flux = field*magnetic
    check("energy conservation",s.simplify(s.diff(density,t)+s.diff(flux,x)) == 0)
    check("mean energy",s.integrate(density.subs({n:2,t:0}),(x,0,2*s.pi)) == s.pi)
    check("opposite fluxes",s.integrate(flux.subs({n:2,t:0}),(x,0,2*s.pi)) == direction*s.pi)
    check("wrong magnetic sign fails", s.diff(field,x)-s.diff(magnetic,t) != 0)

stiffness = s.diag(1,1/n)
check("inverse directions",stiffness.inv() == s.diag(1,n))
A = s.Matrix([[2,1],[1,2]])
B = s.diag(1,2)
check("noncommuting test matrices",A*B != B*A)
check("inverse bound identity",A.inv()*(B-A)*B.inv() == A.inv()-B.inv())
check("fixed-k limit",s.limit(4*s.sin(k*a/2)**2/a**2,a,0) == k**2)
j = s.symbols("j",positive=True,integer=True)
cells = s.symbols("N",positive=True,integer=True)
energy = s.summation(((j-s.Rational(1,2))/cells)**2,(j,1,cells))/(2*cells)
check("cell-weighted storage",s.simplify(energy-(s.Rational(1,6)-1/(24*cells**2))) == 0)
step = lambda v: s.cancel(s.I + (-s.I)*v/(v-s.I))
check("three-cycle", [step(2*s.I),step(-s.I),step(s.I/2)] == [-s.I,s.I/2,2*s.I])
check("third iterate identity",s.cancel(step(step(step(z)))-z) == 0)
matched = (s.sqrt(3)+s.I)/2
check("matched termination",s.simplify(step(matched)-matched) == 0)

# Use peak phasors. The series inductor has unit current and the capacitor
# just after that inductor has voltage phasor matched - i.
capacitor_voltage = matched - s.I
instant_zero = (1+s.re(capacitor_voltage)**2)/2
instant_quarter = s.im(capacitor_voltage)**2/2
check("instantaneous energy", (instant_zero, instant_quarter) == (F(7,8),F(1,8)))
check("time-mean energy",(1+s.Abs(capacitor_voltage)**2)/4 == F(1,2))

def laminate(layers):
    displacement = 1 / sum(thickness/eps for thickness, eps in layers)
    errors = [F(0)]
    energy_density = F(0)
    field_variance = F(0)
    for thickness, eps in layers:
        field = displacement/eps
        errors.append(errors[-1]+(1-field)*thickness)
        energy_density += thickness*eps*field**2/2
        field_variance += thickness*(field-1)**2
    return displacement, energy_density, field_variance, max(map(abs, errors))

edge_aligned = laminate([(F(1,2),2),(F(1,2),8)])
phase_shifted = laminate([(F(1,4),2),(F(1,2),8),(F(1,4),2)])
check("aligned laminate",edge_aligned == (F(16,5),F(8,5),F(9,25),F(3,10)))
check("shifted laminate",phase_shifted == (F(16,5),F(8,5),F(9,25),F(3,20)))
print(json.dumps({
    "outcome":"pass", "sympy":s.__version__, "exact_quadrature_pairs":12*16,
    "Maxwell_mean_energy_both":"1/2", "Maxwell_mean_flux":["+1/2","-1/2"],
    "LC_instant_cell_energy":["7/8","1/8"], "LC_cycle_mean":"1/2",
    "normalized_cell_potential_error_aligned":str(edge_aligned[-1]),
    "normalized_cell_potential_error_shifted":str(phase_shifted[-1])
},indent=2))
