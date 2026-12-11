"""Reconstruct a Hermitian history matrix using sparse indicator-event weights."""
from itertools import combinations, product
from math import comb
import sympy as sp


def weights(matrix, subset):
    return sp.expand(sum(matrix[a, b] for a in subset for b in subset))


def reconstruct(d, single, pair):
    labels = list(combinations(range(d), 2))
    diag = [single([i]) for i in range(d)]
    real, squares = {}, {}
    for edge in labels:
        i, j = edge
        real[edge] = (single([i, j]) - diag[i] - diag[j]) / 2
        modulus2 = (pair([(i, j), (j, i)]) - 2*diag[i]*diag[j]) / 2
        squares[edge] = sp.expand(modulus2 - real[edge]**2)
    assert all(x >= 0 for x in squares.values()), "negative inferred imaginary square"
    imag = dict.fromkeys(labels, 0)
    if labels and max(squares.values()) > 0:
        pivot = max(labels, key=squares.get)
        k, l = pivot
        imag[pivot] = sp.sqrt(squares[pivot])
        for i, j in labels:
            if (i, j) == pivot:
                continue
            cross = (pair([(i, k), (j, l)]) - diag[i]*diag[k] - diag[j]*diag[l])/2
            imag[i, j] = sp.simplify((real[i, j]*real[pivot] - cross) / imag[pivot])
            assert sp.expand(imag[i, j]**2 - squares[i, j]) == 0
    result = sp.diag(*diag)
    for i, j in labels:
        result[i, j] = real[i, j] + sp.I*imag[i, j]
        result[j, i] = sp.conjugate(result[i, j])
    return result


def check(matrix):
    n = matrix.rows
    squared = sp.kronecker_product(matrix, matrix)
    def single(subset):
        return weights(matrix, subset)
    def pair(subset):
        return weights(squared, [n*i+j for i,j in subset])
    output = reconstruct(n, single, pair)
    assert output == matrix or output == matrix.conjugate()
    return single, pair


if __name__ == "__main__":
    i = sp.I
    matrices = [sp.Matrix([[4,i,sign*i],[-i,4,0],[-sign*i,0,4]])/12 for sign in (1,-1)]
    for d in matrices:
        assert d.is_positive_definite and sum(d)==1
    panels = [check(d) for d in matrices]
    for size in range(4):
        for subset in combinations(range(3), size):
            assert panels[0][0](subset) == panels[1][0](subset)
    for a, b in combinations(range(3), 2):
        assert panels[0][1]([(a,b),(b,a)]) == panels[1][1]([(a,b),(b,a)])
    values = [pair([(0,0),(1,2)]) for _,pair in panels]
    assert values == [sp.Rational(5,24), sp.Rational(17,72)]
    check(matrices[0].conjugate())
    check(sp.diag(sp.Rational(3,4),sp.Rational(1,4)))
    check(sp.Matrix([[1,1+i],[1-i,1]])/4)
    check(sp.ones(1))
    print("Relative signs from one mixed event:", values)

    # Ideal four histories of the measured optical event, ordered 00,01,10,11.
    paths = sp.Matrix([[-1, 0], [0, i], [1, 0], [0, i]])/2
    event = sp.Matrix([[1, 1, 0, 1], [0, 0, 1, 0]])
    vectors = event * paths
    optical = vectors.conjugate() * vectors.T
    assert optical == sp.Matrix([[5, -1], [-1, 1]])/4
    # Only the coarse two-event description is required of these rivals.
    components = [optical + sign*sp.Matrix([[0, i], [-i, 0]])/2 for sign in (1, -1)]
    assert all(k.is_positive_semidefinite and sum(k) == 1 for k in components)
    independent = sp.kronecker_product(optical, optical)
    def coupled(reverse):
        return sum((sp.kronecker_product(k, components[j ^ reverse])
                    for j,k in enumerate(components)), sp.zeros(4))/2
    predictions = []
    minus_weights = []
    for joint in (coupled(1), independent, coupled(0)):
        # Marginalize the *event matrix* in either system by summing over both
        # row and column indices of the other system, not by a partial trace.
        for m,n in product(range(2), repeat=2):
            left = sum(joint[2*m+a, 2*n+b] for a,b in product(range(2), repeat=2))
            right = sum(joint[2*a+m, 2*b+n] for a,b in product(range(2), repeat=2))
            assert sp.expand(left) == sp.expand(right) == optical[m,n]
        predictions.append(weights(joint, [1,2]))
        contrast = sp.Matrix([0,1,-1,0])
        minus_weights.append(sp.expand((contrast.T*joint*contrast)[0]))
    assert predictions == [sp.Rational(1,4),sp.Rational(3,4),sp.Rational(5,4)]
    assert minus_weights == [1,sp.Rational(1,2),0]
    assert [p/(p+m) for p,m in zip(predictions,minus_weights)] == [
        sp.Rational(1,5),sp.Rational(3,5),1]
    print("Crossed optical event, opposite / independent / shared phases:", predictions)

    fine_pair = sp.kronecker_product(paths, paths)
    words = [4*a+b for a,b in product(range(4), repeat=2) if (a == 2) != (b == 2)]
    assert len(words) == 6
    accepted = sum((fine_pair.row(word) for word in words), sp.zeros(1, 4))/sp.sqrt(6)
    assert (accepted * accepted.H)[0] == sp.Rational(1, 8)
    difference = sum(((1 if word%4 == 2 else -1)*fine_pair.row(word)
                      for word in words), sp.zeros(1, 4))/sp.sqrt(6)
    assert (difference*difference.H)[0] == sp.Rational(1, 12)
    tags = [paths*sp.Matrix([1,sign]) for sign in (1,-1)]
    reduced = (tags[0]*tags[0].H + tags[1]*tags[1].H)/2
    assert reduced == paths*paths.H and reduced.trace() == 1
    hadamard = sp.Matrix([[1,1],[1,-1]])/sp.sqrt(2)
    analyzer = sp.kronecker_product(hadamard,hadamard)*sp.diag(-1,-i,1,-i)
    assert analyzer*tags[0] == sp.eye(4).col(0)
    assert analyzer*tags[1] == sp.eye(4).col(1)
    for j,sign_correlation in enumerate((-1,0,1)):
        rates = [0,0]
        for a,b in product(range(2), repeat=2):
            pairing = sp.Rational(1 + sign_correlation*(-1)**(a+b), 4)
            psi = sp.kronecker_product(tags[a],tags[b])
            for port in range(2):
                amplitude = sum(psi[word]*(-1 if port and word%4 != 2 else 1)
                                for word in words)/sp.sqrt(6)
                rates[port] += pairing*amplitude*sp.conjugate(amplitude)
        assert [sp.expand(x) for x in rates] == [predictions[j]/6, sp.sympify(minus_weights[j])/6]
    low = sum(comb(17,k)*4**(17-k) for k in range(7))/sp.Integer(5)**17
    middle = sum(comb(17,k)*3**k*2**(17-k) for k in range(7,17))/sp.Integer(5)**17
    assert min(low,middle) > sp.Rational(95,100)
    print("Correct decisions in 17 named tags:", float(low), float(middle), 1)
