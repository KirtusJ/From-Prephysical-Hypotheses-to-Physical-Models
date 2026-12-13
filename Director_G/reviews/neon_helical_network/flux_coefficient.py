"""Independent finite-field Fourier extraction of the proposed extreme coefficient.

Test the full physical Bloch phases, including the half-link Landau phase.
The 16-point transforms resolve every exponent from -6 to +6.
"""
from itertools import product

P = 20161
GENERATOR = 13
INV3 = pow(3, -1, P)


def root(order):
    assert (P - 1) % order == 0
    return pow(GENERATOR, (P - 1) // order, P)


def determinant(matrix):
    result = 1
    for j, row in enumerate(matrix):
        pivot = next((k for k in range(j, len(matrix)) if matrix[k][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            matrix[j], matrix[pivot] = matrix[pivot], row
            row = matrix[j]
            result = -result
        result = result * row[j] % P
        inverse = pow(row[j], -1, P)
        for other in matrix[j + 1:]:
            if other[j]:
                multiple = other[j] * inverse % P
                for col in range(j, len(row)):
                    other[col] = (other[col] - multiple * row[col]) % P
    return result


def fiber_det(q, z, w, eigenvalue, cyclic):
    size = 3 * q
    matrix = [[eigenvalue * (i == j) for j in range(size)] for i in range(size)]
    for x, incoming, outgoing in product(range(q), range(3), range(3)):
        dx, dy = ((1, 0), (0, 1), (-1, -1))[outgoing]
        coin = int(outgoing == (incoming + 1) % 3) if cyclic else (
            2 - 3 * (incoming == outgoing)) * INV3
        phase = pow(root(2*q), (2*x + dx)*dy, P)
        hop = phase * pow(z, dx, P) * pow(w, dy, P)
        i, j = 3*((x + dx) % q) + outgoing, 3*x + incoming
        matrix[i][j] = (matrix[i][j] - hop*coin) % P
    return determinant(matrix)


if __name__ == "__main__":
    phases = [pow(root(16), i, P) for i in range(16)]
    for q, cyclic in product(range(1, 7), (False, True)):
        eigenvalue = 7
        total = sum(pow(z, -q, P) * fiber_det(q, z, w, eigenvalue, cyclic)
                    for z, w in product(phases, repeat=2))
        observed = total * pow(256, -1, P) % P
        expected = 0 if cyclic else -pow(-INV3, q, P) * pow(eigenvalue, 2*q, P) % P
        assert observed == expected, (q, cyclic, observed, expected)
        print(q, "cyclic" if cyclic else "endpoint", observed)
