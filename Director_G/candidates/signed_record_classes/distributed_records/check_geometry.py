"""Check signed circuits for complementarity and access to rectangular Shor codes.

Run python -B check_geometry.py with the standard library. The universal
bounds and source attributions are developed in geometry.md.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Rerun without -O or -OO to enable the checks.")


def cnot(state, control, target):
    assert control != target
    return {bits ^ (((bits >> control) & 1) << target): value
            for bits, value in state.items()}


def splitter(state, site):
    """Hadamard, with the common 1/sqrt(2) removed from both outputs."""
    result = Counter()
    mask = 1 << site
    for bits, value in state.items():
        result[bits & ~mask] += value
        result[bits | mask] += -value if bits & mask else value
    return {bits: value for bits, value in result.items() if value}


def masks(rows, width):
    return [((1 << width)-1) << (i*width) for i in range(rows)]


def encode(bit, rows, width):
    """Gate route, with the common factor 2^(-rows/2) removed."""
    state = {bit: 1}
    seeds = [i*width for i in range(rows)]
    for seed in seeds[1:]:
        state = cnot(state, 0, seed)
    for seed in seeds:
        state = splitter(state, seed)
        for offset in range(1, width):
            state = cnot(state, seed, seed+offset)
    formula = {sum(mask for mask, v in zip(masks(rows, width), choices) if v):
               (-1)**(bit*sum(choices)) for choices in product((0, 1), repeat=rows)}
    assert state == formula
    return state


def traces_for_region(columns, available):
    """Reduce VZV*, VXV*, and V(iY)V* using the four input matrix units.

    Multiplication of Y by i allows an exact signed-integer check of its
    imaginary coefficient. The stars here are transposes on the real encoder.
    """
    z, x, skew = Counter(), Counter(), Counter()
    zero, one = columns
    for a, b in product(zero, repeat=2):
        if (a ^ b) & ~available:
            continue
        key = (a & available, b & available)
        z[key] += zero[a]*zero[b]-one[a]*one[b]
        x[key] += zero[a]*one[b]+one[a]*zero[b]
        skew[key] += zero[a]*one[b]-one[a]*zero[b]
    return tuple(any(operator.values()) for operator in (z, x, skew))


def select_bit(mask):
    assert mask
    return (mask & -mask).bit_length()-1


def decode(state, row_masks, full_row, available):
    """Extract the logical input using only sites in the specified region."""
    pivot = select_bit(full_row)
    other = full_row ^ (1 << pivot)
    while other:
        site = select_bit(other)
        state = cnot(state, pivot, site)
        other ^= 1 << site
    for row in row_masks:
        if row != full_row:
            state = cnot(state, select_bit(row & available), pivot)
    return splitter(state, pivot), pivot


def full_geometry(rows, width):
    columns = [encode(bit, rows, width) for bit in (0, 1)]
    row_masks = masks(rows, width)
    occupancy = Counter()
    for region in range(1 << (rows*width)):
        full = next((row for row in row_masks if row & region == row), None)
        hits_all = all(row & region for row in row_masks)
        z, x, y = traces_for_region(columns, region)
        assert (z, x, y) == (full is not None, hits_all, full is not None and hits_all)
        occupancy[z, x] += 1
        if z and x:
            zero, pivot = decode(columns[0], row_masks, full, region)
            one, _ = decode(columns[1], row_masks, full, region)
            assert all(bits & (1 << pivot) == 0 for bits in zero)
            assert {bits | (1 << pivot): weight for bits, weight in zero.items()} == one
            assert sum(weight*weight for weight in zero.values()) == 2**(rows+1)
    # Independent counts. Each row has empty, partial, or full occupancy.
    all_regions = 2**(width*rows)
    no_full = (2**width-1)**rows
    partial_everywhere = (2**width-2)**rows
    both = no_full-partial_everywhere  # all rows touched, minus none full
    neither = no_full-partial_everywhere  # none full, minus all rows touched
    expected = {(True, True): both, (False, False): neither,
                (False, True): (2**width-2)**rows, (True, False): all_regions-no_full-both}
    assert all(occupancy[category] == count for category, count in expected.items())

    for j in range(width):
        column = sum(1 << (i*width+j) for i in range(rows))
        for logical in (0, 1):
            corrupted = {bits: (-1)**((bits & column).bit_count())*value
                         for bits, value in columns[logical].items()}
            assert corrupted == columns[1-logical]
    return tuple(occupancy[category] for category in
                 ((False, False), (True, False), (False, True), (True, True)))


def saturating_meter():
    """Build the four effects from the two coherent input-column amplitudes."""
    alpha, beta = Fraction(12, 13), Fraction(5, 13)
    bz, bx = alpha**2-beta**2, 2*alpha*beta
    assert (bz, bx) == (Fraction(119, 169), Fraction(120, 169))
    assert bz*bz+bx*bx == 1
    # Conditional XOR into the noisy blank, followed by H on the source.
    # Two further copies of each coordinate must agree within their bank.
    columns = []
    for logical in (0, 1):
        state = cnot({logical: alpha, logical | 2: beta}, 0, 1)
        state = splitter(state, 0)
        for target, source in ((2, 1), (3, 1), (4, 0), (5, 0)):
            state = cnot(state, source, target)
        columns.append(state)
    for bits, v0 in columns[0].items():
        v1 = columns[1][bits]
        x, z = 1-2*(bits & 1), 1-2*((bits >> 1) & 1)
        assert (bits >> 2) & 3 == (3 if z == -1 else 0)
        assert (bits >> 4) & 3 == (3 if x == -1 else 0)
        # The splitter's common factor contributes 1/2 to each Gram.
        assert (v0*v0/2, v0*v1/2, v1*v1/2) == ((1+z*bz)/4, x*bx/4, (1-z*bz)/4)
    assert len(columns[0]) == len(columns[1]) == 4
    return (1+bz)/2, (1+bx)/2


def local_cone(rows, width):
    row_masks = masks(rows, width)
    for i, j in product(range(rows), range(width)):
        for depth in range(rows+width):
            region = sum(1 << (x*width+y) for x, y in product(range(rows), range(width))
                         if abs(x-i)+abs(y-j) <= depth)
            assert any(region & row == row for row in row_masks) == (depth >= max(j, width-1-j))
            assert all(region & row for row in row_masks) == (depth >= max(i, rows-1-i))


def majority_countercontrol(readers, individual_cap):
    threshold = readers//2+1
    assert readers % 2 == 1
    bad = min(Fraction(1), readers*individual_cap/threshold)
    outcomes = list(combinations(range(readers), threshold))
    per_outcome = bad/len(outcomes)
    for i in range(readers):
        individual = sum(per_outcome for outcome in outcomes if i in outcome)
        assert individual == bad*threshold/readers and individual <= individual_cap
    return bad


if __name__ == "__main__":
    pz, px = saturating_meter()
    print(f"Disjoint banks: Z success {pz}, X success {px}, squared biases sum to 1.")
    for rows, width in ((2, 2), (2, 3), (3, 2), (3, 3)):
        counts = full_geometry(rows, width)
        print(f"{rows} x {width}: neither, Z only, X only, full = {counts}; "
              "every authorized subset decoded, every noisy column flipped every row.")
    local_cone(3, 5)
    local_cone(6, 4)
    print("Checked all nearest-neighbor light-cone thresholds on two further rectangles.")
    assert majority_countercontrol(3, Fraction(1, 3)) == Fraction(1, 2)
    assert majority_countercontrol(5, Fraction(2, 3)) == 1
    print("Three individual error rates of 1/3 permit majority error 1/2.")
