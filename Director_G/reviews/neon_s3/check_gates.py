"""Exact S3 Fourier, finite-phase, and eight-state quotient tests. Standard Python."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product


@cache
def root_power(n):
    """Integer coordinates of z^n in the basis 1,...,z^7, Phi_24=z^8-z^4+1."""
    a = [1] + [0] * 7
    for _ in range(n % 24):
        top = a[-1]
        a = [0] + a[:-1]
        a[0] -= top
        a[4] += top
    return tuple(a)


def cyclotomic_sum(exponents):
    return tuple(sum(column) for column in zip((0,) * 8, *(root_power(x) for x in exponents)))


def mul(g, h):
    a, b = divmod(g, 3)
    c, d = divmod(h, 3)
    return 3 * (a ^ c) + ((-1) ** c * b + d) % 3


def fused_first(col):
    """Rows and phases, with common scale 1/sqrt(6). Input |a,b,scratch>."""
    link, scr = divmod(col, 2)
    a, b = divmod(link, 3)
    for k in range(3):
        f3 = 8 * b * k
        end = 6 * a if k == 0 else 0
        for branch in range(2):
            if k == 0:
                row = 6 * branch + scr
                yield row, (f3 + end + 12 * a * branch) % 24
            else:
                row = 6 * a + 2 * k + branch
                yield row, (f3 + 12 * scr * branch) % 24


def last_binary(col):
    """Rows and phases of D_end T D_mid, with scale 1/sqrt(2)."""
    link, scr = divmod(col, 2)
    a, k = divmod(link, 3)
    for branch in range(2):
        if k == 0:
            yield 6 * branch + scr, (-3 + 6 * a + 12 * a * branch + 6 * branch) % 24
        else:
            yield 6 * a + 2 * k + branch, 12 * scr * branch


def check_flat_columns(columns, degree):
    assert all(len(col) == degree for col in columns)
    for j, col in enumerate(columns):
        for other in columns[:j]:
            overlap = [col[r] - other[r] for r in col.keys() & other.keys()]
            assert not any(cyclotomic_sum(overlap))


def full_fourier_and_dilation():
    first = [dict(fused_first(col)) for col in range(12)]
    last = [dict(last_binary(col)) for col in range(12)]
    check_flat_columns(first, 6)
    check_flat_columns(last, 2)
    assert all(p % 3 == 0 for col in last for p in col.values())
    for col, middle in enumerate(first):
        g, scr = divmod(col, 2)
        a, b = divmod(g, 3)
        for row in range(12):
            h, out_scr = divmod(row, 2)
            c, k = divmod(h, 3)
            actual = [p + last[i][row] for i, p in middle.items() if row in last[i]]
            # Comparison in units of 1/sqrt(12). For scalar irreps the magnitude
            # is sqrt(2)=z^3+z^(-3). A standard irrep row has magnitude 2 there.
            expected = []
            if out_scr == scr:
                if k == 0:
                    expected = [12 * a * c + 3, 12 * a * c - 3]
                elif a == c:
                    expected = [8 * k * b] * 2
            assert cyclotomic_sum(actual) == cyclotomic_sum(expected)
    # The presented Fourier rows equal unitary matrix coefficients of
    # rho(r)=diag(omega,omega^-1), rho(s)=X, since rho(g)_{i,j} =
    # delta_{i,j xor a} omega^{(-1)^j b} in the standard irrep.
    for g, h in product(range(6), repeat=2):
        a, b = divmod(g, 3)
        c, d = divmod(h, 3)
        u, v = divmod(mul(g, h), 3)
        for j in range(2):
            assert j ^ c ^ a == j ^ u
            assert ((-1) ** (j ^ c) * b + (-1) ** j * d - (-1) ** j * v) % 3 == 0
    assert all((17 * 3 * n - 3 * n) % 24 == 0 for n in range(8))
    assert root_power(17 * 8) != root_power(8)
    print("Full S3 Fourier x identity: 144 exact entries. Homogeneous degrees 6 then 2, alphabet mu24.")


def fixed_degree_padding():
    # A=F3^dagger diag(1,omega,omega). Its third power is iI.
    for col in range(3):
        paths = [[0] if j == col else [] for j in range(3)]
        for _ in range(3):
            paths = [[(p + 8 * (int(k != 0) - j*k)) % 24
                      for k in range(3) for p in paths[k]] for j in range(3)]
        for j, exponents in enumerate(paths):
            # 3 sqrt(3) i = 3 (zeta24^8 + zeta24^4)
            expected = [8,4] * (3 * int(j == col))
            assert cyclotomic_sum(exponents) == cyclotomic_sum(expected)
    print("Fixed-degree option: four degree-6 ticks, both added dummy registers restored exactly.")


def face_masks():
    def h(x, y):
        return x % 2 + 2 * (y % 2)
    return [sum(1 << i for i in (h(x,y), 4+h(x+1,y), h(x,y+1), 4+h(x,y)))
            for y in range(2) for x in range(2)]


def ring_product(z, w):
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c - b * d


def ring_sum(z, w):
    return z[0] + w[0], z[1] + w[1]


def rank_mod_prime(rows, p):
    a = [list(row) for row in rows]
    rank = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(rank,len(a)) if a[i][j] % p), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][j], -1, p)
        for i in range(rank + 1, len(a)):
            scale = a[i][j] * inv % p
            a[i] = [(x - scale * y) % p for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def quotient_echo():
    faces = face_masks()
    support = {0}
    for f in faces:
        support |= {v ^ f for v in support}
    assert len(support) == 8
    orbit = lambda v: (v in faces, v.bit_count())
    assert len({orbit(v) for v in support}) == 4
    psi = {v: (int(v == 0), 0) for v in support}
    powers = [(1, 0), (0, 1), (-1, -1)]  # 1, omega, omega^2

    def step(state):
        # The electric sign irrep has energy 2 and exp(-4pi i/3)=omega.
        out = {v: ring_product(z, powers[v.bit_count() % 3]) for v,z in state.items()}
        # Magnetic diag(omega^2,1): each factor, scaled by 2, is
        # (1+omega^2)I + (omega^2-1)X_face in the electric-bit basis.
        for f in faces:
            out = {v: ring_sum(ring_product((0,-1),z),ring_product((-2,-1),out[v^f]))
                   for v,z in out.items()}
        return out

    # Verify invariance on a basis, hence for all ticks, including future ones.
    for label in {orbit(v) for v in support}:
        image = step({v: (int(orbit(v) == label),0) for v in support})
        assert all(image[v] == image[w] for v,w in product(support, repeat=2) if orbit(v) == orbit(w))
    echoes = []
    krylov = []
    denom = 1
    for tick in range(25):
        if tick < 4:
            krylov.append([(a + 2*b) % 7 for a,b in psi.values()])
        for v in support:
            for w in support:
                if orbit(v) == orbit(w):
                    assert psi[v] == psi[w]
        if tick:
            a, b = psi[0]
            echoes.append(Fraction(a*a - a*b + b*b, denom**2))
            assert sum(a*a - a*b + b*b for a, b in psi.values()) == denom**2
        psi = step(psi)
        denom *= 16
    assert rank_mod_prime(krylov, 7) == 4
    maximum, mean = max(echoes), sum(echoes) / len(echoes)
    assert (f"{float(maximum):.6f}", f"{float(mean):.6f}") == ("0.938772", "0.414838")
    print(f"mu3: four independent Krylov vectors, eight parity boundary states, "
          f"max {float(maximum):.9f} at tick {echoes.index(maximum)+1}, mean {float(mean):.9f}")
    return echoes[0]


def first_returns():
    tree = {0, 4, 2}
    other = sorted(set(range(8)) - tree)
    inverse = [next(h for h in range(6) if mul(g,h)==0) for g in range(6)]
    chi = (2, -1, -1, 0, 0, 0)
    freq = Counter()
    for values in product(range(6), repeat=5):
        links = dict.fromkeys(tree, 0) | dict(zip(other, values))
        total = 0
        for y, x in product(range(2), repeat=2):
            h = x + 2*y
            right = 4 + (1-x) + 2*y
            top = x + 2*(1-y)
            left = 4+h
            hol = mul(mul(links[h], links[right]), mul(inverse[links[top]], inverse[links[left]]))
            total += chi[hol]
        freq[total] += 1
    result = []
    for m in (3,4,6):
        weights = [(24 // m * k, count) for k,count in freq.items()]
        # Modulus squared is a difference sum in the common cyclotomic field.
        coeff = [0]*8
        for p,n in weights:
            for q,j in weights:
                for i,x in enumerate(root_power(p-q)):
                    coeff[i] += n*j*x
        assert not any(coeff[1:])
        result.append(Fraction(coeff[0], 6**10))
    print("One-tick return probabilities for mu3, mu4, mu6:", *result)
    return result


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    full_fourier_and_dilation()
    fixed_degree_padding()
    first = quotient_echo()
    assert first == first_returns()[0]
