"""Independent algebra and calibration checks. Requires SymPy."""
from fractions import Fraction as Q
from sympy import symbols, expand, discriminant

def zero(x):
    if expand(x) != 0:
        raise ArithmeticError(expand(x))

x,y,s,r = symbols('x y s r')
# Branch 1b. After the AM-GM bound use 3r = 4xy-x^2-y^2-2s.
a=4*x*y-x*x-y*y
lower=x*(x+y)*(y*y-r) - s*(x*x/2+2*r)-s*s
sos=(s+(x-2*y)*(5*x-2*y)/4)**2+(x-2*y)**2*(9*a+5*y*y)/16
zero(3*lower.subs(r,(a-2*s)/3)-sos)
# Branch 2. r denotes the unused squared norm.
u=((x-y)**2+3*r)/2
off = u*u+(y*y-r)*u-r*x*x
zero(discriminant(off,r)+(x-2*y)**2*(3*x*x-4*y*y)/4)
zero(expand(off).coeff(r,1)+y*(4*x-5*y)/2)
diag=(x*x+u)*(y*y+u)-(x*x+u)*r-(r/2+x*y-u)**2
zero(diag-(x-y)**2*(x+y)**2/2-r*(2*(x+y)*(x+3*y)-r)/4)
# Sharp threshold, including both endpoints of the spectral interval.
for i in range(101):
    q=Q(i,100)
    e=(1-q)/(9-q)
    for z in [Q(0),e/2,e,e+Q(1,100),Q(1,2)]:
        U,L=1+z,1-z
        signed=2*U-L/2+q*L/2
        coherent=2*L
        if (signed<coherent)!=(z<e) or (signed==coherent)!=(z==e):
            raise ArithmeticError((i,z))
# Switched saturator. In units of 1/sqrt(2), A=(e1,e1), B=(-e1,e2).
A=((1,0),(1,0))
B=((-1,0),(0,1))
C=tuple(tuple(i+j for i,j in zip(a,b)) for a,b in zip(A,B))
def energy(X):
    return Q(sum(v*v for a in X for v in a),2)
def read(X):
    return Q(sum(sum(a)**2 for a in zip(*X)),4)
if [energy(x) for x in (A,B,C)]!=[1,1,1] or [read(x) for x in (A,B,C)]!=[1,Q(1,2),Q(1,2)]:
    raise ArithmeticError('switched example')
print('Dual identities, 505 exact comparisons and two-label example passed.')
