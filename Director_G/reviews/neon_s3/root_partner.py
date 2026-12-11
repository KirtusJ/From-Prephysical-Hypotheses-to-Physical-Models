"""Exact reconstruction of a three-loop orbit distribution from a joint pair read."""
from itertools import product
from sympy import Matrix, eye, prod, sqrt, zeros
from loop_orientation import G, char, inverse, mul, orbit


def coefficients(measured, true):
    # T times 6 and T^-1 times 3, respectively.
    if measured == true:
        return 4, 5
    same_parity = char(mul(inverse(measured),true)) == -1
    return (1,-1) if same_parity else (0,0)


def orbit_matrices(n):
    groups = {min(orbit(triple)):orbit(triple) for triple in product(G,repeat=n)}
    groups = dict(sorted(groups.items()))
    forward, backward = [], []
    for labels in groups.values():
        forward_row, backward_row = [], []
        for source in groups:
            terms = [list(zip(*(coefficients(h,g) for h,g in zip(target,source))))
                     for target in labels]
            forward_row.append(sum(prod(a) for a,b in terms))
            backward_row.append(sum(prod(b) for a,b in terms))
        forward.append(forward_row)
        backward.append(backward_row)
    return Matrix(forward)/6**n, Matrix(backward)/3**n


if __name__ == "__main__":
    # Construct the real standard representation on the plane of vectors
    # of coordinate sum zero; evaluate the effects without using characters.
    basis = Matrix([[1/sqrt(2),1/sqrt(6)],[-1/sqrt(2),1/sqrt(6)],[0,-2/sqrt(6)]])
    vectors = {}
    for g in G:
        permutation = eye(3)[:,list(g)]
        rotation = basis.T * permutation * basis
        vectors[g] = rotation.reshape(4,1)/sqrt(2)
    effects = {h:2*v*v.T/3 for h,v in vectors.items()}
    assert sum(effects.values(),zeros(4))==eye(4)
    for h,effect in effects.items():
        for g,v in vectors.items():
            assert 6*(v.T*effect*v)[0] == coefficients(h,g)[0]
    for n in (1,2,3):
        t,u = orbit_matrices(n)
        assert u*t == eye(t.rows)
        assert all(sum(t[:,j])==1 for j in range(t.cols))
        print(n, "gauge-orbit outcomes",t.rows,"exact inversion verified")
