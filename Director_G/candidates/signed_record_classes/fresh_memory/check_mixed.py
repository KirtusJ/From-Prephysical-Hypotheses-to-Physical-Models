"""Exact checks of closed mixed dephasing memories. Python 3.10+, SymPy."""

from itertools import combinations, permutations, product
from math import isqrt, lcm

import sympy as sp


def check_grams(controls, initial):
    words = list(product((0, 1), repeat=len(controls)))
    histories = {}
    for word in words:
        op = sp.eye(initial.rows)
        for bit, gate in zip(word, controls):
            if bit:
                op = gate*op
        histories[word] = op
    return sp.Matrix([[(initial*histories[right].H*histories[left]).trace().expand()
                       for right in words] for left in words])


def two_slots():
    g, s = sp.Rational(3, 5), sp.Rational(4, 5)
    identity, z = sp.eye(2), sp.diag(1, -1)
    x = sp.Matrix([[0,1],[1,0]])
    skew = sp.Matrix([[0,-1],[1,0]])
    target = sp.kronecker_product(*[sp.Matrix([[1,g],[g,1]])]*2)
    assert check_grams([z, g*identity+s*skew], (identity+g*z)/2) == target
    assert check_grams([g*identity+sp.I*s*x, g*identity+sp.I*s*z], identity/2) == target
    assert check_grams([z, skew], identity/2) == sp.eye(4)
    assert check_grams([z, g*identity+s*skew], identity/2) != target

    # Rule out every pair of native one-bit relative matrices, even solving
    # over all trace-one real symmetric initial matrices without positivity.
    g = sp.Rational(1, 8)
    rx, rz = sp.symbols("rx rz", real=True)
    rho = (identity+rx*x+rz*z)/2
    target = sp.kronecker_product(*[sp.Matrix([[1,g],[g,1]])]*2)
    controls = [op*sp.diag(a,b) for op in (identity,x) for a,b in product((-1,1),repeat=2)]
    for a, b in product(controls, repeat=2):
        differences = list(check_grams([a,b],rho)-target)
        assert sp.linsolve(differences, (rx,rz)) is sp.EmptySet
    print("Two-use Gram: calibrated mixed real and maximally mixed complex pass.")
    print("All 64 native single-rebit relative-control pairs fail at overlap 1/8.")


def four_squares(value):
    pair = {i*i+j*j:(i,j) for i in range(isqrt(value)+1)
            for j in range(isqrt(value-i*i)+1)}
    for part, (a,b) in pair.items():
        if value-part in pair:
            return a,b,*pair[value-part]
    raise ValueError("Missing four-square decomposition")


def small_dimension_obstructions():
    # An orthogonal dyadic 4x4 with a nonintegral column is half a sign
    # matrix. Enumerate all orthogonal such matrices, including row orders.
    counts = 0
    signs = list(product((-1,1), repeat=4))
    for chosen in combinations(signs, 4):
        if any(sum(x*y for x,y in zip(a,b)) for a,b in combinations(chosen, 2)):
            continue
        for rows in permutations(chosen):
            twice_trace = sum(row[j] for j, row in enumerate(rows))
            assert twice_trace % 2 == 0
            counts += 1
    assert counts == 768
    # Left multiplication by V-gI on 3x3 matrices has inertia (3,6)
    # here. Exhibit a three-dimensional totally isotropic subspace exactly.
    g = sp.Rational(1, 8)
    form = sp.kronecker_product(sp.diag(1,-1,-1)-g*sp.eye(3), sp.eye(3))
    vector = sp.Matrix([sp.sqrt((1+g)/2), sp.sqrt((1-g)/2), 0])
    subspace = sp.kronecker_product(vector, sp.eye(3))
    assert form.eigenvals() == {1-g:3, -1-g:6}
    assert subspace.T*subspace == sp.eye(3)
    assert subspace.T*form*subspace == sp.zeros(3)
    # T=3 requires a four-dimensional history subspace before the last slot.
    assert all(d*(d//2) < 2**(3-1) for d in (1,2,3))
    print("Four-mode native bound: all 768 nonintegral orthogonals have integer trace.")
    print("Odd dimension: (3,6) inertia and a 3-dimensional isotropic subspace verified.")


def native_gates(g):
    q, p = int(g.q), int(g.p)
    a,b,c,d = four_squares(q*q-p*p)
    left = sp.Matrix([[a,-b,-c,-d], [b,a,-d,c], [c,d,a,-b], [d,-c,b,a]])/q
    right = sp.Matrix([[0,-1,0,0], [1,0,0,0], [0,0,0,1], [0,0,-1,0]])
    eye = sp.eye(4)
    assert left*left.T == left.T*left == (1-g*g)*eye
    assert right.T == -right and right**2 == -eye and left*right == right*left
    def rotation(matrix):
        return (g*eye).row_join(-matrix.T).col_join(matrix.row_join(g*eye))
    first, second = rotation(left*right), rotation(left)
    assert first.T*first == second.T*second == sp.eye(8)
    return first,second


def reduce_dyadic(op):
    """Record 1/2/4-mode row operations and replay them to certify exact synthesis."""
    matrix = op.copy()
    ops = []
    walsh = sp.Matrix([[1,1,1,1], [1,-1,1,-1], [1,1,-1,-1], [1,-1,-1,1]])/2
    def apply(target, kind, inds):
        if kind == "flip":
            i, = inds
            target[i,:] = -target[i,:]
        elif kind == "swap":
            target.row_swap(*inds)
        else:
            block = walsh*target[inds,:]
            for k, i in enumerate(inds):
                target[i,:] = block[k,:]
    def add(kind, inds):
        ops.append((kind,inds))
        apply(matrix,kind,inds)
    for col in range(matrix.cols):
        while True:
            denominator = lcm(*(int(matrix[i,col].q) for i in range(col,matrix.rows)))
            assert denominator & (denominator-1) == 0
            if denominator == 1:
                break
            odd = [i for i in range(col,matrix.rows) if int(denominator*matrix[i,col])%2]
            assert len(odd)%4 == 0 and odd
            for i in odd:
                if int(denominator*matrix[i,col])%4 == 3:
                    add("flip",(i,))
            for k in range(0,len(odd),4):
                add("walsh",odd[k:k+4])
        row = next(i for i in range(col,matrix.rows) if matrix[i,col])
        if row != col:
            add("swap",(row,col))
        if matrix[col,col] == -1:
            add("flip",(col,))
    assert matrix == sp.eye(op.rows)
    # Each operation is self-inverse. Rebuild the original controlled map.
    for kind, inds in reversed(ops):
        apply(matrix,kind,inds)
    assert matrix == op
    return len(ops)


def embed(gate, data_bits, index):
    """Act on one data bit and the same trailing two helper bits in every slot."""
    d = 4*(1 << data_bits)
    out = sp.zeros(d)
    for basis in range(d):
        data, helper = divmod(basis,4)
        column = 4*((data >> index) & 1)+helper
        for row in range(8):
            bit, final_helper = divmod(row,4)
            final_data = (data & ~(1 << index)) | (bit << index)
            out[4*final_data+final_helper,basis] = gate[row,column]
    return out


def full_histories(g, slots):
    bits = (slots+1)//2
    first,second = native_gates(g)
    # Fix one mode of the shared seed, retain the columns for each maximally
    # mixed private data mode. Repeat for both a coherent shared preparation
    # and the fully mixed shared seed, checking all pairs of histories.
    data_dim = 1 << bits
    eye = sp.eye(4*data_dim)
    columns = [eye[:,range(h,4*data_dim,4)] for h in range(4)]
    coherent = (columns[0]+columns[2])/sp.sqrt(2)
    gates = [embed((first,second)[i%2],bits,i//2) for i in range(slots)]
    def gram(probe):
        arrays = [probe]
        for gate in gates:
            arrays = [x for a in arrays for x in (a,gate*a)]
        flat = sp.Matrix.hstack(*(m.reshape(m.rows*m.cols,1) for m in arrays))
        return flat.T*flat/data_dim
    words = list(product((0,1),repeat=slots))
    expected = sp.Matrix([[g**sum(a!=b for a,b in zip(h,k)) for h in words] for k in words])
    assert gram(coherent) == expected
    basis_grams = [gram(c) for c in columns]
    assert all(g == expected for g in basis_grams)
    mixed = sum(basis_grams,sp.zeros(2**slots))/4
    assert mixed == expected
    print(f"All {4**slots} history coefficients agree for overlap {g}, {slots} slots, "
          f"{bits} private data bits and 2 shared bits.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please run with assertions enabled (omit -O).")
    two_slots()
    small_dimension_obstructions()
    for g in (sp.Rational(1,8),sp.Rational(1,32)):
        gates = native_gates(g)
        # Each synthesis includes the branch-0 identity and branch-1 rotation.
        lengths = [reduce_dyadic(sp.diag(sp.eye(8),gate)) for gate in gates]
        print(f"Exact signed-mode synthesis at {g}: {lengths} operations respectively.")
        full_histories(g,4)
    full_histories(sp.Rational(1,8),5)
