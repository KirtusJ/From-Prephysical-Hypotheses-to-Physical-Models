"""Exact electric-only native syntheses on the specified S3 link at the packet angles."""

from itertools import product

from check_gates import check_flat_columns, cyclotomic_sum, mul, root_power


def expected_numerator(row, col, z):
    """Six times [z I +(1-z)P1 +(z^2-z)Psign] as a sum of 24th roots."""
    sign = 12 * ((row // 3) ^ (col // 3))
    return cyclotomic_sum([z] * (6 * int(row == col)) + [0, z+12, 2*z+sign, z+12+sign])


def scratch_sign():
    # Six F_3 D steps. Idle branch D=I, active D=diag(1,omega,omega).
    # F_3^6 is inversion J; (F_3 D)^6=-I. Undo J on the idle branch.
    for active, col in product(range(2), range(3)):
        state = [[0] if row == col else [] for row in range(3)]
        for _ in range(6):
            state = [[(p + 8 * (row*i + active*int(i != 0))) % 24
                      for i in range(3) for p in state[i]] for row in range(3)]
        for row, paths in enumerate(state):
            target_row = col if active else -col % 3
            target = [12 * active] * (27 * int(row == target_row))
            assert cyclotomic_sum(paths) == cyclotomic_sum(target)


def cube_root_link():
    # A dephased order-six Butson matrix. Only its first row is prescribed.
    tao = [[0,0,0,0,0,0], [0,0,1,1,2,2], [0,1,0,2,2,1],
           [0,1,2,0,1,2], [0,2,2,1,0,1], [0,2,1,2,1,0]]
    columns = [{r: 8 * tao[r][c] for r in range(6)} for c in range(6)]
    check_flat_columns(columns, 6)
    z = 16  # exp(-2*pi*i/3)
    for row, col in product(range(6), repeat=2):
        paths = []
        for mid in range(6):
            sign = 12 * ((mid // 3) ^ (col // 3))
            for k in range(6):
                stage1 = columns[col][k] - columns[mid][k] + sign + z * int(k == 0)
                for j in range(6):
                    stage2 = columns[mid][j] - columns[row][j] - z * int(j == 0)
                    paths.append(z + stage1 + stage2)
        # Four flat six-way mixing gates scale by 1/36. Compare six times
        # the requested matrix numerator and undo the global scale.
        assert cyclotomic_sum(paths) == tuple(6*x for x in expected_numerator(row,col,z))
    # The underlying Cayley operator is I-X (x) |u><u|, u=(1,1,1)/sqrt(3).
    for g in range(6):
        assert {mul(s,g) for s in range(3,6)} == {h for h in range(6) if h//3 != g//3}
    print("mu3 electric link: Tao projector and clean qutrit sign gadget; 36 exact matrix entries.")


def real_padded_link():
    # Logical b=0,1,2 on input. Fourth input level is available padding.
    # C has squared row norms 3. Its first row selects (1,1,1,0)/sqrt(3).
    c = [[1,1,1,0], [1,-1,0,1], [1,0,-1,-1], [0,1,-1,1]]
    columns = []
    for col in range(8):
        a, b = divmod(col,4)
        phase = {}
        for row in range(8):
            d, j = divmod(row,4)
            if c[j][b]:
                phase[row] = 12 * int((-1)**(a*d) * c[j][b] < 0)
        columns.append(phase)
    check_flat_columns(columns,6)
    for m, z in [(4,18),(6,16)]:
        for col in range(6):
            logical_col = 4*(col//3) + col%3
            for row in range(8):
                common = columns[row].keys() & columns[logical_col].keys()
                paths = [columns[logical_col][j] - columns[row][j] +
                         z * (2*(j//4) if j%4 == 0 else 1) for j in common]
                actual = cyclotomic_sum(paths)
                if row % 4 == 3:
                    assert not any(actual)
                else:
                    assert actual == expected_numerator(3*(row//4) + row%4,col,z)
        print(f"mu{m} electric link: two real-sign degree-6 mixes with folded phase; both padding rows dark.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    scratch_sign()
    cube_root_link()
    real_padded_link()
