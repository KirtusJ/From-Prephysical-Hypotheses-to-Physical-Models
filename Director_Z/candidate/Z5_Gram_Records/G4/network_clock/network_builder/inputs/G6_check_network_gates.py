"""Check the Z5/G6 gate interface for the six Pauli bisectors in Renou et al."""
from collections import deque
from sympy import I, Matrix, eye, kronecker_product, simplify, sqrt


def check():
    h = Matrix([[1,1],[1,-1]])/sqrt(2)
    s = Matrix.diag(1,I)
    t = Matrix.diag(1,(1+I)/sqrt(2))
    x = Matrix([[0,1],[1,0]])
    y = Matrix([[0,-I],[I,0]])
    z = Matrix.diag(1,-1)
    axes = (x,y,z,-x,-y,-z)
    labels = ('X','Y','Z','-X','-Y','-Z')
    from_basis = (t*x*t.H).applyfunc(simplify)
    assert from_basis == (x+y)/sqrt(2)
    queue = deque([(eye(2),'')])
    seen,covered = set(),{}
    while queue:
        u,word = queue.popleft()
        action = tuple(axes.index((u*a*u.H).applyfunc(simplify)) for a in (x,y))
        if action in seen:
            continue
        seen.add(action)
        i,j=action
        # The ordered images of X,Y fix the eight-root bisector as their sum.
        covered.setdefault(tuple((axes[i]+axes[j])/sqrt(2)),word)
        for gate,name in ((h,'H'),(s,'S')):
            queue.append(((gate*u).applyfunc(simplify),word+name))
    assert len(seen)==24
    for i,j in ((2,0),(2,1),(0,1)):
        for sign in (1,-1):
            target = tuple((axes[i]+sign*axes[j])/sqrt(2))
            assert target in covered
            print(labels[i], '+' if sign==1 else '-', labels[j],
                  'Clifford after T on the X axis:', covered[target] or 'identity')
    # Bell preparation is the inverse of a computational Bell read.
    cnot = Matrix([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
    prep = cnot * kronecker_product(h,eye(2))
    assert prep[:,0] == Matrix([1,0,0,1])/sqrt(2)
    assert prep.H*prep == eye(4)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()

