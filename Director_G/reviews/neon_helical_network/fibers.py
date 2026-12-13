"""Exact parity-cell Bloch determinant at pi through the primitive parallelogram."""
import sympy as s
I=s.I
T=2*s.ones(3)/3-s.eye(3)

def fiber(z,w):
    """First three rails have even x; z translates a pair of x cells, w one y cell."""
    U=s.zeros(6)
    z,w=map(s.sympify,(z,w))
    for parity in range(2):
        destinations=[((1-parity)*3,z if parity else 1),
                      (parity*3+1,(-1)**parity*w),
                      ((1-parity)*3+2,I*(-1)**parity/w*(1 if parity else 1/z))]
        for j,(row,weight) in enumerate(destinations):
            for h in range(3): U[row,3*parity+h]=weight*T[j,h]
    return U

if __name__=='__main__':
    l,x=s.symbols("l x")
    z,w=s.symbols("z w",nonzero=True)
    a=-(z+w**2+1/(z*w**2))/9
    conjugate=a.subs({z:1/z,w:1/w},simultaneous=True)
    got=fiber(z,w).charpoly(l).as_expr()
    assert s.cancel(got-(l**6+a*l**4-conjugate*l**2-1))==0
    p=3*x**3-x**2+x-3
    q=9*x**3+(1-2*I)*x**2-(1+2*I)*x-9
    for uv,f,k in [((1,1),p,3),((I,I),q,9)]:
        U=fiber(*uv)
        assert (U.H*U-s.eye(6)).is_zero_matrix
        assert s.expand(k*U.charpoly(l).as_expr()-f.subs(x,l**2))==0
    assert s.resultant(p,q,x)==-4032*I
    for u in (-1,1):
        for v in (-1,1):
            assert s.rem(fiber(u,v).charpoly(l).as_expr(),l**2-1,l)==0
    print("All fiber, unitarity and resultant checks passed.")
