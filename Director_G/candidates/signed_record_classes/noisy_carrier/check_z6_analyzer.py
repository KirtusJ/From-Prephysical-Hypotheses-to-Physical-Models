"""Check the gain-class analyzer for Z6-09, including blind fringe settings."""
from itertools import product
import sympy as sp


def roots_check():
    w = sp.symbols("w")
    total = 0
    for order in range(2,25):
        cyc = sp.Poly(sp.cyclotomic_poly(order,w),w)
        one = sp.Poly(1,w)
        W = sp.Poly(w,w)
        ov_num = phase = one
        for n in range(2*order+1):
            # Twice Re(ov^n) multiplied by (2w)^n.
            vanishes = (ov_num*(one+phase)).rem(cyc).is_zero
            assert vanishes == (n>0 and (order==2 or (2*n)%(2*order)==order))
            ov_num = (ov_num*(one+W)).rem(cyc)
            phase = (phase*W).rem(cyc)
            total += 1
    return total


def analyzer_check():
    w = (1+sp.I*sp.sqrt(3))/2
    H = sp.Matrix([[1,1],[1,-1]])/sp.sqrt(2)
    bit0 = sp.Matrix([1,0])
    def D(z):
        return sp.diag(1,z)
    def weight(v):
        return sp.simplify((v.H*v)[0])
    h,u = H*bit0,D(w)*H*bit0
    read = H*D(w)
    assert sp.simplify(read.H*read)==sp.eye(2)
    for row,col in product(range(2),repeat=2):
        assert sp.simplify(abs(read[row,col])**2)==sp.Rational(1,2)
    assert [sp.simplify(abs((read*r)[0])**2) for r in (h,u)]==[sp.Rational(3,4),sp.Rational(1,4)]
    for n in (1,2,3,4):
        left,right = h,u
        for _ in range(n-1):
            left,right = sp.kronecker_product(left,h),sp.kronecker_product(right,u)
        standard = weight((left+right)/2)
        assert standard == [sp.Rational(7,8),sp.Rational(11,16),sp.Rational(1,2),sp.Rational(23,64)][n-1]
        # Compensating read for two untouched records.
        if n == 2:
            assert weight((left+sp.conjugate(w)*right)/2) == sp.Rational(7,8)
        if n == 3:
            assert weight((left+sp.conjugate(w)*right)/2) == sp.Rational(25,32)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("Zero-real-overlap criterion:",roots_check(),"exact cyclotomic tests.")
    analyzer_check()
    print("Native 6th-root analyzer: record scores 3/4 and 1/4; two-copy compensated port 7/8.")
