"""Check the real sharing, reading, and broadcasting circuits by their matrices."""

from itertools import product
import sympy as sp

i2 = sp.eye(2)
x = sp.Matrix([[0,1],[1,0]])
z = sp.diag(1,-1)
y = sp.I*x*z
h = (x+z)/sp.sqrt(2)
cx = sp.eye(4)
cx.row_swap(2,3)
kron = sp.kronecker_product


def projector(vector):
    return vector*vector.conjugate().T


def verify():
    bell = cx*kron(h,i2)
    phi = kron(z,i2)*bell[:,0]
    assert phi == sp.Matrix([1,0,0,-1])/sp.sqrt(2)
    ref_grade = kron(y,y)
    assert ref_grade * phi == -kron(x,x)*phi == kron(z,z)*phi == phi

    # Data then reference at each station. The adjoint Bell encoder decodes.
    decode = bell.T
    local = kron(y,y)
    assert local == -decode.T*kron(z,z)*decode
    for sign in (-1,1):
        mask = (sp.eye(4)-sign*kron(z,z))/2
        assert decode.T*mask*decode == (sp.eye(4)+sign*local)/2
    for column in range(4):
        coeff = sp.Matrix(2,2,list(bell[:,column]))
        assert coeff.T*coeff == i2/2

    # The nonselective coarse read marginalizes to a Y twirl on each reference.
    # Check its dual on a full reference operator basis; the data input can be arbitrary.
    for a,b in product((i2,x,y,z),repeat=2):
        op = kron(i2,a,i2,b)
        la,lb = kron(local,sp.eye(4)),kron(sp.eye(4),local)
        after = (op+la*op*la+lb*op*lb+la*lb*op*lb*la)/4
        assert after == kron(i2,(a+y*a*y)/2,i2,(b+y*b*y)/2)
    borrowed = projector(phi)
    ref_twirl = sum((gate*borrowed*gate for gate in
                     (sp.eye(4),kron(y,i2),kron(i2,y),ref_grade)),sp.zeros(4))/4
    assert ref_twirl == (sp.eye(4)+ref_grade)/4

    # A real isometry copies either Y eigenstate into the old and new rails.
    broadcast = sp.Matrix([[1,0],[0,1],[0,1],[-1,0]])/sp.sqrt(2)
    assert broadcast.T*broadcast == i2
    for sign in (-1,1):
        v = sp.Matrix([1,sign*sp.I])/sp.sqrt(2)
        assert broadcast*v == kron(v,v)
    first,second = kron(y,i2),kron(i2,y)
    assert broadcast.T*first*broadcast == broadcast.T*second*broadcast == y
    assert broadcast.T*first*second*broadcast == i2
    print("Exact signed Bell preparation, coarse versus fine parity reads, reference twirl and broadcast.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    verify()
