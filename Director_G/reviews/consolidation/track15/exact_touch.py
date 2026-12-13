"""Exact q=3 touching using a ninth-order matrix over the 18th cyclotomic field."""
from sympy import QQ
from sympy.polys.matrices import DomainMatrix

K = QQ.cyclotomic_field(18)
z = K.unit    # exp(i*pi/9), in the specified embedding
w = z**6
U = [[K.zero for j in range(9)] for i in range(9)]
for x in range(3):
    for j, (dx,dy) in enumerate(((1,0),(0,1),(-1,-1))):
        wrap,y = divmod(x+dx,3)
        exponent = (0,6*x,3-6*x)[j] - 3*wrap - dy
        for b in range(3):
            U[3*y+j][3*x+b] = z**(exponent%18) * ((1-w)/3 + (w if j==b else 0))
coeff=DomainMatrix(U,(9,9),K).charpoly()
a,b=z**3,z**12
expected=[K.one,K.zero,K.zero,-a-2*b,K.zero,K.zero,2*a*b+b*b,K.zero,K.zero,-a*b*b]
assert coeff==expected
print("charpoly = (lambda^3-z^3)(lambda^3-z^12)^2 at k1=pi/3, k2=pi/9, z=exp(i*pi/9)")
