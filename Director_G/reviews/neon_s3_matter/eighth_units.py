"""Independent modulo-three proof using units in a quotient ring (no field choice)."""
from sympy import Matrix, Poly, symbols, gcd
x=symbols('x')
def poly(t):return Poly(t,x,modulus=3)
mod=poly(x**4+1)
def reduce(t):return poly(t)%mod
def unit(t):return gcd(reduce(t),mod).degree()==0
C=Matrix([[1,1,2],[1,1,-1],[1,-1,0]])
from sympy import diag
z=Matrix([1,1,-1])
for k in range(1,8):
    M=C.T*diag(1,2*x**(3*k),3*x**(2*k))*C
    witness=(1-x**(3*k))*z*z.T
    assert all(reduce(diff).is_zero for diff in M-witness)
    assert unit(1-x**(3*k))
    assert unit(1+x**k+x**(2*k))
    assert unit(x**k)
print("All seven magnetic factors, electric links between magnetic factors and endpoint units checked in F3[x]/(x^4+1).")
