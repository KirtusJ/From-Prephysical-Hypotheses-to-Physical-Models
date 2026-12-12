"""Exact finite checks for an interference-null reference and two-copy positivity.

Run with Python and SymPy. The inputs below are candidate event kernels, not
experimental data. Compare Boës–Navascués, arXiv:1609.09723, Lemma 3, and
Dowker–Wilkes, arXiv:2011.06120, Lemma 12. All matrix products and event masks
are constructed here; no externally transcribed result is used as an input.
"""
from itertools import combinations, product
import json
from sympy import I, Matrix, Rational, diag, expand, kronecker_product, symbols


def event_weight(kernel, indices):
    return expand(sum(kernel[j, k] for j in indices for k in indices))


def event_weights(kernel):
    # Imaginary entries cancel on every indicator since the matrix is Hermitian.
    real = kernel.applyfunc(lambda z: expand(z).as_real_imag()[0])
    return [event_weight(real, ids) for size in range(1, real.rows + 1)
            for ids in combinations(range(real.rows), size)]


def tensor_event(kernel, words):
    return expand(sum(prod_entries(kernel, u, v) for u in words for v in words))


def prod_entries(kernel, u, v):
    value = 1
    for left, right in zip(u, v):
        value *= kernel[left, right]
    return value


def sign_fibers(values):
    # On the product of k exact dark pairs, each history carries parity ±1;
    # there are 2^(k-1) words of either sign. Each coefficient gets its own
    # fiber, so the same word may be used for two distinct candidate atoms.
    largest = max(abs(v) for v in values)
    k = 1 + (max(1, largest) - 1).bit_length()
    words = list(product(range(2), repeat=k))
    positive = [w for w in words if sum(w) % 2 == 0]
    negative = [w for w in words if sum(w) % 2 == 1]
    selected = []
    for index, value in enumerate(values):
        choices = positive if value >= 0 else negative
        selected.extend((index, word) for word in choices[:abs(value)])
    return k, selected


def parity_block(kernel, copies):
    words = list(product(range(2), repeat=copies))
    classes = [[w for w in words if sum(w) % 2 == p] for p in (0, 1)]
    return Matrix(2, 2, lambda j, k: expand(sum(prod_entries(kernel, a, b)
                                    for a in classes[j] for b in classes[k])))


def run():
    s, t, re, im = symbols("s t re im", real=True)
    symbolic = Matrix([[s, re + I*im], [re - I*im, t]])
    triple = tensor_event(symbolic, [(0, 0, 1), (1, 1, 0)])
    assert expand(triple - (s**2*t+s*t**2+2*re*(re**2+im**2))) == 0
    dark_triple = expand(triple.subs(re, -(s+t)/2))
    assert expand(dark_triple + (s+t)*((s-t)**2/4+im**2)) == 0

    # This complete, normalized fake reference has one ordinary bright atom.
    # Both marginals and the dark union look admissible through two copies.
    fake = diag(Matrix([[1, -1 + I/2], [-1 - I/2, 1]]) / 4, 1)
    assert event_weight(fake, range(3)) == 1 and event_weight(fake, [0, 1]) == 0
    fake_one = event_weights(fake)
    fake_two = event_weights(kronecker_product(fake, fake))
    assert len(fake_one) == 7 and len(fake_two) == 511
    assert min(fake_one) == min(fake_two) == 0
    fake_three = tensor_event(fake, [(0, 0, 1), (1, 1, 0)])
    assert fake_three == -Rational(1, 128)

    candidate = Matrix([[1, 1+I], [1-I, 1]]) / 4
    square = kronecker_product(candidate, candidate)
    assert event_weight(candidate, [0, 1]) == 1
    # Entrywise real parts of both powers are nonnegative. Their indicator
    # weights are monotone under inclusion, between zero and one.
    assert all(expand(z).as_real_imag()[0] >= 0 for matrix in (candidate, square) for z in matrix)
    direct = event_weights(square)
    assert min(direct) == Rational(1, 16) and max(direct) == 1 and len(direct) == 15
    reference = diag(Matrix([[1, -1], [-1, 1]]) / 4, 1)
    assert event_weight(reference, range(3)) == 1
    joint = kronecker_product(square, reference)
    # Candidate pair 01 gets positive reference atom 0; 10 gets negative atom 1.
    joint_weight = event_weight(joint, [1*3 + 0, 2*3 + 1])
    assert joint_weight == candidate.det()/2 == -Rational(1, 32)
    second = Matrix([[2, 2+2*I],[2-2*I, 3]])/9
    assert second.applyfunc(lambda z:z.as_real_imag()[0]).det() == Rational(2, 81)
    assert second.det() == -Rational(2, 81)
    second_square = kronecker_product(second, second)
    assert all(expand(z).as_real_imag()[0] >= 0 for z in second_square)

    # A normalized physical reference can complete this positive-definite
    # two-history block with an orthogonal atom of weight 1/2. The destructive
    # pair still has strictly positive weight A=1/2; B=1 and h is complex.
    noisy = Matrix([[2, -1+I], [-1-I, 4]]) / 8
    assert noisy.det() == Rational(3,32)
    A = event_weight(noisy, [0, 1])
    B = noisy[0,0] + noisy[1,1] - noisy[1,0] - noisy[0,1]
    swap = Matrix([[0, 1], [1, 0]])
    v, u = Matrix([1,-1]), Matrix([1,1])
    actual_events = []
    for n in (1, 2, 3):
        compressed = parity_block(noisy, n)
        flip = swap*compressed*swap
        effective = (compressed + flip)/2
        assert effective == (A**n*u*u.T + B**n*v*v.T)/4
        # Use the two actual parity-assignment events; their average agrees
        # with the effective-block prediction even with hidden complex phase.
        weights = [event_weight(kronecker_product(square, reference_block), [2, 5])
                   for reference_block in (compressed, flip)]
        assert sum(weights)/2 == (-B**n + 3*A**n)/32
        actual_events.append([str(w) for w in weights])
    assert actual_events[:2] == [["1/64", "1/64"], ["-1/128", "-1/128"]]
    # A common global relabel of two blocks can retain cross terms. The
    # independence of the two relabels is needed to realize effective⊗².
    assert (kronecker_product(compressed, compressed) + kronecker_product(flip, flip))/2 != kronecker_product(effective, effective)

    a, b, h, j = symbols("a b h j", real=True)
    D = Matrix([[a, h + I*j], [h - I*j, b]])
    u, v = Matrix(symbols("u0 u1", real=True)), Matrix(symbols("v0 v1", real=True))
    wedge = kronecker_product(u, v) - kronecker_product(v, u)
    product_weight = (wedge.T*kronecker_product(D, D)*wedge)[0]
    mixed = (u.T*D*v)[0]
    gram = (u.T*D*u)[0]*(v.T*D*v)[0] - mixed*mixed.conjugate()
    assert expand(product_weight-2*gram) == 0
    z = u + I*v
    assert expand((z.conjugate().T*D*z)[0] -
                  ((u.T*D*u)[0] + (v.T*D*v)[0] - 2*mixed.as_real_imag()[1])) == 0

    # Reconstruct nontrivial signed integer coefficients from indicator masks.
    vector = [3, -4, 0, 1]
    k, event = sign_fibers(vector)
    block = Matrix([[1, -1], [-1, 1]]) / 4
    direct_mask_weight = expand(sum(square[i, j]*prod_entries(block, w, z)
                                    for i, w in event for j, z in event))
    expected = Rational(1, 4)**k * (Matrix(vector).T*square*Matrix(vector))[0]
    assert expand(direct_mask_weight-expected) == 0
    assert k == 3
    return {"symbolic_dark_triple": "-(s+t)*((s-t)^2/4+im^2)",
            "fake_reference_self_tests": {"single_nonempty": len(fake_one),
                                          "two_nonempty": len(fake_two),
                                          "minimum": "0", "three_copy_event": str(fake_three)},
            "complex_candidate": {"determinant": str(candidate.det()),
                                  "minimum_two_copy_nonempty_indicator": str(min(direct)),
                                  "maximum_two_copy_indicator": str(max(direct)),
                                  "signed_two_copy_event": str(joint_weight)},
            "imperfect_reference": {"A":str(A), "B":str(B),
                                    "actual_parity_relabels_at_1_2_3_copies":actual_events},
            "integer_fiber": {"vector": vector, "reference_copies": k,
                              "selected_joint_atoms": len(event), "weight": str(direct_mask_weight)},
            "symbolic_wedge_identity": True, "symbolic_complex_quadratic_identity": True}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
